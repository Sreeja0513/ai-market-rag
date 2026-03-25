"use client";

import { useState } from "react";
import { TrendingUp, TrendingDown, Minus, Newspaper, Search } from "lucide-react";
import { cn } from "@/lib/utils";

interface WatchlistItem {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
  sentiment: string;
  newsCount: number;
}

interface WatchlistProps {
  data: WatchlistItem[];
  selectedSymbol: string;
  onSelectSymbol: (symbol: string) => void;
}

export function Watchlist({ data, selectedSymbol, onSelectSymbol }: WatchlistProps) {
  const [searchQuery, setSearchQuery] = useState("");

  const filteredData = data.filter(
    (item) =>
      item.symbol.toLowerCase().includes(searchQuery.toLowerCase()) ||
      item.name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const getSentimentIcon = (sentiment: string) => {
    switch (sentiment) {
      case "bullish":
        return <TrendingUp className="h-3 w-3 text-emerald-400" />;
      case "bearish":
        return <TrendingDown className="h-3 w-3 text-red-400" />;
      default:
        return <Minus className="h-3 w-3 text-slate-400" />;
    }
  };

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment) {
      case "bullish":
        return "text-emerald-400";
      case "bearish":
        return "text-red-400";
      default:
        return "text-slate-400";
    }
  };

  return (
    <div className="flex h-full flex-col">
      <div className="border-b border-border p-3">
        <h2 className="mb-3 text-sm font-semibold text-foreground">Watchlist</h2>
        <div className="relative">
          <Search className="absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-muted-foreground" />
          <input
            type="text"
            placeholder="Search stocks..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full rounded-md border border-border bg-secondary px-8 py-1.5 text-xs text-foreground placeholder:text-muted-foreground focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary"
          />
        </div>
      </div>
      
      <div className="flex-1 overflow-y-auto">
        {filteredData.map((item) => (
          <div
            key={item.symbol}
            onClick={() => onSelectSymbol(item.symbol)}
            className={cn(
              "cursor-pointer border-b border-border/50 p-3 transition-all hover:bg-secondary/80",
              selectedSymbol === item.symbol && "bg-secondary border-l-2 border-l-primary"
            )}
          >
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <div className="flex items-center gap-2">
                  <span className="font-mono text-sm font-semibold text-foreground">
                    {item.symbol}
                  </span>
                  {getSentimentIcon(item.sentiment)}
                </div>
                <p className="mt-0.5 text-[10px] text-muted-foreground truncate">
                  {item.name}
                </p>
              </div>
              
              <div className="text-right">
                <p className="font-mono text-sm font-medium text-foreground">
                  {item.price.toLocaleString("en-IN", { maximumFractionDigits: 2 })}
                </p>
                <p
                  className={cn(
                    "font-mono text-[10px] font-medium",
                    item.change >= 0 ? "text-emerald-400" : "text-red-400"
                  )}
                >
                  {item.change >= 0 ? "+" : ""}
                  {item.change.toFixed(2)} ({item.changePercent.toFixed(2)}%)
                </p>
              </div>
            </div>
            
            <div className="mt-2 flex items-center justify-between">
              <span className={cn("text-[10px] capitalize", getSentimentColor(item.sentiment))}>
                {item.sentiment}
              </span>
              <div className="flex items-center gap-1 text-[10px] text-muted-foreground">
                <Newspaper className="h-3 w-3" />
                <span>{item.newsCount} news</span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
