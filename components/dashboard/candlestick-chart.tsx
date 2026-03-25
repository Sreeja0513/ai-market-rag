"use client";

import { useMemo } from "react";
import {
  ComposedChart,
  Bar,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  ReferenceLine,
} from "recharts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { ChartContainer } from "@/components/ui/chart";
import { TrendingUp, TrendingDown } from "lucide-react";
import { cn } from "@/lib/utils";

interface CandlestickData {
  date: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
  ema20: number;
  ema50: number;
}

interface CandlestickChartProps {
  data: CandlestickData[];
  symbol: string;
}

// Custom candlestick shape
const CandlestickBar = (props: {
  x?: number;
  y?: number;
  width?: number;
  height?: number;
  payload?: CandlestickData;
}) => {
  const { x = 0, width = 0, payload } = props;
  if (!payload) return null;

  const { open, high, low, close } = payload;
  const isGreen = close >= open;
  const color = isGreen ? "#22c55e" : "#ef4444";
  
  const candleWidth = Math.max(width * 0.6, 2);
  const candleX = x + (width - candleWidth) / 2;
  
  // Scale values for display
  const scale = 0.2;
  const bodyTop = Math.min(open, close) * scale;
  const bodyBottom = Math.max(open, close) * scale;
  const bodyHeight = Math.max(bodyBottom - bodyTop, 1);
  
  const wickTop = high * scale;
  const wickBottom = low * scale;

  return (
    <g>
      {/* Wick */}
      <line
        x1={x + width / 2}
        y1={wickTop}
        x2={x + width / 2}
        y2={wickBottom}
        stroke={color}
        strokeWidth={1}
      />
      {/* Body */}
      <rect
        x={candleX}
        y={bodyTop}
        width={candleWidth}
        height={bodyHeight}
        fill={isGreen ? color : color}
        stroke={color}
        strokeWidth={1}
      />
    </g>
  );
};

// Custom tooltip
const CustomTooltip = ({ active, payload }: { active?: boolean; payload?: Array<{ payload: CandlestickData }> }) => {
  if (!active || !payload?.length) return null;
  
  const data = payload[0].payload;
  const isGreen = data.close >= data.open;
  
  return (
    <div className="rounded-lg border border-border bg-card p-3 shadow-xl">
      <p className="mb-2 text-xs font-semibold text-foreground">{data.date}</p>
      <div className="grid grid-cols-2 gap-x-4 gap-y-1 text-xs">
        <span className="text-muted-foreground">Open</span>
        <span className="font-mono text-foreground">{data.open.toFixed(2)}</span>
        <span className="text-muted-foreground">High</span>
        <span className="font-mono text-emerald-400">{data.high.toFixed(2)}</span>
        <span className="text-muted-foreground">Low</span>
        <span className="font-mono text-red-400">{data.low.toFixed(2)}</span>
        <span className="text-muted-foreground">Close</span>
        <span className={cn("font-mono font-semibold", isGreen ? "text-emerald-400" : "text-red-400")}>
          {data.close.toFixed(2)}
        </span>
        <span className="text-muted-foreground">Volume</span>
        <span className="font-mono text-foreground">{(data.volume / 1000000).toFixed(2)}M</span>
        <span className="text-muted-foreground">EMA20</span>
        <span className="font-mono text-blue-400">{data.ema20.toFixed(2)}</span>
        <span className="text-muted-foreground">EMA50</span>
        <span className="font-mono text-amber-400">{data.ema50.toFixed(2)}</span>
      </div>
    </div>
  );
};

export function CandlestickChart({ data, symbol }: CandlestickChartProps) {
  const latestData = data[data.length - 1];
  const prevData = data[data.length - 2];
  
  const priceChange = latestData.close - prevData.close;
  const priceChangePercent = (priceChange / prevData.close) * 100;
  const isPositive = priceChange >= 0;

  // Calculate price range for Y axis
  const { minPrice, maxPrice, minVolume, maxVolume } = useMemo(() => {
    const prices = data.flatMap(d => [d.low, d.high, d.ema20, d.ema50]);
    const volumes = data.map(d => d.volume);
    return {
      minPrice: Math.min(...prices) * 0.998,
      maxPrice: Math.max(...prices) * 1.002,
      minVolume: 0,
      maxVolume: Math.max(...volumes) * 1.2,
    };
  }, [data]);

  const chartConfig = {
    close: { label: "Close", color: "#22c55e" },
    ema20: { label: "EMA 20", color: "#3b82f6" },
    ema50: { label: "EMA 50", color: "#f59e0b" },
    volume: { label: "Volume", color: "#6b7280" },
  };

  return (
    <Card className="h-full border-border bg-card">
      <CardHeader className="pb-2">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <CardTitle className="text-lg font-bold text-foreground">{symbol}</CardTitle>
            <div className="flex items-center gap-2">
              <span className="font-mono text-2xl font-bold text-foreground">
                {latestData.close.toLocaleString("en-IN", { maximumFractionDigits: 2 })}
              </span>
              <div className={cn(
                "flex items-center gap-1 rounded-md px-2 py-0.5 text-sm font-semibold",
                isPositive ? "bg-emerald-400/10 text-emerald-400" : "bg-red-400/10 text-red-400"
              )}>
                {isPositive ? <TrendingUp className="h-4 w-4" /> : <TrendingDown className="h-4 w-4" />}
                {isPositive ? "+" : ""}{priceChange.toFixed(2)} ({priceChangePercent.toFixed(2)}%)
              </div>
            </div>
          </div>
          
          <div className="flex items-center gap-4 text-xs">
            <div className="flex items-center gap-2">
              <div className="h-0.5 w-4 bg-blue-500" />
              <span className="text-muted-foreground">EMA 20</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="h-0.5 w-4 bg-amber-500" />
              <span className="text-muted-foreground">EMA 50</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="h-3 w-3 rounded-sm bg-emerald-500/30" />
              <span className="text-muted-foreground">Volume</span>
            </div>
          </div>
        </div>
      </CardHeader>
      
      <CardContent className="h-[calc(100%-80px)] pb-2">
        <ChartContainer config={chartConfig} className="h-full w-full">
          <ResponsiveContainer width="100%" height="100%">
            <ComposedChart data={data} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(217 33% 17%)" vertical={false} />
              <XAxis
                dataKey="date"
                axisLine={false}
                tickLine={false}
                tick={{ fill: "hsl(215 20% 55%)", fontSize: 10 }}
                tickFormatter={(value) => {
                  const date = new Date(value);
                  return `${date.getDate()}/${date.getMonth() + 1}`;
                }}
                interval="preserveStartEnd"
              />
              <YAxis
                yAxisId="price"
                domain={[minPrice, maxPrice]}
                axisLine={false}
                tickLine={false}
                tick={{ fill: "hsl(215 20% 55%)", fontSize: 10 }}
                tickFormatter={(value) => value.toFixed(0)}
                orientation="right"
              />
              <YAxis
                yAxisId="volume"
                domain={[minVolume, maxVolume]}
                axisLine={false}
                tickLine={false}
                tick={false}
                orientation="left"
              />
              <Tooltip content={<CustomTooltip />} />
              
              {/* Volume bars */}
              <Bar
                yAxisId="volume"
                dataKey="volume"
                fill="hsl(215 20% 25%)"
                opacity={0.3}
                radius={[2, 2, 0, 0]}
              />
              
              {/* Candlestick approximation using close prices as bars */}
              <Bar
                yAxisId="price"
                dataKey="close"
                shape={(props: { x?: number; width?: number; payload?: CandlestickData }) => {
                  const { x = 0, width = 0, payload } = props;
                  if (!payload) return null;
                  
                  const { open, high, low, close } = payload;
                  const isGreen = close >= open;
                  const color = isGreen ? "#22c55e" : "#ef4444";
                  
                  const candleWidth = Math.max(width * 0.5, 2);
                  const candleX = x + (width - candleWidth) / 2;
                  const wickX = x + width / 2;
                  
                  // Convert price to chart coordinates
                  const priceRange = maxPrice - minPrice;
                  const chartHeight = 300; // approximate
                  const toY = (price: number) => ((maxPrice - price) / priceRange) * chartHeight;
                  
                  return (
                    <g>
                      {/* Wick */}
                      <line
                        x1={wickX}
                        y1={toY(high)}
                        x2={wickX}
                        y2={toY(low)}
                        stroke={color}
                        strokeWidth={1}
                      />
                      {/* Body */}
                      <rect
                        x={candleX}
                        y={toY(Math.max(open, close))}
                        width={candleWidth}
                        height={Math.max(Math.abs(toY(close) - toY(open)), 1)}
                        fill={color}
                        stroke={color}
                      />
                    </g>
                  );
                }}
              />
              
              {/* EMA Lines */}
              <Line
                yAxisId="price"
                type="monotone"
                dataKey="ema20"
                stroke="#3b82f6"
                strokeWidth={1.5}
                dot={false}
              />
              <Line
                yAxisId="price"
                type="monotone"
                dataKey="ema50"
                stroke="#f59e0b"
                strokeWidth={1.5}
                dot={false}
              />
            </ComposedChart>
          </ResponsiveContainer>
        </ChartContainer>
      </CardContent>
    </Card>
  );
}
