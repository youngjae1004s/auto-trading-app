# 📄 9_전략_마켓_등록.py — 전략 제공자 등록 UI

import streamlit as st
import json
from datetime import datetime

st.title("📤 전략 마켓 등록")

name = st.text_input("전략 이름")
desc = st.text_area("설명")
stype = st.radio("소스", ["template", "api"])
url = st.text_input("URL")

if st.button("등록"):
    new = {"이름": name, "설명": desc, "소스": stype, "url": url, "등록일": datetime.now().isoformat()}
    if "market_strategies" not in st.session_state:
        st.session_state.market_strategies = []
    st.session_state.market_strategies.append(new)
    st.success("✅ 등록 완료")