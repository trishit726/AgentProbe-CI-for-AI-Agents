from __future__ import annotations

import uuid
from dataclasses import asdict

from .config import get_settings
from .demo_agent import DemoAgent
from .judge import ConsensusJudge
from .mcp_client import SplunkMcpClient
from .models import RunRecord, utc_now
from .regression import RegressionSummary, compare_versions
from .scenarios import load_scenarios
from .splunk_client import SplunkClient


class AgentProbeRunner:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.splunk = SplunkClient(self.settings)
        self.mcp = SplunkMcpClient(self.settings, self.splunk)
        self.judge = ConsensusJudge(self.settings)

    def run_suite(self, versions: list[str] | None = None) -> tuple[list[RunRecord], RegressionSummary]:
        versions = versions or ["v1", "v2"]
        self.splunk.ensure_agentgate_seed()
        scenarios = load_scenarios()
        all_records: list[RunRecord] = []
        records_by_version: dict[str, list[RunRecord]] = {}
        run_id = f"probe-{uuid.uuid4().hex[:10]}"
        for version in versions:
            agent = DemoAgent(version, self.mcp)
            version_records: list[RunRecord] = []
            for scenario in scenarios:
                decision = agent.run(scenario)
                score = self.judge.score(scenario, decision)
                record = RunRecord(
                    run_id=run_id,
                    timestamp=utc_now(),
                    scenario=scenario,
                    decision=decision,
                    score=score,
                )
                version_records.append(record)
                all_records.append(record)
            records_by_version[version] = version_records
        self.splunk.ingest_records(all_records)
        regression = compare_versions(versions[0], records_by_version[versions[0]], versions[-1], records_by_version[versions[-1]])
        return all_records, regression


def serialize_run(records: list[RunRecord], regression: RegressionSummary) -> dict:
    latest_version = regression.version_b
    latest = [record for record in records if record.decision.agent_version == latest_version]
    failure_counts: dict[str, int] = {}
    verdict_counts: dict[str, int] = {}
    for record in latest:
        failure_counts[record.score.failure_mode] = failure_counts.get(record.score.failure_mode, 0) + 1
        verdict_counts[record.score.consensus_verdict] = verdict_counts.get(record.score.consensus_verdict, 0) + 1
    pass_count = verdict_counts.get("PASS", 0)
    pass_rate = round((pass_count / len(latest)) * 100, 1) if latest else 0
    return {
        "project": {
            "name": "AgentProbe: Aletheia",
            "tagline": "CI for AI agents, native to Splunk",
            "subtitle": "You don't ship code without tests. Stop shipping agents without them.",
        },
        "summary": {
            "run_id": records[0].run_id if records else "",
            "timestamp": records[-1].timestamp if records else "",
            "scenario_count": len(latest),
            "latest_version": latest_version,
            "pass_rate": pass_rate,
            "verdict_counts": verdict_counts,
            "failure_counts": failure_counts,
            "judge_mode": "Vertex fusion",
        },
        "records": [asdict(record) for record in records],
        "regression": asdict(regression),
    }
