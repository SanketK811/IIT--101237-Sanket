import streamlit as st
import os
from dotenv import load_dotenv
import requests

load_dotenv()

st.title("My Weather Application")

# Initialize session state
if "login" not in st.session_state:
    st.session_state.login = False

if "thanks" not in st.session_state:
    st.session_state.thanks = False


# Login Form
if not st.session_state.login and not st.session_state.thanks:

    st.subheader("User Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "sanket" and password == "12345":
            st.session_state.login = True
            st.rerun()

        else:
            st.error("Invalid Username or Password")


# Weather Page
elif st.session_state.login:

    st.subheader("Check Current Weather")

    city = st.text_input("Enter City")

    if st.button("Get Weather"):

        WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

        weather_params = {
            "q": city,
            "appid": os.getenv("WEATHER_API_KEY"),
            "units": "metric"
        }

        try:
            if not city:
                st.warning("Please enter a city name")

            elif not weather_params["appid"]:
                st.error("OpenWeather API key not found in .env file")

            else:
                resp = requests.get(
                    WEATHER_URL,
                    params=weather_params,
                    timeout=15
                )

                resp.raise_for_status()

                result = resp.json()

                st.subheader("Weather Information")
                st.write("City:", result["name"])
                st.write("Temperature:", result["main"]["temp"], "°C")
                st.write("Humidity:", result["main"]["humidity"], "%")
                st.write("Weather:", result["weather"][0]["description"])
                st.write("Wind Speed:", result["wind"]["speed"], "m/s")

        except Exception as err:
            st.error("ERROR: " + str(err))

    # Logout Button
    if st.button("Logout"):
        st.session_state.login = False
        st.session_state.thanks = True
        st.rerun()


# Thank You Page
elif st.session_state.thanks:

    st.success("Thank You for Using My Weather Application!")

    if st.button("Back to Login"):
        st.session_state.thanks = False
        st.rerun()