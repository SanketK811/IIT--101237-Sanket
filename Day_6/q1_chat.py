import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

st.title("AI ChatBot")

# Sidebar
provider = st.sidebar.selectbox(
    "Select LLM",
    ["Groq", "Ollama"]
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
question = st.chat_input("Ask your question")

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    if provider == "Groq":

        client = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

        model = "openai/gpt-oss-120b"

    else:

        client = OpenAI(
            api_key="ollama",
            base_url="http://localhost:11434/v1"
        )

        model = "llama3.2:3b"

    try:

        response = client.chat.completions.create(
            model=model,
            messages=st.session_state.messages
        )

        answer = response.choices[0].message.content

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        st.rerun()

    except Exception as e:
        st.error(f"Error: {e}")
