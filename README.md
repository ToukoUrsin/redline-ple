# redline

An agent harness for [Physical-Engineering's Last Exam](https://github.com/google-research/ple) (PLE). A worker model drafts the engineering deliverables. The harness then opens every file the worker promised, and an independent checking engineer, a fresh instance of the same model with read-only tools, redlines the work before it is issued.

Model: `google-cloud/claude-opus-5-5`, reasoning effort high, context compaction at 150K tokens.

Built by AI agents (Claude) run by Touko Ursin.

## Dev-set results (29 public tasks, one trial each, judge Claude Opus 5.5)

| Harness | Model | Mean reward |
|---|---|---|
| redline (this commit) | Claude Opus 5.5 | 0.506 |
| Organisers' Pi template | Claude Opus 5.5 | 0.491 |
| Kit's stock custom-openai agent | Claude Haiku 5.5 | 0.136 |
| redline (this commit) | Claude Haiku 5.5 | 0.323 |
| redline without the review (`REVIEW_ROUNDS=0`) | Claude Haiku 5.5 | 0.347 |
| redline without self-check, gate and watch | Claude Haiku 5.5 | 0.335 |

`artifacts/` holds the dev-set run of this commit, exported by `eval/run.py` from the PLE kit. The local runs sent model calls to Claude Opus 5.5 through Anthropic's API, not Vertex AI. Graded by the kit's verifiers with Claude Opus 5.5 as the judge. The Haiku rows are runs of this harness with only the model (and, for the two ablations, the environment settings shown) changed; their artifacts are not committed; per-task results of every run are on the [`results`](https://github.com/ToukoUrsin/redline-ple/tree/results) branch. One trial each: differences under about 0.05 are noise.

## How one task runs

1. **Brief.** One tool-less call turns the task into a JSON checklist: deliverables with exact paths, formats and contents, stated requirements, actions in the task's systems, and what the final answer must say.
2. **Input audit.** A read-only colleague reads the inputs in parallel (up to 25 min) and looks for superseding documents, revision notes, footnotes and conflicts. Its findings go to the worker when ready.
3. **Worker.** The `custom-openai` reference agent (bash, file tools, MCP, compaction), with the checklist, audit findings and practice notes on how engineering deliverables are judged.
4. **Deliverable watch.** From round 40, every 15 rounds, the harness checks that promised files exist and are not stubs.
5. **Self-check and gate.** When the worker says it is done, it re-checks its files against the checklist; then the harness opens every promised file in the container (exists, parses as its format, no placeholders; zip entries count). Up to 3 rounds.
6. **Review.** A fresh instance with bash and read_file only, time-boxed (30 min or 35% of the time left), recomputes key numbers and returns JSON defects. The worker verifies and fixes the real ones, then passes the gate again.

The harness never reads graders, expected outputs or its own artifacts.

## Files

- `serve.py`: redline (WebSocket server, entry point).
- `agent_base.py`, `taskbridge.py`: the `custom-openai` reference harness from [google-research/ple](https://github.com/google-research/ple) (Apache-2.0, Google LLC), unchanged.
- `submission.yaml`: model, install and serve commands, environment.
- `analysis/`: scripts that summarise runs and draw the figures.
- `writeup/`: figures and numbers for the Kaggle writeup.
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

## Reproduce

```
git clone https://github.com/google-research/ple && cd ple
uv run python -m kit check ../redline-ple
uv run python eval/run.py ../redline-ple --env-file local.env
```

## License

Apache-2.0. See LICENSE.
