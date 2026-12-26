
def diagnose_traffic(road):

    reasons = []

    if road["vehicle_count"] > 150:
        reasons.append("High vehicle volume")

    if road["avg_speed"] < 20:
        reasons.append("Low vehicle speed")

    if road["queue_length"] > 50:
        reasons.append("Long vehicle queue")

    if road["weather"].lower() == "rain":
        reasons.append("Rainy weather")

    if not reasons:
        reasons.append("Normal traffic conditions")

    return {
        "road_name": road["road_name"],
        "possible_causes": reasons
    }
