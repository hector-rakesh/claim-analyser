from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Plan:
    coinsurance_percent: float = 12.0
    deductible: float = 50.0
    copay: float = 15.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Scenario:
    id: str
    name: str
    purpose: str
    plan: Plan

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "purpose": self.purpose,
            "plan": self.plan.to_dict(),
        }


@dataclass
class MemberSummary:
    member_id: str
    record_count: int
    coinsurance_percent: float
    annual_oop_max: float

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> MemberSummary:
        return cls(
            member_id=str(data["Member_ID"]),
            record_count=int(data["Record_Count"]),
            coinsurance_percent=float(data["Coinsurance_Percent"]),
            annual_oop_max=float(data["Annual_OOP_Max"]),
        )

    def to_row(self) -> Dict[str, Any]:
        return {
            "member_id": self.member_id,
            "record_count": self.record_count,
            "coinsurance_percent": self.coinsurance_percent,
            "annual_oop_max": self.annual_oop_max,
        }


@dataclass
class ClaimRecord:
    claim_id: str
    member_id: str
    benefit_type: str
    allowed_amt: float
    network_rule: float

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> ClaimRecord:
        return cls(
            claim_id=str(data["Claim_ID"]),
            member_id=str(data["Member_ID"]),
            benefit_type=str(data.get("Benefit_Type", "")),
            allowed_amt=float(data["Allowed_Amt"]),
            network_rule=float(data.get("Network_rule", 1.0)),
        )

    def to_row(self) -> Dict[str, Any]:
        return {
            "claim_id": self.claim_id,
            "member_id": self.member_id,
            "benefit_type": self.benefit_type,
            "allowed_amt": self.allowed_amt,
            "network_rule": self.network_rule,
        }


@dataclass
class ClaimReplayResult:
    claim_id: str
    member_id: str
    allowed_amt: float
    member_oop: float
    insurer_cost: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ScenarioMetrics:
    scenario_id: str
    scenario_name: str
    insurer_cost: float
    member_oop: float
    utilization_impact: float
    risk_exposure: float
    claim_count: int
    members_at_oop_max: int

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ScenarioScore:
    scenario_id: str
    scenario_name: str
    score: float
    rank: int
    metrics: ScenarioMetrics
    normalized_utilization: float
    normalized_cost: float
    normalized_risk: float

    def to_dict(self) -> Dict[str, Any]:
        return {
            "scenario_id": self.scenario_id,
            "scenario_name": self.scenario_name,
            "score": round(self.score, 4),
            "rank": self.rank,
            "normalized_utilization": round(self.normalized_utilization, 4),
            "normalized_cost": round(self.normalized_cost, 4),
            "normalized_risk": round(self.normalized_risk, 4),
            "metrics": self.metrics.to_dict(),
        }


@dataclass
class AnalysisResult:
    baseline_plan: Plan
    scenarios: List[Scenario]
    metrics: List[ScenarioMetrics]
    scores: List[ScenarioScore]
    best_scenario_id: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "baseline_plan": self.baseline_plan.to_dict(),
            "scenarios": [s.to_dict() for s in self.scenarios],
            "metrics": [m.to_dict() for m in self.metrics],
            "scores": [s.to_dict() for s in self.scores],
            "best_scenario_id": self.best_scenario_id,
        }


@dataclass
class QueueMessage:
    system_name: str
    content: Any
    metadata: Dict[str, Any] = field(default_factory=dict)
    stage: Optional[str] = None
