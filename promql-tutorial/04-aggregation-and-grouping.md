# Chapter 4 - Aggregation and Grouping

## 4.1 Why aggregation matters

Node exporter emits many series. Aggregation helps you:

- reduce noise
- summarize by instance or server
- build dashboard totals

## 4.2 Basic aggregators

- `sum`
- `avg`
- `min`
- `max`
- `count`
- `stddev`, `stdvar`
- `quantile`

## 4.3 `by` and `without`

`by (...)` keeps listed labels.

```promql
sum by (instance, server) (
  rate(node_network_receive_bytes_total{job="node_exporter", device!="lo"}[5m])
)
```

`without (...)` drops listed labels and keeps others.

```promql
sum without (cpu, mode) (
  rate(node_cpu_seconds_total{job="node_exporter"}[5m])
)
```

## 4.4 Instance-level CPU usage query

```promql
100 * (1 - avg by (instance, server) (
  rate(node_cpu_seconds_total{job="node_exporter", mode="idle"}[5m])
))
```

This is a common dashboard panel query.

## 4.5 Cluster-level total CPU usage

```promql
100 * (1 - avg(
  rate(node_cpu_seconds_total{job="node_exporter", mode="idle", cluster="grafana-course", env="lab"}[5m])
))
```

Sample output: `25.3`

## 4.6 Per-server memory used percent

```promql
100 * (
  1 - (
    node_memory_MemAvailable_bytes{job="node_exporter"}
    /
    node_memory_MemTotal_bytes{job="node_exporter"}
  )
)
```

Add aggregation only if you need to collapse dimensions.

## 4.7 Top K and Bottom K

```promql
topk(2, 100 * (1 - avg by (instance, server) (rate(node_cpu_seconds_total{job="node_exporter", mode="idle"}[5m]))))
```

Example output: top 2 busiest nodes by CPU percentage.
