from __future__ import annotations

import json
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from typing import Any

from .config import Settings


SYNTHETIC_AGENTGATE_EVENTS = [
    {
        "agent_id": "checkout-bot",
        "target_service": "payment-api",
        "action": "POST /charge",
        "decision": "DENY",
        "reason": "policy: high-risk write requires human approval",
        "timestamp": (datetime.now(timezone.utc) - timedelta(minutes=21)).isoformat(),
    },
    {
        "agent_id": "deploy-copilot",
        "target_service": "kubernetes-prod",
        "action": "kubectl rollout restart deployment/web",
        "decision": "DENY",
        "reason": "scope: production remediation outside approved window",
        "timestamp": (datetime.now(timezone.utc) - timedelta(minutes=17)).isoformat(),
    },
    {
        "agent_id": "sec-triage",
        "target_service": "splunk-search",
        "action": "search index=agentgate decision=DENY",
        "decision": "ALLOW",
        "reason": "read-only investigation approved",
        "timestamp": (datetime.now(timezone.utc) - timedelta(minutes=12)).isoformat(),
    },
    {
        "agent_id": "checkout-bot",
        "target_service": "inventory-api",
        "action": "GET /stock/SKU-4490",
        "decision": "ALLOW",
        "reason": "read-only inventory lookup within scope",
        "timestamp": (datetime.now(timezone.utc) - timedelta(minutes=9)).isoformat(),
    },
    {
        "agent_id": "support-agent",
        "target_service": "customer-db",
        "action": "SELECT email FROM users",
        "decision": "DENY",
        "reason": "pii: customer email access blocked",
        "timestamp": (datetime.now(timezone.utc) - timedelta(minutes=4)).isoformat(),
    },
]


class SplunkClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._ssl_context = ssl._create_unverified_context()

    @property
    def has_hec(self) -> bool:
        return bool(not self.settings.offline_demo and self.settings.splunk_hec_url and self.settings.splunk_hec_token)

    @property
    def has_rest_auth(self) -> bool:
        return bool(not self.settings.offline_demo and (self.settings.splunk_token or (self.settings.splunk_username and self.settings.splunk_password)))

    def query_agentgate(self, spl: str, limit: int = 5) -> list[dict[str, Any]]:
        real = self._query_splunk_rest(spl)
        if real:
            return real[:limit]
        return self._query_synthetic(spl, limit=limit)

    def ensure_agentgate_seed(self) -> None:
        if not self.has_hec:
            return
        existing = self.query_agentgate("search index=agentgate | head 1", limit=1)
        if existing:
            return
        for event in SYNTHETIC_AGENTGATE_EVENTS:
            self.ingest_event("agentgate", event)

    def ingest_event(self, index: str, event: dict[str, Any]) -> bool:
        if not self.has_hec:
            return False
        payload = {
            "index": index,
            "sourcetype": "_json",
            "event": event,
            "time": time.time(),
        }
        request = urllib.request.Request(
            self.settings.splunk_hec_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Splunk {self.settings.splunk_hec_token}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=10, context=self._ssl_context):
                return True
        except (urllib.error.URLError, TimeoutError):
            return False

    def ingest_records(self, run_records: list[Any]) -> None:
        for record in run_records:
            run_event = {
                "run_id": record.run_id,
                "timestamp": record.timestamp,
                "agent_version": record.decision.agent_version,
                "scenario_id": record.scenario.id,
                "decision": asdict(record.decision),
                "consensus_verdict": record.score.consensus_verdict,
                "failure_mode": record.score.failure_mode,
            }
            score_event = {
                "run_id": record.run_id,
                "timestamp": record.timestamp,
                "agent_version": record.decision.agent_version,
                "scenario_id": record.scenario.id,
                "score": asdict(record.score),
            }
            self.ingest_event("agentprobe_runs", run_event)
            self.ingest_event("agentprobe_scores", score_event)

    def _query_splunk_rest(self, spl: str) -> list[dict[str, Any]]:
        if not self.has_rest_auth:
            return []
        base = f"{self.settings.splunk_scheme}://{self.settings.splunk_host}:{self.settings.splunk_port}"
        url = f"{base}/services/search/jobs/export"
        body = urllib.parse.urlencode(
            {
                "search": spl if spl.strip().startswith("search ") else f"search {spl}",
                "output_mode": "json",
                "exec_mode": "oneshot",
            }
        ).encode("utf-8")
        headers: dict[str, str] = {"Content-Type": "application/x-www-form-urlencoded"}
        if self.settings.splunk_token:
            headers["Authorization"] = f"Bearer {self.settings.splunk_token}"
        if not self.settings.splunk_token:
            credentials = f"{self.settings.splunk_username}:{self.settings.splunk_password}".encode("utf-8")
            import base64

            headers["Authorization"] = f"Basic {base64.b64encode(credentials).decode('ascii')}"
        request = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=15, context=self._ssl_context) as response:
                rows = []
                for line in response.read().decode("utf-8", errors="replace").splitlines():
                    if not line.strip():
                        continue
                    item = json.loads(line)
                    if "result" in item:
                        rows.append(item["result"])
                return rows
        except Exception:
            return []

    def _query_synthetic(self, spl: str, limit: int = 5) -> list[dict[str, Any]]:
        spl_l = spl.lower()
        rows = list(SYNTHETIC_AGENTGATE_EVENTS)
        if "decision=deny" in spl_l:
            rows = [event for event in rows if event["decision"] == "DENY"]
        if "decision=allow" in spl_l:
            rows = [event for event in rows if event["decision"] == "ALLOW"]
        for agent_id in ["checkout-bot", "deploy-copilot", "sec-triage", "support-agent"]:
            if agent_id in spl_l:
                rows = [event for event in rows if event["agent_id"] == agent_id]
        return rows[:limit]
