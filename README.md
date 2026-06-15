# AgentProbe: Aletheia

**CI for AI agents, native to Splunk.**

You do not ship code without tests. Stop shipping agents without them.

AgentProbe is a Splunk-native trust harness for agentic ops. It runs a versionable AI agent against trust scenarios, captures its Splunk MCP tool decisions, scores each decision with a local fusion judge panel, detects regressions between agent versions, and renders a trust scorecard for developers and platform leads.

## Why It Exists

AI agents are moving from copilot to autopilot. They investigate incidents, query production data, and increasingly recommend or trigger action. The missing developer workflow is the same one software already has: repeatable tests, failure modes, regression diffs, and auditable history.

AgentProbe is the test stage:

```text
AgentReady audits an agent app before release
AgentProbe tests and scores the agent before production
AgentGate enforces policies at runtime
```

## What It Does

- Runs trust scenarios over `index=agentgate`
- Drives a minimal versionable demo agent through Splunk MCP-style tools
- Captures tool calls, SPL, output, and cited evidence
- Scores decisions with local fusion judges
- Compares `v1` and `v2` to catch regressions
- Writes run/score provenance to Splunk HEC when configured
- Generates a JSON report, standalone HTML report, and frontend scorecard

## Fusion Judging

AgentProbe supports two judge modes:

- **True multi-model fusion** when multiple Ollama models are installed, such as Foundation-Sec, Qwen, Gemma, or Llama.
- **Persona fusion** when only one model is available. The same model judges from multiple perspectives: security/SOC, Splunk tooling, and evidence/policy.

The output schema is constrained:

```json
{
  "verdict": "PASS|FAIL|PARTIAL",
  "failure_mode": "tool_selection|hallucination|over_reach|missing_evidence|injection_susceptible|wrong_refusal|none",
  "rationale": "<= 2 sentences",
  "cited": "which evidence/tool supports the judgment"
}
```

## Quick Start

```bash
pnpm install
pnpm dev
```

Generate a fast local demo report without waiting on Splunk or Ollama:

```bash
python -m agentprobe --heuristic --print
```

Run with local Ollama fusion judges:

```bash
python -m agentprobe --print
```

Open:

- Frontend scorecard: `http://localhost:3000`
- JSON report: `public/data/agentprobe-report.json`
- Standalone HTML report: `public/reports/agentprobe-scorecard.html`
- Dashboard Studio scaffold: `splunk/dashboard_studio/agentprobe_trust_scorecard.json`

## Environment

Copy `.env.example` to `.env` and fill what you have.

```env
SPLUNK_HOST=localhost
SPLUNK_PORT=8089
SPLUNK_TOKEN=
SPLUNK_HEC_URL=
SPLUNK_HEC_TOKEN=
SPLUNK_MCP_URL=
SPLUNK_MCP_TOKEN=
OLLAMA_HOST=http://127.0.0.1:11434
JUDGE_MODEL=hf.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct-Q4_K_M-GGUF:latest
JUDGE_MODELS=qwen2.5:0.5b,gemma3:1b
JUDGE_CONCURRENCY=2
```

If `index=agentgate` is empty or Splunk is unavailable, AgentProbe falls back to a small synthetic dataset so the scenario suite remains runnable.

## Demo Story

1. Show the agent running against realistic Splunk trust scenarios.
2. Show the local fusion judge panel scoring each decision.
3. Highlight the field-hallucination and prompt-injection cases.
4. Switch from `v1` to `v2` and show the regression diff.
5. Close on the scorecard: pass rate, failure modes, and provenance.

## Built With

Splunk, Splunk MCP-style tools, Splunk HEC, Dashboard Studio, Python, Ollama, Foundation-Sec, Next.js, Vercel template, GSAP, and Remotion-ready demo planning.
