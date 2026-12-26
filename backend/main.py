
import pandas as pd

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.traffic_service import get_traffic_data
from services.prediction_service import train_prediction_model


app = FastAPI(
    title="FlowMind AI",
    description="Predictive and Explainable Traffic Intelligence System",
    version="1.0.0"
)


# Allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FlowMind AI",
        "status": "Backend Running Successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "FlowMind AI"
    }


@app.get("/traffic")
def traffic():
    return {
        "traffic_data": get_traffic_data()
    }


@app.get("/predict")
def predict_traffic():

    model = train_prediction_model()

    traffic_data = get_traffic_data()
    df = pd.DataFrame(traffic_data)

    features = df[
        ["vehicle_count", "avg_speed", "road_capacity", "queue_length"]
    ]

    predictions = model.predict(features)

    results = []

    for i, prediction in enumerate(predictions):
        results.append({
            "road_name": df.iloc[i]["road_name"],
            "congestion": "High" if prediction == 1 else "Low"
        })

    return {"predictions": results}
