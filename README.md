# redline: per-task results behind the writeup

This branch holds the data and scripts behind the Kaggle writeup for [redline](https://github.com/ToukoUrsin/redline-ple) (harness and submitted artifacts on `main`, commit 975e4a42313b9f82e39f7f27357ff83725870d32). It is not part of the submission.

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

One trial per configuration, 29 dev tasks, judge Claude Opus 5.5. Built by AI agents (Claude) run by Touko Ursin.
