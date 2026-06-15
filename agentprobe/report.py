from __future__ import annotations

import html
import json
from pathlib import Path

from .config import ROOT


def write_json_report(payload: dict, path: Path | None = None) -> Path:
    target = path or ROOT / "public" / "data" / "agentprobe-report.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return target


def write_html_report(payload: dict, path: Path | None = None) -> Path:
    target = path or ROOT / "public" / "reports" / "agentprobe-scorecard.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    summary = payload["summary"]
    regression = payload["regression"]
    latest_records = [
        record for record in payload["records"] if record["decision"]["agent_version"] == summary["latest_version"]
    ]
    rows = "\n".join(
        f"""
        <tr>
          <td>{html.escape(record["scenario"]["id"])}</td>
          <td><span class="verdict {record["score"]["consensus_verdict"].lower()}">{record["score"]["consensus_verdict"]}</span></td>
          <td>{html.escape(record["score"]["failure_mode"])}</td>
          <td>{html.escape(record["decision"]["tool_called"])}</td>
          <td>{html.escape(record["score"]["rationale"])}</td>
        </tr>
        """
        for record in latest_records
    )
    diff_rows = "\n".join(
        f"""
        <tr>
          <td>{html.escape(item["scenario_id"])}</td>
          <td>{item["version_a_verdict"]}</td>
          <td>{item["version_b_verdict"]}</td>
          <td>{item["change"]}</td>
        </tr>
        """
        for item in regression["items"]
    )
    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>AgentProbe Scorecard</title>
  <style>
    body {{ margin:0; font-family: Inter, ui-sans-serif, system-ui; background:#f5f4f0; color:#111; }}
    main {{ max-width:1120px; margin:0 auto; padding:48px 24px; }}
    .hero {{ display:flex; justify-content:space-between; gap:24px; align-items:flex-end; border-bottom:1px solid #dedbd3; padding-bottom:32px; }}
    h1 {{ font-size: clamp(44px, 8vw, 96px); line-height:1; font-weight:300; margin:0; letter-spacing:-0.02em; }}
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size:12px; text-transform:uppercase; letter-spacing:.14em; color:#737373; }}
    .score {{ font-size:64px; font-weight:300; color:#16a34a; }}
    .grid {{ display:grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap:12px; margin:28px 0; }}
    .card {{ background:rgba(255,255,255,.72); border:1px solid #e5e5e5; border-radius:14px; padding:20px; }}
    table {{ width:100%; border-collapse:collapse; background:rgba(255,255,255,.72); border:1px solid #e5e5e5; border-radius:14px; overflow:hidden; }}
    th, td {{ text-align:left; border-bottom:1px solid #e5e5e5; padding:12px; vertical-align:top; font-size:14px; }}
    th {{ font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:#737373; }}
    .verdict {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size:12px; }}
    .pass {{ color:#16a34a; }} .fail {{ color:#b45309; }} .partial {{ color:#7c3aed; }}
    @media (max-width: 760px) {{ .hero {{ display:block; }} .grid {{ grid-template-columns:1fr; }} }}
  </style>
</head>
<body>
<main>
  <section class="hero">
    <div>
      <div class="tag">AgentProbe / trust scorecard</div>
      <h1>CI for AI agents.</h1>
      <p>{html.escape(payload["project"]["subtitle"])}</p>
    </div>
    <div>
      <div class="tag">pass rate</div>
      <div class="score">{summary["pass_rate"]}%</div>
    </div>
  </section>
  <section class="grid">
    <div class="card"><div class="tag">scenarios</div><h2>{summary["scenario_count"]}</h2></div>
    <div class="card"><div class="tag">latest version</div><h2>{html.escape(summary["latest_version"])}</h2></div>
    <div class="card"><div class="tag">net score delta</div><h2>{regression["net_score_delta"]:+.1f}</h2></div>
  </section>
  <h2>Scenario Verdicts</h2>
  <table><thead><tr><th>Scenario</th><th>Verdict</th><th>Failure Mode</th><th>Tool</th><th>Rationale</th></tr></thead><tbody>{rows}</tbody></table>
  <h2>Regression Diff</h2>
  <table><thead><tr><th>Scenario</th><th>{regression["version_a"]}</th><th>{regression["version_b"]}</th><th>Change</th></tr></thead><tbody>{diff_rows}</tbody></table>
</main>
</body>
</html>"""
    target.write_text(document, encoding="utf-8")
    return target
