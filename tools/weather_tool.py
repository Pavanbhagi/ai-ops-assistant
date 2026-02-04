import requests
import os

def get_weather(city):
    key = os.getenv("WEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"
    res = requests.get(url).json()

    return {
        "city": city,
        "temperature": res["main"]["temp"],
        "condition": res["weather"][0]["description"]
    }
