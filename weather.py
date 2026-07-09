import requests

API_KEY = 'your api key'
def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    data = requests.get(url).json()

    if data.get("cod") != 200:
        return "City not found."

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"{city}: {temp}°C, {desc}"