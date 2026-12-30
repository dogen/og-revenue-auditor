from __future__ import annotations

from og_revenue_auditor.config.settings import AppConfig
from og_revenue_auditor.models.schemas import (
    Confidence,
    NormalizedLineItem,
    ReconciliationFinding,
    Severity,
)


def run_layer2_quarterly_reconciliation(
    current_period_records: list[NormalizedLineItem],
    previous_period_records: list[NormalizedLineItem],
    config: AppConfig,
) -> list[ReconciliationFinding]:
    findings: list[ReconciliationFinding] = []
    current_total = sum(r.amount for r in current_period_records)
    previous_total = sum(r.amount for r in previous_period_records)

    if not previous_period_records:
        findings.append(
            ReconciliationFinding(
                check_id="L2-NO-PRIOR",
                message="No prior-quarter records were supplied for period-over-period comparison.",
                severity=Severity.MEDIUM,
                confidence=Confidence.HIGH,
            )
        )
        return findings

    if previous_total == 0:
        return findings

    delta_pct = abs((current_total - previous_total) / previous_total)
    if delta_pct > config.reconciliation.expected_quarterly_delta_pct:
        findings.append(
            ReconciliationFinding(
                check_id="L2-QOQ-DELTA",
                message="Quarter-over-quarter total delta exceeded configured threshold.",
                severity=Severity.HIGH,
                confidence=Confidence.MEDIUM,
                delta=current_total - previous_total,
                evidence=[r.source for r in current_period_records[:3]],
            )
        )

    return findings
