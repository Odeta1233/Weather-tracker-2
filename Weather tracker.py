import requests

API_KEY = 'f3dd16de22a0e7afef48b200dfa0cba5'
CITY = 'Tirana'
URL = f'https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric'
response = requests.get(URL)
if response.status_code == 200:
    data = response.json()
    print(f"Weather in {CITY}: {data['weather'][0][ 'description']}, Temperature: {data['main']['temp']}°C")
else:
    print("Failed to retrieve weather data")









