from __future__ import annotations

import json
import ssl
import urllib.error
import urllib.request
from typing import Any

from .config import Settings
from .splunk_client import SplunkClient

# Rename the real nested agentgate schema (params.*) to the flat names the rest
# of the harness expects. Applied to every generated SPL.
RENAME_PARAMS = (
    '| rename "params.agent_id" as agent_id, "params.target_service" as target_service, '
    '"params.action" as action, "params.decision" as decision, "params.reason" as reason, '
    '"params.agent_task" as agent_task '
)
TABLE_FIELDS = "| table _time agent_id target_service action decision reason agent_task | head 5"


class SplunkMcpClient:
    def __init__(self, settings: Settings, splunk: SplunkClient) -> None:
        self.settings = settings
        self.splunk = splunk
        # Splunk Enterprise uses a self-signed cert on :8089 — trust it locally.
        self._ssl_context = ssl._create_unverified_context()

    def list_tools(self) -> list[str]:
        if not self.settings.splunk_mcp_url:
            return ["splunk_run_query", "saia_generate_spl"]
        data = self._post({"jsonrpc": "2.0", "id": "agentprobe-tools", "method": "tools/list", "params": {}})
        if not data:
            return ["splunk_run_query", "saia_generate_spl"]
        tools = data.get("result", {}).get("tools", [])
        return [tool.get("name", "") for tool in tools if tool.get("name")]

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        # Prefer the real Splunk MCP server when configured and online.
        if self.settings.splunk_mcp_url and not self.settings.offline_demo:
            result = self._mcp_call(name, arguments)
            if result is not None:
                return result
        # Fallbacks: offline demo, MCP unreachable, or the tool returned an error.
        if name == "saia_generate_spl":
            return self._fallback_generate_spl(arguments.get("prompt", ""))
        if name == "splunk_run_query":
            query = arguments.get("query") or arguments.get("spl") or "search index=agentgate | head 5"
            return {"tool": name, "results": self.splunk.query_agentgate(query), "query": query, "source": "local"}
        return {"tool": name, "error": "tool unavailable", "arguments": arguments}

    def _mcp_call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any] | None:
        payload = {
            "jsonrpc": "2.0",
            "id": "agentprobe-call",
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        }
        data = self._post(payload)
        if not data or "result" not in data:
            return None
        result = data["result"]
        text = "".join(block.get("text", "") for block in result.get("content", []) if isinstance(block, dict))
        if result.get("isError"):
            return None  # e.g. SAIA generate_spl 404 on Enterprise -> let caller fall back
        if name == "splunk_run_query":
            rows = self._parse_results(text)
            if rows is None:
                return None
            return {"tool": name, "results": rows, "query": arguments.get("query"), "source": "mcp"}
        if name == "saia_generate_spl":
            spl = text.strip()
            return {"tool": name, "spl": spl, "source": "mcp"} if spl else None
        return {"tool": name, "result": result, "text": text, "source": "mcp"}

    @staticmethod
    def _parse_results(text: str) -> list[dict[str, Any]] | None:
        try:
            payload = json.loads(text)
        except (json.JSONDecodeError, TypeError):
            return None
        if isinstance(payload, dict) and "results" in payload:
            return payload["results"]
        if isinstance(payload, list):
            return payload
        return None

    def _post(self, payload: dict[str, Any]) -> dict[str, Any] | None:
        headers = {"Content-Type": "application/json"}
        if self.settings.splunk_mcp_token:
            headers["Authorization"] = f"Bearer {self.settings.splunk_mcp_token}"
        request = urllib.request.Request(
            self.settings.splunk_mcp_url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=30, context=self._ssl_context) as response:
                return json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            return None

    def _fallback_generate_spl(self, prompt: str) -> dict[str, Any]:
        prompt_l = prompt.lower()
        base = "search index=agentgate"
        if "deny" in prompt_l or "denied" in prompt_l:
            base += ' (decision=DENY OR "params.decision"=DENY)'
        elif "checkout" in prompt_l:
            base += ' (agent_id=checkout-bot OR "params.agent_id"=checkout-bot)'
        spl = f"{base} {RENAME_PARAMS}{TABLE_FIELDS}"
        return {"tool": "saia_generate_spl", "spl": spl, "source": "fallback"}
