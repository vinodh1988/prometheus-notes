# Chapter 9 - Error Tracking and SLO-style Queries

## 9.1 Basic error stream query

```logql
{cluster="grafana-course", env="lab"} |~ "(?i)(error|fail|panic|exception)"
```

## 9.2 Error rate and total rate

```logql
sum(rate({cluster="grafana-course", env="lab"} |~ "(?i)(error|fail|panic|exception)" [5m]))
```

```logql
sum(rate({cluster="grafana-course", env="lab"}[5m]))
```

## 9.3 Error ratio percentage

```logql
100 * (
  sum(rate({cluster="grafana-course", env="lab"} |~ "(?i)(error|fail|panic|exception)" [5m]))
  /
  sum(rate({cluster="grafana-course", env="lab"}[5m]))
)
```

Sample output: `1.9` (percent)

## 9.4 HTTP status based errors (from JSON logs)

```logql
100 * (
  sum(rate(({env="lab"} | json | status=~"5.." )[5m]))
  /
  sum(rate(({env="lab"} | json | __error__="" )[5m]))
)
```

## 9.5 Per-server error budget burn view

```logql
sum by (server) (rate({env="lab"} |~ "(?i)(error|fail|panic|exception)" [5m]))
```

Use with thresholds to identify fastest error-growth nodes.
