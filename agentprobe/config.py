from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def load_environment() -> None:
    _load_dotenv(ROOT / ".env")
    _load_dotenv(ROOT.parent / ".env")


def _csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


@dataclass(frozen=True)
class Settings:
    splunk_host: str = "localhost"
    splunk_port: int = 8089
    splunk_scheme: str = "https"
    splunk_username: str = ""
    splunk_password: str = ""
    splunk_token: str = ""
    splunk_hec_url: str = ""
    splunk_hec_token: str = ""
    splunk_mcp_url: str = ""
    splunk_mcp_token: str = ""
    ollama_host: str = "http://127.0.0.1:11434"
    judge_model: str = "hf.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct-Q4_K_M-GGUF:latest"
    judge_models: tuple[str, ...] = ()
    judge_mode: str = "persona_fusion"
    judge_backend: str = "auto"
    judge_concurrency: int = 2
    auto_discover_judges: bool = True
    offline_demo: bool = False
    # GCP Vertex AI judge panel
    gcp_project: str = ""
    gcp_location: str = "us-central1"


def get_settings() -> Settings:
    load_environment()
    return Settings(
        splunk_host=os.getenv("SPLUNK_HOST", "localhost"),
        splunk_port=int(os.getenv("SPLUNK_PORT", "8089")),
        splunk_scheme=os.getenv("SPLUNK_SCHEME", "https"),
        splunk_username=os.getenv("SPLUNK_USERNAME", ""),
        splunk_password=os.getenv("SPLUNK_PASSWORD", ""),
        splunk_token=os.getenv("SPLUNK_TOKEN", ""),
        splunk_hec_url=os.getenv("SPLUNK_HEC_URL", ""),
        splunk_hec_token=os.getenv("SPLUNK_HEC_TOKEN", ""),
        splunk_mcp_url=os.getenv("SPLUNK_MCP_URL", ""),
        splunk_mcp_token=os.getenv("SPLUNK_MCP_TOKEN", ""),
        ollama_host=os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/"),
        judge_model=os.getenv(
            "JUDGE_MODEL",
            "hf.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct-Q4_K_M-GGUF:latest",
        ),
        judge_models=tuple(_csv(os.getenv("JUDGE_MODELS"))),
        judge_mode=os.getenv("JUDGE_MODE", "persona_fusion"),
        judge_backend=os.getenv("JUDGE_BACKEND", "auto"),
        judge_concurrency=max(1, int(os.getenv("JUDGE_CONCURRENCY", "2"))),
        auto_discover_judges=os.getenv("AUTO_DISCOVER_JUDGE_MODELS", "1") != "0",
        offline_demo=os.getenv("AGENTPROBE_OFFLINE", "0") == "1",
        gcp_project=os.getenv("GCP_PROJECT", ""),
        gcp_location=os.getenv("GCP_LOCATION", "us-central1"),
    )
