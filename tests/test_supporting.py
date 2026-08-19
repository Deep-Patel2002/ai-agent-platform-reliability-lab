from pathlib import Path
import yaml
from controller.cost import estimate_monthly_cost
from controller.disruption import can_evict

ROOT = Path(__file__).resolve().parents[1]

def test_12_cost_estimate_is_deterministic():
    assert estimate_monthly_cost(1000, 1_000_000, 500_000) == 7.7

def test_13_disruption_budget_guard():
    assert can_evict(current_available=2, min_available=1) is True
    assert can_evict(current_available=1, min_available=1) is False

def test_14_kubernetes_manifests_contain_expected_reliability_controls():
    hpa = yaml.safe_load((ROOT / "k8s/hpa.yaml").read_text())
    pdb = yaml.safe_load((ROOT / "k8s/pdb.yaml").read_text())
    netpol = yaml.safe_load((ROOT / "k8s/network-policy.yaml").read_text())
    assert hpa["kind"] == "HorizontalPodAutoscaler"
    assert pdb["kind"] == "PodDisruptionBudget"
    assert set(netpol["spec"]["policyTypes"]) == {"Ingress", "Egress"}
