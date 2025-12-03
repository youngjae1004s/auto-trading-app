# 📄 config_loader.py — .env 자동 로딩 및 설정값 제공

from dotenv import load_dotenv
import os

load_dotenv()

def get_config():
    return {
        "api_key": os.getenv("BYBIT_API_KEY"),
        "api_secret": os.getenv("BYBIT_API_SECRET"),
        "telegram_token": os.getenv("TELEGRAM_BOT_TOKEN"),
        "chat_id": os.getenv("TELEGRAM_CHAT_ID"),
        "mode": os.getenv("MODE", "test"),
        "symbol": os.getenv("SYMBOL", "BTC/USDT")
    }