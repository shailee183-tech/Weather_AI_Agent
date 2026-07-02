import json
from pathlib import Path

from models.weather import Weather
from services.weather_service import WeatherService


class WeatherAgent:

    def __init__(self):

        self.weather_service = WeatherService()

        file_path = Path("data/cities.json")

        with open(file_path, "r", encoding="utf-8") as file:
            self.city_data = json.load(file)

    def collect_weather(self, region="India"):

        results = []

        cities = self.city_data.get(region, [])

        for city in cities:

            data = self.weather_service.get_weather(
                city["lat"],
                city["lon"]
            )

            if data is None:
                print(f"Skipping {city['city']} (Weather API unavailable)")
                continue

            current = data["current"]

            weather = Weather(
                city=city["city"],
                temperature=current["temperature_2m"],
                humidity=current["relative_humidity_2m"],
                wind_speed=current["wind_speed_10m"],
                precipitation=current["precipitation"],
                timestamp=current["time"]
            )

            results.append(weather)

        return results