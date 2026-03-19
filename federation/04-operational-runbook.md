# 04 - Operational Runbook

## Deployment Checklist

1. Confirm each region exposes `/federate` to global Prometheus network path.
2. Enforce auth/TLS at ingress or proxy where required.
3. Apply `configs/global-prometheus.yml` with region target addresses.
4. Load recording and alerting rules.
5. Validate sample ingestion and query outputs.

## Validation Queries

Use these in global Prometheus after deployment:

```promql
up{job="federate"}
```

```promql
sum by (region) (rate(http_requests_total{environment="prod"}[5m]))
```

```promql
histogram_quantile(
  0.95,
  sum by (le, region) (rate(http_request_duration_seconds_bucket{environment="prod"}[5m]))
)
```

## Troubleshooting Guide

### Symptom: Region Missing from Dashboards

- Check `up{job="federate", region="<region>"}`.
- Confirm DNS, routing, and firewall rules from global to regional endpoint.
- Verify `/federate` path and auth config at regional ingress.

### Symptom: Very Slow Global Queries

- Inspect cardinality growth and top series contributors.
- Move expensive queries into recording rules.
- Reduce federation `match[]` scope to required metrics only.

### Symptom: Alert Noise During Regional Outages

- Add regional gating conditions to global alerts.
- Use multi-window burn-rate logic for stability.
- Separate federation connectivity alerts from service SLO alerts.

## Operational SLO for Federation Layer

Recommended indicators:

- Federation scrape success rate >= 99.9%
- Freshness lag <= 2 scrape intervals
- Rule evaluation success rate >= 99.95%

## Change Management

When adding new federated metrics:

1. Propose metric and expected cardinality impact.
2. Deploy to one canary region.
3. Observe global TSDB and query latency for 24-48 hours.
4. Roll out progressively to remaining regions.
