from openai import OpenAI
import streamlit as st
from code.config import MAX_HISTORY_MESSAGES, MAX_TOKENS, TEMPERATURE
from code.functions import save_chat_history

def call_deepseek_api(api_key, api_base, model, messages, use_system_prompt, system_prompt):
    """调用DeepSeek API"""
    try:
        client = OpenAI(api_key=api_key, base_url=api_base)
        with st.spinner("思考中..."):
            messages_to_send = []
            if use_system_prompt and system_prompt:
                messages_to_send.append({"role": "system", "content": system_prompt})
            history_messages = messages[-MAX_HISTORY_MESSAGES:] if len(messages) > MAX_HISTORY_MESSAGES else messages
            messages_to_send.extend(history_messages)
            response = client.chat.completions.create(
                model=model,
                messages=messages_to_send,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            reply = response.choices[0].message.content
            return reply, None
    except Exception as e:
        return None, str(e)

def process_user_input(prompt, api_key, api_base, model):
    """处理用户输入并获取AI回复"""
    if st.session_state.template_to_apply:
        if prompt.strip() == "":
            prompt = st.session_state.template_to_apply
        else:
            prompt = f"{st.session_state.template_to_apply}\n\n{prompt}"
        st.session_state.template_to_apply = None
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        reply, error = call_deepseek_api(
            api_key, api_base, model,
            st.session_state.messages,
            st.session_state.use_system_prompt,
            st.session_state.prompts_config.get("system_prompt", "")
        )
        if error:
            st.error(f"错误: {error}")
            if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                st.session_state.messages.pop()
            with st.expander("解决方法"):
                st.markdown("""
                1. 检查API密钥是否正确
                2. 确认账户余额
                3. 检查网络连接
                """)
            return False
        else:
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            save_chat_history(st.session_state.messages)
            return True
