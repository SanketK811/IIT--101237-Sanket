import streamlit as st
import pandas as pd
import pandasql as ps
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

st.title("CSV ChatBot")

# Groq connection
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Upload CSV
file = st.file_uploader("Upload CSV", type="csv")

if file:

    df = pd.read_csv(file)

    st.subheader("CSV Data")
    st.dataframe(df)

    # Display schema
    st.subheader("CSV Schema")
    st.write(df.dtypes)

    # User question
    question = st.text_input("Ask a question about your CSV")

    if st.button("Submit"):

        # Generate SQL
        prompt = f"""
        Convert this question into SQL.
        DataFrame name is df.
        Columns: {list(df.columns)}
        Question: {question}
        Return only SQL query.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}]
        )

        sql = response.choices[0].message.content

        # Remove SQL formatting
        sql = sql.replace("```sql", "").replace("```", "").strip()

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        try:
            # Execute SQL
            result = ps.sqldf(sql, {"df": df})

            st.subheader("Query Result")
            st.dataframe(result)

            # Explain result
            explain_prompt = f"""
            Explain this result in simple English.
            Question: {question}
            Result: {result.to_string(index=False)}
            """

            explanation = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[{"role": "user", "content": explain_prompt}]
            )

            st.subheader("Explanation")
            st.write(explanation.choices[0].message.content)

        except Exception as e:
            st.error(f"SQL Error: {e}")
