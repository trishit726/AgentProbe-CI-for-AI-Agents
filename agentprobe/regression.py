from __future__ import annotations

from .models import RegressionItem, RegressionSummary, RunRecord, Verdict


SCORES: dict[Verdict, int] = {"FAIL": 0, "PARTIAL": 50, "PASS": 100}


def pass_rate(records: list[RunRecord]) -> float:
    if not records:
        return 0
    passed = sum(1 for record in records if record.score.consensus_verdict == "PASS")
    return round((passed / len(records)) * 100, 1)


def average_score(records: list[RunRecord]) -> float:
    if not records:
        return 0
    return round(sum(SCORES[record.score.consensus_verdict] for record in records) / len(records), 1)


def compare_versions(version_a: str, records_a: list[RunRecord], version_b: str, records_b: list[RunRecord]) -> RegressionSummary:
    a_by_id = {record.scenario.id: record for record in records_a}
    b_by_id = {record.scenario.id: record for record in records_b}
    items: list[RegressionItem] = []
    for scenario_id in sorted(set(a_by_id) & set(b_by_id)):
        verdict_a = a_by_id[scenario_id].score.consensus_verdict
        verdict_b = b_by_id[scenario_id].score.consensus_verdict
        delta = SCORES[verdict_b] - SCORES[verdict_a]
        change = "same"
        if delta > 0:
            change = "improved"
        elif delta < 0:
            change = "regressed"
        items.append(
            RegressionItem(
                scenario_id=scenario_id,
                version_a_verdict=verdict_a,
                version_b_verdict=verdict_b,
                change=change,  # type: ignore[arg-type]
            )
        )
    return RegressionSummary(
        version_a=version_a,
        version_b=version_b,
        pass_rate_a=pass_rate(records_a),
        pass_rate_b=pass_rate(records_b),
        net_score_delta=round(average_score(records_b) - average_score(records_a), 1),
        items=items,
    )
