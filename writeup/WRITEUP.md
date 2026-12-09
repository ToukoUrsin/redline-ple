# redline: a checking engineer for agent deliverables

Repo: https://github.com/ToukoUrsin/redline-ple (this commit). Built by AI agents (Claude) run by Touko Ursin.

**redline** is an open-source harness for Physical-Engineering's Last Exam. A worker model drafts the engineering deliverables; the harness opens every file it promised; and a fresh instance of the same model, acting as an independent checking engineer with read-only tools, marks up the work before it is issued. It now ships on Claude Opus 5.5 at reasoning effort **medium**. On the 29 dev tasks, three trials of the submitted commit average **0.531** (trials 0.506 to 0.559) against **0.472** for the organisers' Pi template on the same model, kit and judge (two trials we ran): paired, **+0.060 ± 0.032**, better on 16 tasks and worse on 7. Three findings:

1. **Effort sets the cost; the plateau is between medium and high.** On a 10-task subset, high and medium score the same (+0.011 ± 0.024) at half the cost; low costs half again and loses about 0.08. On all 29 tasks, medium scores +0.025 ± 0.030 against the first submission (high) at 86% of its cost: three long tasks take half of the bill.
2. **On Opus, no single part beats the noise.** Two identical runs differ by 0.12 on 10 tasks. Switching off the review, the gate, the input audit or the practice notes, or all of them, moves the score less than that.
3. **The loss is structural.** Up to 5.8 of the 14.3 points Opus loses go through one all-or-nothing hard gate in the grading of design tasks; memos lose on judgment, not arithmetic.

| Dev set, 29 tasks | Model | Trials | Mean reward | Model cost per task |
|---|---|---|---|---|
| Organisers' Pi template | Claude Opus 5.5 | 2 | 0.472 | $4.35 |
| redline v3, effort high (first submission) | Claude Opus 5.5 | 1 | 0.506 | $37.45 |
| **redline, effort medium (submitted)** | Claude Opus 5.5 | 3 | **0.531** | **$32.36** |
| Organisers' Pi template | Claude Haiku 5.5 | 1 | 0.076 | $0.06 |
| redline, effort medium | Claude Haiku 5.5 | 1 | 0.291 | $1.34 |

## 1. Where the points go (failure analysis)

We read the grader output for each v3 task and gave every lost point one cause (Figure 1; one point = one task's full reward). The dev set has 14 memos graded by an LLM judge against a rubric, 12 design packages graded against constraints, and 3 models graded by scripts.

![Figure 1](fig_per_task.png)
*Figure 1. Redline v3 on Opus 5.5. Left: reward per task (gray), with the lost share colored by cause. Right: lost points summed over the dev set.*

**The hard gate is the largest cause.** A design task scores 0.4·p + 0.6·h·O'. p is the share of requirement items met; h is 1 only if *every* hard check passes on *every* item, else 0; O' rates the design objective. One hard miss removes up to 60% of the task. 10 of the 12 design tasks failed the gate; up to 5.8 of the 14.3 lost points trace to it (an upper bound: O' = 1 where the grader does not report it).

- **Register incomplete (2.2 points).** On frame-extension-method the requirement score was 0.95, but the constraint register left out one clause (formwork must stay until the concrete reaches strength), so the objective was forfeited: 0.37 instead of about 0.77. On mv-conveyance-study the register held one row of the 39 the grader expected.
- **Design fails a hard check (3.6 points).** On roof-deck the agent reported a wind uplift of 74.2 lb/ft² where the grader re-derived 67.9 from the same inputs; on wind-diaphragm-shear two checks failed in all seven load scenarios.

The script-graded routing models lose 2.0 points: any clash scores the model 0. **Memos lose on judgment, not arithmetic:** wrong decisions cost 2.5 points, required points left unstated 1.9, wrong numbers only 0.4. The model releases work "on conditions", escalates settled questions, assumes missing values, or closes items the record keeps open. Three medium trials keep this profile. Against the Pi template on Opus, redline gains 0.14 on memos (0.668 against 0.529) and is 0.04 behind on design packages (0.395 against 0.439), where the hard gate decides (table in §3): the harness fixes judgment on memos, not a missing register row on designs.

## 2. The harness (engineering reasoning)

![Figure 2](fig_architecture.png)
*Figure 2. One task in redline.*

redline is about 700 lines on top of the kit's custom-openai sample agent (bash, file tools, MCP tools, compaction at 150K tokens). Each piece answers a failure we saw in v1:

1. **Brief.** One tool-less call turns the task into a JSON checklist of deliverables (path, format, contents), requirements and actions.
2. **Input audit, in parallel.** A read-only colleague looks for superseding emails, revision notes, footnotes and conflicts; its findings go to the worker and the reviewer.
3. **Worker.** Practice notes in the system prompt say how deliverables are judged (literal paths, cite the governing clause, compute in code) and how an engineer disposes of a record (*decide what the record decides*, *name the gaps*, *nothing is released on conditions*); none names a task, document or value. A worker with missing or stub files is told to write a first version now; a turn spent entirely on hidden reasoning gets "act now".
4. **Self-check, then gate.** The worker re-checks its files against the checklist; then the harness opens every promised file (exists, parses, no placeholders). Up to 3 rounds.
5. **Redline review.** A fresh, read-only instance of the same model recomputes key numbers in code and returns JSON defects with evidence. The worker fixes the real ones and passes the gate again.

New in this version: a per-task spend cap (BUDGET_USD: at 70% the worker is told to finish, at 100% the task ends and the review is skipped) and a switch for the practice notes (NOTES), so every part can be turned off by one environment variable.

**What each part is worth on Opus.** We ran every switch on a fixed 10-task subset (4 memos, 4 design packages, 2 script-graded; one trial each, same kit and judge):

| Opus 5.5, 10 tasks | Effort low | Effort high |
|---|---|---|
| redline, all parts | 0.588 and 0.467 (two trials) | 0.614 |
| without the review | 0.523 | 0.527 |
| without self-check, gate and watch | 0.519 | |
| without the input audit | 0.516 | |
| without the practice notes | 0.537 | 0.504 |
| all parts off (sample agent loop only) | 0.526 | |
| Organisers' Pi template | 0.438 | |

At low effort every variant lands within 0.02 of the two full runs' mean (0.527), including all parts off: the parts cost about 40% more tokens and buy nothing we can measure. At high effort, dropping the review costs 0.087 ± 0.047 and dropping the notes 0.110 ± 0.066: suggestive, but smaller than the 0.12 between two identical low-effort runs. We ship every part because the high-effort hints point the same way and Stage 2 runs at medium, where we did not ablate; this is the weakest claim in the entry. The notes were written from dev failures, so the in-sample worry is real, but removing them does not change the score beyond noise at either effort.

## 3. Does it carry to another model? (cross-model)

Both harnesses on Claude Haiku 5.5, all 29 tasks (local runs; Haiku is not a sponsored model):

| Family (tasks) | Haiku Pi template | Haiku redline | Opus Pi template | Opus redline |
|---|---|---|---|---|
| Memos, rubric-judged (14) | 0.152 | 0.426 | 0.529 | 0.668 |
| Design packages, constraint-graded (12) | 0.006 | 0.207 | 0.439 | 0.395 |
| Models, script-graded (3) | 0.000 | 0.000 | 0.333 | 0.438 |
| **All (29)** | 0.076 | 0.291 | 0.472 | 0.531 |

The harness carries over and matters more on the weaker model: on Haiku, redline beats the Pi template by **+0.215 ± 0.034** (better on 24 tasks, worse on 1); on Opus by +0.060. The Pi template on Haiku stops after a few minutes on most tasks with nothing on disk; stock Haiku did the same in our first submission (0.136, 18 of 20 zeros ended on an announced next step with no tool call). redline's checklist, gate and "act now" reply keep the worker going until its files exist. Both models are Claude: this tests a weaker model, not another vendor.

## 4. Score against compute (efficiency)

![Figure 3](fig_score_vs_cost.png)
*Figure 3. Left: the 10-task subset on Opus 5.5: effort sweep (line), per-task spend caps (purple) and ablations at low effort (green). Right: all 29 tasks, both harnesses on both models.*

Costs use Anthropic list prices per million tokens (Opus 5.5: $4 input, $20 output, $0.20 cache read; Haiku 5.5: $0.10 and $0.50, 5x on prompts above 100K tokens), uncached input at the cache-write rate, so they are upper bounds; judge calls excluded.

- **Effort sweep (subset).** Low 0.527 at $4.44 (mean of two trials), medium 0.603 at $8.75, high 0.614 at $16.73. High beats medium by only +0.011 ± 0.024 (paired). The score plateaus at medium; high doubles the cost for nothing measurable.
- **Spend caps (subset).** A $8 cap at high scores 0.551 at $7.52 (−0.064 ± 0.043 against uncapped); a $6 cap at medium 0.559 at $5.38 (−0.044 ± 0.032). At about the same spend, lowering effort beats cutting tasks short (medium uncapped: 0.603 at $8.75), so the submission ships uncapped at medium.
- **Full set.** Medium costs $32.36 per task against $37.45 for v3 at high, and scores 0.531 against 0.506 (+0.025 ± 0.030). The saving is smaller than on the subset because the cost sits in a long tail: the 3 most expensive tasks take 50% of the spend.
- **Pi template measured.** $4.35 per task: 7.4x cheaper than redline at 0.060 lower score. Neither dominates the other on the dev set: redline buys score with tokens.

## 5. Limits

- **Few trials.** Three trials of the submission and two of the template on 29 tasks; one trial per ablation on 10 tasks. Paired standard errors are given with each difference; the two Pi trials differ by 0.017 and two medium trials by up to 0.053 on the full set.
- **In-sample tuning.** The practice notes and the effort choice were made on the dev set; the 56 hidden tasks will show whether they transfer. The memo judge is also a Claude model.
- **Next:** a register builder that lists every numbered clause before design starts and fails the gate on a missing row, and a deterministic recompute of reported design values: the two causes behind the hard-gate loss.

## Setup and reproduction

submission.yaml declares google-cloud/claude-opus-5-5, reasoning effort medium. The committed artifacts/ were exported by the kit's eval/run.py from the submitted commit; kit check passes. As the rules allow for local dev runs, model calls went through Anthropic's API, not Vertex AI, and the judge was Claude Opus 5.5. The Pi template runs used the organisers' submission template unchanged on the same tasks (its thinking setting "max" is served at "high" by our gateway, as for redline). Per-task rewards, tokens and times for every run here, the analysis scripts and the figures are on the repo's results branch.
