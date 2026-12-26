
import pandas as pd
import networkx as nx


def optimize_route(traffic_data):

    df = pd.DataFrame(traffic_data)

    graph = nx.Graph()

    # Create road connections
    road_connections = [
        ("Anna Salai", "Mount Road"),
        ("Anna Salai", "Adyar Road"),
        ("Mount Road", "Guindy Road"),
        ("Adyar Road", "Velachery Road"),
        ("Guindy Road", "Airport Road"),
        ("Velachery Road", "Airport Road"),
        ("Mount Road", "T Nagar Road"),
        ("T Nagar Road", "OMR Road"),
        ("OMR Road", "Airport Road")
    ]

    # Add connections with traffic-based weights
    for start, end in road_connections:

        start_data = df[df["road_name"] == start]
        end_data = df[df["road_name"] == end]

        if not start_data.empty and not end_data.empty:

            start_speed = max(float(start_data.iloc[0]["avg_speed"]), 1)
            end_speed = max(float(end_data.iloc[0]["avg_speed"]), 1)

            weight = (1 / start_speed) + (1 / end_speed)

            graph.add_edge(start, end, weight=weight)

    # Find the best available route
    try:
        route = nx.shortest_path(
            graph,
            source="Anna Salai",
            target="Airport Road",
            weight="weight"
        )

        return {
            "recommended_route": route,
            "message": "Best route identified using traffic-based graph weights"
        }

    except nx.NetworkXNoPath:
        return {
            "recommended_route": [],
            "message": "No available route found"
        }

    except nx.NodeNotFound:
        return {
            "recommended_route": [],
            "message": "Source or destination not found in road network"
        }
