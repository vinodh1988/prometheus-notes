# Federation Project

This project explains Prometheus federation with practical examples, production-oriented YAML, and a detailed case study.

## What You Will Learn

- What federation is and when to use it
- How to design regional and global Prometheus topologies
- How to configure `/federate` scraping safely
- How to create recording and alerting rules for federated metrics
- How to run, validate, and operate federation in production

## Structure

- `01-federation-basics.md`: Concepts and trade-offs
- `02-architecture-and-design.md`: Reference topology and design decisions
- `03-case-study-three-region-ecommerce.md`: Detailed case study
- `04-operational-runbook.md`: Deployment and troubleshooting runbook
- `configs/region-prometheus.yml`: Regional Prometheus example
- `configs/global-prometheus.yml`: Global federation Prometheus example
- `configs/recording-rules.yml`: Aggregation and SLO recording rules
- `configs/alerts-federation.yml`: Federation-related alerting rules

## Quick Start

1. Deploy one Prometheus per region (or cluster) using `configs/region-prometheus.yml` as a base.
2. Deploy a global Prometheus with `configs/global-prometheus.yml` and adjust target addresses.
3. Load `configs/recording-rules.yml` and `configs/alerts-federation.yml` into your global Prometheus.
4. Validate series flow and query correctness from global dashboards.

## Key Recommendation

Start with a small metric allowlist (`match[]`) and grow intentionally. Federation becomes expensive quickly when cardinality is not controlled.
