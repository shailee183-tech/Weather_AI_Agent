from dataclasses import dataclass


@dataclass
class Weather:
    city: str
    temperature: float
    humidity: float
    wind_speed: float
    precipitation: float
    timestamp: str