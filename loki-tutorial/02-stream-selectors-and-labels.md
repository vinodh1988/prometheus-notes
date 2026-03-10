# Chapter 2 - Log Stream Selectors and Label Filters

## 2.1 Exact label matching

```logql
{job="node_exporter", env="lab"}
```

Only streams with exactly these label values are selected.

## 2.2 Regex label matching

```logql
{job=~"node.*", server=~"node.*", env="lab"}
```

Useful when selecting multiple jobs/servers by pattern.

## 2.3 Not-equal and negative regex

```logql
{env="lab", server!="node-3"}
```

```logql
{env="lab", server!~"node-.*"}
```

## 2.4 Label selection strategy

Prefer selective labels with lower cardinality:

- `cluster`, `env`, `job` first
- then `server`, `instance`

Avoid starting with broad selector `{}` on large datasets.

## 2.5 Inspect stream volume quickly

```logql
sum by (server) (count_over_time({cluster="grafana-course", env="lab"}[5m]))
```

Sample output:

| server | lines_5m |
|---|---|
| node1-master | 130 |
| node-2 | 121 |
| node-3 | 118 |

## 2.6 Common selector mistakes

1. Wrong label name (`host` vs `server`).
2. Typo in value (`grafana-course` vs `grafana_course`).
3. Over-broad regex causing slow scans.
