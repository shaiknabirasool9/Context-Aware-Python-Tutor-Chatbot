import json

import streamlit as st
from openai import OpenAI


st.set_page_config(
    page_title="Context-Aware Python Tutor Chatbot",
    page_icon="🐍",
    layout="centered",
)


def get_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "").strip()
        if key:
            return key
    except Exception:
        pass
    return ""


st.title("🐍 Context-Aware Python Tutor Chatbot")

with st.sidebar:
    st.subheader("API Setup")
    entered_key = st.text_input(
        "Groq API Key",
        type="password",
        help="Enter a valid Groq API key.",
    )
    groq_key = entered_key.strip() or get_api_key()

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if not groq_key:
    st.warning("Enter your Groq API key in the sidebar to start.")
    st.stop()

client = OpenAI(
    api_key=groq_key,
    base_url="https://api.groq.com/openai/v1",
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about Python")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful Python instructor. "
                            "Use simple English and practical examples. "
                            "Keep the complete response within 100 words."
                        ),
                    },
                    *st.session_state.messages,
                ],
                temperature=0.2,
            )
            answer = response.choices[0].message.content
            st.markdown(answer)
            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )
        except Exception as error:
            st.error(f"Request failed: {type(error).__name__}")

with st.sidebar:
    chat_json = json.dumps(st.session_state.messages, indent=2)
    st.download_button(
        "Download Chat",
        data=chat_json,
        file_name="Chat_history.json",
        mime="application/json",
        use_container_width=True,
    )
