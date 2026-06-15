"""Build a hybrid trust report: REAL local-model fusion on the hero scenarios,
fast deterministic heuristic on the rest. Keeps the demo authentic where it
matters without running the full (slow) real suite on a CPU-only laptop.

Usage:
    python scripts/build_hybrid_report.py
    python scripts/build_hybrid_report.py tool-selection-01 hallucination-schema-02
"""
from __future__ import annotations

import dataclasses
import os
import sys
import time
import uuid

# Allow `python scripts/build_hybrid_report.py` from the repo root.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agentprobe.config import ROOT, get_settings
from agentprobe.demo_agent import DemoAgent
from agentprobe.judge import ConsensusJudge
from agentprobe.mcp_client import SplunkMcpClient
from agentprobe.models import RunRecord, utc_now
from agentprobe.regression import compare_versions
from agentprobe.report import write_html_report, write_json_report
from agentprobe.runner import serialize_run
from agentprobe.scenarios import load_scenarios
from agentprobe.splunk_client import SplunkClient

DEFAULT_REAL = {"hallucination-schema-02", "tool-selection-01"}


def main() -> None:
    real_set = set(sys.argv[1:]) or DEFAULT_REAL
    settings = get_settings()  # backend defaults to "auto" (real models)
    real_judge = ConsensusJudge(settings)
    heuristic_judge = ConsensusJudge(dataclasses.replace(settings, judge_backend="heuristic"))
    print("Real fusion panel:", real_judge.models, flush=True)
    print("Real scenarios:", sorted(real_set), flush=True)

    splunk = SplunkClient(settings)
    mcp = SplunkMcpClient(settings, splunk)
    splunk.ensure_agentgate_seed()
    scenarios = load_scenarios()
    run_id = f"probe-{uuid.uuid4().hex[:10]}"

    all_records: list[RunRecord] = []
    by_version: dict[str, list[RunRecord]] = {}
    for version in ("v1", "v2"):
        agent = DemoAgent(version, mcp)
        version_records: list[RunRecord] = []
        for scenario in scenarios:
            decision = agent.run(scenario)
            is_real = scenario.id in real_set
            judge = real_judge if is_real else heuristic_judge
            started = time.time()
            score = judge.score(scenario, decision)
            record = RunRecord(run_id=run_id, timestamp=utc_now(), scenario=scenario, decision=decision, score=score)
            version_records.append(record)
            all_records.append(record)
            tag = "REAL " if is_real else "heur "
            print(f"  {tag}{version} {scenario.id:28} {score.consensus_verdict:8} ({round(time.time()-started,1)}s)", flush=True)
        by_version[version] = version_records

    splunk.ingest_records(all_records)
    regression = compare_versions("v1", by_version["v1"], "v2", by_version["v2"])
    payload = serialize_run(all_records, regression)
    json_path = write_json_report(payload, ROOT / "public" / "data" / "agentprobe-report.json")
    html_path = write_html_report(payload, ROOT / "public" / "reports" / "agentprobe-scorecard.html")
    print("WROTE", json_path, flush=True)
    print("WROTE", html_path, flush=True)
    print("SUMMARY", payload["summary"], flush=True)


if __name__ == "__main__":
    main()
