import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

def create_candlestick_chart(df: pd.DataFrame, ticker: str):
    """
    Constructs a highly dense, professional Candlestick chart featuring OHLC, 
    Volume bars, EMA20/50, and dynamic tooltips mimicking TradingView.
    """
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                        row_heights=[0.8, 0.2], 
                        vertical_spacing=0.01)

    o, h, l, c, v = df['Open'].squeeze(), df['High'].squeeze(), df['Low'].squeeze(), df['Close'].squeeze(), df['Volume'].squeeze()

    # Explicit Candle Colors
    # Plotly uses increasing/decreasing properties for the bodies.
    fig.add_trace(go.Candlestick(
        x=df.index, open=o, high=h, low=l, close=c,
        increasing_line_color="green", increasing_fillcolor="green",
        decreasing_line_color="red", decreasing_fillcolor="red",
        name="Price",
        hoverinfo="x+y+name"
    ), row=1, col=1)
    
    # EMAs
    fig.add_trace(go.Scatter(x=df.index, y=df['EMA20'].squeeze(), line=dict(color='#eab308', width=1.5), name="EMA20", hoverinfo="y"), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df['EMA50'].squeeze(), line=dict(color='#3b82f6', width=1.5), name="EMA50", hoverinfo="y"), row=1, col=1)

    # Current Price Line overlay
    last_price = float(c.iloc[-1])
    line_color = "green" if last_price >= o.iloc[0] else "red"
    fig.add_hline(y=last_price, line_dash="dash", line_color=line_color, line_width=1, row=1, col=1, 
                  annotation_text=f"{last_price:.2f}", annotation_position="right", annotation_font_color=line_color)

    # Volume Bar Trace
    # Green = Close > Open, Red = Close < Open
    v_colors = ['green' if c.iloc[i] > o.iloc[i] else 'red' for i in range(len(df))]
    fig.add_trace(go.Bar(
        x=df.index, y=v, marker_color=v_colors, name="Volume", hoverinfo="y", opacity=0.8
    ), row=2, col=1)

    # TradingView style layout parameters
    fig.update_layout(
        template="plotly_dark", 
        height=600, 
        margin=dict(l=5, r=50, t=10, b=5), # Right margin for price label
        xaxis_rangeslider_visible=False, 
        showlegend=False,
        plot_bgcolor="#0b0e14", 
        paper_bgcolor="#0b0e14",
        hovermode="x unified",
        xaxis=dict(showgrid=True, gridcolor="#1f2937", zeroline=False),
        yaxis=dict(showgrid=True, gridcolor="#1f2937", zeroline=False, side="right"),
        xaxis2=dict(showgrid=False, zeroline=False),
        yaxis2=dict(showgrid=False, zeroline=False, showticklabels=False)
    )
    
    # Enable zoom/pan via config during rendering
    return fig

def create_sentiment_distribution(bullish_pct: float, bearish_pct: float, neutral_pct: float):
    fig = go.Figure()
    
    fig.add_trace(go.Bar(y=['Bias'], x=[bullish_pct], name='Bullish', orientation='h', marker=dict(color='#10b981')))
    fig.add_trace(go.Bar(y=['Bias'], x=[neutral_pct], name='Neutral', orientation='h', marker=dict(color='#eab308')))
    fig.add_trace(go.Bar(y=['Bias'], x=[bearish_pct], name='Bearish', orientation='h', marker=dict(color='#ef4444')))

    fig.update_layout(
        barmode='stack',
        height=40,
        margin=dict(l=0, r=0, t=0, b=0),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, showticklabels=False, range=[0, 100]),
        yaxis=dict(showgrid=False, showticklabels=False),
        showlegend=False
    )
    return fig
