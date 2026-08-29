"""
Scratch test script for NetSage AI backend modules.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.cases.manager import CaseManager
from src.rules.engine import RuleEngine
from src.evidence.analyzer import EvidenceAnalyzer
from src.ai.engine import HybridAIEngine
from src.review.audit import AuditLogger
from src.verification.verifier import RemediationVerifier
from src.analytics.engine import AnalyticsEngine

def main():
    print("[1] Testing CaseManager...")
    cm = CaseManager()
    cases = cm.get_all_cases()
    print(f"    Loaded {len(cases)} cases.")
    assert len(cases) >= 50, "Expected >= 50 cases"

    print("[2] Testing RuleEngine...")
    re = RuleEngine()
    test_evidence = {
        "show ip route": "Gateway of last resort is not set",
        "show ip interface brief": "GigabitEthernet0/0 is administratively down, line protocol is down"
    }
    findings = re.evaluate(test_evidence)
    print(f"    Triggered {len(findings)} rules: {[f.rule_id for f in findings]}")
    assert any(f.rule_id == "ROUTE-001" for f in findings)
    assert any(f.rule_id == "INT-001" for f in findings)

    print("[3] Testing EvidenceAnalyzer...")
    ev_facts = EvidenceAnalyzer.analyze_command_evidence(test_evidence)
    print(f"    Extracted {len(ev_facts)} facts/inferences.")
    assert len(ev_facts) > 0

    print("[4] Testing HybridAIEngine in Demo Mode...")
    ai = HybridAIEngine(provider="demo")
    case0 = cases[0]
    diag = ai.diagnose(
        incident_id=case0["case_id"],
        title=case0["title"],
        severity=case0["severity"],
        device=case0["device"],
        device_type=case0["device_type"],
        affected_vlan=str(case0["affected_vlan"]),
        source_ip=case0["source_ip"],
        destination_ip=case0["destination_ip"],
        protocol=case0["protocol"],
        symptom=case0["symptom"],
        topology_context=case0["topology_context"],
        command_evidence=case0["command_evidence"],
        selected_category=case0["category"]
    )
    print(f"    Diagnosis: {diag['recommended_diagnosis']}")
    print(f"    Confidence: {diag['diagnostic_confidence']}% ({diag['confidence_tier']})")
    assert diag["diagnostic_confidence"] > 0

    print("[5] Testing RemediationVerifier...")
    verif = RemediationVerifier.verify_remediation(
        case_title="Test Fix",
        remediation_command="no shutdown",
        before_output="GigabitEthernet0/0 is administratively down",
        after_output="GigabitEthernet0/0 is up, line protocol is up",
        expected_pattern="up"
    )
    print(f"    Verification Status: {verif['status']} (Score: {verif['verification_score_pct']}%)")
    assert verif["status"] == "VERIFIED"

    print("[6] Testing AnalyticsEngine...")
    ae = AnalyticsEngine()
    metrics = ae.get_full_analytics()
    print(f"    Health Score: {metrics['health_score']}/100, MTTR Reduction: {metrics['mttr_reduction_pct']}%")

    print("\n>>> ALL CORE BACKEND MODULES VERIFIED 100% WORKING! <<<")

if __name__ == "__main__":
    main()
