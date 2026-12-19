
import joblib
from skl2onnx import to_onnx
from skl2onnx.common.data_types import FloatTensorType

# Load trained model
model = joblib.load("heartguard_model.pkl")

# Convert model to ONNX
onnx_model = to_onnx(
    model,
    initial_types=[
        ("input", FloatTensorType([None, 6]))
    ],
    options={id(model): {"zipmap": False}},
    target_opset=17
)

# Save ONNX model
with open("heartguard_model.onnx", "wb") as file:
    file.write(onnx_model.SerializeToString())

print("Model converted successfully!")
print("Saved as: heartguard_model.onnx")
