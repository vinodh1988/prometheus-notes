# 02 - Architecture and Design

## Reference Topology

- Layer 1 (Regional): one Prometheus per region/cluster
- Layer 2 (Global): one or two Prometheus servers federating selected regional metrics

Example labels used consistently across all regions:

- `region`: `us-east`, `eu-west`, `ap-south`
- `environment`: `prod`, `staging`
- `cluster`: Kubernetes cluster identifier

## Target Use Cases for Global Layer

- Cross-region SLO dashboards
- Capacity and saturation rollups
- Global error-budget alerting
- Federation health monitoring

## Metric Selection Strategy

Start with these categories:

- Request volume and latency histograms
- Error counters (5xx, timeout, circuit-breaker)
- Resource saturation (CPU throttling, memory pressure)
- Regional health signals (`up`, scrape freshness)

Avoid in global federation unless required:

- Pod-level ephemeral labels
- Per-request identifiers
- Highly dynamic labels from logs or traces

## Label Normalization

Before federating, make labels consistent across regions.

Checklist:

- Same label keys for region/cluster/app dimensions
- Consistent units and suffixes (`_seconds`, `_bytes`)
- Avoid duplicated semantics in multiple labels

## Reliability Considerations

- Use HA pair for global Prometheus when possible.
- Configure scrape and evaluation intervals appropriate for WAN links.
- Keep global queries focused on pre-aggregated metrics when possible.
- Limit response sizes from `/federate` with strict `match[]` expressions.

## Security Considerations

- Restrict `/federate` exposure to trusted networks only.
- Use TLS and authentication at ingress/proxy layers.
- Apply network policies so only global Prometheus can scrape regional `/federate`.

## Capacity Planning

Track and budget:

- `scrape_samples_scraped` and `scrape_duration_seconds`
- TSDB head series growth in global layer
- Query latency for dashboard-critical panels
- Rule evaluation duration and missed intervals

A practical target is to keep global federation as an aggregation tier, not a full duplicate of every regional raw metric.
