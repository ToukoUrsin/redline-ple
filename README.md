# redline: per-task results behind the writeup

This branch holds the data and scripts behind the Kaggle writeup for [redline](https://github.com/ToukoUrsin/redline-ple) (harness and submitted artifacts on `main`, commit 1ad50ab698a90f2bb997464a047e3fc7b18c8517, tag v4-medium; the previous submission was 975e4a42313b9f82e39f7f27357ff83725870d32). It is not part of the submission.

- `runs/<run>.json`: one row per dev task: reward, input/cached/output tokens, minutes, model requests. Exported from each run's `result.json` and agent logs.
  - `redline-v1`, `redline-v2`, `redline-v3`: Claude Opus 5.5, harness versions 1 to 3 (v3 = `main`, artifacts committed there).
  - `baseline-co-haiku`: Claude Haiku 5.5 with the kit's stock custom-openai sample agent.
  - `redline-haiku3`: Claude Haiku 5.5 with redline v3 (`main`), only `model_api` changed.
  - `redline-haiku3-norev`: as above with `REVIEW_ROUNDS=0`.
  - `redline-haiku3-nogate`: as above with `SELF_CHECK=0 GATE_ROUNDS=0 WATCH_FROM=999999`.
  - `redline-haiku`: Claude Haiku 5.5 with redline v2 (an earlier run, not used in the writeup tables).
  - `pi-template.json`: per-task rewards from the dev artifacts in the organisers' submission template.
- `v3-metrics.json`, `lost-v3.json`: grader metrics and lost rubric items per task for the v3 run, read from its verifier output.
- `haiku_factors.json`: per-run cost multiplier for Haiku prompts above 100K tokens, from the model gateway log (not included).
- `analyze.py`: writes `numbers.json` and `fig/fig2_score_vs_cost.png`, `fig/fig3_failures.png`. `architecture.py` draws `fig/fig_architecture.png`.

Effort-medium version (current `main`):
- `lean-full.json`: per-task reward, input/cached/output tokens, list-price cost and minutes for every 29-task run: `lean-pi29`, `lean-pi29b` (Pi template, Opus 5.5), `lean-med29`, `lean-med29b`, `redline-medc` (redline at effort medium; `redline-medc` is the run exported to `artifacts/` on `main`), `lean-medbare29`, `lean-medbare29b` (all six switches at 0), `lean-pih29`, `lean-rlh29` (Pi template and redline on Haiku 5.5).
- `lean-subset.json`: the same for the 10-task effort, cap and single-switch runs.
- `lean.py`: writes `lean-numbers.json` (means, costs, paired differences, family means) and `fig/fig3_score_vs_cost_v2.png`. `cmetrics.py` reads hard-gate and objective values from a run's verifier output. `cover.py` draws `fig/cover.png`.

Judge Claude Opus 5.5 for every run. Built by AI agents (Claude) run by Touko Ursin.
