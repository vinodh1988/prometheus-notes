# Loki Query Tutorial (Chapter-wise)

This guide teaches Loki LogQL step by step, similar to the PromQL tutorial.

It assumes labels similar to your environment, for example:

- `cluster="grafana-course"`
- `env="lab"`
- `job="node_exporter"` (or app-specific jobs)
- `server` and `instance`

## How to use

1. Open Grafana Explore and select Loki data source.
2. Run each query in `Logs` mode first.
3. For metric queries, switch to `Graph`/time series view.
4. Compare your live results with the sample output shapes in each chapter.

## Chapters

1. [Chapter 1 - Loki and LogQL Basics](01-loki-logql-basics.md)
2. [Chapter 2 - Log Stream Selectors and Label Filters](02-stream-selectors-and-labels.md)
3. [Chapter 3 - Line Filters and Regex](03-line-filters-and-regex.md)
4. [Chapter 4 - Parsing Logs (json, logfmt, regex, pattern)](04-parsing-logs.md)
5. [Chapter 5 - Formatting and Label Extraction](05-formatting-and-label-extraction.md)
6. [Chapter 6 - Metric Queries from Logs](06-metric-queries.md)
7. [Chapter 7 - Aggregations and Grouping](07-aggregations-and-grouping.md)
8. [Chapter 8 - Time Functions and Rates](08-time-functions-and-rates.md)
9. [Chapter 9 - Error Tracking and SLO-style Queries](09-error-tracking-and-slo.md)
10. [Chapter 10 - Grafana Dashboard Patterns with Loki](10-grafana-patterns-loki.md)
11. [Chapter 11 - Performance and Query Optimization](11-performance-and-optimization.md)
12. [Chapter 12 - Cheat Sheet and Practice Set](12-cheat-sheet-and-practice.md)

## Output note

Log data is dynamic, so exact values vary. This tutorial shows expected output structure and interpretation so you can validate correctness quickly.
