"use client";

import { useState, useMemo } from "react";
import { TopBar } from "@/components/dashboard/top-bar";
import { Watchlist } from "@/components/dashboard/watchlist";
import { CandlestickChart } from "@/components/dashboard/candlestick-chart";
import { TradingSignals } from "@/components/dashboard/trading-signals";
import { MarketInsights } from "@/components/dashboard/market-insights";
import {
  watchlistData,
  generateCandlestickData,
  tradingSignals,
  marketInsights,
  topBarStats,
} from "@/lib/mock-data";

export default function TradingDashboard() {
  const [selectedSymbol, setSelectedSymbol] = useState("RELIANCE");
  
  // Generate candlestick data - memoized to prevent regeneration on every render
  const candlestickData = useMemo(() => generateCandlestickData(), []);

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-background">
      {/* Top Bar - Fixed Height */}
      <header className="h-14 shrink-0">
        <TopBar stats={topBarStats} />
      </header>

      {/* Main Content Area */}
      <main className="flex flex-1 overflow-hidden">
        {/* Left Sidebar - Watchlist */}
        <aside className="w-64 shrink-0 border-r border-border bg-card overflow-hidden">
          <Watchlist
            data={watchlistData}
            selectedSymbol={selectedSymbol}
            onSelectSymbol={setSelectedSymbol}
          />
        </aside>

        {/* Center Content */}
        <div className="flex flex-1 flex-col overflow-hidden">
          {/* Chart Area */}
          <div className="flex-1 p-3 overflow-hidden">
            <CandlestickChart data={candlestickData} symbol={selectedSymbol} />
          </div>

          {/* Bottom - Market Insights */}
          <div className="h-48 shrink-0 border-t border-border p-3">
            <MarketInsights
              bullish={marketInsights.bullish}
              bearish={marketInsights.bearish}
            />
          </div>
        </div>

        {/* Right Panel - Trading Signals */}
        <aside className="w-80 shrink-0 border-l border-border bg-card p-3 overflow-hidden">
          <TradingSignals signals={tradingSignals} />
        </aside>
      </main>
    </div>
  );
}
