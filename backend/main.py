
import pandas as pd

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.traffic_service import get_traffic_data
from services.prediction_service import train_prediction_model
from services.diagnosis_service import diagnose_traffic
from services.optimization_service import optimize_route
from services.explanation_service import explain_prediction
from services.simulation_service import simulate_intervention
from services.forecast_service import generate_forecast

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

@app.get("/forecast")
def forecast_traffic():

    print("FORECAST API WAS CALLED", flush=True)

    try:
        result = generate_forecast()

        print("FORECAST COMPLETED SUCCESSFULLY", flush=True)

        return result

    except Exception as e:

        print("FORECAST ERROR:", repr(e), flush=True)

        raise
    
@app.get("/diagnose")
def diagnose_all_traffic():

    traffic_data = get_traffic_data()

    results = []

    for road in traffic_data:
        diagnosis = diagnose_traffic(road)
        results.append(diagnosis)

    return {
        "diagnoses": results
    }

@app.get("/optimize")
def optimize_traffic():

    traffic_data = get_traffic_data()

    result = optimize_route(traffic_data)

    return result

@app.get("/explain")
def explain_traffic():

    result = explain_prediction()

    return result

@app.get("/simulate")
def simulate_traffic():
    traffic_data = get_traffic_data()
    result = simulate_intervention(traffic_data)
    return result