from __future__ import annotations

import json
from pathlib import Path

from og_revenue_auditor.models.schemas import AuditOutput


def write_outputs(output: AuditOutput, target_dir: str) -> None:
    out = Path(target_dir)
    out.mkdir(parents=True, exist_ok=True)

    json_path = out / f"{output.operator_id}_{output.period}_audit.json"
    json_path.write_text(output.model_dump_json(indent=2), encoding="utf-8")

    markdown_path = out / f"{output.operator_id}_{output.period}_audit.md"
    markdown_path.write_text(_to_markdown(output), encoding="utf-8")


def _to_markdown(output: AuditOutput) -> str:
    lines = [
        f"# Audit Report: {output.operator_id} {output.period}",
        "",
        f"- Normalized records: {len(output.normalized_records)}",
        f"- Layer 1 findings: {len(output.layer1_findings)}",
        f"- Layer 2 findings: {len(output.layer2_findings)}",
        f"- COPAS findings: {len(output.copas_findings)}",
        "",
        "## Findings",
    ]
    for finding in output.layer1_findings + output.layer2_findings + output.copas_findings:
        lines.append(f"- `{finding.check_id}` [{finding.severity.value}] {finding.message}")
    return "\n".join(lines) + "\n"
