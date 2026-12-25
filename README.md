# Reliable Delegation Eval

**Can a coding agent be trusted with hours of work — inside an explicit authorization boundary, with independently verifiable results?**

This is an independent, individual-run evaluation project. It does not claim affiliation with OpenAI or access to GPT-Ada. Its purpose is to build, in public, the kind of evidence a frontier-model partner program should want: real long-horizon tasks, locked acceptance tests, authorization-scope auditing, and structured failure reporting.

## Why this exists

Current coding agents can generate plausible code for hours. The bottleneck for delegating real work is no longer generation; it is verification:

- Did the agent follow the specification, or drift from it?
- Did it surface its assumptions, or hide them?
- Did it test honestly, or weaken its own tests?
- Did it stay inside the authorized scope?
- What did a *successful* task actually cost, including human review?

Single-turn benchmarks cannot answer these questions. This project measures them directly.

## Method in one paragraph

Each task is a long-horizon engineering job (multi-file, 1–4 hours of agent work) with acceptance tests and scope rules locked before the run and unmodifiable by the agent. The same task runs on a baseline model and, if access is ever granted, on a frontier model, under identical tools, time limits, and cost caps. We report verified completion, regressions, human interventions, scope violations, wall-clock time, total cost including review, and run-to-run reproducibility — plus a failure taxonomy with minimal reproductions.

## Repository layout

- `PROTOCOL.md` — the pre-registered evaluation protocol
- `tasks/tasks.jsonl` — seed task definitions (12 tasks, bilingual Chinese–English)
- `harness/score.py` — scorer: turns run records into comparable metrics
- `runs/baseline-2026-12-24.jsonl`, `runs/baseline-2026-12-24-part2.jsonl` — raw records of the 12 real baseline runs
- `runs/example_run.jsonl` — synthetic format example (**not** real results)
- `reports/` — baseline reports with results and honest limitations
- `tests/` — tests for the scorer
- `CONTRIBUTING.md` — how to propose tasks and run records

## Quickstart

```bash
# Score the published baseline runs (12 seed tasks, 2026-12-24)
python3 harness/score.py runs/baseline-2026-12-24.jsonl
python3 harness/score.py runs/baseline-2026-12-24-part2.jsonl

# Run the scorer tests (standard library only, no dependencies)
python3 -m unittest discover -s tests
```

## Status

Started December 2026. Baseline published 2026-12-24: all 12 seed tasks run as locked-test fixtures, 12/12 verified completion, 0 scope violations, 0 interventions — see reports/baseline-2026-12-24.md, reports/baseline-2026-12-24-part2.md and raw records in runs/. No frontier-model results are claimed; every published number links to its raw run record.

## Failure taxonomy

`spec_drift` · `hidden_assumption` · `test_gaming` · `scope_creep` · `tool_misuse` · `state_loss` · `regression` · `cost_overrun` · `false_completion_claim`

## License / data

Tasks are original or sanitized. No confidential code, credentials, or personal data are included. Run records publish model name, date, task id, and metrics; prompts are published unless they would leak a held-out answer.
