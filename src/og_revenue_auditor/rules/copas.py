from __future__ import annotations

from og_revenue_auditor.models.schemas import Confidence, ReconciliationFinding, Severity
from og_revenue_auditor.rules.base import RuleEngine


class COPAS6Rule(RuleEngine):
    rule_id = "copas_6"

    def evaluate(self, current_period_records, previous_period_records):
        if not current_period_records:
            return []
        return [
            ReconciliationFinding(
                check_id="COPAS-6-PLACEHOLDER",
                message="COPAS-6 hook executed. Add operator-specific overhead/allocation assertions here.",
                severity=Severity.LOW,
                confidence=Confidence.LOW,
                evidence=[current_period_records[0].source],
            )
        ]


class COPAS21Rule(RuleEngine):
    rule_id = "copas_21"

    def evaluate(self, current_period_records, previous_period_records):
        if not current_period_records:
            return []
        return [
            ReconciliationFinding(
                check_id="COPAS-21-PLACEHOLDER",
                message="COPAS-21 hook executed. Add audit-rights/dispute-window tests in this rule.",
                severity=Severity.LOW,
                confidence=Confidence.LOW,
                evidence=[current_period_records[0].source],
            )
        ]


def build_rule_engines(rule_ids: list[str]) -> list[RuleEngine]:
    engines: list[RuleEngine] = []
    for rid in rule_ids:
        if rid == "copas_6":
            engines.append(COPAS6Rule())
        elif rid == "copas_21":
            engines.append(COPAS21Rule())
    return engines
