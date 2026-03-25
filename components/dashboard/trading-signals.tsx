"use client";

import { TrendingUp, TrendingDown, Minus, Clock, Zap } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cn } from "@/lib/utils";

interface Signal {
  symbol: string;
  signal: string;
  confidence: number;
  reason: string;
  time: string;
}

interface TradingSignalsProps {
  signals: Signal[];
}

export function TradingSignals({ signals }: TradingSignalsProps) {
  const getSignalIcon = (signal: string) => {
    switch (signal) {
      case "BUY":
        return <TrendingUp className="h-4 w-4" />;
      case "SELL":
        return <TrendingDown className="h-4 w-4" />;
      default:
        return <Minus className="h-4 w-4" />;
    }
  };

  const getSignalColor = (signal: string) => {
    switch (signal) {
      case "BUY":
        return "text-emerald-400 bg-emerald-400/10 border-emerald-400/20";
      case "SELL":
        return "text-red-400 bg-red-400/10 border-red-400/20";
      default:
        return "text-amber-400 bg-amber-400/10 border-amber-400/20";
    }
  };

  const getConfidenceColor = (confidence: number) => {
    if (confidence >= 80) return "text-emerald-400";
    if (confidence >= 60) return "text-amber-400";
    return "text-red-400";
  };

  const getConfidenceBarColor = (confidence: number) => {
    if (confidence >= 80) return "bg-emerald-400";
    if (confidence >= 60) return "bg-amber-400";
    return "bg-red-400";
  };

  return (
    <Card className="h-full border-border bg-card">
      <CardHeader className="pb-2">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-foreground">
            <Zap className="h-4 w-4 text-primary" />
            Trading Signals
          </CardTitle>
          <span className="rounded-full bg-primary/10 px-2 py-0.5 text-[10px] font-medium text-primary">
            AI Generated
          </span>
        </div>
      </CardHeader>
      
      <CardContent className="space-y-2 overflow-y-auto">
        {signals.map((item, index) => (
          <div
            key={index}
            className="group rounded-lg border border-border bg-secondary/30 p-3 transition-all hover:border-primary/30 hover:bg-secondary/50"
          >
            <div className="flex items-start justify-between">
              <div className="flex items-center gap-2">
                <span className="font-mono text-sm font-bold text-foreground">
                  {item.symbol}
                </span>
                <span
                  className={cn(
                    "flex items-center gap-1 rounded-md border px-2 py-0.5 text-xs font-semibold",
                    getSignalColor(item.signal)
                  )}
                >
                  {getSignalIcon(item.signal)}
                  {item.signal}
                </span>
              </div>
              
              <div className="text-right">
                <p className={cn("font-mono text-lg font-bold", getConfidenceColor(item.confidence))}>
                  {item.confidence}%
                </p>
                <p className="text-[10px] text-muted-foreground">confidence</p>
              </div>
            </div>
            
            {/* Confidence bar */}
            <div className="mt-2 h-1 w-full overflow-hidden rounded-full bg-secondary">
              <div
                className={cn("h-full rounded-full transition-all", getConfidenceBarColor(item.confidence))}
                style={{ width: `${item.confidence}%` }}
              />
            </div>
            
            <p className="mt-2 text-xs text-muted-foreground">
              {item.reason}
            </p>
            
            <div className="mt-2 flex items-center gap-1 text-[10px] text-muted-foreground">
              <Clock className="h-3 w-3" />
              {item.time}
            </div>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}
