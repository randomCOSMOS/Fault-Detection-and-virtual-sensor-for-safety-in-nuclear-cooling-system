# Abstract:
Reliable sensor measurements are critical for safe operation of nuclear reactor cooling systems, as they directly influence protection logic such as SCRAM and emergency core cooling actuation. However, sensors are prone to drift, bias, noise, and failures, which can cause incorrect state estimation and unsafe control actions. This project proposes an AI‑based fault detection framework using virtual sensors to enhance the reliability of nuclear cooling instrumentation. Due to restricted access to real nuclear data, a multi‑source dataset strategy is adopted: (i) physics‑based digital twin (ODE model), (ii) MATLAB/Simulink cooling‑loop simulation with fault injection, and (iii) the Tennessee Eastman Process (TEP) benchmark for validation. A GRU/LSTM virtual sensor predicts expected sensor values, and residual‑based anomaly detection identifies faults, followed by fault classification. A nuclear safety layer estimates sensor health, severity, and safety impact, while SHAP‑based explainable AI provides interpretable alarms. The system aims to detect faults early, reduce false alarms during transients, and improve nuclear plant safety and reliability.
# Introduction:
Nuclear power plants rely on highly sensitive instrumentation to continuously monitor the reactor coolant system (RCS). Sensors measuring temperature, pressure, and flow directly influence safety mechanisms such as reactor trip (SCRAM), loss‑of‑coolant accident (LOCA) detection, and emergency core cooling system (ECCS) actuation. Any incorrect sensor reading can therefore result in unsafe control actions or unnecessary plant shutdowns.

However, physical sensors are prone to drift, bias, noise, ageing, and sudden failure. These faults often develop slowly and are difficult to detect using traditional rule‑based or threshold methods. In complex nuclear systems with tightly coupled variables, a single faulty sensor can mislead operators and protection logic, increasing safety risk and reducing plant reliability.

To address this challenge, this project proposes an AI‑based fault detection and diagnosis system using virtual sensors for nuclear cooling instrumentation. A virtual sensor estimates the expected value of a physical sensor using correlated measurements from other instruments. Any mismatch between the real and predicted values forms a residual, which is used as a fault signature.
# Literature Survey (outdated):
| S. No | Title (Journal, Author, Year)                                                                                                              | Methodology (Summary)                                                   | Identification of Gaps & Limitations                                        | Result (Include relevant metrics)                                    |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1     | AI-Driven Fault Detection and Diagnostics in Nuclear Power Plant Control Systems: A Review (Sarcouncil J. Eng. & CS, Bonsu & Adeoye, 2025) | Review of SVM, CNN, LSTM, AE, and hybrid digital twins for nuclear FDD. | Data scarcity, black-box AI, lack of XAI, and cybersecurity risks.          | Shows AI improves early fault detection and system reliability.      |
| 2     | Sensor Anomaly Detection in Nuclear Power Plant Using Deep LSTM Denoising Autoencoder (IEEE Sensors, Gandhimathinathan, 2024)              | Deep LSTM Denoising Autoencoder with Isolation Forest.                  | Handling sensor error drift without physical soft sensor redundancy.        | Detects drifts as low as 2×10⁻³; recovers temporal features.         |
| 3     | A Digital Twin Framework for Nuclear Power Equipment Maintenance (Digital Twin, Zhang et al., 2025)                                        | Multi-physics digital twin integration with real-time state monitoring. | Fragmented optimization and reliance on manual periodic inspections.        | High state-monitoring accuracy validated on cooling water pumps.     |
| 4     | Edge Temporal Digital Twin Network for Sensor-Driven Fault Detection in Nuclear Systems (Sensors, Wang, 2025)                              | Edge Digital Twin with graph neural networks for continuous variables.  | Data privacy restrictions and static treatment of sensor data.              | Top accuracy and F1 score in non-sharing data environments.          |
| 5     | Early Fault Detection in Nuclear Systems: A Digital Engineering Approach (IEEE OJSE, Smith, 2025)                                          | Integration of digital twins, MBSE, AI, and Extended Reality (XR).      | Lack of real-time virtual environment access for plant operators.           | Demonstrated significant improvements in early risk reduction.       |
| 6     | Virtual Sensor-Based Fault Detection Framework for District Heating Systems (SDU, Bank, 2024)                                              | Digital twin virtual sensors estimating mass flow via clustering.       | Complex fault localization without hardware sensor redundancy.              | Accurately distinguishes local versus upstream systemic faults.      |
| 7     | A Sensor Fault Detection and Imputation Framework for Electrical Grids (IEEE, Schmidt, 2024)                                               | Data-driven virtual sensor imputation strategy.                         | Algorithm failures caused by missing or inaccurate real-time data.          | Successfully detects and imputes fatal hardware sensor failures.     |
| 8     | Multi-Working States Sensor Anomaly Detection Using Deep Learning (PMC, Zhao, 2025)                                                        | LSTM networks with dynamic input-selection via prediction errors.       | Inadequately labeled datasets and shifting machine operational states.      | Isolated drift anomalies with reduced redundant sensor influence.    |
| 9     | Anomaly Detection with Machine Learning in Large-Scale Power Grids (arXiv, Pagnier, 2025)                                                  | Supervised/unsupervised ML (LSTM, MLPC) for transient analysis.         | Spotting rare, instantaneous anomalies during extreme operational limits.   | High performance identifying maximal multidimensional deviations.    |
| 10    | Virtual-Structure-Based Type-3 Fuzzy System for Predictive Sensor Detection (IEEE, Alizadeh, 2024)                                         | Type-3 fuzzy logic with model predictive control and virtual structure. | Traditional methods require full dynamic models and do post-event analysis. | Real-time active compensation while maintaining system stability.    |
| 11    | AI-Based Fault Detection and Predictive Analysis for Smart Power Systems (WCU, Das, 2025)                                                  | Hybrid deep learning (CNN, LSTM, BiLSTM) with sliding windows.          | Traditional regression models fail on non-linear temporal patterns.         | High classification accuracy on image-transformed fault data.        |
| 12    | Comprehensive Review of AI Integration for Fault Detection (MDPI Energies, Liu, 2025)                                                      | Review of hybrid AI models and reinforcement learning frameworks.       | Class imbalance and poor data noise extraction capabilities.                | Deep learning maintained >98.5% accuracy under 10dB noise.           |
| 13    | AI-Based Fault Detection and Diagnosis in High Voltage Equipment (ResearchGate, Patel, 2025)                                               | Supervised CNNs + unsupervised autoencoders in edge-cloud architecture. | Conventional static thresholds miss subtle precursors and sensor drift.     | Millisecond-level alarms at the edge with minimized false positives. |
# Research Gaps:
•Lack of real nuclear sensor fault datasets by using multi‑source digital twin and benchmark data.
•Black‑box AI models by integrating explainable AI (SHAP) for transparent fault decisions.
•No safety‑aware interpretation by linking sensor faults to nuclear protection logic (SCRAM, ECCS, LOCA).
•High false alarms during normal reactor transients by learning transient‑aware patterns using deep time‑series models.
•No fault severity estimation by introducing severity and safety‑impact scoring.
•Absence of sensor redundancy by implementing AI‑based virtual sensors.
•No continuous sensor health tracking by generating a real‑time sensor health index.
•Lack of cross‑dataset validation by testing the same AI pipeline on ODE, Simulink, and TEP data.
•No residual‑driven hybrid frameworks by combining virtual sensors with residual‑based anomaly detection.
# Objectives:
•To develop an AI-based virtual sensor framework to estimate safety-critical nuclear cooling parameters (temperature, pressure, flow) using correlated reactor measurements.
•To detect early sensor faults by analyzing residuals between measured and predicted signals using ML and statistical anomaly detection.
•To classify sensor fault patterns such as drift, bias, noise, stuck-at faults, and signal dropout for accurate diagnosis.
•To assess fault severity and safety impact by linking detected faults with nuclear protection functions (SCRAM, LOCA detection, ECCS actuation).
•To minimize false alarms during normal reactor transients by differentiating true plant dynamics from sensor degradation.
•To enhance decision transparency using explainable AI (SHAP) for operator and regulatory confidence.
•To monitor sensor health continuously and generate reliability/health scores to support predictive maintenance.
# Justification for Project SDG:
SDG 7: Affordable and Clean Energy aims to ensure reliable, sustainable, and modern energy for all. Nuclear power is a major source of low‑carbon, base‑load electricity, but its safe and continuous operation depends on highly reliable sensor systems in the reactor cooling loop. Sensor faults such as drift, bias, and noise can lead to incorrect plant state estimation, false reactor trips, or delayed safety actions, which reduce plant availability and increase operational costs.

This project supports SDG 7 by developing an AI‑based, safety‑aware fault detection system that:
- Improves reliability of nuclear cooling instrumentation
- Reduces unplanned shutdowns and false alarms
- Enhances early fault detection and maintenance planning
- Increases operational safety and system efficiency

By strengthening the safety and reliability of nuclear power plants, the proposed system contributes to sustainable, affordable, and clean energy production.

# References:
[1] **Schmidt, T.**, “A sensor fault detection and imputation framework for electrical grids,” _IEEE Transactions on Smart Grid_, 2024.
[2] **Zhao, Y.**, “Multi-working states sensor anomaly detection using deep learning,” _IEEE Access_, 2025.
[3] **Gandhimathinathan, S.**, “Sensor anomaly detection in nuclear power plant using deep LSTM denoising autoencoder,” _IEEE Sensors Journal_, 2024.
[4] **Bonsu, J. O., & Adeoye, M. B.**, “AI-Driven fault detection and diagnostics in nuclear power plant control systems: A review,” _Sarcouncil Journal of Engineering and Computer Sciences_, vol. 4, no. 9, pp. 552–559, 2025.
[5] **Zhang, H., et al.**, “A digital twin framework for nuclear power equipment maintenance,” _Digital Twin_, 2025.
[6] **Wang, L.**, “Edge temporal digital twin network for sensor-driven fault detection in nuclear systems,” _Sensors_, 2025.
[7] **Smith, J.**, “Early fault detection in nuclear systems: A digital engineering approach,” _IEEE Open Journal of Systems Engineering_, 2025.
[8] **Bank, M.**, “Virtual sensor-based fault detection framework for district heating systems,” _Energy Informatics_, 2024.
[9] **Alizadeh, M.**, “Virtual-structure-based type-3 fuzzy system for predictive sensor fault detection,” _IEEE Transactions on Industrial Electronics_, 2024.
[10] **Li, X., Zhang, Y., & Chen, G.**, “Digital twin-driven predictive maintenance for complex industrial systems,” _IEEE Access_, 2023.
[11] **Kaur, D., Singh, J., & Kaur, P.**, “Deep learning-based anomaly detection for industrial cyber-physical systems,” _Engineering Applications of Artificial Intelligence_, 2023.
[12] **Kim, J., Park, S., & Lee, H.**, “Physics-informed digital twin framework for monitoring industrial process systems,” _Journal of Process Control_, 2024.
[13] **Ahmed, S., Hassan, M., & Khan, R.**, “Machine learning-based sensor fault detection for critical infrastructure monitoring,” _Applied Energy_, 2023.





