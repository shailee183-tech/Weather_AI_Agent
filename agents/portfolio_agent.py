from models.portfolio import Portfolio


class PortfolioAgent:

    def __init__(self):

        self.initial_balance = 100000

    def analyze(self, trades):

        invested = 0

        open_positions = 0

        closed_positions = 0

        for trade in trades:

            invested += trade.investment

            if trade.status == "OPEN":
                open_positions += 1
            else:
                closed_positions += 1

        available = self.initial_balance - invested

        portfolio_value = available + invested

        return Portfolio(
            initial_balance=self.initial_balance,
            available_balance=round(available, 2),
            invested_amount=round(invested, 2),
            portfolio_value=round(portfolio_value, 2),
            total_trades=len(trades),
            open_positions=open_positions,
            closed_positions=closed_positions,
        )