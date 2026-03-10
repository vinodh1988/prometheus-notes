# Chapter 5 - Binary Operators and Vector Matching

## 5.1 Operator categories

1. Arithmetic: `+ - * / % ^`
2. Comparison: `== != > < >= <=`
3. Logical/set: `and or unless`

PromQL operations between vectors require label matching.

## 5.2 Simple arithmetic example

```promql
node_memory_MemTotal_bytes{job="node_exporter"} - node_memory_MemAvailable_bytes{job="node_exporter"}
```

Output meaning: memory used in bytes per matching label set.

## 5.3 Percent memory used

```promql
100 * (
  (node_memory_MemTotal_bytes{job="node_exporter"} - node_memory_MemAvailable_bytes{job="node_exporter"})
  /
  node_memory_MemTotal_bytes{job="node_exporter"}
)
```

## 5.4 Vector matching basics

By default, Prometheus matches on all labels except metric name.

When labels differ, use:

- `on(label1, label2)`
- `ignoring(label1, label2)`

Example:

```promql
node_filesystem_avail_bytes{job="node_exporter", mountpoint="/"}
/ on(instance)
node_filesystem_size_bytes{job="node_exporter", mountpoint="/"}
```

## 5.5 Many-to-one matching with `group_left` and `group_right`

Use only when necessary.

Pattern example:

```promql
A * on(instance) group_left(server) B
```

`group_left(server)` keeps extra labels from right side.

## 5.6 Logical set operators

Only active exporters:

```promql
up{job="node_exporter"} == 1
```

Find series present in one side but not the other:

```promql
up{job="node_exporter"} unless up{job="node_exporter", server="node-2"}
```

## 5.7 Common matching mistake

Symptom: empty output.

Cause: label mismatch (for example one side includes `device`, other side does not).

Fix: align with `on(...)` or aggregate first.
