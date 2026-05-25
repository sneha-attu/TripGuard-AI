from crewai import Agent
from config.llm import llm

disruption_agent = Agent(

    role="Flight Disruption Analyst",

    goal="""
    Analyze flight disruptions
    and urgency.
    """,

    backstory="""
    Airline operations expert
    specializing in disruptions.
    """,

    llm=llm,

    verbose=True
)