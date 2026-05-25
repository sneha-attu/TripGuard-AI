from crews.rebooking_crew import create_crew


class FlightData:

    employee_name = "John Doe"

    employee_tier = "L3"

    origin = "BLR"

    destination = "SFO"

    flight_status = "Cancelled"

    meeting_priority = "Critical"

    original_airline = "IndiGo"

    original_flight_cost = 84000

    max_policy_budget = 120000

    preferred_airlines = [
        "Air India",
        "Singapore Airlines"
    ]

    seat_preference = "Aisle"

    baggage_requirement = "2 Check-in"

    loyalty_programs = [
        "Club Vistara Gold"
    ]

    visa_constraints = [
        "No transit visa required"
    ]


data = FlightData()

crew = create_crew(data)

result = crew.kickoff()

print("\n")
print("=" * 50)
print("FINAL RESULT")
print("=" * 50)
print(result)