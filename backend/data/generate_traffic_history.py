
import pandas as pd
import numpy as np

# Make the generated data reproducible
np.random.seed(42)

# Our 8 roads
roads = [
    ("R1", "Anna Salai", 200),
    ("R2", "Mount Road", 220),
    ("R3", "Guindy Road", 180),
    ("R4", "OMR Road", 200),
    ("R5", "Velachery Road", 150),
    ("R6", "Airport Road", 220),
    ("R7", "Adyar Road", 180),
    ("R8", "T Nagar Road", 200)
]

# Generate observations every 5 minutes for 3 days
timestamps = pd.date_range(
    start="2026-12-23 00:00:00",
    periods=3 * 24 * 12,
    freq="5min"
)

records = []

for road_id, road_name, capacity in roads:

    for timestamp in timestamps:

        hour = timestamp.hour

        # Morning and evening traffic peaks
        morning_peak = np.exp(-((hour - 9) ** 2) / 8)
        evening_peak = np.exp(-((hour - 18) ** 2) / 8)

        traffic_level = 0.3 + 0.5 * (
            morning_peak + evening_peak
        )

        # Generate vehicle count
        vehicle_count = int(
            capacity * traffic_level
            + np.random.normal(0, 8)
        )

        vehicle_count = max(5, vehicle_count)

        # Estimate average speed
        avg_speed = max(
            5,
            55 - (vehicle_count / capacity) * 40
            + np.random.normal(0, 3)
        )

        # Estimate queue length
        queue_length = max(
            0,
            int((vehicle_count / capacity) * 80
                + np.random.normal(0, 5))
        )

        records.append({
            "road_id": road_id,
            "road_name": road_name,
            "timestamp": timestamp,
            "vehicle_count": vehicle_count,
            "avg_speed": round(avg_speed, 2),
            "road_capacity": capacity,
            "queue_length": queue_length
        })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save the historical data
df.to_csv("data/traffic_history.csv", index=False)

print("Traffic history dataset generated successfully!")
print("Total records:", len(df))
print(df.head())
