from agents.weather_agent import WeatherAgent
from agents.research_agent import ResearchAgent
from agents.prediction_agent import PredictionAgent
from agents.risk_agent import RiskAgent
from agents.trading_agent import TradingAgent
from agents.portfolio_agent import PortfolioAgent

from database.database import create_tables

from repositories.weather_repository import WeatherRepository
from repositories.prediction_repository import PredictionRepository
from repositories.trade_repository import TradeRepository

def main():

    create_tables()

    weather_agent = WeatherAgent()
    prediction_agent = PredictionAgent()
    research_agent = ResearchAgent()
    risk_agent = RiskAgent()
    trading_agent = TradingAgent()
    portfolio_agent = PortfolioAgent()

    weather_data = weather_agent.collect_weather("India")

    if not weather_data:
        print("No weather data received. Exiting...")
        return

    research_data = research_agent.prepare(weather_data)

    print("\n========== INDIA WEATHER ==========\n")

    weather_repo = WeatherRepository()

    for weather in weather_data:

        print(f"City          : {weather.city}")
        print(f"Temperature   : {weather.temperature} °C")
        print(f"Humidity      : {weather.humidity}%")
        print(f"Wind Speed    : {weather.wind_speed} km/h")
        print(f"Precipitation : {weather.precipitation} mm")
        print(f"Time          : {weather.timestamp}")
        print("-" * 50)

        weather_repo.save(weather)

    print("\n========== AI PREDICTIONS ==========\n")

    predictions = prediction_agent.predict(research_data)

    for prediction in predictions:

        print(f"\nCity: {prediction.city}")
        print(f"Prediction : {prediction.prediction}")
        print(f"Confidence : {prediction.confidence}%")
        print(f"Reasoning  : {prediction.reasoning}")
        print("-" * 60)

    prediction_repo = PredictionRepository()

    for prediction in predictions:
        prediction_repo.save(prediction)

    risk_results = risk_agent.analyze(predictions)

    print("\n========== RISK ANALYSIS ==========\n")

    for risk in risk_results:

        print(f"City                  : {risk.city}")
        print(f"Confidence            : {risk.confidence}%")
        print(f"Probability           : {risk.probability:.2f}")
        print(f"Kelly Fraction        : {risk.kelly_fraction}")
        print(f"Recommended Position  : {risk.recommended_position}%")
        print(f"Risk Level            : {risk.risk_level}")
        print(f"Action                : {risk.action}")

        print("-" * 60)

    trades = trading_agent.execute(risk_results)

    print("\n========== PAPER TRADES ==========\n")

    for trade in trades:

        print(f"City         : {trade.city}")
        print(f"Action       : {trade.action}")
        print(f"Investment   : ₹{trade.investment}")
        print(f"Entry Price  : ₹{trade.entry_price}")
        print(f"Quantity     : {trade.quantity}")
        print(f"Status       : {trade.status}")

        print("-" * 60)

    trade_repo = TradeRepository()

    for trade in trades:
        trade_repo.save(trade)

    portfolio = portfolio_agent.analyze(trades)

    print("\n========== PORTFOLIO ==========\n")

    print(f"Initial Balance    : ₹{portfolio.initial_balance}")
    print(f"Available Balance  : ₹{portfolio.available_balance}")
    print(f"Invested Amount    : ₹{portfolio.invested_amount}")
    print(f"Portfolio Value    : ₹{portfolio.portfolio_value}")
    print(f"Total Trades       : {portfolio.total_trades}")
    print(f"Open Positions     : {portfolio.open_positions}")
    print(f"Closed Positions   : {portfolio.closed_positions}")


if __name__ == "__main__":
    main()