import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")

OPENMETEO_URL = os.getenv("OPENMETEO_URL")

DATABASE_URL = os.getenv("DATABASE_URL")