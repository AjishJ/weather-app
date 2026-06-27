import requests

print("--- Welcome to the Weather App ---")
city = input("Enter a city (e.g., London, New York, Tokyo): ").lower()

# 1. Weather servers understand Latitude and Longitude coordinates.
# Let's map a few common cities to their coordinates.
coordinates = {
    "london": {"lat": 51.5074, "lon": -0.1278},
    "new york": {"lat": 40.7128, "lon": -74.0060},
    "tokyo": {"lat": 35.6762, "lon": 139.6503},
    "mangaluru": {"lat": 12.9141, "lon": 74.8560}
}

if city in coordinates:
    lat = coordinates[city]["lat"]
    lon = coordinates[city]["lon"]
    
    # 2. This is the API endpoint (the web address we ask for data)
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"
    
    # 3. Use the requests library to grab the live data from the internet
    response = requests.get(url)
    
    # 4. Convert the raw data into a Python dictionary (called JSON)
    weather_data = response.json()
    
    # 5. Extract the specific pieces of data we want out of the dictionary
    current_temp = weather_data["current"]["temperature_2m"]
    wind_speed = weather_data["current"]["wind_speed_10m"]
    
    # 6. Print it cleanly for the user
    print(f"\nCurrent weather in {city.title()}:")
    print(f"🌡️ Temperature: {current_temp}°C")
    print(f"💨 Wind Speed: {wind_speed} km/h")

else:
    print("Sorry, that city isn't in our coordinate dictionary yet! Try 'London' or 'Mangaluru'.")