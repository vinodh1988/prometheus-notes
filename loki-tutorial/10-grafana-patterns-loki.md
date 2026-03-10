# Chapter 10 - Grafana Dashboard Patterns with Loki

## 10.1 Recommended variables

Create dashboard variables:

- `$cluster`
- `$env`
- `$server`

## 10.2 Logs panel query

```logql
{cluster=~"$cluster", env=~"$env", server=~"$server"} |~ "(?i)(error|warn|panic)"
```

## 10.3 Time series: log volume by server

```logql
sum by (server) (rate({cluster=~"$cluster", env=~"$env", server=~"$server"}[5m]))
```

## 10.4 Time series: error percentage

```logql
100 * (
  sum(rate({cluster=~"$cluster", env=~"$env", server=~"$server"} |~ "(?i)(error|fail|panic|exception)" [5m]))
  /
  sum(rate({cluster=~"$cluster", env=~"$env", server=~"$server"}[5m]))
)
```

## 10.5 Table panel for top noisy servers

```logql
topk(5, sum by (server) (count_over_time({cluster=~"$cluster", env=~"$env"}[15m])))
```

## 10.6 Useful panel settings

1. Set min interval according to log volume.
2. Use legend `{{server}}` for grouped queries.
3. Keep query windows consistent across related panels.
4. Pair logs panel with metric panel in same row for fast triage.
