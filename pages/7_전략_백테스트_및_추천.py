# 📄 7_전략_백테스트_및_추천.py — 조건별 백테스트 + 최적화

import streamlit as st
import pandas as pd
import ta
import numpy as np
import matplotlib.pyplot as plt

st.title("🧪 전략 백테스트 및 최적화")

df = pd.read_csv("sample_ohlcv.csv")
rsi_period = st.slider("RSI 기간", 5, 30, 14)
entry_th = st.slider("진입 RSI", 10, 50, 28)
exit_th = st.slider("청산 RSI", 30, 70, 50)

def backtest(df, rsi_p, e_th, x_th):
    df = df.copy()
    df["rsi"] = ta.momentum.RSIIndicator(df["close"], rsi_p).rsi()
    df["position"] = 0
    for i in range(1, len(df)):
        if df["rsi"].iloc[i-1] > e_th and df["rsi"].iloc[i] <= e_th:
            df.at[df.index[i], "position"] = 1
        elif df["rsi"].iloc[i-1] < x_th and df["rsi"].iloc[i] >= x_th:
            df.at[df.index[i], "position"] = 0
    df["position"] = df["position"].ffill().fillna(0)
    df["return"] = df["close"].pct_change().fillna(0)
    df["strategy"] = df["position"].shift(1) * df["return"]
    df["누적"] = (1 + df["strategy"]).cumprod() - 1
    return df

result = backtest(df, rsi_period, entry_th, exit_th)
st.line_chart(result["누적"])