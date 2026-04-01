import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dashboard.data_loader import fetch_market_data, get_signal_data, get_watchlist_data, fetch_latest_news, get_ipo_tracker, get_market_alerts, get_top_movers, get_autocomplete_list
from dashboard.chart_utils import create_candlestick_chart, create_sentiment_distribution
from dashboard.ui_components import get_style_css, render_top_navbar, render_metric_card
from rag.generator import generate_rag_response

# ================= APP CONFIG =================
st.set_page_config(layout="wide", page_title="Stock Intelligence", page_icon="globe")
st.markdown(get_style_css(), unsafe_allow_html=True)

# Update interval: every 30-60 secs handles real-time needs natively
st_autorefresh(interval=45000, key="data_refresh")

# ================= STATE =================
if "active_ticker" not in st.session_state:
    st.session_state.active_ticker = "RELIANCE.NS"
if "insight_cache" not in st.session_state:
    st.session_state.insight_cache = {}

ac_list = get_autocomplete_list()
WATCH_TICKERS = list(ac_list.keys())[:8]

def on_search_change():
    selected = st.session_state.search_bar_input.strip()
    if selected:
        # User can type ANY ticker exactly as requested.
        st.session_state.active_ticker = selected.upper()

# ================= TOP NAV & SEARCH =================
render_top_navbar()

col_search, col_spc = st.columns([3, 7])
with col_search:
    st.text_input("Search company or ticker", placeholder="e.g. AAPL, INFY.NS", key="search_bar_input", on_change=on_search_change)

ticker = st.session_state.active_ticker
st.write(f"<span style='color: #9ca3af; font-size: 0.85rem;'>Currently Viewing: <b style='color: #10b981;'>{ticker}</b></span>", unsafe_allow_html=True)

# ================= METRICS ROW =================
sentiment, decision, conf = get_signal_data(ticker)
news_count = len(fetch_latest_news(ticker))

ms = st.columns(4)
with ms[0]: render_metric_card("Market Bias", f"{sentiment:.2f}", "badge-buy" if sentiment>0.05 else "badge-sell" if sentiment<-0.05 else "badge-hold")
with ms[1]: render_metric_card("Trading Signal", decision, f"badge-{decision.lower()}")
with ms[2]: render_metric_card("Confidence Score", f"{conf:.1f}%")
with ms[3]: render_metric_card("News Volume", str(news_count))

st.markdown("<hr style='border-color: #1f2937; margin: 10px 0;'>", unsafe_allow_html=True)

# ================= 3-COLUMN DENSE LAYOUT =================
left, center, right = st.columns([1.8, 5.5, 2.7], gap="small")

with left:
    st.markdown("<h3>Watchlist</h3>", unsafe_allow_html=True)
    w_data = get_watchlist_data(WATCH_TICKERS)
    
    # Render Watchlist buttons that trigger an instant chart reload
    for w in w_data:
        sym = w['ticker']
        # Show Name, Ticker, Bias inline
        if st.button(f"{w['name'][:10]} ({sym}) • Bias: {w['Market Bias']:.2f}", key=sym, use_container_width=True):
            st.session_state.active_ticker = sym
            st.rerun()

with center:
    st.markdown(f"<h3>{ticker} Chart</h3>", unsafe_allow_html=True)
    # Always fetching 5d, 15m as per requirements
    df = fetch_market_data(ticker, "5d", "15m")
    
    # Interactive Chart configuration (Zoom, Pan, Tooltips enabled via Plotly template)
    fig = create_candlestick_chart(df, ticker)
    st.plotly_chart(fig, use_container_width=True, config={
        'displayModeBar': False,
        'scrollZoom': True
    })
    
    st.markdown("<h3>Live News Stream</h3>", unsafe_allow_html=True)
    df_news = fetch_latest_news(ticker)
    st.dataframe(
        df_news[['Time', 'Company', 'Headline', 'Bias']],
        hide_index=True,
        use_container_width=True,
        height=180
    )
    
with right:
    st.markdown("<h3>Trading Signals</h3>", unsafe_allow_html=True)
    
    # Render mini stats
    st.markdown("<div class='metric-card' style='margin-bottom: 15px;'>", unsafe_allow_html=True)
    st.markdown(f"<span style='font-size: 0.8rem; color: #9ca3af;'>Market Bias Distribution</span>", unsafe_allow_html=True)
    bull = 50 + (sentiment * 50) if sentiment > 0 else 50
    bear = 50 + (abs(sentiment) * 50) if sentiment < 0 else 50
    neut = max(0, 100 - bull - bear) if sentiment == 0 else 0
    pie = create_sentiment_distribution(bull, bear, neut)
    st.plotly_chart(pie, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<h3>AI Analyst Report</h3>", unsafe_allow_html=True)
    if ticker not in st.session_state.insight_cache:
        with st.spinner("Compiling insights..."):
            ans, _ = generate_rag_response(f"Why should taking a {decision} position be considered for {ticker}? Discuss impact and confidence.", ticker)
            st.session_state.insight_cache[ticker] = ans
            
    report = st.session_state.insight_cache.get(ticker)
    st.markdown(f"<div class='analyst-report'>{report}</div>", unsafe_allow_html=True)

# ================= BOTTOM DENSE AREA =================
st.markdown("<hr style='border-color: #1f2937; margin: 10px 0;'>", unsafe_allow_html=True)

bot1, bot2, bot3 = st.columns([3.3, 3.3, 3.3], gap="large")

with bot1:
    st.markdown("<h3>Top Gainers & Losers</h3>", unsafe_allow_html=True)
    st.dataframe(get_top_movers(), hide_index=True, use_container_width=True, height=180)

with bot2:
    st.markdown("<h3>IPO Tracker</h3>", unsafe_allow_html=True)
    st.dataframe(get_ipo_tracker(), hide_index=True, use_container_width=True, height=150)

with bot3:
    st.markdown("<h3>Market Alerts</h3>", unsafe_allow_html=True)
    st.markdown("<div style='background-color:#111827; border: 1px solid #1f2937; border-radius: 4px; padding: 5px; height: 150px; overflow-y: auto;'>", unsafe_allow_html=True)
    for alert in get_market_alerts():
        st.markdown(f"<div class='alert-box'><span class='alert-time'>{alert['time']}</span><span>{alert['text']}</span></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)