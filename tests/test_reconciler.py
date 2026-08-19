from controller.models import TenantActual, TenantSpec
from controller.reconciler import desired_replicas, priority_score, reconcile

def actual(**overrides):
    values = dict(replicas=2, cpu_utilization=0.5, queue_depth=0, p95_latency_ms=400, monthly_cost_usd=500)
    values.update(overrides)
    return TenantActual(**values)

def spec(**overrides):
    values = dict(name="tenant-a", cpu_millicores=500, memory_mb=512, max_concurrency=10, monthly_budget_usd=1000, priority="standard")
    values.update(overrides)
    return TenantSpec(**values)

def test_01_critical_priority_score():
    assert priority_score("critical") == 100

def test_02_batch_priority_score():
    assert priority_score("batch") == 10

def test_03_unknown_priority_raises():
    try:
        priority_score("urgent")
        raised = False
    except ValueError:
        raised = True
    assert raised

def test_04_queue_pressure_scales_out():
    assert desired_replicas(actual(queue_depth=30)) == 3

def test_05_heavy_queue_scales_out_by_two():
    assert desired_replicas(actual(queue_depth=120)) == 4

def test_06_cpu_pressure_scales_out():
    assert desired_replicas(actual(cpu_utilization=0.9)) == 3

def test_07_idle_capacity_scales_down():
    assert desired_replicas(actual(replicas=3, cpu_utilization=0.1, queue_depth=0)) == 2

def test_08_minimum_replica_floor():
    assert desired_replicas(actual(replicas=1, cpu_utilization=0.1)) == 1

def test_09_maximum_replica_cap():
    assert desired_replicas(actual(replicas=10, queue_depth=200)) == 10

def test_10_budget_guardrail_blocks_scale_out():
    plan = reconcile(spec(monthly_budget_usd=400), actual(queue_depth=100, monthly_cost_usd=500))
    assert plan.within_budget is False
    assert plan.desired_replicas == 2

def test_11_reconcile_preserves_concurrency_limit():
    plan = reconcile(spec(max_concurrency=37), actual())
    assert plan.allowed_concurrency == 37
