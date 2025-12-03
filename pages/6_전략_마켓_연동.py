# 📄 6_전략_마켓_연동.py — 외부 전략 템플릿/API 연동

import streamlit as st
import requests
import pandas as pd

st.title("🧠 전략 마켓 연동")

strategies = [
    {"이름": "RSI 반전", "설명": "RSI < 30", "소스": "template", "url": "https://.../rsi.json"},
    {"이름": "AI 전략", "설명": "GPT 기반", "소스": "api", "url": "https://.../ai_signal"}
]

selected = st.selectbox("전략 선택", [s["이름"] for s in strategies])
strategy = next(s for s in strategies if s["이름"] == selected)

df = pd.read_csv("sample_ohlcv.csv")
latest = df.iloc[-1]

if strategy["소스"] == "template":
    data = requests.get(strategy["url"]).json()
    result = eval(data["entry_condition"], {}, latest.to_dict())
    st.success("✅ 진입 조건 충족" if result else "⏳ 조건 미충족")
else:
    payload = {"price": latest["close"]}
    res = requests.post(strategy["url"], json=payload).json()
    st.write(res)