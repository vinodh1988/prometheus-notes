# Chapter 1 - Loki and LogQL Basics

## 1.1 What Loki stores

Loki stores logs as streams identified by labels.

A log stream is like:

`{job="node_exporter", cluster="grafana-course", env="lab", server="node1-master"}`

Each stream contains timestamped log lines.

## 1.2 First query: select streams

```logql
{cluster="grafana-course", env="lab"}
```

This returns log lines from all streams matching these labels.

## 1.3 Narrow to one job

```logql
{cluster="grafana-course", env="lab", job="node_exporter"}
```

Example output shape:

| timestamp | labels | line |
|---|---|---|
| 2026-03-09T10:00:01Z | server=node1-master, instance=34.59.32.12:9200 | exporter started |
| 2026-03-09T10:00:04Z | server=node-2, instance=35.188.115.81:9200 | scrape complete |

## 1.4 Log query vs metric query

- Log query: returns log lines.
- Metric query: returns numeric time series derived from logs.

Metric query example:

```logql
count_over_time({cluster="grafana-course", env="lab"}[5m])
```

## 1.5 Why labels are key

Fast Loki queries depend on efficient label selection first, then line filtering.

Good habit:

1. Select narrow streams with labels.
2. Then apply content filters.
