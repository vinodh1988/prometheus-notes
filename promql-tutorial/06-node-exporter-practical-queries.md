# Chapter 6 - Node Exporter Practical Queries

This chapter provides production-style queries for CPU, memory, disk, and network.

## 6.1 CPU usage percent per node

```promql
100 * (1 - avg by (instance, server) (
  rate(node_cpu_seconds_total{job="node_exporter", mode="idle", cluster="grafana-course", env="lab"}[5m])
))
```

Sample output:

| server | cpu_usage_percent |
|---|---|
| node1-master | 21.4 |
| node-2 | 35.1 |
| node-3 | 18.8 |

## 6.2 Load average (1m) per node

```promql
node_load1{job="node_exporter", cluster="grafana-course", env="lab"}
```

Interpret with CPU core count for context.

## 6.3 Memory used percent per node

```promql
100 * (
  1 - node_memory_MemAvailable_bytes{job="node_exporter", cluster="grafana-course", env="lab"}
      / node_memory_MemTotal_bytes{job="node_exporter", cluster="grafana-course", env="lab"}
)
```

## 6.4 Disk usage percent on root mount

```promql
100 * (
  1 - node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"}
      / node_filesystem_size_bytes{job="node_exporter", mountpoint="/", fstype!~"tmpfs|overlay"}
)
```

## 6.5 Disk read throughput

```promql
sum by (instance, server) (
  rate(node_disk_read_bytes_total{job="node_exporter"}[5m])
)
```

## 6.6 Disk write throughput

```promql
sum by (instance, server) (
  rate(node_disk_written_bytes_total{job="node_exporter"}[5m])
)
```

## 6.7 Network receive/transmit throughput

```promql
sum by (instance, server) (
  rate(node_network_receive_bytes_total{job="node_exporter", device!="lo"}[5m])
)
```

```promql
sum by (instance, server) (
  rate(node_network_transmit_bytes_total{job="node_exporter", device!="lo"}[5m])
)
```

## 6.8 Node uptime

```promql
time() - node_boot_time_seconds{job="node_exporter"}
```

Convert seconds to days in Grafana unit settings.

## 6.9 Detect scraping gaps

```promql
max_over_time(up{job="node_exporter", cluster="grafana-course", env="lab"}[10m])
```

Use with `min_over_time` to catch intermittent failures.
