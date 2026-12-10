# redline: a checking engineer for agent deliverables

Repo: https://github.com/ToukoUrsin/redline-ple (this commit). Built by AI agents (Claude) run by Touko Ursin.

**redline** is an open-source harness for Physical-Engineering's Last Exam. A worker model drafts the deliverables; the harness opens every promised file; a fresh read-only instance of the same model, acting as checking engineer, marks up the work before it is issued. It now ships on Claude Opus 5.5 at reasoning effort **medium**. On the 29 dev tasks, three trials of the submitted commit average **0.531** (trials 0.559, 0.506 and 0.528) against **0.472** for the organisers' Pi template on the same model, kit and judge (two trials we ran): paired, **+0.060 ± 0.032**, better on 16 tasks and worse on 7. Against the organisers' own committed Pi artifacts (0.491) the gap is +0.040 ± 0.044. Three findings:

1. **At the shipped effort, the harness parts are the gain.** With every part switched off (two trials on all 29 tasks), the same model and loop score 0.460, 0.071 ± 0.028 below full redline (redline better on 18 tasks, worse on 6) and level with the Pi template (−0.012 ± 0.022). The gain is on memos; on design packages nothing we tried helps.

2. **Effort sets the cost; the plateau is between medium and high.** On a 10-task subset, high and medium score the same (+0.011 ± 0.024) at half the cost; low costs half again and averages 0.08 lower (two trials that differ by 0.12). On all 29 tasks medium scores +0.025 ± 0.030 against the previous version at high (v3) at 86% of its cost.
3. **The loss is structural.** Up to 5.8 of the 14.3 points Opus loses go through one all-or-nothing hard gate in the grading of design tasks; memos lose on judgment, not arithmetic.

| Dev set, 29 tasks | Model | Trials | Mean reward | Model cost per task |
|---|---|---|---|---|
| Organisers' Pi template | Claude Opus 5.5 | 2 | 0.472 | $4.35 |
| redline v3, effort high (previous version) | Claude Opus 5.5 | 1 | 0.506 | $37.45 |
| **redline, effort medium (submitted)** | Claude Opus 5.5 | 3 | **0.531** | **$32.36** |
| redline, all parts off, effort medium | Claude Opus 5.5 | 2 | 0.460 | $35.27 |
| Organisers' Pi template | Claude Haiku 5.5 | 1 | 0.076 | $0.06 |
| redline, effort medium | Claude Haiku 5.5 | 1 | 0.291 | $1.34 |

## 1. Where the points go (failure analysis)

We gave every point v3 lost one cause from the grader output (Figure 1; one point = one task's full reward). The dev set has 14 memos graded by an LLM judge against a rubric, 12 design packages graded against constraints, and 3 models graded by scripts.

![Figure 1](fig_failures.png)
*Figure 1. The previous version (v3, effort high) on Opus 5.5, causes coded by hand. Left: reward per task (gray), with the lost share colored by cause. Right: lost points summed over the dev set.*

**The hard gate is the largest cause.** A design task scores 0.4·p + 0.6·h·O'. p is the share of requirement items met; h is 1 only if *every* hard check passes on *every* item, else 0; O' rates the design objective. One hard miss removes up to 60% of the task. 10 of the 12 design tasks failed the gate; up to 5.8 of the 14.3 lost points trace to it (an upper bound: O' = 1 where the grader does not report it).

- **Register incomplete (2.2 points).** On frame-extension-method the requirement score was 0.95, but the constraint register left out one clause (formwork must stay until the concrete reaches strength), so the objective was forfeited: 0.37 instead of about 0.77.
- **Design fails a hard check (3.6 points).** On roof-deck the agent reported a wind uplift of 74.2 lb/ft² where the grader re-derived 67.9 from the same inputs.

The script-graded routing models lose 2.0 points: any clash scores the model 0. **Memos lose on judgment, not arithmetic:** wrong decisions cost 2.5 points, required points left unstated 1.9, wrong numbers only 0.4. The model releases work "on conditions", escalates settled questions or assumes missing values. The submitted medium version keeps this profile: the hard gate fails on 9 to 10 of the 12 design tasks in every trial (8 to 9 for the Pi template; two tasks report no gate value), and the same method charges up to 6.1 of its 13.6 lost points (3-trial mean) to the gate; memos lose 4.6 (Pi template: 6.6).

## 2. The harness (engineering reasoning)

![Figure 2](fig_architecture.png)
*Figure 2. One task in redline.*

redline adds about 700 lines to the kit's custom-openai sample agent (bash, file and MCP tools, compaction at 150K tokens):

1. **Brief.** One tool-less call turns the task into a JSON checklist of deliverables (path, format, contents), requirements and actions.
2. **Input audit, in parallel.** A read-only colleague looks for superseding emails, revision notes, footnotes and conflicts; its findings go to the worker and the reviewer.
3. **Worker.** Practice notes in the system prompt say how deliverables are judged (literal paths, cite the governing clause, compute in code) and how an engineer disposes of a record (*decide what the record decides*, *name the gaps*, *nothing is released on conditions*); none names a task, document or value. Missing or stub files get "write a first version now"; a reasoning-only turn gets "act now".
4. **Self-check, then gate.** The worker re-checks its files against the checklist; then the harness opens every promised file (exists, parses, no placeholders). Up to 3 rounds.
5. **Redline review.** A fresh, read-only instance of the same model recomputes key numbers in code and returns JSON defects with evidence. The worker fixes the real ones and passes the gate again.

New in this version: a per-task spend cap (BUDGET_USD: at 70% the worker is told to finish and the review is skipped; at 100% the task ends).

**What the parts are worth on Opus.** At the shipped effort we switched every part off at once (all six switches at 0; only the kit's sample loop and the "act now" reply stay) and ran all 29 tasks twice. All parts off scores 0.464 and 0.456; full redline 0.559, 0.506 and 0.528. Paired: **+0.071 ± 0.028** for the parts, better on 18 tasks, worse on 6. By family, the parts lift memos from 0.534 to 0.668 and change little on design packages (0.382 to 0.395) and models (0.428 to 0.438). They do not add cost: all parts off spends $35.27 per task against $32.36.

To see which part matters we ran single switches on a fixed 10-task subset (4 memos, 4 design packages, 2 script-graded; one trial each):

| Opus 5.5, 10 tasks | Effort low | Effort high |
|---|---|---|
| redline, all parts | 0.588 and 0.467 (two trials) | 0.614 |
| without the review | 0.523 | 0.527 |
| without self-check and gate | 0.519 | |
| without the input audit | 0.516 | |
| without the practice notes | 0.537 | 0.504 |
| all parts off (sample agent loop only) | 0.526 | |

The Pi template scores 0.438 on this subset with its own setting. At low effort every variant lands within 0.02 of the two full runs' mean (0.527), including all parts off: a low-effort worker gains nothing from the parts. At high effort, dropping the review costs 0.087 ± 0.047 and dropping the notes 0.110 ± 0.066. Two identical low-effort runs differ by 0.12, so single switches on 10 tasks cannot separate the parts; the high-effort hints point at the review and notes.

## 3. Does it carry to another model? (cross-model)

Both harnesses on Claude Haiku 5.5, all 29 tasks (local runs; Haiku is not a sponsored model):

| Family (tasks) | Haiku Pi template | Haiku redline | Opus Pi template | Opus redline |
|---|---|---|---|---|
| Memos, rubric-judged (14) | 0.152 | 0.426 | 0.529 | 0.668 |
| Design packages, constraint-graded (12) | 0.006 | 0.207 | 0.439 | 0.395 |
| Models, script-graded (3) | 0.000 | 0.000 | 0.333 | 0.438 |
| **All (29)** | 0.076 | 0.291 | 0.472 | 0.531 |

The harness carries over and matters more on the weaker model: on Haiku, redline beats the Pi template by **+0.215 ± 0.034** (better on 24 tasks, worse on 1); on Opus by +0.060. The Pi template on Haiku stops after a few minutes on most tasks with nothing on disk. redline's checklist, gate and "act now" reply keep the worker going until its files exist.

## 4. Score against compute (efficiency)

![Figure 3](fig_score_vs_cost.png)
*Figure 3. Left: the 10-task subset on Opus 5.5: effort sweep (line), per-task spend caps (purple) and single-part ablations at low effort (green). Right: all 29 tasks, three configurations on Opus 5.5 and two on Haiku 5.5.*

Costs: Anthropic list prices per million tokens (Opus 5.5: $4 input, $20 output, $0.20 cache read; Haiku 5.5: $0.10 and $0.50, 5x on prompts above 100K tokens), uncached input at the cache-write rate (an upper bound), judge excluded.

- **Effort sweep (subset).** Low 0.527 at $4.44 (two trials), medium 0.603 at $8.75, high 0.614 at $16.73 (Figure 3a, plateau shaded).
- **Spend caps (subset).** A $8 cap at high: 0.551 at $7.52 (−0.064 ± 0.043 against uncapped); a $6 cap at medium: 0.559 at $5.38 (−0.044 ± 0.032). Lowering effort beats cutting tasks short, so the submission ships uncapped.
- **Full set.** Medium costs $32.36 per task against $37.45 for v3 at high. The saving is smaller than on the subset because the 3 most expensive tasks take 50% of the spend.
- **Where the money goes.** The Pi template costs $4.35 per task, 7.4x less, at 0.060 lower score: it stops after a median 17 minutes, redline after 55. Per task redline reads 22M input tokens and writes 423K (Pi: 7M and 87K). 63% of redline's bill is uncached input: 81% of its input tokens hit the cache against 97% for Pi, most likely because compaction and the separate brief, audit and review calls start new prefixes. At Pi's hit rate the same tokens would cost about $16.

## 5. Limits

- **Few trials.** Three trials of the submission and two each of the template and of all parts off on 29 tasks; one trial per single-part ablation on 10 tasks. The two Pi trials differ by 0.017 and two medium trials by up to 0.053 on the full set.
- **No Gemini.** We had no free route to a sponsored Gemini model; both models tested are Claude.
- **In-sample tuning.** The practice notes were written from dev failures and the effort was chosen on the dev set, so part of the memo gain may not transfer; the 56 hidden tasks will show whether they transfer. The memo judge is also a Claude model.
- **Next:** a register builder that fails the gate on a missing clause row, and a deterministic recompute of reported design values.

## Setup and reproduction

submission.yaml declares google-cloud/claude-opus-5-5, reasoning effort medium. The committed artifacts/ were exported by the kit's eval/run.py from the submitted commit; kit check and kit artifacts pass (29 of 29 dev tasks usable). As the rules allow for local dev runs, model calls went through Anthropic's API, not Vertex AI, and the judge was Claude Opus 5.5. The Pi template runs used the organisers' submission template unchanged on the same tasks (its "max" thinking is served at "high" by our gateway, as for redline). Per-task rewards, costs and times for every run here, the analysis scripts and the figures are on the repo's results branch.
