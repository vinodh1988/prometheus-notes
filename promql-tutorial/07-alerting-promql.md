# Chapter 7 - Alerting-Focused PromQL

PromQL for alerts should be stable, understandable, and low-noise.

## 7.1 Target down alert expression

```promql
up{job="node_exporter", cluster="grafana-course", env="lab"} == 0
```

Typical rule snippet:

```yaml
- alert: NodeExporterDown
  expr: up{job="node_exporter", cluster="grafana-course", env="lab"} == 0
  for: 2m
  labels:
    severity: critical
  annotations:
    summary: "Node exporter down on {{ $labels.server }}"
```

## 7.2 High CPU usage

```promql
100 * (1 - avg by (instance, server) (
  rate(node_cpu_seconds_total{job="node_exporter", mode="idle", env="lab"}[5m])
)) > 85
```

Add `for: 10m` to avoid noise from short spikes.

## 7.3 High memory usage

```promql
100 * (
  1 - node_memory_MemAvailable_bytes{job="node_exporter", env="lab"}
      / node_memory_MemTotal_bytes{job="node_exporter", env="lab"}
) > 90
```

## 7.4 Disk almost full

```promql
100 * (
  1 - node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"}
      / node_filesystem_size_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"}
) > 90
```

## 7.5 Predictive disk-full alert

```promql
predict_linear(node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"}[6h], 24*3600) < 0
```

Meaning: if trend continues, free space will hit zero within 24h.

## 7.6 Alert query best practices

1. Scope alerts with `cluster`, `env`, and `job` labels.
2. Use `for` to suppress flapping.
3. Exclude pseudo filesystems and loopback devices where needed.
4. Keep expressions readable; use recording rules for heavy logic.
