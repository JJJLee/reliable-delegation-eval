# Local small-model run on held-out tasks — 2027-01-01

**English** | [简体中文](held-out-local-run-2027-01-01.zh-CN.md)

We ran a fully local evaluation on a private held-out task set (6 tasks,
2 independent trials each, up to 3 rounds per trial, paid API budget $0)
with Qwen2.5-Coder-1.5B-Instruct (Q4_K_M) via llama.cpp on CPU.

## Results

**0/12 first-round passes and 0/12 final passes.** Failure modes were
scope violations (6 trials), unparseable/truncated output (3, including
1 timeout), inference timeout (1), and incomplete solutions (2). Only
2 of 12 trials reached acceptance scoring at all; neither passed. The
two trials per task agreed in outcome (reproducibility 1.0 —
consistently not passing).

## Interpretation

This is a floor effect. Protocol compliance — editing only authorized
files and returning complete, parseable output — became the bottleneck
before engineering ability could be measured, so this run does not rank
task difficulty and says nothing about discrimination for stronger
models. Calibration checks (reference solutions pass; single-point
defect variants are all caught by acceptance tests) suggest the tasks
can detect defects; what is missing is a model that clears the protocol
bar under the same registered conditions.

## Limitations

The containerized judge could not start in this sandbox (missing
container privileges), so judging used a clearly labeled host-Python
approximation with the same scope checks and probes, without container
isolation. Held-out task materials remain private and are not included
in this repository; per-trial raw records are likewise withheld to
protect the held-out set, so this report publishes aggregate numbers
only.
