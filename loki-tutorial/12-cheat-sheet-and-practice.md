# Chapter 12 - Cheat Sheet and Practice Set

## 12.1 Quick cheat sheet

Select logs:

```logql
{cluster="grafana-course", env="lab"}
```

Error lines:

```logql
{cluster="grafana-course", env="lab"} |~ "(?i)(error|fail|panic|exception)"
```

Log volume (lines/sec):

```logql
sum(rate({cluster="grafana-course", env="lab"}[5m]))
```

Error rate by server:

```logql
sum by (server) (rate({cluster="grafana-course", env="lab"} |= "error" [5m]))
```

JSON parse + filter:

```logql
{env="lab"} | json | level="error"
```

P95 latency from logs:

```logql
quantile_over_time(0.95, ({env="lab"} | json | unwrap duration_ms)[5m])
```

## 12.2 Practice exercises

1. Write a query to show top 3 servers by log volume in last 10m.
2. Build an error percentage query for `env="lab"`.
3. Parse JSON logs and filter only `status=500` lines.
4. Compare current 5m log rate with previous hour using `offset`.
5. Build a query that excludes `debug` lines and includes only `timeout` lines.

## 12.3 Sample answers

1.

```logql
topk(3, sum by (server) (count_over_time({cluster="grafana-course", env="lab"}[10m])))
```

2.

```logql
100 * (
  sum(rate({env="lab"} |~ "(?i)(error|fail|panic|exception)" [5m]))
  /
  sum(rate({env="lab"}[5m]))
)
```

3.

```logql
{env="lab"} | json | status="500"
```

4.

```logql
sum(rate({env="lab"}[5m])) - sum(rate({env="lab"}[5m] offset 1h))
```

5.

```logql
{env="lab"} != "debug" |= "timeout"
```

## 12.4 Next steps

1. Add application-specific labels (`service`, `namespace`) and update queries.
2. Build Loki alert rules in Grafana for error spikes and ingestion drops.
3. Pair Loki panels with Prometheus metrics for full observability.
