from crewai import Crew

from agents.disruption_agent import disruption_agent
from agents.flight_agent import flight_agent
from agents.policy_agent import policy_agent

from tasks.tasks import create_tasks


def create_crew(data):

    tasks = create_tasks(data)

    crew = Crew(

        agents=[
            disruption_agent,
            flight_agent,
            policy_agent
        ],

        tasks=tasks,

        verbose=True
    )

    return crew