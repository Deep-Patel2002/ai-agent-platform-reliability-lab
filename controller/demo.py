from .models import TenantSpec, TenantActual
from .reconciler import reconcile

def main():
    spec = TenantSpec(
        name="clinical-retrieval",
        cpu_millicores=1000,
        memory_mb=2048,
        max_concurrency=20,
        monthly_budget_usd=1500,
        priority="critical",
    )
    actual = TenantActual(
        replicas=2,
        cpu_utilization=0.82,
        queue_depth=55,
        p95_latency_ms=920,
        monthly_cost_usd=870,
    )
    print(reconcile(spec, actual))

if __name__ == "__main__":
    main()
