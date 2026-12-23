# Contributing

Thanks for helping measure whether coding agents can be trusted with long-horizon work.

## Propose a task
Open an issue with: category, specification summary, allowed paths, forbidden
actions, how acceptance is locked and verified, time and cost caps. Tasks must
be original or sanitized — no confidential code, credentials, or personal data.

## Submit a run record
Run records are JSONL, one object per line, following `runs/example_run.jsonl`.
Real runs must set `"synthetic": false` (or omit the field) and include model
name, date, task id, and all metrics in PROTOCOL.md. Never mix synthetic
examples with real results. Negative results are welcome and valuable.

## Code changes
Keep the scorer dependency-free (Python standard library only) and add a test
in `tests/` for any behavior change.
