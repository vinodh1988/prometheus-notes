# Chapter 8 - Recording Rules and Performance

## 8.1 Why recording rules

Recording rules precompute expensive expressions and store them as new series. Benefits:

- faster dashboards
- lower query CPU
- simpler alert expressions

## 8.2 Example recording rules

```yaml
groups:
- name: node_exporter.rules
  interval: 30s
  rules:
  - record: node:cpu_usage_percent:5m
    expr: 100 * (1 - avg by (instance, server, cluster, env) (
            rate(node_cpu_seconds_total{job="node_exporter", mode="idle"}[5m])
          ))

  - record: node:mem_used_percent
    expr: 100 * (1 - node_memory_MemAvailable_bytes{job="node_exporter"}
                    / node_memory_MemTotal_bytes{job="node_exporter"})
```

Then dashboards can query:

```promql
node:cpu_usage_percent:5m{cluster="grafana-course", env="lab"}
```

## 8.3 Query performance tips

1. Always scope with labels (`job`, `cluster`, `env`).
2. Avoid regex on high-cardinality labels unless needed.
3. Aggregate early when possible.
4. Use longer range windows carefully (`[24h]` is expensive).
5. Prefer recording rules for repeated complex queries.

## 8.4 Cardinality awareness

High-cardinality labels (for example random IDs in labels) hurt performance and memory.

Node exporter is usually safe, but filesystem and network device labels can still multiply series.

## 8.5 Validate rule output

After enabling rules, run:

```promql
node:cpu_usage_percent:5m
```

If you get no data, check:

- rule file loaded
- group interval
- expression syntax
- label selectors in rule expression
