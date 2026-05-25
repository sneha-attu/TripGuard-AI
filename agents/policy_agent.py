from crewai import Agent
from config.llm import llm

policy_agent = Agent(

    role="Travel Policy Officer",

    goal="""
    Validate company travel policy.
    """,

    backstory="""
    Enterprise travel compliance expert.
    """,

    llm=llm,

    verbose=True
)