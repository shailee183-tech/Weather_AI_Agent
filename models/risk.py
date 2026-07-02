from dataclasses import dataclass


@dataclass
class Risk:

    city: str

    confidence: int

    probability: float

    kelly_fraction: float

    recommended_position: float

    risk_level: str

    action: str