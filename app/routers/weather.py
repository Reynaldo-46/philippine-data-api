from fastapi import APIRouter, HTTPException, Query
import httpx
import os
from typing import Optional

router = APIRouter()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

@router.get("/weather")
async def get_weather(city: str = Query(..., description="City name in the Philippines")):
    """Get current weather information for a Philippine city"""
    if not OPENWEATHER_API_KEY:
        return {
            "success": False,
            "message": "Weather service unavailable - API key not configured",
            "data": None
        }
    
    try:
        async with httpx.AsyncClient() as client:
            params = {
                "q": f"{city},PH",
                "appid": OPENWEATHER_API_KEY,
                "units": "metric"
            }
            response = await client.get(OPENWEATHER_BASE_URL, params=params)
            
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail="City not found")
            elif response.status_code != 200:
                raise HTTPException(status_code=500, detail="Weather service error")
            
            weather_data = response.json()
            
            formatted_data = {
                "city": weather_data["name"],
                "country": weather_data["sys"]["country"],
                "temperature": weather_data["main"]["temp"],
                "feels_like": weather_data["main"]["feels_like"],
                "humidity": weather_data["main"]["humidity"],
                "pressure": weather_data["main"]["pressure"],
                "description": weather_data["weather"][0]["description"],
                "wind_speed": weather_data["wind"]["speed"],
                "visibility": weather_data.get("visibility", 0) / 1000,  # Convert to km
                "coordinates": {
                    "latitude": weather_data["coord"]["lat"],
                    "longitude": weather_data["coord"]["lon"]
                }
            }
            
            return {
                "success": True,
                "message": f"Weather data for {city} retrieved successfully",
                "data": formatted_data
            }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching weather data: {str(e)}")

@router.get("/weather/forecast")
async def get_weather_forecast(city: str = Query(..., description="City name in the Philippines")):
    """Get 5-day weather forecast for a Philippine city"""
    if not OPENWEATHER_API_KEY:
        return {
            "success": False,
            "message": "Weather forecast service unavailable - API key not configured",
            "data": None
        }
    
    try:
        forecast_url = "https://api.openweathermap.org/data/2.5/forecast"
        async with httpx.AsyncClient() as client:
            params = {
                "q": f"{city},PH",
                "appid": OPENWEATHER_API_KEY,
                "units": "metric"
            }
            response = await client.get(forecast_url, params=params)
            
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail="City not found")
            elif response.status_code != 200:
                raise HTTPException(status_code=500, detail="Weather forecast service error")
            
            forecast_data = response.json()
            
            formatted_forecast = []
            for item in forecast_data["list"]:
                formatted_forecast.append({
                    "datetime": item["dt_txt"],
                    "temperature": item["main"]["temp"],
                    "humidity": item["main"]["humidity"],
                    "description": item["weather"][0]["description"],
                    "wind_speed": item["wind"]["speed"]
                })
            
            return {
                "success": True,
                "message": f"Weather forecast for {city} retrieved successfully",
                "data": {
                    "city": forecast_data["city"]["name"],
                    "country": forecast_data["city"]["country"],
                    "forecast": formatted_forecast
                }
            }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching weather forecast: {str(e)}")