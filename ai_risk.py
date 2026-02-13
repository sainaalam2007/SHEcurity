def predict_risk(location, time):
    high_risk_areas = ["isolated", "dark", "unknown"]

    if any(area in location.lower() for area in high_risk_areas) or time >= 22:
        return "HIGH RISK"
    elif time >= 18:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"