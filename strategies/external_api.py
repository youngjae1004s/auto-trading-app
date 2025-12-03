# 📄 external_api.py — 외부 전략 API 연동

import requests

def check_entry(df):
    try:
        latest_price = df.iloc[-1]['close']
        payload = {"price": latest_price}
        url = "https://your-api.com/signal"
        res = requests.post(url, json=payload)
        data = res.json()
        return data.get("entry", False), data.get("reason", "응답 없음")
    except Exception as e:
        return False, f"API 오류: {e}"