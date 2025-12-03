# 📄 4_전략_템플릿_업로드.py — JSON 전략 템플릿 업로드 및 실행

import streamlit as st
import pandas as pd
import json

st.title("📦 전략 템플릿 업로드")

uploaded_file = st.file_uploader("전략 템플릿 업로드 (JSON)", type=["json"])
if uploaded_file:
    template = json.load(uploaded_file)
    st.json(template)

    df = pd.read_csv("sample_ohlcv.csv")
    latest = df.iloc[-1]
    try:
        result = eval(template["entry_condition"], {}, latest.to_dict())
        st.success("✅ 진입 조건 충족" if result else "⏳ 조건 미충족")
    except Exception as e:
        st.error(f"❌ 오류: {e}")