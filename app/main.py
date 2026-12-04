"""
The web layer: this is where URLs ("endpoints") are defined.

Each function below is decorated with @app.get or @app.post. That decorator
tells FastAPI: "when someone sends a GET/POST request to this URL, run me."

Run it with:   uvicorn app.main:app --reload
Then open:     http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, Path

from .bazi import calculate_reading, zodiac_for_year
from .schemas import ReadingRequest, ReadingResponse, ZodiacResponse

app = FastAPI(
    title="Feng Shui SuanMing API",
    description="Get a BaZi (Four Pillars of Destiny) reading from your birth date, time and gender.",
    version="1.0.0",
)


@app.get("/", tags=["General"])
def home():
    """A friendly 'is it alive?' check. Monitoring tools love endpoints like this."""
    return {"message": "Welcome to the Feng Shui SuanMing API. Visit /docs to try it out."}


@app.post("/api/v1/readings", response_model=ReadingResponse, tags=["Fortune"])
def create_reading(request: ReadingRequest):
    """Send your birth details, get back your Four Pillars, element balance,
    lucky Feng Shui colours/directions and 10-year luck cycles."""
    return calculate_reading(
        birth_date=request.birth_date,
        birth_time=request.birth_time,
        gender=request.gender,
        name=request.name,
    )


@app.get("/api/v1/zodiac/{year}", response_model=ZodiacResponse, tags=["Fortune"])
def get_zodiac(year: int = Path(ge=1900, le=2100, examples=[2026])):
    """Look up the Chinese zodiac animal and element for a year."""
    return zodiac_for_year(year)
