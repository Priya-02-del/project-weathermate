from fastapi import FastAPI
from app.routers import weather

app = FastAPI(
    title="WeatherMate API",
    description="JSON Weather API - returns temperature, humidity, and conditions",
    version="1.0.0"
)

@app.get("/health")
def health():
    return {"ok": True}

# Include weather routes
app.include_router(weather.router, prefix="/v1")
