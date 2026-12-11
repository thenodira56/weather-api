import os
import requests
from dotenv import load_dotenv

load_dotenv()
kalit = os.getenv("API_KEY")

url = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    parameter = {"q": f"{city}", "appid": kalit, "units": "metric"}

    request = requests.get(url, params=parameter, timeout=10)

    ob_havo = request.json()
    print(f"{ob_havo["weather"][0]["main"]} {ob_havo["weather"][0]["description"]} ")
    print(f"{ob_havo["main"]["temp"]} C")
          
get_weather("london")