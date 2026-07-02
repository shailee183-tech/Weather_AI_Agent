from dataclasses import dataclass


@dataclass
class Trade:

    city: str

    action: str

    investment: float

    confidence: int

    entry_price: float

    quantity: float

    status: str