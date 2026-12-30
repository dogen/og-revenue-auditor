from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from og_revenue_auditor.config.settings import AppConfig
from og_revenue_auditor.connectors.pdf_loader import extract_line_items_from_pdf
from og_revenue_auditor.models.schemas import (
    AuditContext,
    Confidence,
    NormalizedLineItem,
    ReconciliationFinding,
    Severity,
)


def run_layer1(context: AuditContext, config: AppConfig) -> tuple[list[NormalizedLineItem], list[ReconciliationFinding]]:
    records: list[NormalizedLineItem] = []
    findings: list[ReconciliationFinding] = []

    pdf_files = sorted(Path(context.input_dir).glob("*.pdf"))
    for pdf in pdf_files:
        records.extend(extract_line_items_from_pdf(pdf, context.operator_id, context.period))

    if not records:
        findings.append(
            ReconciliationFinding(
                check_id="L1-NO-RECORDS",
                message="No parseable line items were extracted from PDFs.",
                severity=Severity.HIGH,
                confidence=Confidence.HIGH,
            )
        )
        return records, findings

    category_totals = defaultdict(float)
    for record in records:
        category_totals[record.category] += record.amount

    gross = sum(record.amount for record in records)
    if abs(gross) < config.reconciliation.tolerance:
        findings.append(
            ReconciliationFinding(
                check_id="L1-LOW-GROSS",
                message="Gross sum is near zero after extraction; mapping may be incomplete.",
                severity=Severity.MEDIUM,
                confidence=Confidence.MEDIUM,
                delta=gross,
            )
        )

    return records, findings
