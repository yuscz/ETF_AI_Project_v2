import streamlit as st
from etf_data import get_etf_data
from utils import calculate_returns

st.set_page_config(page_title="ETF AI Dashboard", layout="wide")
st.title("📊 ETF 可视化分析工具")

etf_symbol = st.sidebar.text_input("输入ETF代码（如 SPY, QQQ）", value="SPY")

if etf_symbol:
    df = get_etf_data(etf_symbol)
    if df is None or df.empty:
        st.warning("未能获取有效数据，请检查ETF代码或稍后重试。")
    else:
        st.line_chart(df["Close"], height=400, use_container_width=True)
        st.write("简单收益率：", calculate_returns(df))
