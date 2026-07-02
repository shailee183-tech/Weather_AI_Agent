import json

from models.prediction import Prediction
from services.llm_service import LLMService


class PredictionAgent:

    def __init__(self):
        self.llm = LLMService()

    def predict(self, research_data):

        print(f"\nDEBUG: Sending {len(research_data)} cities to Gemini...\n")

        prompt = f"""
You are an expert weather forecasting AI.

Analyze the following researched weather information.

Predict the next 24 hours.

Return ONLY valid JSON.

Rules:

1. Return JSON only.
2. Do not use markdown.
3. Return a JSON array.
4. Confidence must be between 0 and 100.

Example:

[
    {{
        "city":"Delhi",
        "prediction":"Rain expected",
        "confidence":87,
        "reasoning":"Humidity is very high."
    }}
]

Research Data:

{json.dumps(research_data, indent=2)}
"""

        response = self.llm.ask(prompt)

        response = (
            response.replace("```json", "")
            .replace("```", "")
            .strip()
        )

        try:

            prediction_data = json.loads(response)

            predictions = []

            for item in prediction_data:

                predictions.append(
                    Prediction(
                        city=item["city"],
                        prediction=item["prediction"],
                        confidence=int(item["confidence"]),
                        reasoning=item["reasoning"],
                    )
                )

            return predictions

        except Exception as e:

            print(e)
            print(response)

            return []