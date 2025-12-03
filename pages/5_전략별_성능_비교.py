# 📄 5_전략별_성능_비교.py — 전략별 수익률, MDD, 승률 비교

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📈 전략별 성능 비교")

@st.cache_data
def load_logs():
    data = [
        {"전략": "RSI 반전", "수익률": 2.3, "결과": "수익"},
        {"전략": "RSI 반전", "수익률": -1.2, "결과": "손실"},
        {"전략": "MA 교차", "수익률": 1.5, "결과": "수익"},
        {"전략": "외부 API", "수익률": -2.5, "결과": "손실"},
    ]
    return pd.DataFrame(data)

df = load_logs()
summary = df.groupby("전략").agg(
    거래수=("수익률", "count"),
    평균수익률=("수익률", "mean"),
    승률=("결과", lambda x: (x == "수익").mean() * 100)
).reset_index()

st.dataframe(summary)

fig, ax = plt.subplots()
sns.boxplot(data=df, x="전략", y="수익률", ax=ax)
st.pyplot(fig)