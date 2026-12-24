import requests
import os 
from dotenv import load_dotenv

# READ THE .ENV FILE
load_dotenv()

api_key = os.getenv("OPENWEATHERMAP_API_KEY")
zip_code = input("Enter your zip code: ")
country_code = input("Enter your country code: ")

weather_url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},{country_code}&appid={api_key}"

response = requests.get(weather_url)
print(response.json())