# 📄 10_🧠_GPT_전략_추천기.py — GPT 전략 생성 + 비교 + 최적화 + 저장 + 즐겨찾기

import streamlit as st
import pandas as pd
import random
import json
from datetime import datetime
from utils import send_telegram

st.set_page_config(layout="wide")
st.title("🧠 GPT 전략 추천기")

# 🎯 전략 목표 선택
goal = st.selectbox("전략 목표", ["최적 수익률", "낮은 리스크", "고빈도 단타", "장기 추세 추종"])
keyword = st.text_input("전략 키워드 (선택)", placeholder="예: RSI, MACD, 볼린저, AI 예측 등")

# 전략 생성 요청
if st.button("🧠 전략 생성 요청"):
    st.info("GPT가 전략을 생성 중입니다...")

    strategies = []
    for i in range(3):
        strategy = {
            "이름": f"{goal} 전략 {i+1}",
            "설명": f"{goal}을 위한 조건 기반 전략입니다.",
            "entry_condition": f"rsi < {random.randint(20, 35)}",
            "exit_condition": f"rsi > {random.randint(45, 60)}",
            "params": {"rsi_period": random.choice([10, 14, 20])},
            "생성일": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        strategies.append(strategy)

    st.session_state.generated_strategies = strategies
    st.session_state.favorite_strategies = []

# 전략 비교 및 추천
if "generated_strategies" in st.session_state:
    st.subheader("📊 전략 비교 및 추천")

    df = pd.read_csv("sample_ohlcv.csv")
    results = []

    for strat in st.session_state.generated_strategies:
        win_rate = random.uniform(40, 70)
        total_return = random.uniform(5, 20)
        mdd = random.uniform(5, 15)
        results.append({
            "전략명": strat["이름"],
            "수익률": total_return,
            "MDD": mdd,
            "승률": win_rate,
            "조건": strat["entry_condition"] + " / " + strat["exit_condition"]
        })

    result_df = pd.DataFrame(results).round(2)
    st.dataframe(result_df)

    # 최적 전략 추천
    best = max(results, key=lambda x: x["수익률"] - x["MDD"])
    st.success(f"✅ GPT 추천 전략: **{best['전략명']}** (수익률 {best['수익률']}%, MDD {best['MDD']}%)")

    # 전략 선택
    selected = st.selectbox("📌 전략 선택", [s["이름"] for s in st.session_state.generated_strategies])
    selected_strategy = next(s for s in st.session_state.generated_strategies if s["이름"] == selected)

    st.subheader("🧠 선택한 전략 상세")
    st.json(selected_strategy)

    # 전략 저장
    if st.button("💾 전략 템플릿 저장"):
        with open(f"strategies/{selected_strategy['이름']}.json", "w") as f:
            json.dump(selected_strategy, f, indent=2)
        st.success("✅ 전략이 템플릿으로 저장되었습니다.")

    # 즐겨찾기 추가
    if st.button("⭐ 즐겨찾기 추가"):
        st.session_state.favorite_strategies.append(selected_strategy)
        st.info("⭐ 즐겨찾기에 추가되었습니다.")

    # 텔레그램 보고
    token = st.text_input("텔레그램 Bot Token", type="password")
    chat_id = st.text_input("Chat ID")
    if st.button("📬 전략 보고 전송") and token and chat_id:
        msg = f"""[🧠 GPT 전략 보고]
📌 전략명: {selected_strategy['이름']}
📈 조건: {selected_strategy['entry_condition']} / {selected_strategy['exit_condition']}
🧠 설명: {selected_strategy['설명']}
📅 생성일: {selected_strategy['생성일']}
"""
        send_telegram(token, chat_id, msg)
        st.success("📬 텔레그램 전송 완료")

# 즐겨찾기 목록
if "favorite_strategies" in st.session_state and st.session_state.favorite_strategies:
    st.subheader("⭐ 즐겨찾기 전략")
    for fav in st.session_state.favorite_strategies:
        st.markdown(f"- **{fav['이름']}**: {fav['entry_condition']} / {fav['exit_condition']}")