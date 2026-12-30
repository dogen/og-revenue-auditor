from __future__ import annotations

from pathlib import Path

from og_revenue_auditor.config.settings import load_config
from og_revenue_auditor.connectors.ndic_loader import load_ndic_quarterly
from og_revenue_auditor.core.layer1 import run_layer1
from og_revenue_auditor.core.layer2 import run_layer2_quarterly_reconciliation
from og_revenue_auditor.models.schemas import AuditContext, AuditOutput, NormalizedLineItem
from og_revenue_auditor.reporting.writer import write_outputs
from og_revenue_auditor.rules.copas import build_rule_engines


def run_audit(context: AuditContext) -> AuditOutput:
    config = load_config(context.config_path)
    current_records, layer1_findings = run_layer1(context, config)

    previous_context = _previous_period_context(context)
    previous_records: list[NormalizedLineItem] = []
    if previous_context is not None:
        previous_records, _ = run_layer1(previous_context, config)

    layer2_findings = run_layer2_quarterly_reconciliation(current_records, previous_records, config)

    copas_findings = []
    for engine in build_rule_engines(config.copas_rules):
        copas_findings.extend(engine.evaluate(current_records, previous_records))

    metadata = {}
    ndic_candidate = _find_ndic_file(context.input_dir)
    if config.ndic.enabled and ndic_candidate:
        ndic_quarters = load_ndic_quarterly(ndic_candidate)
        metadata["ndic_quarters"] = ndic_quarters.to_dict(orient="records")

    output = AuditOutput(
        operator_id=context.operator_id,
        period=context.period,
        normalized_records=current_records,
        layer1_findings=layer1_findings,
        layer2_findings=layer2_findings,
        copas_findings=copas_findings,
        metadata=metadata,
    )
    write_outputs(output, context.output_dir)
    return output


def _find_ndic_file(input_dir: str) -> Path | None:
    candidates = sorted(Path(input_dir).glob("*ndic*.csv"))
    return candidates[0] if candidates else None


def _previous_period_context(context: AuditContext) -> AuditContext | None:
    if "Q" not in context.period:
        return None
    year_str, quarter_str = context.period.split("Q", maxsplit=1)
    year = int(year_str)
    quarter = int(quarter_str)
    if quarter == 1:
        prev_period = f"{year - 1}Q4"
    else:
        prev_period = f"{year}Q{quarter - 1}"

    prev_input = Path(context.input_dir).parent / prev_period
    if not prev_input.exists():
        return None
    return AuditContext(
        operator_id=context.operator_id,
        period=prev_period,
        input_dir=str(prev_input),
        output_dir=context.output_dir,
        config_path=context.config_path,
    )
