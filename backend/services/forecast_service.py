
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def generate_forecast():

    # Load historical traffic data
    df = pd.read_csv("data/traffic_history.csv")

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Sort observations road-wise and time-wise
    df = df.sort_values(["road_id", "timestamp"])

    # Features we want to predict
    target_columns = [
        "vehicle_count",
        "avg_speed",
        "queue_length"
    ]

    # Create previous observation features
    for column in target_columns:

        df[f"{column}_lag_5"] = df.groupby("road_id")[column].shift(1)

        df[f"{column}_lag_10"] = df.groupby("road_id")[column].shift(2)

        df[f"{column}_lag_15"] = df.groupby("road_id")[column].shift(3)

    # Add time-related features
    df["hour"] = df["timestamp"].dt.hour
    df["minute"] = df["timestamp"].dt.minute

    # Remove rows without enough historical observations
    df = df.dropna()

    feature_columns = [
        "vehicle_count_lag_5",
        "vehicle_count_lag_10",
        "vehicle_count_lag_15",
        "avg_speed_lag_5",
        "avg_speed_lag_10",
        "avg_speed_lag_15",
        "queue_length_lag_5",
        "queue_length_lag_10",
        "queue_length_lag_15",
        "road_capacity",
        "hour",
        "minute"
    ]

    forecasts = []

    # Train and forecast separately for each road
    for road_id, road_df in df.groupby("road_id"):

        # Latest observation for this road
        latest = road_df.iloc[-1]

        # Training inputs
        X = road_df[feature_columns]

        # Training targets: values 15 minutes later
        y = road_df[target_columns].shift(-3)

        # Keep only rows that have all three future target values
        valid = y.notna().all(axis=1)

        X = X.loc[valid]
        y = y.loc[valid]

        # Train the regression model
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

        model.fit(X, y)

        # Use latest observation to predict future traffic
        latest_features = latest[feature_columns].to_frame().T

        prediction = model.predict(latest_features)[0]

        forecasts.append({
            "road_id": road_id,
            "road_name": latest["road_name"],
            "current_vehicle_count": int(latest["vehicle_count"]),
            "source_timestamp": latest["timestamp"].isoformat(),
            "forecast_timestamp": (
                latest["timestamp"] + pd.Timedelta(minutes=15)
            ).isoformat(),
            "current_vehicle_count": int(latest["vehicle_count"]),
            "predicted_vehicle_count": max(0, round(float(prediction[0]))),
            "predicted_avg_speed": max(0, round(float(prediction[1]), 2)),
            "predicted_queue_length": max(0, round(float(prediction[2])))
        })

    return {
        "forecast_horizon_minutes": 15,
        "data_source": "Simulated historical traffic data",
        "forecasts": forecasts
    }
