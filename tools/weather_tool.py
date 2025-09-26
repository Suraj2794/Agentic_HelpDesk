# ai_assistant/tools/weather_tool.py
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
WEATHERAPI_KEY = os.getenv("WEATHERAPI_KEY")


def get_weather(location: str) -> str:
    """
    Fetch current weather for a given location using WeatherAPI.com.
    """

    if not WEATHERAPI_KEY:
        return "[Error] Missing WEATHERAPI_KEY in .env file."

    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={WEATHERAPI_KEY}&q={location}"
        response = requests.get(url)
        data = response.json()

        if "error" in data:
            return f"[Error] Could not fetch weather: {data['error']['message']}"

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        city = data["location"]["name"]
        country = data["location"]["country"]

        resp = {"city": city, "country": country, "temp": temp, "condition": condition}
        return resp  # f"The current temperature in {city}, {country} is {temp}°C with {condition}."
    except Exception as e:
        return {"error": e}
