import yfinance as yf
import pandas as pd

def get_etf_data(symbol):
    try:
        df = yf.download(symbol, period="6mo", interval="1d")
        df.dropna(inplace=True)
        return df
    except Exception as e:
        print(f"数据获取失败: {e}")
        return None