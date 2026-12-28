import os
import requests 
from dotenv import load_dotenv

# READ THE .ENV FILE
load_dotenv()

def get_weather(zip_code,country_code):
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},{country_code}&appid={api_key}"
    response = requests.get(weather_url)
    return response.json()
