import streamlit as st
from code.config import PAGE_TITLE, LAYOUT, DEFAULT_API_BASE, MODEL_OPTIONS
from code.functions import *

def setup_page_config():
    """设置页面配置"""
    st.set_page_config(page_title=PAGE_TITLE, layout=LAYOUT)
    st.title(PAGE_TITLE)

def render_sidebar(api_key, api_base, model):
    """渲染侧边栏"""
    with st.sidebar:
        st.header("设置")
        st.subheader("API配置")
        api_key = st.text_input("API密钥", type="password", value=api_key)
        api_base = st.text_input("API地址", value=api_base or DEFAULT_API_BASE)
        model = st.selectbox("模型", MODEL_OPTIONS, index=MODEL_OPTIONS.index(model) if model in MODEL_OPTIONS else 0)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("保存配置", use_container_width=True):
                st.session_state.api_key = api_key
                st.session_state.api_base = api_base
                st.session_state.model = model
                save_current_config()
                st.success("已保存")
        with col2:
            if st.button("新建对话", use_container_width=True):
                st.session_state.messages = []
                st.session_state.current_history_file = None
                st.rerun()
        st.divider()
        render_prompt_settings()
        st.divider()
        render_history_management()
        st.divider()
        if st.session_state.messages:
            st.caption(f"消息数: {len(st.session_state.messages)}")
    return api_key, api_base, model

def render_prompt_settings():
    """渲染提示词设置"""
    st.subheader("提示词设置")
    with st.expander("系统提示词", expanded=False):
        use_system = st.checkbox("启用", value=st.session_state.use_system_prompt, key="use_system_checkbox")
        st.session_state.use_system_prompt = use_system
        system_prompt = st.text_area("内容", value=st.session_state.prompts_config.get("system_prompt", ""), height=150)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("保存", use_container_width=True):
                st.session_state.prompts_config["system_prompt"] = system_prompt
                save_prompts_config(st.session_state.prompts_config)
                save_current_config()
                st.success("已保存")
        with col2:
            if st.button("清除", use_container_width=True):
                st.session_state.prompts_config["system_prompt"] = ""
                save_prompts_config(st.session_state.prompts_config)
                save_current_config()
                st.rerun()
    with st.expander("提示词模板", expanded=False):
        new_name = st.text_input("模板名称", key="new_name", placeholder="名称")
        new_content = st.text_area("模板内容", key="new_content", height=80)
        if st.button("添加", use_container_width=True):
            if new_name and new_content:
                st.session_state.prompts_config["custom_prompts"].append({"name": new_name, "content": new_content})
                save_prompts_config(st.session_state.prompts_config)
                save_current_config()
                st.success(f"已添加: {new_name}")
                st.rerun()
            else:
                st.warning("请填写名称和内容")
        st.markdown("---")
        if st.session_state.prompts_config.get("custom_prompts"):
            for idx, prompt in enumerate(st.session_state.prompts_config["custom_prompts"]):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.text(prompt['name'])
                with col2:
                    if st.button("应用", key=f"apply_{idx}", use_container_width=True):
                        st.session_state.template_to_apply = prompt['content']
                        st.success(f"已应用: {prompt['name']}")
                if st.button("删除", key=f"del_{idx}", use_container_width=True):
                    st.session_state.prompts_config["custom_prompts"].pop(idx)
                    save_prompts_config(st.session_state.prompts_config)
                    save_current_config()
                    st.rerun()
                st.markdown("---")
        else:
            st.info("暂无模板")

def render_history_management():
    """渲染历史对话管理"""
    st.subheader("历史对话")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("保存当前", use_container_width=True):
            if st.session_state.messages:
                filename = export_chat_history(st.session_state.messages)
                st.session_state.current_history_file = filename
                st.success(f"已保存: {filename}")
            else:
                st.warning("无内容")
    with col2:
        if st.button("清空当前", use_container_width=True):
            st.session_state.messages = []
            st.session_state.current_history_file = None
            st.rerun()
    st.markdown("---")
    history_files = list_history_files()
    if history_files:
        st.caption(f"共 {len(history_files)} 个历史对话")
        for file in history_files:
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.text(file['name'])
            with col2:
                if st.button("加载", key=f"load_{file['name']}", use_container_width=True):
                    messages = load_chat_history(file['name'])
                    if messages:
                        st.session_state.messages = messages
                        st.session_state.current_history_file = file['name']
                        st.success(f"已加载: {file['name']}")
                        st.rerun()
            with col3:
                if st.button("删除", key=f"del_{file['name']}", use_container_width=True):
                    if delete_history_file(file['name']):
                        st.rerun()
            st.caption(file['time'])
    else:
        st.info("暂无历史对话")

def render_chat_messages():
    """渲染聊天消息"""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
