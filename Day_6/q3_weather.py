import streamlit as st
import requests
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

st.title("AI Weather Application")

# Groq connection
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Weather API key
weather_key = os.getenv("WEATHER_API_KEY")

# City input
city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": weather_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind = data["wind"]["speed"]

        st.subheader("Weather Details")

        st.write("City:", city)
        st.write("Temperature:", temp, "°C")
        st.write("Humidity:", humidity, "%")
        st.write("Weather:", weather)
        st.write("Wind Speed:", wind, "m/s")

        # LLM explanation
        prompt = f"""
        Explain this weather in simple English:
        Temperature: {temp} degree Celsius
        Humidity: {humidity} percent
        Weather: {weather}
        Wind Speed: {wind} m/s
        """

        answer = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}]
        )

        st.subheader("AI Weather Explanation")
        st.write(answer.choices[0].message.content)

    else:
        st.error("City not found or Weather API error.")
