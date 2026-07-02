class ResearchAgent:

    def prepare(self, weather_data):

        research = []

        for weather in weather_data:

            research.append(
                {
                    "city": weather.city,
                    "temperature": weather.temperature,
                    "humidity": weather.humidity,
                    "wind_speed": weather.wind_speed,
                    "precipitation": weather.precipitation,
                    "summary": (
                        f"{weather.city}: "
                        f"{weather.temperature}°C, "
                        f"{weather.humidity}% humidity, "
                        f"{weather.wind_speed} km/h wind."
                    )
                }
            )

        return research