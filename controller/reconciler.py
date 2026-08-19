from __future__ import annotations
from .models import TenantSpec, TenantActual, ReconcilePlan


PRIORITY_SCORE = {
    "batch": 10,
    "standard": 50,
    "critical": 100,
}


def priority_score(priority: str) -> int:
    if priority not in PRIORITY_SCORE:
        raise ValueError(f"unknown priority: {priority}")
    return PRIORITY_SCORE[priority]


def desired_replicas(actual: TenantActual, min_replicas: int = 1, max_replicas: int = 10) -> int:
    replicas = max(min_replicas, actual.replicas)

    # Scale aggressively for queue pressure, conservatively for pure CPU pressure.
    if actual.queue_depth >= 100:
        replicas += 2
    elif actual.queue_depth >= 25:
        replicas += 1
    elif actual.cpu_utilization >= 0.75:
        replicas += 1
    elif actual.cpu_utilization < 0.25 and actual.queue_depth == 0 and replicas > min_replicas:
        replicas -= 1

    return min(max_replicas, max(min_replicas, replicas))


def reconcile(spec: TenantSpec, actual: TenantActual) -> ReconcilePlan:
    within_budget = actual.monthly_cost_usd <= spec.monthly_budget_usd
    target = desired_replicas(actual)

    if not within_budget:
        target = max(1, min(target, actual.replicas))
        reason = "budget guardrail prevents scale-out"
    elif actual.queue_depth >= 25:
        reason = "queue pressure requires scale-out"
    elif actual.cpu_utilization >= 0.75:
        reason = "cpu pressure requires scale-out"
    elif actual.cpu_utilization < 0.25 and actual.queue_depth == 0 and actual.replicas > 1:
        reason = "idle capacity can scale down"
    else:
        reason = "current capacity is healthy"

    return ReconcilePlan(
        desired_replicas=target,
        priority_score=priority_score(spec.priority),
        within_budget=within_budget,
        allowed_concurrency=spec.max_concurrency,
        reason=reason,
    )
