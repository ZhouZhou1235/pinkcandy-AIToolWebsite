import json
import os
from datetime import datetime
from code.config import *
import streamlit as st

def load_chat_history(filename=None):
    """加载聊天记录"""
    if filename:
        filepath = os.path.join(CHAT_HISTORY_DIR, filename)
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    else:
        return st.session_state.get("messages", [])

def save_chat_history(messages, filename=None):
    """保存聊天记录"""
    os.makedirs(CHAT_HISTORY_DIR, exist_ok=True)
    if filename:
        filepath = os.path.join(CHAT_HISTORY_DIR, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
        return filename
    else:
        st.session_state.messages = messages
        return None

def export_chat_history(messages):
    """导出聊天记录到新文件"""
    os.makedirs(CHAT_HISTORY_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"chat_{timestamp}.json"
    filepath = os.path.join(CHAT_HISTORY_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)
    return filename

def list_history_files():
    """列出所有历史对话文件"""
    os.makedirs(CHAT_HISTORY_DIR, exist_ok=True)
    files = []
    for file in os.listdir(CHAT_HISTORY_DIR):
        if file.endswith('.json'):
            filepath = os.path.join(CHAT_HISTORY_DIR, file)
            mtime = os.path.getmtime(filepath)
            files.append({
                "name": file,
                "path": filepath,
                "time": datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
            })
    files.sort(key=lambda x: x["time"], reverse=True)
    return files

def delete_history_file(filename):
    """删除历史对话文件"""
    filepath = os.path.join(CHAT_HISTORY_DIR, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False

def load_prompts_config():
    """加载提示词配置"""
    config = load_config()
    return {
        "system_prompt": config.get("system_prompt", ""),
        "custom_prompts": config.get("custom_prompts", [])
    }

def save_prompts_config(prompts_config):
    """保存提示词配置"""
    config = load_config()
    config["system_prompt"] = prompts_config.get("system_prompt", "")
    config["custom_prompts"] = prompts_config.get("custom_prompts", [])
    save_config(config)

def init_session_state():
    """初始化session_state"""
    config = load_config()
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "api_key" not in st.session_state:
        st.session_state.api_key = config.get("api_key", "")
    if "api_base" not in st.session_state:
        st.session_state.api_base = config.get("api_base", "https://api.deepseek.com")
    if "model" not in st.session_state:
        st.session_state.model = config.get("model", "deepseek-chat")
    if "use_system_prompt" not in st.session_state:
        st.session_state.use_system_prompt = config.get("use_system_prompt", False)
    if "prompts_config" not in st.session_state:
        st.session_state.prompts_config = {
            "system_prompt": config.get("system_prompt", ""),
            "custom_prompts": config.get("custom_prompts", [])
        }
    if "template_to_apply" not in st.session_state:
        st.session_state.template_to_apply = None
    if "current_history_file" not in st.session_state:
        st.session_state.current_history_file = None

def save_current_config():
    """保存当前配置到文件"""
    config = {
        "api_key": st.session_state.api_key,
        "api_base": st.session_state.api_base,
        "model": st.session_state.model,
        "use_system_prompt": st.session_state.use_system_prompt,
        "system_prompt": st.session_state.prompts_config.get("system_prompt", ""),
        "custom_prompts": st.session_state.prompts_config.get("custom_prompts", [])
    }
    save_config(config)
