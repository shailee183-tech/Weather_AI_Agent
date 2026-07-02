from database.database import SessionLocal
from database.models import WeatherRecord


class WeatherRepository:

    def save(self, weather):

        db = SessionLocal()

        db.add(
            WeatherRecord(
                city=weather.city,
                temperature=weather.temperature,
                humidity=weather.humidity,
                wind_speed=weather.wind_speed,
                precipitation=weather.precipitation,
                timestamp=weather.timestamp,
            )
        )

        db.commit()

        db.close()