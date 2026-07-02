import time
import requests

from utils.config import OPENMETEO_URL


class WeatherService:

    def get_weather(self, latitude: float, longitude: float):

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "wind_speed_10m",
                "precipitation",
            ],
            "timezone": "auto",
        }

        retries = 3

        for attempt in range(retries):

            try:

                response = requests.get(
                    OPENMETEO_URL,
                    params=params,
                    timeout=30,
                )

                response.raise_for_status()

                return response.json()

            except requests.exceptions.RequestException as e:

                print(
                    f"Attempt {attempt+1}/{retries} failed "
                    f"for ({latitude}, {longitude})"
                )
                print(e)

                time.sleep(2)

        return None