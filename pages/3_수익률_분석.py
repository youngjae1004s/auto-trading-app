# 📄 3_수익률_분석.py — 거래 로그 기반 수익률 분석

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 수익률 분석")

if "log_df" in st.session_state:
    df = st.session_state.log_df.copy()
    df["수익률"] = df["수량"] * 0.01  # 예시 계산
    df["누적"] = df["수익률"].cumsum()

    st.line_chart(df["누적"])
    st.dataframe(df)
else:
    st.info("아직 주문 로그가 없습니다.")