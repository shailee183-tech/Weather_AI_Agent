# 🌦 Weather AI Trading Agent

An AI-powered multi-agent weather forecasting and paper trading system built using **Python**, **Google Gemini**, **Open-Meteo API**, **SQLAlchemy**, **SQLite**, and **Streamlit**.

The application collects real-time weather data, analyzes it using AI, performs risk assessment with the Kelly Criterion, simulates paper trades, stores results in a SQLite database, and visualizes everything through an interactive Streamlit dashboard.

---

## 🚀 Features

- 🌤 Real-time weather data collection using Open-Meteo API
- 🤖 AI-generated 24-hour weather predictions using Google Gemini
- 🔍 Research Agent to prepare structured weather context
- ⚠️ Risk analysis using Kelly Criterion
- 💹 Paper trading simulation
- 💼 Portfolio management
- 🗄 Persistent storage using SQLite
- 📊 Interactive Streamlit dashboard
- 🏗 Modular multi-agent architecture

---

# 🏗 Project Architecture

```
                        User
                          │
                          ▼
                Streamlit Dashboard
                          │
                          ▼
                  Weather Agent
                          │
                          ▼
                 Open-Meteo API
                          │
                          ▼
                 Research Agent
                          │
                          ▼
                Prediction Agent
                          │
                          ▼
                  Google Gemini
                          │
                          ▼
                   Risk Agent
                          │
                          ▼
                Trading Agent
                          │
                          ▼
               Portfolio Agent
                          │
                          ▼
                SQLite Database
```

---

# 📂 Project Structure

```
Weather-AI-Agent/
│
├── agents/
│   ├── weather_agent.py
│   ├── research_agent.py
│   ├── prediction_agent.py
│   ├── risk_agent.py
│   ├── trading_agent.py
│   └── portfolio_agent.py
│
├── dashboard/
│   └── app_dashboard.py
│
├── database/
│   ├── database.py
│   └── models.py
│
├── repositories/
│
├── services/
│   ├── weather_service.py
│   ├── gemini_service.py
│   └── llm_service.py
│
├── models/
│
├── utils/
│
├── data/
│   └── cities.json
│
├── weather_agent.db
├── main.py
├── requirements.txt
└── README.md
```

---

# 🤖 AI Agents

## 1. Weather Agent

Responsible for collecting real-time weather information for predefined cities using the Open-Meteo API.

Outputs:

- Temperature
- Humidity
- Wind Speed
- Precipitation
- Timestamp

---

## 2. Research Agent

Converts raw weather information into structured research data that is easier for the LLM to analyze.

---

## 3. Prediction Agent

Uses Google Gemini to generate weather forecasts for the next 24 hours.

Each prediction contains:

- City
- Prediction
- Confidence Score
- Reasoning

---

## 4. Risk Agent

Evaluates prediction confidence using the Kelly Criterion.

Produces:

- Probability
- Kelly Fraction
- Recommended Position Size
- Risk Level
- Suggested Action

---

## 5. Trading Agent

Simulates paper trades based on the calculated risk.

Each trade contains:

- BUY / HOLD decision
- Investment amount
- Quantity
- Entry price
- Trade status

---

## 6. Portfolio Agent

Calculates portfolio statistics including:

- Initial Balance
- Available Balance
- Invested Amount
- Total Trades
- Open Positions
- Closed Positions

---

# 📊 Dashboard

The Streamlit dashboard provides:

- Live weather information
- AI weather predictions
- Risk analysis
- Paper trades
- Portfolio summary
- Interactive analytics and charts

---

# 🗄 Database

SQLite is used for persistent storage.

Tables:

- weather
- predictions
- trades

---

# ⚙ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Open-Meteo API
- SQLAlchemy
- SQLite
- Plotly
- Pandas
- Requests
- python-dotenv

---

# ⚙ Installation

Clone the repository

```bash
git clone <repository-url>

cd Weather-AI-Agent
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
LLM_PROVIDER=gemini

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

OPENMETEO_URL=https://api.open-meteo.com/v1/forecast

DATABASE_URL=sqlite:///weather_agent.db
```

---

# ▶ Run the Backend

```bash
python main.py
```

---

# ▶ Launch Dashboard

```bash
streamlit run dashboard/app_dashboard.py
```

---

# 📈 Workflow

```
Weather API
      │
      ▼
Weather Agent
      │
      ▼
Research Agent
      │
      ▼
Gemini Prediction Agent
      │
      ▼
Risk Agent
      │
      ▼
Trading Agent
      │
      ▼
Portfolio Agent
      │
      ▼
SQLite Database
      │
      ▼
Streamlit Dashboard
```

---

# 🎯 Future Improvements

- Multi-country weather support
- Historical weather analysis
- Configurable trading strategies
- Live market data integration
- Automated scheduling for periodic weather updates
- Deployment to cloud platforms

---

# 👩‍💻 Author

**Shailee Singh**

Computer Science Engineering Student

Python | AI Agents | Machine Learning | Development

---
