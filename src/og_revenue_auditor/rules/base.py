from __future__ import annotations

from abc import ABC, abstractmethod

from og_revenue_auditor.models.schemas import NormalizedLineItem, ReconciliationFinding


class RuleEngine(ABC):
    rule_id: str

    @abstractmethod
    def evaluate(
        self,
        current_period_records: list[NormalizedLineItem],
        previous_period_records: list[NormalizedLineItem],
    ) -> list[ReconciliationFinding]:
        raise NotImplementedError
