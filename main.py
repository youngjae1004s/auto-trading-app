# 📄 main.py — 앱 진입점

import streamlit as st
from exchange.exchange_selector import select_exchange_ui

st.set_page_config(page_title="자동매매 시스템", layout="wide")
st.title("📊 자동매매 통합 플랫폼")

# 거래소 연결 UI
select_exchange_ui()

st.markdown("왼쪽 사이드바에서 기능을 선택하세요.")