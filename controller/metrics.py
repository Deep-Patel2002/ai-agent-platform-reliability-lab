from prometheus_client import Counter, Gauge, Histogram

REQUESTS = Counter(
    "agent_requests_total",
    "Total agent requests",
    ["tenant", "status"],
)
LATENCY = Histogram(
    "agent_request_latency_seconds",
    "Agent request latency",
    ["tenant"],
)
QUEUE_DEPTH = Gauge(
    "agent_queue_depth",
    "Queued agent work items",
    ["tenant"],
)
TENANT_COST = Gauge(
    "agent_tenant_monthly_cost_usd",
    "Estimated monthly cost by tenant",
    ["tenant"],
)
