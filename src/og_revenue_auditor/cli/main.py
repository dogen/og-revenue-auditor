from __future__ import annotations

import typer
from rich import print

from og_revenue_auditor.core.pipeline import run_audit
from og_revenue_auditor.models.schemas import AuditContext

app = typer.Typer(help="Oil & Gas revenue audit CLI.")


@app.command("run")
def run(
    operator_id: str = typer.Option(..., help="Operator identifier."),
    period: str = typer.Option(..., help="Quarter period, e.g. 2026Q1."),
    input_dir: str = typer.Option(..., help="Directory containing PDF and NDIC inputs."),
    config: str = typer.Option(..., help="Path to YAML config."),
    output_dir: str = typer.Option("./audit_output", help="Directory for report outputs."),
) -> None:
    context = AuditContext(
        operator_id=operator_id,
        period=period,
        input_dir=input_dir,
        output_dir=output_dir,
        config_path=config,
    )
    output = run_audit(context)
    print(
        f"[green]Audit complete[/green] | records={len(output.normalized_records)} "
        f"l1={len(output.layer1_findings)} l2={len(output.layer2_findings)} "
        f"copas={len(output.copas_findings)}"
    )


if __name__ == "__main__":
    app()
