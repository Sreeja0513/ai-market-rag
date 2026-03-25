"use client";

import { TrendingUp, TrendingDown, Activity, Newspaper, BarChart3, Clock } from "lucide-react";
import { cn } from "@/lib/utils";

interface TopBarStats {
  overallSentiment: string;
  sentimentScore: number;
  activeSignal: string;
  newsTracked: number;
  buyRatio: number;
  sellRatio: number;
  marketStatus: string;
  nifty50: { value: number; change: number };
  sensex: { value: number; change: number };
}

interface TopBarProps {
  stats: TopBarStats;
}

export function TopBar({ stats }: TopBarProps) {
  const currentTime = new Date().toLocaleTimeString("en-IN", {
    hour: "2-digit",
    minute: "2-digit",
  });

  return (
    <div className="flex h-full items-center justify-between border-b border-border bg-card px-4">
      {/* Logo and Market Status */}
      <div className="flex items-center gap-6">
        <div className="flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary/20">
            <Activity className="h-4 w-4 text-primary" />
          </div>
          <div>
            <h1 className="text-sm font-bold text-foreground">AI Market RAG</h1>
            <p className="text-[10px] text-muted-foreground">Trading Dashboard</p>
          </div>
        </div>
        
        <div className="flex items-center gap-2">
          <div className={cn(
            "h-2 w-2 rounded-full",
            stats.marketStatus === "Open" ? "bg-emerald-400 animate-pulse" : "bg-red-400"
          )} />
          <span className="text-xs font-medium text-foreground">{stats.marketStatus}</span>
          <span className="text-xs text-muted-foreground">
            <Clock className="mr-1 inline h-3 w-3" />
            {currentTime}
          </span>
        </div>
      </div>

      {/* Market Indices */}
      <div className="flex items-center gap-6">
        <div className="flex items-center gap-4">
          <div className="text-right">
            <p className="text-[10px] text-muted-foreground">NIFTY 50</p>
            <div className="flex items-center gap-1">
              <span className="font-mono text-sm font-semibold text-foreground">
                {stats.nifty50.value.toLocaleString("en-IN")}
              </span>
              <span className={cn(
                "flex items-center text-[10px] font-medium",
                stats.nifty50.change >= 0 ? "text-emerald-400" : "text-red-400"
              )}>
                {stats.nifty50.change >= 0 ? <TrendingUp className="h-3 w-3 mr-0.5" /> : <TrendingDown className="h-3 w-3 mr-0.5" />}
                {stats.nifty50.change >= 0 ? "+" : ""}{stats.nifty50.change}%
              </span>
            </div>
          </div>
          
          <div className="h-6 w-px bg-border" />
          
          <div className="text-right">
            <p className="text-[10px] text-muted-foreground">SENSEX</p>
            <div className="flex items-center gap-1">
              <span className="font-mono text-sm font-semibold text-foreground">
                {stats.sensex.value.toLocaleString("en-IN")}
              </span>
              <span className={cn(
                "flex items-center text-[10px] font-medium",
                stats.sensex.change >= 0 ? "text-emerald-400" : "text-red-400"
              )}>
                {stats.sensex.change >= 0 ? <TrendingUp className="h-3 w-3 mr-0.5" /> : <TrendingDown className="h-3 w-3 mr-0.5" />}
                {stats.sensex.change >= 0 ? "+" : ""}{stats.sensex.change}%
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Stats */}
      <div className="flex items-center gap-4">
        {/* Sentiment */}
        <div className="flex items-center gap-2 rounded-lg bg-secondary px-3 py-1.5">
          <div className={cn(
            "flex items-center gap-1",
            stats.overallSentiment === "Bullish" ? "text-emerald-400" : "text-red-400"
          )}>
            {stats.overallSentiment === "Bullish" ? (
              <TrendingUp className="h-4 w-4" />
            ) : (
              <TrendingDown className="h-4 w-4" />
            )}
            <span className="text-xs font-semibold">{stats.overallSentiment}</span>
          </div>
          <div className="text-xs text-muted-foreground">
            <span className="font-mono font-medium text-foreground">{stats.sentimentScore}%</span>
          </div>
        </div>

        {/* Signal */}
        <div className="flex items-center gap-2 rounded-lg bg-secondary px-3 py-1.5">
          <Activity className="h-4 w-4 text-primary" />
          <span className="text-xs text-muted-foreground">Signal:</span>
          <span className={cn(
            "text-xs font-semibold",
            stats.activeSignal === "BUY" ? "text-emerald-400" : stats.activeSignal === "SELL" ? "text-red-400" : "text-amber-400"
          )}>
            {stats.activeSignal}
          </span>
        </div>

        {/* News Tracked */}
        <div className="flex items-center gap-2 rounded-lg bg-secondary px-3 py-1.5">
          <Newspaper className="h-4 w-4 text-blue-400" />
          <span className="text-xs text-muted-foreground">News:</span>
          <span className="font-mono text-xs font-semibold text-foreground">{stats.newsTracked}</span>
        </div>

        {/* Buy/Sell Ratio */}
        <div className="flex items-center gap-2 rounded-lg bg-secondary px-3 py-1.5">
          <BarChart3 className="h-4 w-4 text-purple-400" />
          <div className="flex items-center gap-1 text-xs">
            <span className="font-semibold text-emerald-400">{stats.buyRatio}%</span>
            <span className="text-muted-foreground">/</span>
            <span className="font-semibold text-red-400">{stats.sellRatio}%</span>
          </div>
        </div>
      </div>
    </div>
  );
}
