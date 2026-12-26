import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")


def start():
    print("\n========== WEATHER APP ==========")

    if not API_KEY:
        print("API key missing. .env file check karo.")
        return

    city = input("Enter your city name: ")

    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"q": city, "appid": API_KEY, "units": "metric"},
        timeout=10,
    )
    data = response.json()

    if response.status_code == 200:
        print("\nCity:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Weather:", data["weather"][0]["description"])
        print("Humidity:", data["main"]["humidity"], "%")
        print("Wind Speed:", data["wind"]["speed"], "m/s")
    else:
        print("Error:", response.status_code, data.get("message"))