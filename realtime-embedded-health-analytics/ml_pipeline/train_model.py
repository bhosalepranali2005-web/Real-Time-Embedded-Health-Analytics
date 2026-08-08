import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Set seed for reproducibility
np.random.seed(42)
N_SAMPLES = 2000

# 1. Generate Synthetic Health Telemetry Dataset
heart_rate = np.random.normal(75, 12, N_SAMPLES)
spo2 = np.random.uniform(90, 100, N_SAMPLES)
body_temp = np.random.normal(36.8, 0.6, N_SAMPLES)
step_count = np.random.poisson(250, N_SAMPLES)
activity_level = np.random.choice([0, 1, 2], size=N_SAMPLES, p=[0.5, 0.35, 0.15])

# Calculate composite risk score to assign labels
# Risk Categories: 0 = Low Risk, 1 = Moderate Risk, 2 = High Risk
risk_score = (
    (heart_rate > 90).astype(int) * 2 +
    (spo2 < 94).astype(int) * 3 +
    (body_temp > 37.5).astype(int) * 2 +
    (step_count < 100).astype(int) * 1
)

labels = np.where(risk_score >= 4, 2, np.where(risk_score >= 2, 1, 0))

df = pd.DataFrame({
    'heart_rate': heart_rate,
    'spo2': spo2,
    'body_temp': body_temp,
    'step_count': step_count,
    'activity_level': activity_level,
    'risk_label': labels
})

# 2. Train Random Forest Pipeline
X = df.drop(columns=['risk_label'])
y = df['risk_label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

clf = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=8)
clf.fit(X_train_scaled, y_train)

# 3. Compute Percentile Distribution Metadata for Telemetry
percentiles = {col: np.percentile(df[col], [25, 50, 75]).tolist() for col in X.columns}

# 4. Save Artifacts
model_artifacts = {
    'model': clf,
    'scaler': scaler,
    'percentiles': percentiles
}

joblib.dump(model_artifacts, '../models/health_rf_model.pkl')
print("Model training complete. Saved to ../models/health_rf_model.pkl")