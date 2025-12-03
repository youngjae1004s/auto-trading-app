# 📄 ma_cross.py — 이동평균 교차 전략

def check_entry(df):
    latest = df.iloc[-1]
    prev = df.iloc[-2]
    if prev['ma5'] < prev['ma20'] and latest['ma5'] > latest['ma20'] and latest['vol_ratio'] > 1.5:
        return True, "MA5 > MA20 + 거래량 급증"
    return False, "조건 미충족"