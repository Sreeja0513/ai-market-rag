"use client";

import { TrendingUp, TrendingDown, Flame, Snowflake } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cn } from "@/lib/utils";

interface InsightItem {
  symbol: string;
  reason: string;
  change: number;
}

interface MarketInsightsProps {
  bullish: InsightItem[];
  bearish: InsightItem[];
}

export function MarketInsights({ bullish, bearish }: MarketInsightsProps) {
  return (
    <div className="grid h-full grid-cols-2 gap-3">
      {/* Bullish Section */}
      <Card className="border-border bg-card">
        <CardHeader className="pb-2">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold">
            <div className="flex h-6 w-6 items-center justify-center rounded-md bg-emerald-400/10">
              <Flame className="h-3.5 w-3.5 text-emerald-400" />
            </div>
            <span className="text-foreground">Top Bullish</span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-2">
          {bullish.map((item, index) => (
            <div
              key={index}
              className="group flex items-center justify-between rounded-md border border-border/50 bg-secondary/30 p-2 transition-all hover:border-emerald-400/30 hover:bg-emerald-400/5"
            >
              <div className="flex items-center gap-3">
                <span className="flex h-5 w-5 items-center justify-center rounded bg-emerald-400/10 text-xs font-bold text-emerald-400">
                  {index + 1}
                </span>
                <div>
                  <p className="font-mono text-xs font-semibold text-foreground">
                    {item.symbol}
                  </p>
                  <p className="text-[10px] text-muted-foreground truncate max-w-[120px]">
                    {item.reason}
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-1 text-emerald-400">
                <TrendingUp className="h-3 w-3" />
                <span className="font-mono text-xs font-semibold">
                  +{item.change}%
                </span>
              </div>
            </div>
          ))}
        </CardContent>
      </Card>

      {/* Bearish Section */}
      <Card className="border-border bg-card">
        <CardHeader className="pb-2">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold">
            <div className="flex h-6 w-6 items-center justify-center rounded-md bg-red-400/10">
              <Snowflake className="h-3.5 w-3.5 text-red-400" />
            </div>
            <span className="text-foreground">Top Bearish</span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-2">
          {bearish.map((item, index) => (
            <div
              key={index}
              className="group flex items-center justify-between rounded-md border border-border/50 bg-secondary/30 p-2 transition-all hover:border-red-400/30 hover:bg-red-400/5"
            >
              <div className="flex items-center gap-3">
                <span className="flex h-5 w-5 items-center justify-center rounded bg-red-400/10 text-xs font-bold text-red-400">
                  {index + 1}
                </span>
                <div>
                  <p className="font-mono text-xs font-semibold text-foreground">
                    {item.symbol}
                  </p>
                  <p className="text-[10px] text-muted-foreground truncate max-w-[120px]">
                    {item.reason}
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-1 text-red-400">
                <TrendingDown className="h-3 w-3" />
                <span className="font-mono text-xs font-semibold">
                  {item.change}%
                </span>
              </div>
            </div>
          ))}
        </CardContent>
      </Card>
    </div>
  );
}
