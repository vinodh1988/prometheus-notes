# 03 - Case Study: Three-Region E-Commerce Platform

## Scenario

A global e-commerce company runs production workloads in three regions:

- `us-east`: checkout-heavy traffic
- `eu-west`: catalog-heavy traffic
- `ap-south`: rapidly growing mobile traffic

Each region has its own Kubernetes cluster and Prometheus instance. Leadership wants a single global operations view for SLOs and incident response, without centralizing all raw metrics.

## Initial Problems

- On-call engineers had to pivot across three Grafana folders and Prometheus data sources.
- During incidents, teams could not quickly answer: "Is this regional or global?"
- Query performance degraded when dashboards attempted to query too many high-cardinality series.
- Error-budget reporting was inconsistent between regions due to label differences.

## Objectives

- Build a global federation layer within two weeks.
- Keep existing regional Prometheus ownership unchanged.
- Provide global dashboards for:
  - Request rate
  - Error rate
  - P95 latency
  - Burn-rate alerts
- Ensure mean dashboard load time under 3 seconds.

## Target Architecture

1. Keep regional Prometheus as source of truth for raw metrics.
2. Add global Prometheus that scrapes `/federate` from all regions.
3. Federate only selected metrics required for cross-region operations.
4. Compute global recording rules from federated metrics.
5. Alert on both service health and federation freshness.

## Implementation Details

### Phase 1: Label Standardization

Regional teams normalized labels:

- Added mandatory `region` label at scrape-time or via relabeling.
- Aligned service name to `service` label in all regions.
- Standardized HTTP metrics on a shared naming convention.

### Phase 2: Controlled Federation

Global Prometheus configured strict `match[]` selectors:

- `up{job=~"kubernetes-service-endpoints|api-gateway"}`
- `http_requests_total{environment="prod"}`
- `http_request_duration_seconds_bucket{environment="prod"}`

No pod-level custom metrics were federated initially.

### Phase 3: Global Recording Rules

Global rules generated low-cost rollups:

- `global:request_rate_5m`
- `global:error_rate_5m`
- `global:latency_p95_5m`

Dashboards and alerts moved to recording-rule outputs instead of raw histogram queries.

### Phase 4: Alerting and Runbook

Added alerts for:

- Cross-region elevated error rate
- SLO burn rate
- Federation scrape failures and stale series

Runbook documented how to isolate issues to region, service, and dependency.

## Results (After 30 Days)

- Incident triage time reduced by 42%.
- Median dashboard load time reduced from 6.1s to 2.4s.
- False positives dropped after moving to normalized labels and recording-rule based alerts.
- On-call confidence improved due to one global view with drill-down paths.

## Lessons Learned

- Federation succeeds when scope is explicit; uncontrolled metric pull causes cost and latency spikes.
- Label consistency is a prerequisite, not an optimization.
- Recording rules should absorb expensive calculations before dashboard usage.
- Federation health must be monitored like any other production dependency.

## What They Changed Next

- Introduced per-region SLO scorecards and compared against global SLO.
- Added canary metrics federation for new services before full rollout.
- Planned remote-write archival for 13-month trend analysis while keeping federation for operations.
