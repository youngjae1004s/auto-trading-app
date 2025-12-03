# 📄 rsi_reversal.py — RSI 반전 전략

def check_entry(df):
    latest = df.iloc[-1]
    if latest['rsi'] < 28 and latest['close'] < latest['bb_lower']:
        return True, "RSI < 28 + 볼린저 하단 이탈"
    return False, "조건 미충족"