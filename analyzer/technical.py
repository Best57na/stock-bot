import yfinance as yf
import pandas as pd


def get_stock_data(symbol: str) -> dict:
    ticker = yf.Ticker(symbol)
    data = ticker.history(period="1y")
    data.columns = data.columns.get_level_values(0)

    data["MA20"] = data["Close"].rolling(window=20).mean()
    data["MA50"] = data["Close"].rolling(window=50).mean()
    last = data.iloc[-1]

    price = float(last["Close"])
    ma20 = float(last["MA20"])
    ma50 = float(last["MA50"])

    if ma20 > ma50 and price > ma20:
        signal = "BUY"
        signal_detail = "Golden Cross + ราคาอยู่เหนือ MA20"
    elif ma20 > ma50:
        signal = "BUY"
        signal_detail = "Golden Cross (MA20 > MA50)"
    elif ma20 < ma50 and price < ma20:
        signal = "SELL"
        signal_detail = "Death Cross + ราคาต่ำกว่า MA20"
    else:
        signal = "WAIT"
        signal_detail = "ยังไม่มีสัญญาณชัดเจน"

    news_list = ticker.news[:5]
    news_titles = []
    for item in news_list:
        try:
            news_titles.append(item["content"]["title"])
        except (KeyError, TypeError):
            pass

    return {
        "symbol": symbol,
        "price": price,
        "ma20": ma20,
        "ma50": ma50,
        "signal": signal,
        "signal_detail": signal_detail,
        "news_titles": news_titles,
    }
