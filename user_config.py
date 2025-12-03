# 📄 user_config.py — 사용자 설정 저장/불러오기

import json
import os

CONFIG_PATH = "user_configs"

def save_user_config(user_id, config):
    os.makedirs(CONFIG_PATH, exist_ok=True)
    with open(f"{CONFIG_PATH}/{user_id}.json", "w") as f:
        json.dump(config, f, indent=2)

def load_user_config(user_id):
    try:
        with open(f"{CONFIG_PATH}/{user_id}.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}