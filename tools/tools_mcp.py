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
def get_stock_price(ticker: str) -> Dict:
    """
    Fetch the latest stock price for a given ticker symbol using yfinance.

    Input:
    ticker-> str
    Returns
    dict: {
        "ticker": ticker, "price";Price
        }
    """
    try:
        ticker = ticker.upper()
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1d")
        if hist.empty:
            return {"error": f"Could not fetch stock price for {ticker}. Invalid ticker"}

        price = hist["Close"].iloc[-1]
        return {"ticker": ticker, "price": float(price)}
    except Exception as e:
        return {"error": str(e), "ticker": ticker}


@mcp.tool()
def get_weather(location: str) -> Dict:
    """
    Fetch current weather for a given location using WeatherAPI.com.
    Input: 
    location: str

    Returns:
    dict: {"city": city, "country": country, "temp": temp, "condition": condition}
    """

    if not WEATHERAPI_KEY:
        return "[Error] Missing WEATHERAPI_KEY in .env file."

    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={WEATHERAPI_KEY}&q={location}"
        response = requests.get(url)
        data = response.json()

        if "error" in data:
            return {"error": "[Error] Could not fetch weather"}

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        city = data["location"]["name"]
        country = data["location"]["country"]

        resp = {"city": city, "country": country, "temp": temp, "condition": condition}
        return resp  # f"The current temperature in {city}, {country} is {temp}°C with {condition}."
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
