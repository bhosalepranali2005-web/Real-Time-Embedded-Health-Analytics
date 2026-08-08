
# Real-Time Embedded Health Analytics

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Embedded C](https://img.shields.io/badge/Embedded_C-A8B9CC?style=flat&logo=c&logoColor=white)](https://en.cppreference.com/w/c)
[![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)

A predictive health risk evaluation pipeline leveraging **Random Forest classification** on simulated sensor telemetry to yield real-time risk stratification and percentile ranking.

---

## Key Features

- **Embedded C Telemetry Simulation:** Lightweight C routines to capture and format biometric telemetry (Heart Rate, SpO2, Body Temp, Step Count).
- **Random Forest Machine Learning:** Trained Scikit-Learn model classifying health risk into *Low*, *Moderate*, and *High* tiers.
- **Percentile Ranking Engine:** Contextualizes incoming biometric values against baseline population distributions.
- **RESTful Inference API:** Flask backend accepting sensor payloads and returning instant JSON diagnostics.

---

## Architecture Overview

1. **Sensor Node (C):** Samples biometric hardware interfaces and serializes data to JSON.
2. **Inference Backend (Flask):** Scaled pre-processing pipeline standardizes inputs.
3. **ML Classifier:** Evaluates risk metrics and returns confidence scores and comparative percentile buckets.

---

## Quickstart

### 1. Embedded C Simulation
Compile and test the telemetry module:
```bash
gcc -o telemetry firmware/sensor_telemetry.c
./telemetry
