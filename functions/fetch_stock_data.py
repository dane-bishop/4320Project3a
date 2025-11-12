from core.core import BASE_URL, API_KEY
import requests

def fetch_stock_data(symbol, function):
    params = {
        "function": function,
        "symbol": symbol,
        "apikey": API_KEY,
        "outputsize": "full"
    }

    # Alpha Vantage requires an interval for intraday
    if function == "TIME_SERIES_INTRADAY":
        params["interval"] = "60min"

    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data
