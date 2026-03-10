# Chapter 1 - Prometheus and PromQL Basics

## 1.1 What Prometheus stores

Prometheus stores time series data in this form:

`metric_name{label1="value1", label2="value2", ...} value @ timestamp`

For your setup, one example series identity can be:

`up{job="node_exporter", instance="34.59.32.12:9200", server="node1-master", cluster="grafana-course", env="lab"}`

## 1.2 First query: Is each target healthy?

```promql
up{job="node_exporter", cluster="grafana-course", env="lab"}
```

Expected meaning:

- `1` -> target is up
- `0` -> target is down

Example table output:

| instance | server | value |
|---|---|---|
| 34.59.32.12:9200 | node1-master | 1 |
| 35.188.115.81:9200 | node-2 | 1 |
| 34.72.76.217:9200 | node-3 | 1 |

## 1.3 Filter by one server

```promql
up{job="node_exporter", server="node-2"}
```

Example output:

| instance | server | value |
|---|---|---|
| 35.188.115.81:9200 | node-2 | 1 |

## 1.4 Regex label matching

```promql
up{job="node_exporter", server=~"node.*"}
```

Use regex match `=~` when selecting multiple label values by pattern.

## 1.5 Common selector operators

- `=` exact match
- `!=` not equal
- `=~` regex match
- `!~` regex not match

## 1.6 Instant vs range query

- Instant query: one point at evaluation time.
- Range query: many points over time, used for trend graphs.

Example instant query:

```promql
node_load1{job="node_exporter"}
```

Example range query (in UI range mode):

```promql
node_load1{job="node_exporter"}
```

The expression is the same, but in range mode Prometheus evaluates over multiple timestamps.

## 1.7 Why labels matter

Labels are dimensions. In your case:

- `server` is human-readable node name.
- `instance` is endpoint identity.
- `cluster` and `env` isolate environment and cluster scope.

This lets you answer:

- per instance
- per server
- per environment
- per cluster

in one query language.
