# 01 - Federation Basics

## What Is Federation?

Prometheus federation is a pull-based pattern where one Prometheus server scrapes selected time series from another Prometheus server through the `/federate` endpoint.

- Upstream: regional or source Prometheus servers
- Downstream: global or aggregate Prometheus server

The downstream server requests only metrics that match one or more `match[]` selectors.

## Why Teams Use Federation

- Multi-cluster or multi-region visibility in one place
- Separation of local high-resolution scraping from global aggregations
- Better blast-radius control than a single giant Prometheus
- Simple model that preserves Prometheus pull semantics

## Federation vs Remote Write (Quick Comparison)

- Federation:
  - Pull model between Prometheus servers
  - Selective metric retrieval via `match[]`
  - Good for hierarchical aggregation and selective global views
- Remote write:
  - Push model to long-term/back-end storage
  - Better for retention, global query at very large scale, and central storage

Many production systems use both: federation for near-real-time operational rollups, remote write for long retention and broad analytics.

## Federation Data Flow

1. Regional Prometheus scrapes local targets.
2. Regional Prometheus stores local raw series.
3. Global Prometheus scrapes `/federate` from each region with selected `match[]` expressions.
4. Global Prometheus evaluates cross-region recording rules and alerts.

## Design Principles

- Keep federation scope narrow: federate only what global use cases require.
- Prefer recording rules in regional layers for heavy computations.
- Preserve source labels (`region`, `cluster`, `job`, `instance`) for debugging.
- Use clear naming for federated recording rules to avoid confusion with raw metrics.

## Common Mistakes

- Federating everything from all regions
- Ignoring label normalization across environments
- Alerting globally on raw high-cardinality metrics
- No SLO for federation freshness (stale or delayed data unnoticed)
