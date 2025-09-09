# 🌦 WeatherMate – JSON Weather API

## 🚀 Setup
1. Clone project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your OpenWeather API key in `.env`
   ```
   OPENWEATHER_API_KEY=your_api_key
   ```
4. Run server:
   ```bash
   uvicorn app.main:app --reload
   ```

## 📌 Endpoints
- **Health Check:**  
  GET `/health`
- **Weather:**  
  GET `/v1/weather?city=London`

## ✅ Example Response
```json
{
  "city": "London",
  "temperature": 18.5,
  "humidity": 72,
  "conditions": "Cloudy"
}
```
