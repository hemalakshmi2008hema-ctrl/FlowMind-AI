
import pandas as pd
import shap

from services.prediction_service import train_prediction_model
from services.traffic_service import get_traffic_data


def explain_prediction():
    
    traffic_data = get_traffic_data()
    df = pd.DataFrame(traffic_data)

    features = df[
        ["vehicle_count", "avg_speed", "road_capacity", "queue_length"]
    ]

    model = train_prediction_model()

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(features)

    explanations = []

    for i, road in df.iterrows():

        values = shap_values[i]

        if len(values.shape) == 2:
            values = values[:, 1]

        feature_impact = {}

        feature_names = features.columns

        for j, feature in enumerate(feature_names):
            feature_impact[feature] = round(float(values[j]), 4)

        explanations.append({
            "road_name": road["road_name"],
            "feature_impact": feature_impact
        })

    return {"explanations": explanations}
