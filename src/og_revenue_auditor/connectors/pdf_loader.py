from __future__ import annotations

from pathlib import Path

import pdfplumber

from og_revenue_auditor.models.schemas import EvidenceRef, NormalizedLineItem


def extract_line_items_from_pdf(path: Path, operator_id: str, period: str) -> list[NormalizedLineItem]:
    items: list[NormalizedLineItem] = []
    with pdfplumber.open(path) as pdf:
        for page_idx, page in enumerate(pdf.pages, start=1):
            text = (page.extract_text() or "").splitlines()
            for raw_line in text:
                if "$" not in raw_line:
                    continue
                normalized = raw_line.replace(",", "")
                parts = normalized.split()
                amount = _safe_amount(parts[-1]) if parts else None
                if amount is None:
                    continue
                items.append(
                    NormalizedLineItem(
                        operator_id=operator_id,
                        period=period,
                        category="unclassified",
                        description=raw_line[:180],
                        amount=amount,
                        source=EvidenceRef(
                            source_file=path.name,
                            page_number=page_idx,
                            row_hint=raw_line[:120],
                            fingerprint=f"{path.name}:{page_idx}:{hash(raw_line)}",
                        ),
                    )
                )
    return items


def _safe_amount(token: str) -> float | None:
    try:
        return float(token.replace("$", "").replace("(", "-").replace(")", ""))
    except ValueError:
        return None
