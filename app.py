import streamlit as st
import requests

st.title("Weather Dashboard")
if st.button("Get Weather"):
    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=31.95"
        "&longitude=35.91"
        "&current=temperature_2m"
    )
    data = requests.get(url).json()
    temp = data["current"]["temperature_2m"]
    st.write(
        f"Temperature: {temp}°C"
    )
