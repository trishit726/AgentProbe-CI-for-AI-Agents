from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .config import ROOT
from .report import write_html_report, write_json_report
from .runner import AgentProbeRunner, serialize_run


def main() -> None:
    parser = argparse.ArgumentParser(description="AgentProbe trust harness")
    parser.add_argument("--json", default=str(ROOT / "public" / "data" / "agentprobe-report.json"))
    parser.add_argument("--html", default=str(ROOT / "public" / "reports" / "agentprobe-scorecard.html"))
    parser.add_argument("--heuristic", action="store_true", help="Use deterministic local heuristic judges for a fast demo run")
    parser.add_argument("--print", action="store_true", help="Print summary JSON to stdout")
    args = parser.parse_args()

    if args.heuristic:
        os.environ["JUDGE_BACKEND"] = "heuristic"
        os.environ.setdefault("AGENTPROBE_OFFLINE", "1")
    runner = AgentProbeRunner()
    records, regression = runner.run_suite(["v1", "v2"])
    payload = serialize_run(records, regression)
    json_path = write_json_report(payload, Path(args.json))
    html_path = write_html_report(payload, Path(args.html))
    if args.print:
        print(json.dumps({"json": str(json_path), "html": str(html_path), "summary": payload["summary"]}, indent=2))
    else:
        print(f"Wrote {json_path}")
        print(f"Wrote {html_path}")


if __name__ == "__main__":
    main()
