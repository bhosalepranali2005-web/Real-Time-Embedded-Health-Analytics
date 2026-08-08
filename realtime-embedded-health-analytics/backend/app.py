from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load serialized pipeline artifacts
artifacts = joblib.load('../models/health_rf_model.pkl')
model = artifacts['model']
scaler = artifacts['scaler']
percentiles = artifacts['percentiles']

RISK_MAPPING = {0: "Low Risk", 1: "Moderate Risk", 2: "High Risk"}

def compute_percentile_rank(feature_name, value):
    p25, p50, p75 = percentiles[feature_name]
    if value < p25: return "< 25th percentile"
    elif value < p50: return "25th - 50th percentile"
    elif value < p75: return "50th - 75th percentile"
    else: return "> 75th percentile"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    
    required_keys = ['heart_rate', 'spo2', 'body_temp', 'step_count', 'activity_level']
    if not all(k in data for k in required_keys):
        return jsonify({'error': 'Missing required telemetry fields'}), 400

    features = np.array([[
        data['heart_rate'],
        data['spo2'],
        data['body_temp'],
        data['step_count'],
        data['activity_level']
    ]])
    
    scaled_features = scaler.transform(features)
    prediction = model.predict(scaled_features)[0]
    probabilities = model.predict_proba(scaled_features)[0].tolist()

    # Calculate percentile rankings for health metrics
    rankings = {k: compute_percentile_rank(k, data[k]) for k in required_keys}

    return jsonify({
        'status': 'success',
        'evaluation': {
            'risk_level': RISK_MAPPING[prediction],
            'confidence': round(float(np.max(probabilities)), 4),
            'risk_class_id': int(prediction)
        },
        'percentile_rankings': rankings
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)