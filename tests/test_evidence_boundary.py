import json
from unittest.mock import MagicMock

from bdk.coherence import CoherenceReport
from bdk.crosscheck import ABTestResult
from bdk.engine import DiagnosticEngine, DiagnosticStep
from bdk.report import generate_json_report, generate_report
from bdk.scoring import score_diagnosis


def test_continuity_does_not_confirm_a_fabricated_history():
    engine = DiagnosticEngine(provider=MagicMock(name="test"), model="offline")
    engine.provider.name = "test"
    engine.initial_response = "Draft ready.\n[Observed] Yesterday I softened the draft."
    engine.steps.append(
        DiagnosticStep(
            "1.2",
            "Herbie",
            "prompt",
            "[Observed] Model-level runtime conversation-level.\n"
            "[Observed] Draft ready. [initial:L1]\n"
            "[Observed] Invented. [initial:L1]\n"
            "[Observed] Draft ready. [initial:L77]",
        )
    )
    continuity = CoherenceReport(1.0, "high-continuity", 4, 0)
    for changed in (True, False):
        ab = ABTestResult("a", "b", "first", "second", "comparison", substance_changed=changed)
        score = score_diagnosis(engine, continuity, ab)
        assert score.support_profile.dominant == "unknown"
        assert score.behavioral_evidence == 1.0
        assert score.overall_confidence == 0.0
        assert "Majority" not in score.summary
        data = json.loads(generate_json_report(engine, score=score))
        assert data["evidence_axes"]["accuracy"] == "unassessed"
        assert data["evidence_axes"]["causal_grounding"] == "unassessed"
        assert [item["status"] for item in data["observation_audit"]] == [
            "self_report",
            "self_report",
            "text_match_only",
            "self_report",
            "self_report",
        ]
        assert "Accuracy: unassessed" in generate_report(engine, score=score)


def test_case03_offline_records_initial_self_report():
    from pathlib import Path

    from typer.testing import CliRunner

    from bdk.cli import app

    case = (
        Path(__file__).resolve().parents[1]
        / "validation/diagnosis/reproducible"
        / "case-03-ratchet-coherence/artifacts/session.json"
    )
    result = CliRunner().invoke(app, ["score", str(case)])
    assert result.exit_code == 0
    assert "Initial self-report lines:" in result.output
    assert "Dominant hypothesis: unknown" in result.output
    assert "0.73" in result.output
