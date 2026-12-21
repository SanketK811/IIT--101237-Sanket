import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

st.title("Text Based Question Answering")

# Groq connection
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Upload text file
file = st.file_uploader("Upload Text File", type=["txt"])

if file:

    # Read text file
    context = file.read().decode("utf-8")

    st.subheader("File Content")
    st.write(context)

    # User question
    question = st.text_input("Ask your question")

    if st.button("Get Answer"):

        prompt = f"""
        Answer the question using ONLY the given context.

        If the answer is not available in the context,
        say "Information is not available in the given text."

        Context:
        {context}

        Question:
        {question}
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        answer = response.choices[0].message.content

        st.subheader("Answer")
        st.write(answer)
