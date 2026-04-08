import json
import os

CONFIG_FILE = "save/config.json"

DEFAULT_CONFIG = {
    "api_key": "",
    "api_base": "https://api.deepseek.com",
    "model": "deepseek-chat",
    "use_system_prompt": False,
    "system_prompt": "",
    "custom_prompts": []
}

CHAT_HISTORY_DIR = "save/history"
PROMPTS_CONFIG_FILE = "save/prompts_config.json"

DEFAULT_API_BASE = "https://api.deepseek.com"
DEFAULT_MODEL = "deepseek-chat"
MODEL_OPTIONS = ["deepseek-chat", "deepseek-coder"]

MAX_HISTORY_MESSAGES = 20
MAX_TOKENS = 2000
TEMPERATURE = 0.7

PAGE_TITLE = "粉糖 AI工具网站"
LAYOUT = "wide"

def load_config():
    """加载配置文件"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return DEFAULT_CONFIG.copy()
    return DEFAULT_CONFIG.copy()

def save_config(config):
    """保存配置文件"""
    os.makedirs("save", exist_ok=True)
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
