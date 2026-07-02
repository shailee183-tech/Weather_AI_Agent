from models.trade import Trade


class TradingAgent:

    def __init__(self):
        self.balance = 100000.0

    def execute(self, risk_results):

        trades = []

        for risk in risk_results:

            if risk.action == "BUY":

                investment = min(
                    self.balance,
                    self.balance * (risk.recommended_position / 100)
                )

                self.balance -= investment

                status = "OPEN"

            else:

                investment = 0

                status = "NOT_OPENED"

            entry_price = 100

            quantity = (
                investment / entry_price
                if investment > 0
                else 0
            )

            trade = Trade(
                city=risk.city,
                action=risk.action,
                investment=round(investment, 2),
                confidence=risk.confidence,
                entry_price=entry_price,
                quantity=round(quantity, 2),
                status=status,
            )

            trades.append(trade)

        return trades