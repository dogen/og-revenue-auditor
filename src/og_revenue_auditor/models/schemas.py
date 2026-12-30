from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Confidence(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class EvidenceRef(BaseModel):
    source_file: str
    page_number: int | None = None
    row_hint: str | None = None
    fingerprint: str | None = None


class NormalizedLineItem(BaseModel):
    operator_id: str
    period: str
    category: str
    description: str
    amount: float
    source: EvidenceRef


class ReconciliationFinding(BaseModel):
    check_id: str
    message: str
    severity: Severity
    confidence: Confidence
    delta: float | None = None
    evidence: list[EvidenceRef] = Field(default_factory=list)


class AuditOutput(BaseModel):
    operator_id: str
    period: str
    normalized_records: list[NormalizedLineItem] = Field(default_factory=list)
    layer1_findings: list[ReconciliationFinding] = Field(default_factory=list)
    layer2_findings: list[ReconciliationFinding] = Field(default_factory=list)
    copas_findings: list[ReconciliationFinding] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


@dataclass(frozen=True)
class AuditContext:
    operator_id: str
    period: str
    input_dir: str
    output_dir: str
    config_path: str
