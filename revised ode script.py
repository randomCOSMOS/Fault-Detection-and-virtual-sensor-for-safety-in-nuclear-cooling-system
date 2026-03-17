import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

DT = 0.1
T_STOP = 200
TIME = np.arange(0, T_STOP + DT, DT)

RPM_INITIAL = 1500
RPM_FINAL = 3000
RPM_STEP_TIME = 5

TIN_CLEAN = 280
VALVE_POS = 0.8

TAU_F = 8
TAU_TOUT = 5
TAU_P = 6

K_F_RPM = 0.01
K_TOUT_F = 0.05
K_P_F = 2
K_P_V = 1

DRIFT = 0.02

BIAS = {
    "RPM": 5,
    "F": 0.1,
    "P": 0.5,
    "Tin": 2,
    "Tout": 2,
    "V": 0
}

NOISE = {
    "RPM": 0.01,
    "F": 0.02,
    "P": 0.02,
    "Tin": 0.02,
    "Tout": 0.02,
    "V": 0.003
}

RPM_STUCK = 2500
F_STUCK = 4.5
TOUT_STUCK = 300
P_STUCK = 150

def rpm_command(t):
    return RPM_INITIAL if t < RPM_STEP_TIME else RPM_FINAL

def reactor_ode(t, y):

    F, Tout, P = y
    RPM = rpm_command(t)

    dF_dt = (K_F_RPM * RPM - F) / TAU_F
    dTout_dt = ((TIN_CLEAN + K_TOUT_F * F) - Tout) / TAU_TOUT
    dP_dt = ((K_P_F * F - K_P_V * VALVE_POS) - P) / TAU_P

    return [dF_dt, dTout_dt, dP_dt]

F0 = K_F_RPM * RPM_INITIAL
Tout0 = TIN_CLEAN + K_TOUT_F * F0
P0 = K_P_F * F0 - K_P_V * VALVE_POS

y0 = [F0, Tout0, P0]

solution = solve_ivp(
    reactor_ode,
    [0, T_STOP],
    y0,
    t_eval=TIME,
    method="RK45"
)

F_clean = solution.y[0]
Tout_clean = solution.y[1]
P_clean = solution.y[2]

RPM_clean = np.array([rpm_command(t) for t in TIME], dtype=float)
Tin_clean = np.full_like(TIME, TIN_CLEAN, dtype=float)
V_clean = np.full_like(TIME, VALVE_POS, dtype=float)

F = F_clean.copy()
Tout = Tout_clean.copy()
P = P_clean.copy()
RPM = RPM_clean.copy()
Tin = Tin_clean.copy()
V = V_clean.copy()

np.random.seed(42)

F += np.random.normal(0, NOISE["F"], len(TIME))
Tout += np.random.normal(0, NOISE["Tout"], len(TIME))
P += np.random.normal(0, NOISE["P"], len(TIME))
RPM += np.random.normal(0, NOISE["RPM"], len(TIME))
Tin += np.random.normal(0, NOISE["Tin"], len(TIME))
V += np.random.normal(0, NOISE["V"], len(TIME))

fault_label = np.zeros(len(TIME))

bias_mask = (TIME >= 60)
drift_mask = (TIME >= 60) & (TIME < 120)
stuck_mask = (TIME >= 120) & (TIME < 140)
dropout_mask = (TIME >= 140) & (TIME <= 150)
post_dropout_mask = (TIME > 150)

drift = DRIFT * np.clip(TIME - 60, 0, 60)

RPM[bias_mask] += BIAS["RPM"] + drift[bias_mask]
F[bias_mask] += BIAS["F"] + drift[bias_mask]
P[bias_mask] += BIAS["P"] + drift[bias_mask]
Tin[bias_mask] += BIAS["Tin"] + drift[bias_mask]
Tout[bias_mask] += BIAS["Tout"] + drift[bias_mask]

fault_label[drift_mask] = 1

RPM[stuck_mask] = RPM_STUCK
F[stuck_mask] = F_STUCK
Tout[stuck_mask] = TOUT_STUCK
P[stuck_mask] = P_STUCK

fault_label[stuck_mask] = 3

Tin[dropout_mask] = np.nan
Tout[dropout_mask] = np.nan
F[dropout_mask] = np.nan
P[dropout_mask] = np.nan
RPM[dropout_mask] = np.nan
V[dropout_mask] = np.nan

fault_label[dropout_mask] = 4

RPM[post_dropout_mask] = RPM_STUCK
F[post_dropout_mask] = F_STUCK
Tout[post_dropout_mask] = TOUT_STUCK
P[post_dropout_mask] = P_STUCK

fault_label[post_dropout_mask] = 3

df = pd.DataFrame({
    "Time": TIME,
    "Tin": Tin,
    "Tout": Tout,
    "P": P,
    "F": F,
    "RPM": RPM,
    "V": V,
    "fault_label": fault_label
})

df.to_csv("./Data/Reactor_ODE_Final.csv", index=False)

print("ODE simulation completed: Reactor_ODE_Final.csv")