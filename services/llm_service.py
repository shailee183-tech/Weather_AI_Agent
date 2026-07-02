from utils.config import LLM_PROVIDER

from services.gemini_service import GeminiService


class LLMService:

    def __init__(self):

        if LLM_PROVIDER == "gemini":
            self.provider = GeminiService()

        else:
            raise ValueError(
                f"Unsupported provider: {LLM_PROVIDER}"
            )

    def ask(self, prompt):
        return self.provider.ask(prompt)