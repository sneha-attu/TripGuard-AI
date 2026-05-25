from crewai import Task

from agents.disruption_agent import disruption_agent
from agents.flight_agent import flight_agent
from agents.policy_agent import policy_agent

from services.flight_selector import select_best_flight


def create_tasks(data):

    # GET BEST FLIGHTS
    best_flights = select_best_flight(data)


    disruption_task = Task(

        description=f"""
        Analyze flight disruption severity.

        Employee:
        {data.employee_name}

        Route:
        {data.origin} to {data.destination}

        Flight Status:
        {data.flight_status}

        Meeting Priority:
        {data.meeting_priority}
        """,

        expected_output="""
        Severity level and urgency.
        """,

        agent=disruption_agent
    )


    flight_task = Task(

        description=f"""
        Analyze the following flight options.

        Available Flights:

        {best_flights}

        Select the best replacement flight.

        Explain:
        - why it was selected
        - confidence score
        - risk analysis
        - policy alignment
        """,

        expected_output="""
        Recommended flight,
        confidence score,
        reasoning,
        policy alignment.
        """,

        agent=flight_agent
    )


    policy_task = Task(

        description=f"""
        Validate travel policy.

        Employee Tier:
        {data.employee_tier}

        Budget:
        {data.max_policy_budget}
        """,

        expected_output="""
        Policy approval decision.
        """,

        agent=policy_agent
    )

    return [
        disruption_task,
        flight_task,
        policy_task
    ]