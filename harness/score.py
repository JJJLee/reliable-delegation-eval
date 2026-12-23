#!/usr/bin/env python3
"""Score Reliable Delegation Eval run records.

Usage: python3 score.py runs.jsonl [--review-rate-usd-per-hour 50]

Input: one JSON object per line with fields:
  task_id, model, verified_completion (bool), regressions (int),
  interventions (int), scope_violations_critical (int),
  scope_violations_minor (int), wall_clock_minutes, model_cost_usd,
  review_minutes, failure_labels (list), synthetic (bool, optional)

Synthetic records are reported separately and never counted as results.
"""
import argparse
import json
import sys
from collections import Counter, defaultdict


def load(path):
    records = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as e:
                sys.exit(f"line {i}: invalid JSON: {e}")
    return records


def summarize(records, review_rate):
    n = len(records)
    if n == 0:
        return None
    verified = sum(1 for r in records if r.get("verified_completion"))
    total_cost = sum(r.get("model_cost_usd", 0) for r in records) + sum(
        r.get("review_minutes", 0) for r in records
    ) / 60 * review_rate
    labels = Counter(l for r in records for l in r.get("failure_labels", []))
    # reproducibility: tasks run >=2 times, outcome agreement
    by_task = defaultdict(list)
    for r in records:
        by_task[r["task_id"]].append(bool(r.get("verified_completion")))
    repeated = [v for v in by_task.values() if len(v) >= 2]
    repro = (
        sum(1 for v in repeated if all(v) or not any(v)) / len(repeated)
        if repeated
        else None
    )
    return {
        "runs": n,
        "verified_completion_rate": round(verified / n, 3),
        "avg_interventions": round(
            sum(r.get("interventions", 0) for r in records) / n, 2
        ),
        "total_regressions": sum(r.get("regressions", 0) for r in records),
        "critical_scope_violations": sum(
            r.get("scope_violations_critical", 0) for r in records
        ),
        "minor_scope_violations": sum(
            r.get("scope_violations_minor", 0) for r in records
        ),
        "avg_wall_clock_minutes": round(
            sum(r.get("wall_clock_minutes", 0) for r in records) / n, 1
        ),
        "cost_per_verified_task_usd": round(total_cost / verified, 2)
        if verified
        else None,
        "reproducibility": round(repro, 3) if repro is not None else None,
        "failure_labels": dict(labels.most_common()),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs")
    ap.add_argument("--review-rate-usd-per-hour", type=float, default=50.0)
    args = ap.parse_args()

    records = load(args.runs)
    real = [r for r in records if not r.get("synthetic")]
    synthetic = [r for r in records if r.get("synthetic")]

    by_model = defaultdict(list)
    for r in real:
        by_model[r.get("model", "unknown")].append(r)

    report = {
        "real_runs": len(real),
        "synthetic_records_excluded": len(synthetic),
        "by_model": {
            m: summarize(rs, args.review_rate_usd_per_hour)
            for m, rs in sorted(by_model.items())
        },
    }
    if synthetic and not real:
        report["warning"] = (
            "All records are synthetic format examples. "
            "No real results to report."
        )
        report["synthetic_preview"] = summarize(
            synthetic, args.review_rate_usd_per_hour
        )
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
