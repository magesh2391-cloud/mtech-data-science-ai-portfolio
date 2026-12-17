# HVAC Sensor Telemetry Fault Detection & Deep Generative Synthesis

End-to-end Applied Machine Learning and Deep Architecture study addressing **predictive maintenance and fault detection** on multi-sensor residential HVAC telemetry.

## Highlights
- **Dataset (`data/hvac_dataset.csv`)**: 3,000 operational HVAC telemetry records across 6 sensor channels (`IndoorTemp`, `OutdoorTemp`, `Humidity`, `Pressure`, `FanRPM`, `PowerConsumption`) and binary `Fault` labels.
- **Supervised Deep Architecture (`hvac_fault_detection_mlp.ipynb`)**: Benchmarks a **Multi-Layer Perceptron (`64x32` ReLU `MLPClassifier`, Adam)** against a **Logistic Regression** baseline using `StandardScaler` pipelines, `F1-Score`, `Precision`, `Recall`, Confusion Matrices, and `ROC-AUC`.
- **Unsupervised Deep Generative Architecture (`docs/`)**: Designs **Variational Autoencoder (VAE)** anomaly reconstruction and **Generative Adversarial Network (GAN)** rare-fault data synthesis workflows to overcome severe failure-class imbalance in Building Management Systems (BMS).
