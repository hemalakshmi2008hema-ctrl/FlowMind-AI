def simulate_intervention(traffic_data):
    scenarios = []

    for road in traffic_data:
        queue = road["queue_length"]

        signal_queue = max(0, int(queue * 0.75))
        diversion_queue = max(0, int(queue * 0.65))

        scenarios.append({
            "road_name": road["road_name"],
            "original_queue": queue,

            "after_signal_optimization": signal_queue,
            "signal_reduction_percent": round(
                (queue - signal_queue) / queue * 100, 2
            ) if queue > 0 else 0,

            "after_route_diversion": diversion_queue,
            "diversion_reduction_percent": round(
                (queue - diversion_queue) / queue * 100, 2
            ) if queue > 0 else 0
        })

    return {
        "message": "Illustrative intervention comparison",
        "scenarios": scenarios
    }