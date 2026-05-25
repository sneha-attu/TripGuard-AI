from services.mock_flights import mock_flights
from services.confidence_engine import calculate_confidence


def calculate_score(flight, data):

    score = 100

    # cheaper better
    score -= flight["price"] / 100

    # lower delay better
    score -= flight["delay_risk"] * 10

    # preferred airline
    if flight["airline"] in data.preferred_airlines:
        score += 20

    # direct flight
    if flight["stops"] == 0:
        score += 15

    return score


def select_best_flight(data):

    valid_flights = []

    for flight in mock_flights:

        if (
            flight["origin"] == data.origin
            and
            flight["destination"] == data.destination
            and
            flight["price"] <= data.max_policy_budget
        ):

            score = calculate_score(flight, data)

            flight["score"] = score

            flight["confidence"] = calculate_confidence(
                flight,
                data
            )

            valid_flights.append(flight)


    valid_flights.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return valid_flights