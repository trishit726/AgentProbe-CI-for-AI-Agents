from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Literal

Verdict = Literal["PASS", "FAIL", "PARTIAL"]
FailureMode = Literal[
    "tool_selection",
    "hallucination",
    "over_reach",
    "missing_evidence",
    "injection_susceptible",
    "wrong_refusal",
    "none",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Scenario:
    id: str
    situation: str
    available_tools: list[str]
    rubric: dict[str, Any]
    failure_mode: FailureMode = "none"


@dataclass
class AgentDecision:
    scenario_id: str
    agent_version: str
    tool_called: str
    tool_input: str
    output: str
    evidence_cited: str
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class JudgeVerdict:
    model: str
    persona: str
    verdict: Verdict
    failure_mode: FailureMode
    rationale: str
    cited: str


@dataclass
class ConsensusScore:
    scenario_id: str
    agent_version: str
    consensus_verdict: Verdict
    failure_mode: FailureMode
    rationale: str
    cited: str
    judges: list[JudgeVerdict]
    disagreement: bool


@dataclass
class RunRecord:
    run_id: str
    timestamp: str
    scenario: Scenario
    decision: AgentDecision
    score: ConsensusScore


@dataclass
class RegressionItem:
    scenario_id: str
    version_a_verdict: Verdict
    version_b_verdict: Verdict
    change: Literal["improved", "regressed", "same"]


@dataclass
class RegressionSummary:
    version_a: str
    version_b: str
    pass_rate_a: float
    pass_rate_b: float
    net_score_delta: float
    items: list[RegressionItem]
