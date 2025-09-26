def calculate_returns(df):
    if "Close" not in df.columns:
        return "缺少收盘价数据"

    close_prices = df["Close"].dropna()
    if close_prices.empty:
        return "无可用收盘价数据"
    if len(close_prices) < 2:
        return "数据不足，无法计算收益"

    try:
        returns = close_prices.iloc[-1] / close_prices.iloc[0] - 1
        return f"{returns:.2%}"
    except Exception as e:
        return f"计算失败: {e}"
