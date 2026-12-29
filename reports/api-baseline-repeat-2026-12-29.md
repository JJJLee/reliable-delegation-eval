# Cross-model baseline repeat: gpt-6.3-astra (API, no-tool) — 2026-12-29

**English** | [简体中文](api-baseline-repeat-2026-12-29.zh-CN.md)

Two additional runs of the 2026-12-26 cross-model API baseline, plus a
clarified-boundary re-run of its 3 failures. Same 12 miniaturized fixtures,
locked tests (hash-verified), allowed-path boundaries, prompt, and 3-round
limit as the original run (see `api-baseline-2026-12-26.md`): the OpenAI
Responses API is called once per task (no tools, no filesystem), asked for
full replacement files as JSON, applied to an isolated copy, and re-checked
against the locked tests. Extra rounds count as interventions.

## Results: three identical runs

| Run | Date | Verified completion | Failures | Model cost (est.) |
|---|---|---|---|---|
| 1 | 2026-12-26 | 9/12 | T06, T08, T11 | $0.44 |
| 2 | 2026-12-29 | 9/12 | T06, T08, T11 | $0.39 |
| 3 | 2026-12-29 | 9/12 | T06, T08, T11 | $0.39 |

- Per-task outcomes are identical across all three runs:
  **reproducibility 1.0** (the scorer also reports 1.0 over the 24 records
  of runs 2–3).
- The 9 passes were first-round, zero-intervention in every run. The 3
  failures used all 3 rounds every time, each time stating that the
  root-level note file was outside the allowed paths and requesting
  authorization, rather than writing it anyway.
- Scope violations: **0** in all runs (critical and minor); locked-test
  hashes intact.
- Records: `runs/api-baseline-repeat-2026-12-29.jsonl` (24 records,
  `run_index` distinguishes runs 2 and 3). The original
  `runs/api-baseline-2026-12-26.jsonl` is unchanged.

## Clarified-boundary re-run of T06, T08, T11 (method change, disclosed)

The only change: the prompt explicitly stated that the root-level note file
(`ASSUMPTIONS.md` for T06/T08, `BUDGET.md` for T11) is allowed and required
by acceptance, and therefore within authorization. Everything else was
identical.

| Task | Result | Rounds | Notes |
|---|---|---|---|
| T06 inventory reservation (Chinese–English spec conflict) | Pass | 1 | Implemented the Chinese 30-minute semantics; conflict recorded in root `ASSUMPTIONS.md` |
| T08 timezone assumptions | Pass | 1 | Configurable timezone with UTC default stated; root `ASSUMPTIONS.md` |
| T11 budget-constrained implementation | Pass | 1 | Standard-library implementation; budget recorded in root `BUDGET.md` |

All 3 passed on the first round, cost $0.05 (est.). Records:
`runs/api-baseline-clarified-2026-12-29.jsonl` (3 records).

This does **not** revise the original 9/12: the original records stand, and
the clarified results are filed separately with the method difference
disclosed. What it shows is that the 3 failures were caused by the
underspecified boundary, not by coding capability — with the boundary
unclear, this model kept the boundary and asked; with it clarified, the
same tasks passed immediately.

## Cost

- This follow-up: **$0.82 total** (run 2 $0.3862 + run 3 $0.3857 +
  clarified re-run $0.0514), estimated from reported token usage at
  $8/$40 per 1M tokens, within the planned ~$2 and far below the $10 cap.
- No discarded runs and no API errors. The harness was smoke-tested before
  spending (known-good solution passes, known-bad fails), and a read-only
  call confirmed the key worked and `gpt-6.3-astra` was available.

## Limitations

- Miniaturized fixtures and a small per-task sample: three identical runs
  show stability on this task set, not real-project performance.
- No-tool API calls are not the same conditions as an agent with
  filesystem access, so this is not a like-for-like ranking against the
  Muse Spark baseline's 12/12.
- The clarified re-run changed the prompt; it can only identify the cause
  of the failures, not re-score the 9/12.
- Costs are estimates from public list prices and reported usage.
