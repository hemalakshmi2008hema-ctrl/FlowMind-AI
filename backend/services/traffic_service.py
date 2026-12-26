import pandas as pd

def get_traffic_data():
    df = pd.read_csv("data/traffic_data.csv")
    return df.to_dict(orient="records")