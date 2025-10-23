import requests

def get_predicted_age(name):
    url = f"https://api.agify.io?name={name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(f"Predicted age for {name}: {data['age']}")
    else:
        print("Failed to get data")

# Test with different names
names = ["Ali", "Ayesha", "John"]
for name in names:
    get_predicted_age(name)

import requests

def post_request_practice():
    url = "https://httpbin.org/post"
    data = {"course": "Python", "level": "Beginner"}
    response = requests.post(url, json=data)
    if response.status_code == 200:
        print(response.json())
    else:
        print("Failed to post data")

post_request_practice()

import requests

def post_request_practice():
    url = "https://httpbin.org/post"
    data = {"course": "Python", "level": "Beginner"}
    response = requests.post(url, json=data)
    if response.status_code == 200:
        print(response.json())
    else:
        print("Failed to post data")

post_request_practice()

import requests

def get_weather_data(city):
    url = "https://api.open-meteo.com/v1/forecast"
    # Note: Open-Meteo API requires latitude and longitude. For simplicity, we'll use hardcoded coords for a city like Karachi.
    # In a real app, you'd use a geocoding service to get lat/lon from city name.
    cities = {
        "Karachi": {"lat": 24.8607, "lon": 67.0011},
        # Add more cities as needed
    }
    if city in cities:
        params = {
            "latitude": cities[city]["lat"],
            "longitude": cities[city]["lon"],
            "current_weather": True
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            current_weather = data.get('current_weather', {})
            print(f"Weather in {city}:")
            print(f"Temperature: {current_weather.get('temperature')}°C")
            print(f"Humidity: Not directly available in this API's current_weather; use hourly or daily for more data")
            print(f"Wind Speed: {current_weather.get('windspeed')} km/h")
        else:
            print("Failed to get weather data")
    else:
        print("City not found")

get_weather_data("Karachi")