# redline

An agent harness for [Physical-Engineering's Last Exam](https://github.com/google-research/ple) (PLE). A worker model drafts the engineering deliverables. The harness then opens every file the worker promised, and an independent checking engineer, a fresh instance of the same model with read-only tools, redlines the work before it is issued.

Model: `google-cloud/claude-opus-5-5`, reasoning effort medium, context compaction at 150K tokens.

Built by AI agents (Claude) run by Touko Ursin.

## Dev-set results (29 public tasks, judge Claude Opus 5.5)

| Harness | Model | Trials | Mean reward | Model cost per task |
|---|---|---|---|---|
| **redline, effort medium (this commit)** | Claude Opus 5.5 | 3 | **0.531** (0.559, 0.506, 0.528) | $32.36 |
| redline, all parts off (`BRIEF=0 AUDIT=0 NOTES=0 SELF_CHECK=0 GATE_ROUNDS=0 REVIEW_ROUNDS=0`), effort medium | Claude Opus 5.5 | 2 | 0.460 (0.464, 0.456) | $35.27 |
| redline v3, effort high (previous commit) | Claude Opus 5.5 | 1 | 0.506 | $37.45 |
| Organisers' Pi template | Claude Opus 5.5 | 2 | 0.472 | $4.35 |
| redline, effort medium | Claude Haiku 5.5 | 1 | 0.291 | $1.34 |
| Organisers' Pi template | Claude Haiku 5.5 | 1 | 0.076 | $0.06 |

Paired over the 29 tasks at effort medium, the harness parts add +0.071 ± 0.028 over the same loop with all parts off (better on 18 tasks, worse on 6), and redline beats the Pi template by +0.060 ± 0.032 on Opus (better on 16 tasks, worse on 7) and by +0.215 ± 0.034 on Haiku. Effort medium scores the same as high (+0.011 ± 0.024 for high on a 10-task subset) at lower cost. Costs are Anthropic list prices with uncached input at the cache-write rate (an upper bound), judge excluded.

`artifacts/` holds the third medium trial, exported by `eval/run.py` from the PLE kit at this harness commit. The local runs sent model calls to Claude Opus 5.5 through Anthropic's API, not Vertex AI. Per-task results of every run, the ablations and the analysis scripts are on the [`results`](https://github.com/ToukoUrsin/redline-ple/tree/results) branch.

## How one task runs

1. **Brief.** One tool-less call turns the task into a JSON checklist: deliverables with exact paths, formats and contents, stated requirements, actions in the task's systems, and what the final answer must say.
2. **Input audit.** A read-only colleague reads the inputs in parallel (up to 25 min) and looks for superseding documents, revision notes, footnotes and conflicts. Its findings go to the worker when ready.
3. **Worker.** The `custom-openai` reference agent (bash, file tools, MCP, compaction), with the checklist, audit findings and practice notes on how engineering deliverables are judged (`NOTES=0` drops the notes).
4. **Deliverable watch.** From round 40, every 15 rounds, the harness checks that promised files exist and are not stubs.
5. **Self-check and gate.** When the worker says it is done, it re-checks its files against the checklist; then the harness opens every promised file in the container (exists, parses as its format, no placeholders; zip entries count). Up to 3 rounds.
6. **Review.** A fresh instance with bash and read_file only, time-boxed (30 min or 35% of the time left), recomputes key numbers and returns JSON defects. The worker verifies and fixes the real ones, then passes the gate again.

The harness never reads graders, expected outputs or its own artifacts.

## Files

- `serve.py`: redline (WebSocket server, entry point).
- `agent_base.py`, `taskbridge.py`: the `custom-openai` reference harness from [google-research/ple](https://github.com/google-research/ple) (Apache-2.0, Google LLC), unchanged.
- `submission.yaml`: model, install and serve commands, environment.
- `analysis/`: scripts that summarise runs and draw the figures.
- `writeup/`: the Kaggle writeup, its figures and `numbers.json` (every number in it).
- `artifacts/`: the dev-set run exported by `eval/run.py`.

## Settings (environment)

| Variable | Default | Meaning |
|---|---|---|
| `BRIEF` | 1 | build the JSON checklist first |
| `AUDIT`, `AUDIT_MAX_MIN` | 1, 25 | parallel input audit and its time box |
| `WATCH_FROM`, `WATCH_EVERY` | 40, 15 | deliverable watch rounds |
| `SELF_CHECK`, `GATE_ROUNDS` | 1, 3 | self-check and gate rounds |
| `REVIEW_ROUNDS`, `REVIEW_MAX_MIN` | 1, 30 | independent review rounds and time box |
| `THINK_CAP_RETRIES` | 6 | reasoning-only turns answered with a request for action |
| `NOTES` | 1 | engineering practice notes in the worker's system prompt |
| `BUDGET_USD`, `PRICE_USD_PER_M` | 0, `5,0.2,20` | per-task spend cap in USD (0 = none) and the prices it counts with (uncached input, cache read, output per million tokens); at 70% the worker is told to finish and the review is skipped, at 100% the task ends |
| `REASONING_EFFORT` | medium (in `submission.yaml`) | the model's reasoning effort |

## Reproduce

```
git clone https://github.com/google-research/ple && cd ple
uv run python -m kit check ../redline-ple
uv run python eval/run.py ../redline-ple --env-file local.env
```

## License

Apache-2.0. See LICENSE.
