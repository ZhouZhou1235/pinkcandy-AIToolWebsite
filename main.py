import streamlit as st
from code.gui import setup_page_config, render_sidebar, render_chat_messages
from code.api_handler import process_user_input
from code.functions import init_session_state, save_chat_history, save_current_config

def main():
    """主函数"""
    setup_page_config()
    init_session_state()
    st.session_state.api_key, st.session_state.api_base, st.session_state.model = render_sidebar(
        st.session_state.api_key, st.session_state.api_base, st.session_state.model
    )
    render_chat_messages()
    if prompt := st.chat_input("......"):
        if not st.session_state.api_key:
            st.error("请先配置API密钥")
            st.stop()
        process_user_input(prompt, st.session_state.api_key, st.session_state.api_base, st.session_state.model)
    if st.session_state.messages and st.session_state.current_history_file:
        save_chat_history(st.session_state.messages, st.session_state.current_history_file)

if __name__ == "__main__":
    main()
