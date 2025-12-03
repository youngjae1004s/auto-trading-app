# 📄 exchange_selector.py — 거래소 선택 및 연결 UI

import streamlit as st
import ccxt

EXCHANGES = {
    "Bybit": ccxt.bybit,
    "Upbit": ccxt.upbit,
    "Binance": ccxt.binance,
    "Bithumb": ccxt.bithumb
}

def select_exchange_ui():
    st.sidebar.header("🌐 거래소 연결")

    selected = st.sidebar.selectbox("📌 거래소 선택", list(EXCHANGES.keys()))
    st.session_state.exchange_name = selected

    api_key = st.sidebar.text_input("🔑 API Key", type="password")
    api_secret = st.sidebar.text_input("🔒 API Secret", type="password")

    if st.sidebar.button("🔗 연결 시도"):
        try:
            exchange_class = EXCHANGES[selected]
            exchange = exchange_class({
                'apiKey': api_key,
                'secret': api_secret,
                'enableRateLimit': True
            })
            exchange.fetch_balance()
            st.session_state.exchange = exchange
            st.sidebar.success(f"✅ {selected} 연결 성공")
        except Exception as e:
            st.sidebar.error(f"❌ 연결 실패: {e}")