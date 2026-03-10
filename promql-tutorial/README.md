# PromQL Tutorial (Chapter-wise)

This tutorial is designed for your Prometheus setup with these `node_exporter` targets:

- `34.59.32.12:9200` (`server="node1-master"`)
- `35.188.115.81:9200` (`server="node-2"`)
- `34.72.76.217:9200` (`server="node-3"`)

Common labels used throughout:

- `cluster="grafana-course"`
- `env="lab"`
- `job="node_exporter"`
- `instance` and `server`

## How to use this tutorial

1. Open Prometheus expression browser.
2. Paste each query from a chapter.
3. Start with `Table` view to understand labels and values.
4. Then switch to `Graph` view for trend queries.

## Chapters

1. [Chapter 1 - Prometheus and PromQL Basics](01-prometheus-promql-basics.md)
2. [Chapter 2 - PromQL Data Types and Selectors](02-data-types-and-selectors.md)
3. [Chapter 3 - Time Windows, Range Vectors, and Core Functions](03-range-vectors-and-functions.md)
4. [Chapter 4 - Aggregation and Grouping](04-aggregation-and-grouping.md)
5. [Chapter 5 - Binary Operators and Vector Matching](05-binary-operators-vector-matching.md)
6. [Chapter 6 - Node Exporter Practical Queries](06-node-exporter-practical-queries.md)
7. [Chapter 7 - Alerting-Focused PromQL](07-alerting-promql.md)
8. [Chapter 8 - Recording Rules and Performance](08-recording-rules-and-performance.md)
9. [Chapter 9 - Grafana Patterns with PromQL](09-grafana-patterns.md)
10. [Chapter 10 - Debugging and Common Mistakes](10-debugging-and-common-mistakes.md)
11. [Chapter 11 - Advanced PromQL Patterns](11-advanced-promql-patterns.md)
12. [Chapter 12 - Cheat Sheet and Practice Set](12-cheat-sheet-and-practice.md)

## Important note on outputs

Exact numbers change every scrape. This tutorial shows **expected output shape** and **sample values** so you can validate queries even when your live values differ.
