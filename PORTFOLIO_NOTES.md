# Portfolio / Interview Notes

## 30-second explanation

This project is a reliability-oriented control plane for multi-tenant AI workloads.
A Python reconciler computes desired capacity and policy decisions, while Kubernetes,
Helm, Argo CD, Prometheus, and Grafana represent the deployment and operations layer.

## What to demo

1. Run `python -m controller.demo`.
2. Run `pytest -q` and show 14 passing tests.
3. Walk through the HPA, PDB, ResourceQuota, PriorityClass, and default-deny NetworkPolicy.
4. Show Argo CD `selfHeal: true`.
5. Start the metrics endpoint and discuss request rate, P95 latency, queue depth, and cost.
6. Run `helm template agent-platform helm/agent-platform`.

## Engineering tradeoff to discuss

Autoscaling is intentionally bounded by cost and policy constraints. Queue pressure
can justify scale-out, but a tenant already beyond budget does not receive unlimited
capacity. Reliability includes availability, isolation, observability, and cost control.
