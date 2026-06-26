import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_key = os.getenv("Weather_API_KEY")

st.set_page_config(
    page_title="Weather app",
    page_icon="💦",
    
    )

st.title("🌤️Weather App")
st.write("Enter your city and click the button to get the weather")

city=st.text_input("Enter city Name")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric"


print(city)

if st.button("Get Weather"):
    response = requests.get(API_URL)
    
    if response.status_code == 200:
        st.success("Weather data fetched successfully!")
        data = response.json()
        print(data)
        name=data["name"]
        country=data["sys"]["country"]
        st.metric("Weather data for ",f"{name}, {country}")

        col1,col2,col3,col4= st.columns(4)



        st.subheader(f"weather data for {city}")
        #Fetch data in variable
        temperature =data["main"]["temp"]
        col1.metric("Temperature", f"{temperature} °C")

        feels_like = data["main"]["feels_like"]
        col2.metric("Feels Like", f"😵{feels_like} °C")

        humidity = data["main"]["humidity"]    
        col3.metric("🧴Humidity", f"{humidity} %")

        wind_speed = data["wind"]["speed"]
        col4.metric("Wind Speed", f"💨{wind_speed} m/s")

        weather =data["weather"][0]["description"]
        st.metric("Weather", f"🌧️{weather}")
    
    else:
         st.error("City not found. Please check the city name and try again.")

       
        
    





