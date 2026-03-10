# Chapter 10 - Debugging and Common Mistakes

## 10.1 Empty result debugging checklist

1. Confirm metric exists:

```promql
count({__name__=~"node_.*"})
```

2. Confirm target up:

```promql
up{job="node_exporter"}
```

3. Relax selectors step by step:

Start with `node_load1`, then add `job`, then `env`, then `cluster`.

## 10.2 Wrong function for metric type

- Counter + raw subtraction -> wrong.
- Counter + `rate`/`increase` -> correct.
- Gauge + `rate` sometimes misleading.

## 10.3 Too-short range windows

If scrape interval is 15s, a `[30s]` range has only 2 points and is noisy.

Use `[5m]` for stable alerts in most infra cases.

## 10.4 Label mismatch in binary ops

If expression returns empty, inspect labels on both sides.

Use:

```promql
count by (__name__, instance, server, device, mountpoint) (node_filesystem_size_bytes{job="node_exporter"})
```

Then align with `on(...)` / aggregation.

## 10.5 High cardinality symptoms

- Queries slow down.
- Panels timeout.
- Prometheus memory increases.

Mitigation:

- reduce unneeded labels at scrape time
- avoid broad regex
- precompute with recording rules

## 10.6 Validate scrape freshness

```promql
time() - timestamp(up{job="node_exporter"})
```

Large values indicate stale scraping or ingest delay.

## 10.7 Common mistakes summary

1. Missing `job`/`env`/`cluster` filters.
2. Not excluding `tmpfs`, `overlay`, `lo` in infra queries.
3. Using `irate` for alerting instead of `rate`.
4. No `for` duration in alerts.
5. Doing heavy computations repeatedly in dashboards.
