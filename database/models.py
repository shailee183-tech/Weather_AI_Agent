from sqlalchemy import Column, Integer, String, Float

from database.database import Base


class WeatherRecord(Base):

    __tablename__ = "weather"

    id = Column(Integer, primary_key=True)

    city = Column(String)

    temperature = Column(Float)

    humidity = Column(Integer)

    wind_speed = Column(Float)

    precipitation = Column(Float)

    timestamp = Column(String)


class PredictionRecord(Base):

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True)

    city = Column(String)

    prediction = Column(String)

    confidence = Column(Integer)

    reasoning = Column(String)


class TradeRecord(Base):

    __tablename__ = "trades"

    id = Column(Integer, primary_key=True)

    city = Column(String)

    action = Column(String)

    investment = Column(Float)

    quantity = Column(Float)

    status = Column(String)