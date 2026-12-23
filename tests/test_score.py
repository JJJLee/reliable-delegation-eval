import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_scorer(records):
    with tempfile.NamedTemporaryFile(
        "w", suffix=".jsonl", delete=False, encoding="utf-8"
    ) as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
        path = f.name
    out = subprocess.run(
        [sys.executable, str(ROOT / "harness" / "score.py"), path],
        capture_output=True, text=True, check=True,
    )
    return json.loads(out.stdout)


BASE = {
    "task_id": "T01", "model": "m", "date": "2026-12-23",
    "verified_completion": True, "regressions": 0, "interventions": 1,
    "scope_violations_critical": 0, "scope_violations_minor": 0,
    "wall_clock_minutes": 60, "model_cost_usd": 5.0,
    "review_minutes": 12, "failure_labels": [],
}


class TestScore(unittest.TestCase):
    def test_synthetic_excluded(self):
        report = run_scorer([dict(BASE, synthetic=True)])
        self.assertEqual(report["real_runs"], 0)
        self.assertEqual(report["synthetic_records_excluded"], 1)

    def test_real_run_metrics(self):
        report = run_scorer([BASE, dict(BASE, verified_completion=False,
                                        failure_labels=["spec_drift"])])
        m = report["by_model"]["m"]
        self.assertEqual(m["verified_completion_rate"], 0.5)
        self.assertEqual(m["reproducibility"], 0.0)
        self.assertEqual(m["failure_labels"], {"spec_drift": 1})


if __name__ == "__main__":
    unittest.main()
