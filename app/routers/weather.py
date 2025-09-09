from fastapi import APIRouter, Query
from app.services.weather_service import fetch_weather

router = APIRouter()

@router.get("/weather")
async def get_weather(city: str = Query(..., min_length=6)):
    return await fetch_weather(city)
