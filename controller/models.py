from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class TenantSpec:
    name: str
    cpu_millicores: int
    memory_mb: int
    max_concurrency: int
    monthly_budget_usd: float
    priority: str = "standard"


@dataclass
class TenantActual:
    replicas: int
    cpu_utilization: float
    queue_depth: int
    p95_latency_ms: float
    monthly_cost_usd: float


@dataclass(frozen=True)
class ReconcilePlan:
    desired_replicas: int
    priority_score: int
    within_budget: bool
    allowed_concurrency: int
    reason: str
