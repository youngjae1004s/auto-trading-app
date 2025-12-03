# 📄 2_메모장_및_텔레그램.py — 전략 대응 메모 및 텔레그램 전송

import streamlit as st
from utils import send_telegram

st.title("📝 전략 대응 메모장")

memo = st.text_area("전략 대응 메모 작성")
token = st.text_input("텔레그램 Bot Token", type="password")
chat_id = st.text_input("Chat ID")

if st.button("📬 텔레그램 전송"):
    send_telegram(token, chat_id, memo)
    st.success("✅ 전송 완료")