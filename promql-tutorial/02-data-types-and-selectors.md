# Chapter 2 - PromQL Data Types and Selectors

## 2.1 PromQL data types

PromQL works with four major types:

1. Instant vector: set of time series at one timestamp.
2. Range vector: set of time series over a time window.
3. Scalar: a single number.
4. String: rarely used in user queries.

## 2.2 Instant vector examples

```promql
node_memory_MemAvailable_bytes{job="node_exporter", env="lab"}
```

Sample output shape:

| instance | server | value |
|---|---|---|
| 34.59.32.12:9200 | node1-master | 3.85e+09 |
| 35.188.115.81:9200 | node-2 | 4.11e+09 |
| 34.72.76.217:9200 | node-3 | 3.77e+09 |

## 2.3 Range vector examples

```promql
node_cpu_seconds_total{job="node_exporter", mode="idle"}[5m]
```

This returns 5 minutes of samples per matching series.

## 2.4 Metric name selector and label selector

```promql
node_filesystem_avail_bytes{job="node_exporter", mountpoint="/", fstype!="tmpfs"}
```

`metric + label filter` is the core selection model in PromQL.

## 2.5 Selecting series carefully

Bad (too broad):

```promql
node_cpu_seconds_total
```

Better (scoped):

```promql
node_cpu_seconds_total{job="node_exporter", cluster="grafana-course", env="lab"}
```

## 2.6 Counting how many series matched

```promql
count(up{job="node_exporter", env="lab"})
```

Example output: `3`

## 2.7 Verify labels available on a metric

```promql
count by (job, instance, server, cluster, env) (up)
```

Use this to inspect label cardinality and check scrape metadata.
