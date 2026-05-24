from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load trained model
model = joblib.load("models/final_model.pkl")

app = FastAPI()

# Input schema
class BatteryFeatures(BaseModel):
    cycle: float
    ambient_temperature: float
    voltage_measured: float
    current_measured: float
    temperature_measured: float
    current_load: float
    voltage_load: float
    time: float

@app.post("/predict_status")
def predict_status(features: BatteryFeatures):
    # Convert input to numpy array
    X = np.array([[features.cycle,
                   features.ambient_temperature,
                   features.voltage_measured,
                   features.current_measured,
                   features.temperature_measured,
                   features.current_load,
                   features.voltage_load,
                   features.time]])
    
    # Predict capacity
    predicted_capacity = float(model.predict(X)[0])
    
    # Decide status based on thresholds
    if predicted_capacity >= 1.5:
        status = "Healthy"
    elif predicted_capacity >= 1.38:
        status = "Needs Attention"
    else:
        status = "Red Flag"
    
    return {
        "predicted_capacity": predicted_capacity,
        "battery_status": status
    }