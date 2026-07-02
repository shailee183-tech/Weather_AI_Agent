from models.risk import Risk
from utils.kelly import calculate_kelly


class RiskAgent:

    def analyze(self, predictions):

        results = []

        for prediction in predictions:

            confidence = prediction.confidence

            probability = confidence / 100

            kelly = calculate_kelly(confidence)

            if confidence >= 90:
                risk = "Low"
                action = "BUY"

            elif confidence >= 75:
                risk = "Medium"
                action = "HOLD"

            else:
                risk = "High"
                action = "SKIP"

            results.append(
                Risk(
                    city=prediction.city,
                    confidence=confidence,
                    probability=probability,
                    kelly_fraction=kelly,
                    recommended_position=round(kelly * 100, 2),
                    risk_level=risk,
                    action=action,
                )
            )

        return results