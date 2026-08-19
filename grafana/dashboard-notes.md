# Suggested Grafana panels

1. Request rate: `rate(agent_requests_total[5m])`
2. P95 latency: `histogram_quantile(0.95, sum(rate(agent_request_latency_seconds_bucket[5m])) by (le, tenant))`
3. Queue depth: `agent_queue_depth`
4. Per-tenant monthly cost: `agent_tenant_monthly_cost_usd`
