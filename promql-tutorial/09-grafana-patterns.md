# Chapter 9 - Grafana Patterns with PromQL

## 9.1 Reusable dashboard filters

Use Grafana template variables:

- `$cluster`
- `$env`
- `$server`

Example query with variables:

```promql
100 * (1 - avg by (instance, server) (
  rate(node_cpu_seconds_total{job="node_exporter", cluster=~"$cluster", env=~"$env", server=~"$server", mode="idle"}[5m])
))
```

## 9.2 Stat panel query

Current average CPU across selected nodes:

```promql
avg(node:cpu_usage_percent:5m{cluster=~"$cluster", env=~"$env", server=~"$server"})
```

## 9.3 Time series panel query

Per-node CPU trends:

```promql
node:cpu_usage_percent:5m{cluster=~"$cluster", env=~"$env", server=~"$server"}
```

Legend suggestion: `{{server}}`

## 9.4 Top nodes panel

```promql
topk(3, node:cpu_usage_percent:5m{cluster=~"$cluster", env=~"$env"})
```

## 9.5 Table panel for health view

```promql
up{job="node_exporter", cluster=~"$cluster", env=~"$env"}
```

Show columns: `server`, `instance`, `Value`.

## 9.6 Combine query + panel settings

PromQL gives the signal. Grafana transformations and units make it readable:

- CPU, memory, disk: unit `%`
- throughput: `bytes/sec`
- uptime: `seconds` -> days/hours display

## 9.7 Alerting in Grafana vs Prometheus

- Prometheus alerting rules: central and version-controlled.
- Grafana alerts: UI-driven and panel-local.

Both use PromQL; choose based on your operational model.
