# Chapter 11 - Advanced PromQL Patterns

## 11.1 Quantiles across nodes

```promql
quantile(0.95, node:cpu_usage_percent:5m{cluster="grafana-course", env="lab"})
```

This estimates the 95th percentile CPU usage across selected nodes.

## 11.2 Volatility detection (stddev)

```promql
stddev_over_time(node_load1{job="node_exporter", env="lab"}[30m])
```

Higher values indicate unstable load.

## 11.3 Compare current vs previous period

```promql
node:cpu_usage_percent:5m{env="lab"}
- node:cpu_usage_percent:5m{env="lab"} offset 1h
```

Useful for change detection.

## 11.4 Detect sudden spike with clamp

```promql
clamp_min(
  node:cpu_usage_percent:5m{env="lab"} - node:cpu_usage_percent:5m{env="lab"} offset 10m,
  0
)
```

Returns positive spike size, ignores drops.

## 11.5 Boolean filtering style

```promql
(node:cpu_usage_percent:5m{env="lab"} > 80) * 1
```

Converts boolean vector to numeric 0/1 style values.

## 11.6 Multi-condition alert expression pattern

```promql
(
  node:cpu_usage_percent:5m{env="lab"} > 85
)
and on(instance)
(
  100 * (1 - node_memory_MemAvailable_bytes{job="node_exporter", env="lab"}
            / node_memory_MemTotal_bytes{job="node_exporter", env="lab"}) > 90
)
```

Meaning: alert only where both high CPU and high memory occur on same instance.

## 11.7 Trend projection pattern

```promql
predict_linear(node_filesystem_avail_bytes{job="node_exporter", mountpoint="/"}[12h], 48*3600)
```

Interpret as expected free bytes in 48 hours.
