# Chapter 6 - Metric Queries from Logs

Metric queries convert log streams into numeric time series.

## 6.1 Count lines per stream in 5m

```logql
count_over_time({cluster="grafana-course", env="lab"}[5m])
```

Output: one time series per stream.

## 6.2 Total log rate per second

```logql
sum(rate({cluster="grafana-course", env="lab"}[5m]))
```

Sample output: `12.5` lines/sec

## 6.3 Error rate using line filter

```logql
sum(rate({cluster="grafana-course", env="lab"} |= "error" [5m]))
```

## 6.4 Per-server error rate

```logql
sum by (server) (rate({cluster="grafana-course", env="lab"} |= "error" [5m]))
```

Sample shape:

| server | error_lines_per_sec |
|---|---|
| node1-master | 0.07 |
| node-2 | 0.12 |
| node-3 | 0.03 |

## 6.5 Parse + unwrap numeric field

If logs contain `duration_ms`:

```logql
avg_over_time(({env="lab"} | json | unwrap duration_ms)[5m])
```

## 6.6 P95 latency from logs

```logql
quantile_over_time(0.95, ({env="lab"} | json | unwrap duration_ms)[5m])
```

Use this when application metrics are missing but latency is in logs.
