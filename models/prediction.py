from dataclasses import dataclass


@dataclass
class Prediction:

    city: str

    prediction: str

    confidence: int

    reasoning: str