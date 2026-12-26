import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def train_prediction_model():

    df = pd.read_csv("data/traffic_data.csv")

    df["congestion"] = (
        (df["avg_speed"] < 20) &
        (df["vehicle_count"] > 100)
    ).astype(int)

    X = df[["vehicle_count", "avg_speed", "road_capacity", "queue_length"]]
    y = df["congestion"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    return model