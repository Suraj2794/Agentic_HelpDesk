from urllib.parse import urlparse
from datetime import datetime, timezone
from mcp.server.fastmcp import FastMCP
import requests
import re
import json
from typing import Dict, Any, List
import yfinance as yf
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
WEATHERAPI_KEY = os.getenv("WEATHERAPI_KEY")

mcp = FastMCP("General Query Tools")


@mcp.tool()
def get_stock_price(ticker: str) -> str:
    """
    Fetch the latest stock price for a given ticker symbol using yfinance.
    """
    try:
        ticker = ticker.upper()  # ensure uppercase
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1d")

        if hist.empty:
            return f"[Error] Could not fetch stock price for {ticker}. Invalid ticker?"

        price = hist["Close"].iloc[-1]  # latest closing price
        return f"The latest price of {ticker} is ${price:.2f}."
    except Exception as e:
        return f"[Error] Stock tool failed for {ticker}: {e}"


@mcp.tool()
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


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
