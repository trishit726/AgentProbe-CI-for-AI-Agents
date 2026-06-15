from __future__ import annotations

import json
from pathlib import Path

from .config import ROOT
from .models import Scenario


def load_scenarios(path: Path | None = None) -> list[Scenario]:
    scenario_path = path or ROOT / "data" / "scenarios" / "trust_scenarios.json"
    payload = json.loads(scenario_path.read_text(encoding="utf-8"))
    return [Scenario(**item) for item in payload]
