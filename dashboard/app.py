import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
import yfinance as yf
import plotly.graph_objects as go

# ================= UI CONFIG =================
st.set_page_config(layout="wide", page_title="AI Stock Intelligence")

st.markdown("""
<style>
body { background-color: #0e1117; }
h1, h2, h3 { font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 📈 AI STOCK INTELLIGENCE TERMINAL")

# ================= LOAD DATA =================
base = Path(__file__).resolve().parent.parent
data_path = base / "data" / "processed_news.json"

if not data_path.exists():
    st.error("Run pipeline first")
    st.stop()

df = pd.read_json(data_path)

# ================= SAFE FIX =================
if "collected_at" not in df.columns:
    df["collected_at"] = datetime.utcnow()

df["collected_at"] = pd.to_datetime(df["collected_at"], errors="coerce")
df = df.dropna(subset=["collected_at"])

# ================= TIME =================
def time_ago(t):
    diff = datetime.utcnow() - t.to_pydatetime()
    sec = diff.total_seconds()
    if sec < 60:
        return f"{int(sec)}s ago"
    elif sec < 3600:
        return f"{int(sec//60)}m ago"
    else:
        return f"{int(sec//3600)}h ago"

df["time_ago"] = df["collected_at"].apply(time_ago)

# ================= SIDEBAR =================
st.sidebar.title("⚙️ CONTROL PANEL")

companies = ["ALL"] + sorted(df["company"].unique().tolist())
selected = st.sidebar.selectbox("Company", companies)

ticker_input = st.sidebar.text_input("Manual Ticker (e.g. TCS.NS)")

period = st.sidebar.selectbox("Period", ["5d", "1mo", "3mo"], index=0)
interval = st.sidebar.selectbox("Interval", ["15m", "1h", "1d"], index=0)

search = st.sidebar.text_input("Search news")

# ================= FILTER =================
if selected != "ALL":
    df = df[df["company"] == selected]

if search:
    s = search.lower()
    df = df[df["title"].str.lower().str.contains(s)]

if df.empty:
    st.warning("No data available")
    st.stop()

# ================= METRICS =================
avg = df["score"].mean()
decision = "BUY" if avg > 0.05 else "SELL" if avg < -0.05 else "HOLD"

c1, c2, c3, c4 = st.columns(4)
c1.metric("Sentiment", round(avg, 3))
c2.metric("Decision", decision)
c3.metric("News", len(df))
c4.metric("Latest", df.iloc[0]["sentiment"])

# ================= LAYOUT =================
left, right = st.columns([2,1])

# ================= CHART =================
with left:
    st.subheader("📊 Live Candlestick Chart")

    TICKERS = {
        "Reliance": "RELIANCE.NS",
        "HDFC Bank": "HDFCBANK.NS",
        "ICICI Bank": "ICICIBANK.NS",
        "Infosys": "INFY.NS",
        "TCS": "TCS.NS",
        "Wipro": "WIPRO.NS",
        "Adani": "ADANIENT.NS",
    }

    ticker = ticker_input if ticker_input else TICKERS.get(selected)

    if ticker:

        def fetch_data():
            try:
                data = yf.download(ticker, period=period, interval=interval, progress=False)

                if not data.empty:
                    return data

                # fallback
                fallbacks = [("7d", "15m"), ("1mo", "1h"), ("3mo", "1d")]

                for p, i in fallbacks:
                    data = yf.download(ticker, period=p, interval=i, progress=False)
                    if not data.empty:
                        st.warning(f"Using fallback: {p} / {i}")
                        return data

                return None

            except Exception as e:
                st.error(f"Error: {e}")
                return None

        data = fetch_data()

        if data is None:
            st.error("No market data available")
        else:
            data["EMA20"] = data["Close"].ewm(span=20).mean()
            data["EMA50"] = data["Close"].ewm(span=50).mean()

            fig = go.Figure()

            fig.add_trace(go.Candlestick(
                x=data.index,
                open=data["Open"],
                high=data["High"],
                low=data["Low"],
                close=data["Close"],
                increasing_line_color="green",
                decreasing_line_color="red"
            ))

            fig.add_trace(go.Scatter(x=data.index, y=data["EMA20"], name="EMA20"))
            fig.add_trace(go.Scatter(x=data.index, y=data["EMA50"], name="EMA50"))

            fig.add_trace(go.Bar(
                x=data.index,
                y=data["Volume"],
                name="Volume",
                opacity=0.2,
                yaxis="y2"
            ))

            fig.update_layout(
                template="plotly_dark",
                height=600,
                xaxis_rangeslider_visible=False,
                hovermode="x unified",
                yaxis2=dict(overlaying="y", side="right")
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Select company or enter ticker")

# ================= INSIGHTS =================
with right:
    st.subheader("📊 Market Insights")

    top_pos = df.sort_values("score", ascending=False).head(3)
    top_neg = df.sort_values("score").head(3)

    st.markdown("### 🟢 Bullish")
    for _, r in top_pos.iterrows():
        st.success(f"{r['company']} ({round(r['score'],2)})")

    st.markdown("### 🔴 Bearish")
    for _, r in top_neg.iterrows():
        st.error(f"{r['company']} ({round(r['score'],2)})")

# ================= SIGNALS =================
st.subheader("📢 Trading Signals")

cols = st.columns(3)
for i, r in df.head(6).iterrows():
    if r["score"] > 0:
        cols[i % 3].success(f"{r['company']} → BUY")
    else:
        cols[i % 3].error(f"{r['company']} → SELL")

# ================= NEWS =================
st.subheader("📰 News Timeline")

for _, r in df.head(10).iterrows():
    st.markdown(f"""
    **{r['company']}**  
    {r['title']}  
    ⏱ {r['time_ago']}
    ---
    """)