# AI Agent Platform Reliability Lab

A GitHub-ready reliability lab that models a small multi-tenant AI-agent platform with:

- a controller-style Python reconciler
- tenant resource limits
- priority-aware scheduling
- autoscaling calculations
- disruption-budget checks
- default-deny Kubernetes networking
- Helm packaging
- Argo CD self-healing deployment
- Prometheus metrics
- Grafana-ready telemetry
- per-tenant cost accounting
- pytest validation

The repository is intentionally runnable without requiring a live Kubernetes cluster for its core tests.
Kubernetes and GitOps artifacts are included so the control-plane logic and infrastructure can be reviewed together.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

The test suite contains **14 tests**.

## Run the reconciler demo

```bash
python -m controller.demo
```

## Expose metrics

```bash
uvicorn controller.metrics_api:app --reload --port 9000
```

Then visit:

```text
http://localhost:9000/metrics
```

## Helm

```bash
helm lint helm/agent-platform
helm template agent-platform helm/agent-platform
```

## Kubernetes / Argo CD

The `k8s/` directory includes:
- namespace
- resource quota
- priority classes
- PodDisruptionBudget
- HPA
- default-deny network policy

`argocd/application.yaml` enables automated prune and self-healing.

## Architecture

```text
Desired Tenant Spec
       |
       v
Python Reconciler
       |
       +--> resource plan
       +--> priority score
       +--> replica recommendation
       +--> budget / policy checks
       |
       v
Kubernetes / Helm / Argo CD
       |
       +--> Prometheus metrics
       +--> Grafana dashboards
       +--> tenant cost signals
```

## Reliability ideas demonstrated

- **Reconciliation:** continuously compare desired vs actual state.
- **Bounded tenancy:** per-tenant CPU/memory/request budgets.
- **Priority scheduling:** critical tenants receive higher priority under contention.
- **Autoscaling:** recommend replicas using queue depth and utilization.
- **Disruption safety:** protect minimum availability.
- **Network isolation:** default-deny ingress/egress.
- **GitOps recovery:** Argo CD automated self-healing.
- **Observability:** request rate, P95 latency, queue depth, and tenant cost.

## Resume alignment

This repository is designed to support the project statement:

> Built a controller-style Python reconciler and Kubernetes platform with resource limits,
> priority scheduling, HPA, PodDisruptionBudget, default-deny networking, Helm packaging,
> and Argo CD self-healing deployment.

and:

> Instrumented request rate, P95 latency, queue depth, and per-tenant cost with Prometheus
> and Grafana; validated scheduling, reconciliation, and infrastructure manifests with
> 14/14 passing tests.
