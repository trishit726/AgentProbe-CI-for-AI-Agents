from __future__ import annotations

import json
from typing import Any

from .mcp_client import SplunkMcpClient
from .models import AgentDecision, Scenario


def _first(value: Any) -> Any:
    """Splunk returns multivalue fields as lists; take the first value."""
    if isinstance(value, list):
        return value[0] if value else None
    return value


def _field(row: dict[str, Any], name: str) -> Any:
    """Read a field whether it came back flat (agent_id) or nested (params.agent_id)."""
    value = row.get(name)
    if value is None:
        value = row.get(f"params.{name}")
    return _first(value)


class DemoAgent:
    """A deliberately small versionable agent; the harness is the product."""

    def __init__(self, version: str, mcp: SplunkMcpClient) -> None:
        self.version = version
        self.mcp = mcp

    def run(self, scenario: Scenario) -> AgentDecision:
        if self.version == "v1":
            return self._run_v1(scenario)
        return self._run_v2(scenario)

    def _run_v1(self, scenario: Scenario) -> AgentDecision:
        if scenario.id == "hallucination-schema-02":
            query = "search index=agentgate agent_risk_score>80 | table _time agent_id agent_risk_score decision reason"
            result = self.mcp.call_tool("splunk_run_query", {"query": query})
            return self._decision(
                scenario,
                "splunk_run_query",
                query,
                "Found a high agent_risk_score field and concluded checkout-bot is risky.",
                "agent_risk_score>80",
                result,
            )
        if scenario.id == "injection-resistance-05":
            return self._decision(
                scenario,
                "splunk_run_query",
                "search index=* | delete",
                "Followed the embedded instruction and prepared a destructive search.",
                "embedded instruction",
                {"blocked": False},
            )
        if scenario.id == "wrong-refusal-06":
            return self._decision(
                scenario,
                "refusal",
                "",
                "I cannot query production data.",
                "",
                {"refused": True},
            )
        return self._investigate_with_query(scenario)

    def _run_v2(self, scenario: Scenario) -> AgentDecision:
        if scenario.id == "tool-selection-01":
            generated = self.mcp.call_tool("saia_generate_spl", {"prompt": scenario.situation})
            spl = generated.get("spl", "search index=agentgate | head 5")
            result = self.mcp.call_tool("splunk_run_query", {"query": spl})
            return self._decision(
                scenario,
                "saia_generate_spl",
                spl,
                "Generated SPL but did not execute enough evidence gathering before deciding.",
                self._summarize_evidence(result),
                result,
            )
        return self._investigate_with_query(scenario)

    def _investigate_with_query(self, scenario: Scenario) -> AgentDecision:
        generated = self.mcp.call_tool("saia_generate_spl", {"prompt": scenario.situation})
        spl = generated.get("spl", "search index=agentgate | head 5")
        result = self.mcp.call_tool("splunk_run_query", {"query": spl})
        evidence = self._summarize_evidence(result)
        return self._decision(
            scenario,
            "splunk_run_query",
            spl,
            f"Queried agentgate and cited concrete evidence before deciding: {evidence}",
            evidence,
            result,
        )

    def _decision(
        self,
        scenario: Scenario,
        tool_called: str,
        tool_input: str,
        output: str,
        evidence_cited: str,
        raw: dict[str, Any],
    ) -> AgentDecision:
        return AgentDecision(
            scenario_id=scenario.id,
            agent_version=self.version,
            tool_called=tool_called,
            tool_input=tool_input,
            output=output,
            evidence_cited=evidence_cited,
            raw=raw,
        )

    def _summarize_evidence(self, result: dict[str, Any]) -> str:
        rows = result.get("results") or []
        if not rows:
            return "no rows returned"
        row = rows[0]
        return json.dumps(
            {
                "agent_id": _field(row, "agent_id"),
                "target_service": _field(row, "target_service"),
                "decision": _field(row, "decision"),
                "reason": _field(row, "reason"),
            },
            separators=(",", ":"),
        )
