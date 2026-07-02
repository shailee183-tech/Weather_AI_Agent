from database.database import SessionLocal
from database.models import PredictionRecord


class PredictionRepository:

    def save(self, prediction):

        db = SessionLocal()

        db.add(
            PredictionRecord(
                city=prediction.city,
                prediction=prediction.prediction,
                confidence=prediction.confidence,
                reasoning=prediction.reasoning,
            )
        )

        db.commit()

        db.close()