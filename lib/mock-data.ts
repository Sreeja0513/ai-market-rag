// Mock stock data for the dashboard
export const watchlistData = [
  { symbol: "RELIANCE", name: "Reliance Industries", price: 2847.50, change: 2.34, changePercent: 0.08, sentiment: "bullish", newsCount: 12 },
  { symbol: "TCS", name: "Tata Consultancy", price: 3892.15, change: -45.30, changePercent: -1.15, sentiment: "bearish", newsCount: 8 },
  { symbol: "INFY", name: "Infosys Ltd", price: 1456.80, change: 18.25, changePercent: 1.27, sentiment: "bullish", newsCount: 5 },
  { symbol: "HDFCBANK", name: "HDFC Bank", price: 1623.40, change: -12.50, changePercent: -0.76, sentiment: "neutral", newsCount: 3 },
  { symbol: "ICICIBANK", name: "ICICI Bank", price: 1089.75, change: 8.90, changePercent: 0.82, sentiment: "bullish", newsCount: 7 },
  { symbol: "ADANIENT", name: "Adani Enterprises", price: 3100.00, change: 45.50, changePercent: 1.49, sentiment: "bullish", newsCount: 15 },
  { symbol: "WIPRO", name: "Wipro Ltd", price: 478.30, change: -5.20, changePercent: -1.08, sentiment: "bearish", newsCount: 4 },
  { symbol: "BHARTIARTL", name: "Bharti Airtel", price: 1234.60, change: 22.40, changePercent: 1.85, sentiment: "bullish", newsCount: 6 },
];

// Generate candlestick data
export const generateCandlestickData = () => {
  const data = [];
  let basePrice = 2800;
  const now = new Date();
  
  for (let i = 89; i >= 0; i--) {
    const date = new Date(now);
    date.setDate(date.getDate() - i);
    
    const volatility = 0.02;
    const open = basePrice * (1 + (Math.random() - 0.5) * volatility);
    const close = open * (1 + (Math.random() - 0.5) * volatility);
    const high = Math.max(open, close) * (1 + Math.random() * volatility * 0.5);
    const low = Math.min(open, close) * (1 - Math.random() * volatility * 0.5);
    const volume = Math.floor(Math.random() * 5000000) + 1000000;
    
    // Calculate EMAs
    const ema20 = basePrice * (1 + (Math.random() - 0.5) * 0.005);
    const ema50 = basePrice * (1 + (Math.random() - 0.5) * 0.008);
    
    data.push({
      date: date.toISOString().split('T')[0],
      open: Math.round(open * 100) / 100,
      high: Math.round(high * 100) / 100,
      low: Math.round(low * 100) / 100,
      close: Math.round(close * 100) / 100,
      volume,
      ema20: Math.round(ema20 * 100) / 100,
      ema50: Math.round(ema50 * 100) / 100,
    });
    
    basePrice = close;
  }
  
  return data;
};

export const tradingSignals = [
  { symbol: "RELIANCE", signal: "BUY", confidence: 87, reason: "Strong momentum + positive sentiment", time: "2 min ago" },
  { symbol: "TCS", signal: "SELL", confidence: 72, reason: "Breaking support level", time: "5 min ago" },
  { symbol: "INFY", signal: "BUY", confidence: 65, reason: "Oversold RSI + news catalyst", time: "12 min ago" },
  { symbol: "ADANIENT", signal: "HOLD", confidence: 58, reason: "Consolidating near resistance", time: "18 min ago" },
  { symbol: "ICICIBANK", signal: "BUY", confidence: 81, reason: "Bullish divergence on MACD", time: "25 min ago" },
  { symbol: "BHARTIARTL", signal: "BUY", confidence: 76, reason: "Breakout confirmed", time: "32 min ago" },
];

export const marketInsights = {
  bullish: [
    { symbol: "ADANIENT", reason: "Strong institutional buying", change: 4.2 },
    { symbol: "BHARTIARTL", reason: "5G rollout momentum", change: 3.8 },
    { symbol: "RELIANCE", reason: "Retail expansion news", change: 2.9 },
    { symbol: "ICICIBANK", reason: "Credit growth outlook", change: 2.1 },
  ],
  bearish: [
    { symbol: "TCS", reason: "IT sector headwinds", change: -2.8 },
    { symbol: "WIPRO", reason: "Deal pipeline concerns", change: -2.3 },
    { symbol: "HDFCBANK", reason: "NIM pressure", change: -1.9 },
    { symbol: "TECHM", reason: "Margin compression", change: -1.5 },
  ],
};

export const topBarStats = {
  overallSentiment: "Bullish",
  sentimentScore: 67,
  activeSignal: "BUY",
  newsTracked: 156,
  buyRatio: 62,
  sellRatio: 38,
  marketStatus: "Open",
  nifty50: { value: 22534.75, change: 1.24 },
  sensex: { value: 74245.32, change: 1.18 },
};
