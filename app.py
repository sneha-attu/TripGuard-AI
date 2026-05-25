from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from pydantic import BaseModel
from typing import List

from crews.rebooking_crew import create_crew

app = FastAPI()


# FRONTEND FOLDER
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")


# OPEN MAIN PAGE
@app.get("/")
async def root():
    return FileResponse("frontend/index.html")


# REQUEST MODEL
class FlightRequest(BaseModel):

    employee_name: str
    employee_tier: str
    origin: str
    destination: str
    flight_status: str
    meeting_priority: str
    original_airline: str
    original_flight_cost: int
    max_policy_budget: int
    preferred_airlines: List[str]
    seat_preference: str
    baggage_requirement: str
    loyalty_programs: List[str]
    visa_constraints: List[str]


# AI ENDPOINT
@app.post("/rebook")
async def rebook(data: FlightRequest):

    crew = create_crew(data)

    result = await crew.kickoff_async()

    return {
        "result": str(result)
    }