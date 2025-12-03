import schedule, time
from utils import send_telegram
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def report_trade():
    msg = "[📈 거래내역 알림] 최근 1시간 거래 요약입니다."
    send_telegram(TOKEN, CHAT_ID, msg)

def report_signal():
    msg = "[🚨 강한 진입 시그널 발생] 전략 조건 충족!"
    send_telegram(TOKEN, CHAT_ID, msg)

def report_asset():
    msg = "[💼 총 자산 보고] 현재 총 자산 내역입니다."
    send_telegram(TOKEN, CHAT_ID, msg)

# 스케줄 등록
schedule.every(1).hours.do(report_trade)
schedule.every(6).hours.do(report_asset)

# 강한 시그널은 전략 판단 시 조건 충족 시점에 직접 호출
# 예: if signal == True and confidence > 0.9: report_signal()

while True:
    schedule.run_pending()
    time.sleep(1)