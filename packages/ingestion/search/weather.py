import requests
from packages.core.config import settings

API_URL = "https://api.weatherapi.com/v1/forecast.json"


def get_weather(location: str, days: int = 1) -> dict:
    """Current + forecast weather for a location via WeatherAPI.com, trimmed to key fields."""
    response = requests.get(
        API_URL,
        params={
            "key": settings.weather_key,
            "q": location,
            "days": days,
            "aqi": "no",
            "alerts": "no",
        },
    )
    response.raise_for_status()
    data = response.json()

    current = data["current"]
    return {
        "location": data["location"]["name"],
        "region": data["location"]["region"],
        "country": data["location"]["country"],
        "localtime": data["location"]["localtime"],
        "temp_c": current["temp_c"],
        "feelslike_c": current["feelslike_c"],
        "condition": current["condition"]["text"],
        "humidity": current["humidity"],
        "wind_kph": current["wind_kph"],
        "forecast": [
            {
                "date": day["date"],
                "max_temp_c": day["day"]["maxtemp_c"],
                "min_temp_c": day["day"]["mintemp_c"],
                "condition": day["day"]["condition"]["text"],
                "chance_of_rain": day["day"]["daily_chance_of_rain"],
            }
            for day in data["forecast"]["forecastday"]
        ],
    }
