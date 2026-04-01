import streamlit as st

def get_style_css():
    """Returns the CSS necessary to force a dense Trading Terminal look."""
    return """
    <style>
        /* Global Backgrounds */
        .reportview-container, .main, div.block-container { background-color: #0b0e14 !important; color: #d1d5db; font-family: 'Inter', sans-serif; }
        
        /* Remove whitespace and adjust padding */
        div.block-container { padding: 0.5rem 1rem 1rem 1rem !important; max-width: 100% !important; }
        
        /* Header / Navbar Styling */
        .top-navbar { display: flex; justify-content: space-between; align-items: center; background-color: #111827; padding: 10px 15px; border-bottom: 1px solid #1f2937; margin-bottom: 10px; border-radius: 4px; }
        .top-navbar .app-title { font-size: 1.1rem; font-weight: 700; color: #f3f4f6; letter-spacing: 0.5px; }
        .live-indicator { display: flex; align-items: center; gap: 6px; font-size: 0.8rem; font-weight: 500; color: #10b981; }
        .dot { height: 8px; width: 8px; background-color: #10b981; border-radius: 50%; box-shadow: 0 0 8px #10b981; animation: blink 1.5s infinite; }
        @keyframes blink { 0% { opacity: 1; } 50% { opacity: 0.4; } 100% { opacity: 1; } }

        /* Unified Card Styling */
        .metric-card { background-color: #111827; border: 1px solid #1f2937; padding: 10px; border-radius: 4px; text-align: left; }
        .metric-card-title { font-size: 0.75rem; color: #9ca3af; text-transform: uppercase; margin-bottom: 4px; }
        .metric-card-value { font-size: 1.1rem; font-weight: 600; color: #f3f4f6; }
        
        /* Typography overrides */
        h1, h2, h3 { color: #f3f4f6; font-weight: 600; letter-spacing: -0.02em; padding-bottom: 0px; margin-bottom: 5px; }
        h3 { font-size: 0.8rem; text-transform: uppercase; color: #9ca3af; border-bottom: 1px solid #1f2937; padding-bottom: 5px; }
        
        /* Watchlist Row Hover */
        .wl-name { font-weight: 500; color: #d1d5db; }
        div.stButton > button:first-child { text-align: left !important; justify-content: flex-start !important; padding: 5px 10px !important; border: none; background: transparent; font-size: 0.85rem; border-bottom: 1px solid #1f2937; }
        div.stButton > button:first-child:hover { background-color: #1f2937; color: #fff; }
        
        /* Tags / Badges */
        .badge { padding: 2px 6px; border-radius: 3px; font-size: 0.7rem; font-weight: bold; }
        .badge-buy { background: rgba(16, 185, 129, 0.15); color: #10b981; border: 1px solid #10b981; }
        .badge-sell { background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid #ef4444; }
        .badge-hold { background: rgba(234, 179, 8, 0.15); color: #eab308; border: 1px solid #eab308; }
        
        /* Dataframes */
        .stDataFrame { font-size: 0.8rem; }
        div[data-testid="stDataFrame"] > div { border: 1px solid #1f2937; border-radius: 4px; }
        tbody tr:nth-child(even) { background-color: rgba(31, 41, 55, 0.4) !important; }
        tbody tr:hover { background-color: rgba(55, 65, 81, 0.7) !important; }

        /* Report Layout */
        .analyst-report { background-color: #111827; border: 1px solid #1f2937; border-left: 3px solid #3b82f6; padding: 12px; border-radius: 4px; font-size: 0.85rem; line-height: 1.5; color: #d1d5db; }
        .alert-box { font-size: 0.85rem; padding: 8px; border-bottom: 1px solid #1f2937; display: flex; align-items: flex-start; gap: 10px; }
        .alert-time { font-size: 0.75rem; color: #9ca3af; min-width: 50px; }
        
        /* Hide UI clutter */
        header {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
    """

def render_top_navbar():
    st.markdown("""
    <div class="top-navbar">
        <div class="app-title">STOCK INTELLIGENCE</div>
        <div class="live-indicator">LIVE MARKET <div class="dot"></div></div>
    </div>
    """, unsafe_allow_html=True)

def render_metric_card(title, value, badge_class=""):
    cls_str = f" badge {badge_class}" if badge_class else ""
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-card-title">{title}</div>
        <div class="metric-card-value"><span class="{cls_str}">{value}</span></div>
    </div>
    """, unsafe_allow_html=True)
