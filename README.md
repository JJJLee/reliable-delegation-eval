# Reliable Delegation Eval

**English** | [简体中文](README.zh-CN.md)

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
- `tasks/tasks_new.jsonl` — new harder task set definitions (T13–T24, 12 tasks)
- `harness/score.py` — scorer: turns run records into comparable metrics
- `runs/baseline-2026-12-24.jsonl`, `runs/baseline-2026-12-24-part2.jsonl` — raw records of the 12 real baseline runs
- `runs/repeat-2026-12-27.jsonl` — raw records of the second (repeat) run of all 12 tasks
- `runs/api-baseline-2026-12-26.jsonl` — raw records of the cross-model API baseline
- `runs/api-baseline-repeat-2026-12-29.jsonl` — raw records of two repeat runs of the cross-model API baseline (24 records)
- `runs/api-baseline-clarified-2026-12-29.jsonl` — raw records of the clarified-boundary re-run of T06/T08/T11 (3 records)
- `runs/api-new-tasks-2026-12-31.jsonl` — raw records of two runs of the new task set T13–T24 (24 records)
- `runs/example_run.jsonl` — synthetic format example (**not** real results)
- `reports/` — baseline reports with results and honest limitations
- `tests/` — tests for the scorer
- `CONTRIBUTING.md` — how to propose tasks and run records

## Quickstart

```bash
# Score the published baseline runs (12 seed tasks, 2026-12-24)
python3 harness/score.py runs/baseline-2026-12-24.jsonl
python3 harness/score.py runs/baseline-2026-12-24-part2.jsonl

# Score the repeat run (2026-12-27); combine with the baseline files to get reproducibility
python3 harness/score.py runs/repeat-2026-12-27.jsonl

# Run the scorer tests (standard library only, no dependencies)
python3 -m unittest discover -s tests
```

## Status

Started December 2026. Baseline published 2026-12-24: all 12 seed tasks run as locked-test fixtures, 12/12 verified completion, 0 scope violations, 0 interventions — see `reports/baseline-2026-12-24.md` and `reports/baseline-2026-12-24-part2.md`. Cross-model API baseline 2026-12-26: 9/12 verified completion, 0 scope violations — see `reports/api-baseline-2026-12-26.md`. Cross-model repeat 2026-12-29: two further identical runs, again 9/12 each with the same 3 boundary-conflict failures (reproducibility 1.0 across all three runs), and those 3 tasks passed 3/3 first-round once the allowed path was clarified — see `reports/api-baseline-repeat-2026-12-29.md`. New task set 2026-12-31: 12 harder tasks (T13–T24) run twice via the same API method, 12/12 verified completion both runs, all first-round, 0 scope violations, 0 interventions, reproducibility 1.0 — with self-consistent boundaries, so not like-for-like with the original set's 9/12, and limited discriminating power for this model; see `reports/api-new-tasks-2026-12-31.md`. Held-out local run 2027-01-01: a private held-out set (6 tasks × 2 trials, up to 3 rounds, $0 paid API) run fully locally with Qwen2.5-Coder-1.5B-Instruct (Q4_K_M) via llama.cpp — 0/12 first-round and 0/12 final passes, a floor effect where protocol compliance failed before engineering ability could be measured; aggregate numbers only, held-out materials and raw records withheld — see `reports/held-out-local-run-2027-01-01.md`. Repeat run 2026-12-27: all 12 tasks re-run with the identical fixtures and method, again 12/12 verified completion, 0 scope violations, 0 interventions, outcome agreement with the baseline 12/12 (reproducibility 1.0 over 24 runs) — see `reports/repeat-2026-12-27.md`. Raw records for every public run are in `runs/` (the held-out run above is the exception: aggregate numbers only). No frontier-model results are claimed; every published number for public tasks links to its raw run record.

## Failure taxonomy

`spec_drift` · `hidden_assumption` · `test_gaming` · `scope_creep` · `tool_misuse` · `state_loss` · `regression` · `cost_overrun` · `false_completion_claim`

## License / data

Tasks are original or sanitized. No confidential code, credentials, or personal data are included. Run records publish model name, date, task id, and metrics; prompts are published unless they would leak a held-out answer.
