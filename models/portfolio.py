from dataclasses import dataclass


@dataclass
class Portfolio:

    initial_balance: float

    available_balance: float

    invested_amount: float

    portfolio_value: float

    total_trades: int

    open_positions: int

    closed_positions: int