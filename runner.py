from crews.rebooking_crew import create_crew


def run_tripguard(data):

    crew = create_crew(data)

    result = crew.kickoff()

    return str(result)