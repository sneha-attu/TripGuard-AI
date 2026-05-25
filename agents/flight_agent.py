from crewai import Agent
from config.llm import llm

flight_agent = Agent(

    role="Flight Intelligence Specialist",

    goal="""
    Suggest best alternative flights.
    """,

    backstory="""
    Airline routing and travel expert.
    """,

    llm=llm,

    verbose=True
)