# 📄 1_전략_대시보드.py — 전략 판단 및 시그널 확인

import streamlit as st
import pandas as pd
from strategies_loader import load_strategy, run_strategy

st.title("📊 전략 대시보드")

strategy_name = st.selectbox("전략 선택", ["rsi_reversal", "ma_cross", "external_api"])
df = pd.read_csv("sample_ohlcv.csv")

strategy_module, error = load_strategy(strategy_name)
if strategy_module:
    signal, reason = run_strategy(strategy_module, df)
    if signal:
        st.success(f"✅ 진입 조건 충족: {reason}")
    else:
        st.warning(f"⏳ 조건 미충족: {reason}")
else:
    st.error(error)