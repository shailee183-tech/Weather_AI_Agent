from loguru import logger

logger.add(
    "outputs/weather_agent.log",
    rotation="5 MB",
    level="INFO"
)