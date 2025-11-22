import requests

API_KEY = "c0980eb3fb26221767fb6037ee49fe53"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    print("Requesting:", requests.Request('GET', url=BASE_URL, params=params).prepare().url)

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        # Handle errors properly
        if str(data.get("cod")) != "200":
            print("City not found:", data.get("message", "Unknown error"))
            return

        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        print(f"\n weather in {city.title()}:")
        print(f"\nTemperature: {temp}°C")
        print(f"\nDescription: {description}")
        print(f"\nHumidity: {humidity}%")
        print(f"\n Wind_speed: {wind_speed}m/s")

    except Exception as e:
        print("Error fetching weather: ", e)

def main():
    print("=== Weather App === ")
    city = input("Enter a city name: ")
    get_weather(city)

if __name__ == "__main__":
    main()