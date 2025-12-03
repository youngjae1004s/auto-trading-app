# 📄 8_실전_주문_및_자동_기록.py — 실전 주문 + 자동 기록 + 텔레그램

import streamlit as st
from order_executor import execute_order
from utils import send_telegram
import pandas as pd
from datetime import datetime

st.title("🛒 실전 주문 실행")

side = st.radio("방향", ["buy", "sell"])
amount = st.number_input("수량", 0.001, 10.0, 0.01)
mode = st.selectbox("모드", ["test", "live"])

if st.button("🚀 주문 실행"):
    result = execute_order(st.session_state.exchange, "BTC/USDT", side, amount, mode=mode)
    st.write(result)

    if "log_df" not in st.session_state:
        st.session_state.log_df = pd.DataFrame(columns=["시간", "방향", "수량", "결과"])
    st.session_state.log_df.loc[len(st.session_state.log_df)] = {
        "시간": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "방향": side,
        "수량": amount,
        "결과": result["message"]
    }
    st.dataframe(st.session_state.log_df)