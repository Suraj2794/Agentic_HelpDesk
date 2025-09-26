# ai_assistant/tools/stock_tool.py
import yfinance as yf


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
