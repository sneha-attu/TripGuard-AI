def calculate_confidence(flight, data):

    confidence = 0.50


    # preferred airline
    if flight["airline"] in data.preferred_airlines:
        confidence += 0.15


    # budget fit
    if flight["price"] <= data.max_policy_budget:
        confidence += 0.10


    # lower delay risk
    if flight["delay_risk"] <= 2:
        confidence += 0.15


    # direct flight
    if flight["stops"] == 0:
        confidence += 0.05


    # seat available
    if flight["seat_available"]:
        confidence += 0.05


    # confidence cap
    confidence = min(confidence, 0.99)

    return round(confidence, 2)