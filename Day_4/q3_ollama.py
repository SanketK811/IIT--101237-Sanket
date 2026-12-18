import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.title("AI Chat Application")

# Sidebar
st.sidebar.title("Select AI Model")

model = st.sidebar.radio(
    "Choose Model",
    ["Groq", "Ollama"]
)

# User question
question = st.text_input("Enter your question")

if st.button("Submit"):

    if question:

        if model == "Groq":

            api_key = os.getenv("GROQ_API_KEY")

            url = "https://api.groq.com/openai/v1/chat/completions"

            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }

            data = {
                "model": "openai/gpt-oss-20b",
                "messages": [
                    {"role": "user", "content": question}
                ]
            }

            response = requests.post(
                url, headers=headers, json=data
            )

            answer = response.json()["choices"][0]["message"]["content"]

        else:

            url = "http://localhost:11434/api/generate"

            data = {
                "model": "llama3.2:3b",
                "prompt": question,
                "stream": False
            }

            response = requests.post(url, json=data)

            answer = response.json()["response"]

        st.subheader(model + " Response")
        st.write(answer)

    else:
        st.warning("Please enter a question")