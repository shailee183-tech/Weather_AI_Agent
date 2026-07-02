from database.database import SessionLocal
from database.models import TradeRecord


class TradeRepository:

    def save(self, trade):

        db = SessionLocal()

        db.add(
            TradeRecord(
                city=trade.city,
                action=trade.action,
                investment=trade.investment,
                quantity=trade.quantity,
                status=trade.status,
            )
        )

        db.commit()

        db.close()