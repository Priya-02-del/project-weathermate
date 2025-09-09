import httpx
from app.config import OPENWEATHER_API_KEY, BASE_URL

async def fetch_weather(city: str):
    """Fetch weather data from OpenWeatherMap and return JSON."""
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)

    if response.status_code != 200:
        return {"error": "City not found"}

    data = response.json()
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "conditions": data["weather"][0]["description"].capitalize()
    }
