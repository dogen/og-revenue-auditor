from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class OperatorConfig(BaseModel):
    operator_id: str
    statement_patterns: list[str] = Field(default_factory=list)
    ownership_patterns: list[str] = Field(default_factory=list)
    jib_patterns: list[str] = Field(default_factory=list)
    afe_patterns: list[str] = Field(default_factory=list)
    column_map: dict[str, str] = Field(default_factory=dict)


class NDICConfig(BaseModel):
    enabled: bool = True
    file_pattern: str = "*ndic*.csv"


class ReconciliationConfig(BaseModel):
    tolerance: float = 1.0
    expected_quarterly_delta_pct: float = 0.15


class AppConfig(BaseModel):
    operator: OperatorConfig
    ndic: NDICConfig = Field(default_factory=NDICConfig)
    reconciliation: ReconciliationConfig = Field(default_factory=ReconciliationConfig)
    copas_rules: list[str] = Field(default_factory=lambda: ["copas_6", "copas_21"])


def load_config(path: str) -> AppConfig:
    raw: dict[str, Any] = yaml.safe_load(Path(path).read_text()) or {}
    return AppConfig.model_validate(raw)
