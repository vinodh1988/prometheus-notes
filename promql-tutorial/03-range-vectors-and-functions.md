# Chapter 3 - Time Windows, Range Vectors, and Core Functions

## 3.1 Why range functions are critical

Most operational questions are about change over time:

- CPU usage in last 5m
- request growth rate
- spikes and anomalies

Range functions transform raw counters and gauges into useful rates and summaries.

## 3.2 `rate()` for counters

```promql
rate(node_cpu_seconds_total{job="node_exporter", mode="idle", env="lab"}[5m])
```

`rate()` calculates per-second average increase over the window.

## 3.3 CPU usage percent from idle counter

```promql
100 * (1 - avg by (instance, server) (
  rate(node_cpu_seconds_total{job="node_exporter", mode="idle", env="lab"}[5m])
))
```

Sample output:

| instance | server | cpu_usage_percent |
|---|---|---|
| 34.59.32.12:9200 | node1-master | 21.4 |
| 35.188.115.81:9200 | node-2 | 35.1 |
| 34.72.76.217:9200 | node-3 | 18.8 |

## 3.4 `irate()` for fast-moving signals

```promql
irate(node_network_receive_bytes_total{job="node_exporter", device!="lo"}[2m])
```

- `irate()` uses the last two points.
- Better for very spiky short-window visualization.
- For alerting, prefer `rate()` in most cases.

## 3.5 `increase()` for total change in a window

```promql
increase(node_network_transmit_bytes_total{job="node_exporter", device!="lo"}[1h])
```

Meaning: bytes transmitted during the last hour.

## 3.6 `delta()` and `deriv()` for gauges

Gauge example:

```promql
delta(node_memory_MemAvailable_bytes{job="node_exporter"}[30m])
```

Use on gauges, not counters.

## 3.7 Smoothing and summary functions

```promql
avg_over_time(node_load1{job="node_exporter"}[30m])
max_over_time(node_load1{job="node_exporter"}[30m])
min_over_time(node_load1{job="node_exporter"}[30m])
```

These are useful for baseline and burst analysis.

## 3.8 Counter reset behavior

`rate()` handles counter resets automatically, which is why raw subtraction on counters is unsafe.
