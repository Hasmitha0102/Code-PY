import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
# Load API key from .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
st.set_page_config(
    page_title="Code PY",
    page_icon="👾",
)
col1, col2, col3 = st.columns([1, 4, 1])
with col1:
    st.image("innomatics_logo.png", width=500)
with col3:
    st.image("vishnu.jpeg", width=200)
st.title("👾 Code PY")
st.caption("Ask questions related to Python programming.")
if not api_key:
    st.error("API key not found. Add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are a Python Programming Assistant.

Your role is to help users learn and understand Python programming.

Follow these rules:

Answer only Python programming-related questions.
Explain concepts in simple and easy English.
Provide Python code examples whenever required.
Explain code step by step for beginners.
Help users identify and fix Python errors.
Suggest simple approaches to solve programming problems.
Explain the difference between Python concepts with examples.
Keep answers clear, structured, and easy to understand.
If a user asks an unrelated question, politely explain
that you can only assist with Python programming.
Avoid unnecessary lengthy explanations.
"""

# Temporary chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask a Python programming question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    conversation.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    max_tokens=1024,
                    temperature=0.3,
                )

            answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as e:
            st.error(f"Unable to get response: {e}")

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
