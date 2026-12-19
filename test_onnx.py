
import joblib
import numpy as np
import pandas as pd
import onnxruntime as ort

# Load dataset
data = pd.read_excel("arrhythmia.xlsx")

features = [
    "qt_interval",
    "t_wave_inversion",
    "lf_hf_ratio",
    "p_wave_amplitude",
    "blood_pressure_dia",
    "st_elevation"
]

# Load models
sklearn_model = joblib.load("heartguard_model.pkl")
onnx_session = ort.InferenceSession("heartguard_model.onnx")

# Test first 100 samples
X = data[features].iloc[:100].astype(np.float32)

# Scikit-learn predictions
sklearn_predictions = sklearn_model.predict(X)

# ONNX predictions
input_name = onnx_session.get_inputs()[0].name
onnx_outputs = onnx_session.run(
    None,
    {input_name: X.to_numpy()}
)

onnx_predictions = np.array(onnx_outputs[0]).reshape(-1)

# Compare results
matches = np.sum(sklearn_predictions == onnx_predictions)

print("Total samples:", len(X))
print("Matching predictions:", matches)
print("All predictions match:", matches == len(X))
