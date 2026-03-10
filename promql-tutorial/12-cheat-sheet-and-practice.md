# Chapter 12 - Cheat Sheet and Practice Set

## 12.1 Quick cheat sheet

Health:

```promql
up{job="node_exporter", cluster="grafana-course", env="lab"}
```

CPU usage percent:

```promql
100 * (1 - avg by (instance, server) (rate(node_cpu_seconds_total{job="node_exporter", mode="idle"}[5m])))
```

Memory used percent:

```promql
100 * (1 - node_memory_MemAvailable_bytes{job="node_exporter"} / node_memory_MemTotal_bytes{job="node_exporter"})
```

Disk used percent (`/`):

```promql
100 * (1 - node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"} / node_filesystem_size_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"})
```

Network receive bytes/sec:

```promql
sum by (instance, server) (rate(node_network_receive_bytes_total{job="node_exporter", device!="lo"}[5m]))
```

## 12.2 Practice exercises

1. Write a query to show top 2 servers by memory used percent.
2. Write a query to calculate average CPU usage for `env="lab"`.
3. Build a query to identify any server with disk usage above 85%.
4. Compare current network receive rate with 30 minutes ago.
5. Create one expression that returns only servers where `up == 1` and CPU > 70%.

## 12.3 Sample answers

1.

```promql
topk(2, 100 * (1 - node_memory_MemAvailable_bytes{job="node_exporter", env="lab"} / node_memory_MemTotal_bytes{job="node_exporter", env="lab"}))
```

2.

```promql
avg(100 * (1 - avg by (instance) (rate(node_cpu_seconds_total{job="node_exporter", mode="idle", env="lab"}[5m]))))
```

3.

```promql
100 * (1 - node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay", env="lab"} / node_filesystem_size_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay", env="lab"}) > 85
```

4.

```promql
sum by (instance, server) (rate(node_network_receive_bytes_total{job="node_exporter", device!="lo", env="lab"}[5m]))
-
sum by (instance, server) (rate(node_network_receive_bytes_total{job="node_exporter", device!="lo", env="lab"}[5m] offset 30m))
```

5.

```promql
(up{job="node_exporter", env="lab"} == 1)
and on(instance)
(100 * (1 - avg by (instance) (rate(node_cpu_seconds_total{job="node_exporter", mode="idle", env="lab"}[5m]))) > 70)
```

## 12.4 Next learning path

1. Add kube-state-metrics and practice PromQL for Kubernetes objects.
2. Create recording rules for the top 10 repeated dashboard queries.
3. Build alert rules with clear severity, runbooks, and silence strategy.
