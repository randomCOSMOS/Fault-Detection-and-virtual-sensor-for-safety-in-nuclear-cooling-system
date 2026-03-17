
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

# ============================================================
# Calibrated ODE generator
# ------------------------------------------------------------
# Purpose:
#   Generate ODE data that follows the Simulink reference
#   as closely as possible, while keeping the model structure
#   aligned with the provided transfer-function description.
#
# Key calibration assumption:
#   The Simulink CSV appears to use a shared additive disturbance
#   (noise / bias / drift) across many channels. We infer that
#   disturbance from Tin because Tin is nominally constant at 280 C.
#
# Inputs:
#   - Simulink CSV used as reference for disturbance / fault timing
#
# Outputs:
#   - updated_ode_output_calibrated.csv
#   - updated_ode_output_calibrated.npz
# ============================================================

SIMULINK_CSV = "Simulink data.csv"
OUT_CSV = "updated_ode_output_calibrated.csv"
OUT_NPZ = "updated_ode_output_calibrated.npz"

# Nominal parameters calibrated from the reference data
DT = 0.1
T_STOP = 200.0

RPM_INITIAL = 1500.0
RPM_FINAL = 3000.0   # calibrated from the reference CSV
RPM_STEP_TIME = 5.0

TIN_NOMINAL = 280.0
V_NOMINAL = 0.8

TAU_F = 8.0
K_F_RPM = 0.01

TAU_TOUT = 5.0
K_TOUT_F = 0.05

TAU_P = 6.0
K_P_F = 2.0
K_P_V = 1.0

K_L = 0.01
P_REFERENCE = 150.0

# Fault values
RPM_STUCK = 2500.0
F_STUCK = 5.0
TOUT_STUCK = 300.0
P_STUCK = 150.0


def infer_time_vector(df: pd.DataFrame, dt: float = DT) -> np.ndarray:
    if "t" in df.columns:
        return df["t"].to_numpy(dtype=float)
    return np.arange(len(df), dtype=float) * dt


def rpm_command(t: float) -> float:
    return RPM_INITIAL if t < RPM_STEP_TIME else RPM_FINAL


def reactor_ode(t: float, y: np.ndarray) -> list[float]:
    F, Tout, P, L = y
    rpm = rpm_command(t)

    dF_dt = (K_F_RPM * rpm - F) / TAU_F
    dTout_dt = ((TIN_NOMINAL + K_TOUT_F * F) - Tout) / TAU_TOUT
    dP_dt = ((K_P_F * F - K_P_V * V_NOMINAL) - P) / TAU_P
    dL_dt = K_L * (P - P_REFERENCE)

    return [dF_dt, dTout_dt, dP_dt, dL_dt]


def main() -> None:
    sim_df = pd.read_csv(SIMULINK_CSV)
    t = infer_time_vector(sim_df, DT)

    # Shared additive disturbance inferred from Tin.
    # Tin is nominally constant in the model description, so
    # Tin - 280 is treated as the disturbance profile.
    if "Tin" in sim_df.columns:
        shared_disturbance = sim_df["Tin"].to_numpy(dtype=float) - TIN_NOMINAL
    else:
        shared_disturbance = np.zeros_like(t)

    # Fault labels are used to keep timing aligned with the reference.
    if "fault_label" in sim_df.columns:
        fault_label = sim_df["fault_label"].to_numpy(dtype=int)
    else:
        fault_label = np.zeros_like(t, dtype=int)

    # Initial conditions on the nominal (disturbance-removed) states.
    # The reference file strongly suggests near-zero plant starts.
    y0 = [0.0, 0.0, 0.0, 0.0]

    sol = solve_ivp(
        reactor_ode,
        (float(t[0]), float(t[-1])),
        y0,
        t_eval=t,
        method="RK45",
        rtol=1e-7,
        atol=1e-9,
    )

    F_nom, Tout_nom, P_nom, L_nom = sol.y

    # Build nominal channels
    rpm_nom = np.where(t < RPM_STEP_TIME, RPM_INITIAL, RPM_FINAL)
    tin_nom = np.full_like(t, TIN_NOMINAL, dtype=float)
    v_nom = np.full_like(t, V_NOMINAL, dtype=float)

    # Apply the inferred shared disturbance so the ODE output follows
    # the same noise / bias / drift pattern as the Simulink reference.
    out = pd.DataFrame({
        "t": t,
        "Tin": tin_nom + shared_disturbance,
        "Tout": Tout_nom + shared_disturbance,
        "P": P_nom + shared_disturbance,
        "F": F_nom + shared_disturbance,
        "RPM": rpm_nom + shared_disturbance,
        "V": v_nom + shared_disturbance,
        "L": L_nom + shared_disturbance,
        "fault_label": fault_label,
    })

    # Fault enforcement aligned to the reference fault labels
    mask_stuck = fault_label == 3
    out.loc[mask_stuck, ["RPM", "F", "Tout", "P"]] = [
        RPM_STUCK, F_STUCK, TOUT_STUCK, P_STUCK
    ]

    mask_dropout = fault_label == 4
    out.loc[mask_dropout, ["Tin", "Tout", "P", "F", "RPM", "V", "L"]] = 0.0

    # Save results
    out.to_csv(OUT_CSV, index=False)
    np.savez(
        OUT_NPZ,
        t=out["t"].to_numpy(),
        Tin=out["Tin"].to_numpy(),
        Tout=out["Tout"].to_numpy(),
        P=out["P"].to_numpy(),
        F=out["F"].to_numpy(),
        RPM=out["RPM"].to_numpy(),
        V=out["V"].to_numpy(),
        L=out["L"].to_numpy(),
        fault_label=out["fault_label"].to_numpy(),
    )

    print(f"Saved: {OUT_CSV}")
    print(f"Saved: {OUT_NPZ}")


if __name__ == "__main__":
    main()
