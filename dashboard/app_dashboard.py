import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px

# ----------------------------------------
# PAGE CONFIG
# ----------------------------------------

st.set_page_config(
    page_title="Weather AI Trading Dashboard",
    page_icon="🌦",
    layout="wide",
)

# ----------------------------------------
# DATABASE
# ----------------------------------------

conn = sqlite3.connect(
    "weather_agent.db",
    check_same_thread=False
)

weather_df = pd.read_sql(
    "SELECT * FROM weather",
    conn
)

try:
    prediction_df = pd.read_sql(
        "SELECT * FROM predictions",
        conn
    )
except:
    prediction_df = pd.DataFrame()

try:
    trade_df = pd.read_sql(
        "SELECT * FROM trades",
        conn
    )
except:
    trade_df = pd.DataFrame()

# ----------------------------------------
# SIDEBAR
# ----------------------------------------

st.sidebar.title("🌦 Weather AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Weather",
        "Predictions",
        "Trades",
        "Portfolio"
    ]
)

st.sidebar.divider()

city_list = ["All"] + sorted(
    weather_df["city"].unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "Choose City",
    city_list
)

if selected_city != "All":

    weather_df = weather_df[
        weather_df["city"] == selected_city
    ]

    if not prediction_df.empty:

        prediction_df = prediction_df[
            prediction_df["city"] == selected_city
        ]

    if not trade_df.empty:

        trade_df = trade_df[
            trade_df["city"] == selected_city
        ]

st.sidebar.divider()

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

# ----------------------------------------
# HEADER
# ----------------------------------------

st.title("🌦 Weather AI Trading Dashboard")

st.caption(
    "Powered by Gemini • Open-Meteo • SQLAlchemy • Streamlit"
)

st.success("Database Connected Successfully")

st.divider()

# ----------------------------------------
# TOP METRICS
# ----------------------------------------

buy_count = 0

investment = 0

if not trade_df.empty:

    buy_count = len(
        trade_df[
            trade_df["action"] == "BUY"
        ]
    )

    investment = trade_df[
        "investment"
    ].sum()

prediction_count = len(prediction_df)

city_count = len(
    weather_df["city"].unique()
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Cities",
        city_count
    )

with col2:

    st.metric(
        "Predictions",
        prediction_count
    )

with col3:

    st.metric(
        "BUY Signals",
        buy_count
    )

with col4:

    st.metric(
        "Investment",
        f"₹{investment:,.0f}"
    )

st.divider()

# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.header("📊 Dashboard Overview")

    left, right = st.columns(2)

    with left:

        st.subheader("🌡 Latest Weather")

        latest_weather = weather_df.copy()

        if "id" in latest_weather.columns:
            latest_weather = latest_weather.sort_values(
                "id",
                ascending=False
            )

        st.dataframe(
            latest_weather,
            use_container_width=True,
            hide_index=True
        )

    with right:

        st.subheader("🤖 Latest Predictions")

        if prediction_df.empty:

            st.info("No predictions available.")

        else:

            latest_predictions = prediction_df.copy()

            if "id" in latest_predictions.columns:
                latest_predictions = latest_predictions.sort_values(
                    "id",
                    ascending=False
                )

            st.dataframe(
                latest_predictions,
                use_container_width=True,
                hide_index=True
            )


# =====================================================
# WEATHER PAGE
# =====================================================

elif page == "Weather":

    st.header("🌤 Live Weather")

    st.dataframe(
        weather_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download Weather CSV",
        weather_df.to_csv(index=False),
        "weather.csv",
        "text/csv"
    )


# =====================================================
# PREDICTIONS PAGE
# =====================================================

elif page == "Predictions":

    st.header("🤖 AI Predictions")

    if prediction_df.empty:

        st.warning("No prediction records found.")

    else:

        st.dataframe(
            prediction_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Predictions CSV",
            prediction_df.to_csv(index=False),
            "predictions.csv",
            "text/csv"
        )


# =====================================================
# TRADES PAGE
# =====================================================

elif page == "Trades":

    st.header("💹 Paper Trades")

    if trade_df.empty:

        st.warning("No trades available.")

    else:

        st.dataframe(
            trade_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Trades CSV",
            trade_df.to_csv(index=False),
            "trades.csv",
            "text/csv"
        )


# =====================================================
# PORTFOLIO PAGE
# =====================================================

elif page == "Portfolio":

    st.header("💼 Portfolio Summary")

    if trade_df.empty:

        st.info("No portfolio data available.")

    else:

        total_investment = trade_df["investment"].sum()

        open_positions = len(
            trade_df[
                trade_df["status"] == "OPEN"
            ]
        )

        closed_positions = len(
            trade_df[
                trade_df["status"] != "OPEN"
            ]
        )

        total_trades = len(trade_df)

        initial_balance = 100000

        available_balance = (
            initial_balance - total_investment
        )

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                "Initial Balance",
                f"₹{initial_balance:,.2f}"
            )

            st.metric(
                "Available Balance",
                f"₹{available_balance:,.2f}"
            )

            st.metric(
                "Invested Amount",
                f"₹{total_investment:,.2f}"
            )

        with c2:

            st.metric(
                "Total Trades",
                total_trades
            )

            st.metric(
                "Open Positions",
                open_positions
            )

            st.metric(
                "Closed Positions",
                closed_positions
            )

        st.divider()

        st.subheader("Trade History")

        st.dataframe(
            trade_df,
            use_container_width=True,
            hide_index=True
        )

# =====================================================
# ANALYTICS
# =====================================================

st.divider()

st.header("📊 Analytics Dashboard")

# ---------------- Temperature ----------------

col1, col2 = st.columns(2)

with col1:

    fig = px.bar(
        weather_df,
        x="city",
        y="temperature",
        color="temperature",
        title="🌡 Temperature by City"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.bar(
        weather_df,
        x="city",
        y="humidity",
        color="humidity",
        title="💧 Humidity by City"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------- Wind & Rain ----------------

col3, col4 = st.columns(2)

with col3:

    fig = px.line(
        weather_df,
        x="city",
        y="wind_speed",
        markers=True,
        title="🌬 Wind Speed"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col4:

    fig = px.bar(
        weather_df,
        x="city",
        y="precipitation",
        color="precipitation",
        title="🌧 Precipitation"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------- Prediction Charts ----------------

if not prediction_df.empty:

    st.divider()

    st.header("🤖 AI Prediction Analytics")

    col5, col6 = st.columns(2)

    with col5:

        fig = px.bar(
            prediction_df,
            x="city",
            y="confidence",
            color="confidence",
            title="Prediction Confidence"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col6:

        fig = px.histogram(
            prediction_df,
            x="confidence",
            nbins=10,
            title="Confidence Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ---------------- Trade Charts ----------------

if not trade_df.empty:

    st.divider()

    st.header("💹 Trading Analytics")

    col7, col8 = st.columns(2)

    with col7:

        fig = px.pie(
            trade_df,
            names="city",
            values="investment",
            title="Investment Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col8:

        action_count = (
            trade_df["action"]
            .value_counts()
            .reset_index()
        )

        action_count.columns = [
            "Action",
            "Count"
        ]

        fig = px.bar(
            action_count,
            x="Action",
            y="Count",
            color="Action",
            title="BUY vs HOLD"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ---------------- Trade Status ----------------

if not trade_df.empty:

    st.subheader("Trade Status")

    status_count = (
        trade_df["status"]
        .value_counts()
        .reset_index()
    )

    status_count.columns = [
        "Status",
        "Count"
    ]

    fig = px.pie(
        status_count,
        names="Status",
        values="Count",
        title="Trade Status"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------- Footer ----------------

st.divider()

st.markdown(
    """
---
### 🌦 Weather AI Trading Agent

Built with:

- 🤖 Google Gemini AI
- 🌤 Open-Meteo API
- 🗄 SQLite
- ⚙ SQLAlchemy
- 📈 Plotly
- 🎯 Kelly Criterion
- 💹 Paper Trading
- 🚀 Streamlit Dashboard

"""
)

conn.close()