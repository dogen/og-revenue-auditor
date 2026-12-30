# OG Revenue Auditor

Local, durable auditing toolkit for oil and gas revenue workflows. This package is designed for quarterly historical runs and repeated future audits against new document drops.

## Scope

- Layer 1: Parse and normalize raw documents (mostly PDFs), validate arithmetic, and reconcile statement totals with evidence pointers.
- Layer 2: Compare quarterly periods, flag suspicious deltas, and map findings back to Layer 1 evidence.
- Standards: COPAS-6 and COPAS-21 rule adapters (local and future MCP-compatible shape).
- External data: NDIC monthly production feeds normalized into quarterly aggregates.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
audit run --operator-id demo-op --period 2025Q4 --input-dir ./examples/input --config ./examples/config.yaml --output-dir ./examples/output
```

## Status

This is an initial scaffold with durable interfaces and report schemas ready for iterative hardening.
