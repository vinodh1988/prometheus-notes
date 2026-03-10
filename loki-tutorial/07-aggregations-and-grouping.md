# Chapter 7 - Aggregations and Grouping

## 7.1 Core aggregators

- `sum`
- `avg`
- `min`, `max`
- `count`
- `topk`, `bottomk`

## 7.2 Group by server

```logql
sum by (server) (count_over_time({cluster="grafana-course", env="lab"}[5m]))
```

## 7.3 Group by level from parsed JSON

```logql
sum by (level) (count_over_time(({env="lab"} | json | __error__="" )[5m]))
```

## 7.4 Top noisy servers

```logql
topk(3, sum by (server) (rate({cluster="grafana-course", env="lab"}[5m])))
```

## 7.5 Error percentage by server

```logql
100 * (
  sum by (server) (rate({cluster="grafana-course", env="lab"} |= "error" [5m]))
  /
  sum by (server) (rate({cluster="grafana-course", env="lab"}[5m]))
)
```

Sample output:

| server | error_percent |
|---|---|
| node1-master | 1.2 |
| node-2 | 2.9 |
| node-3 | 0.8 |
