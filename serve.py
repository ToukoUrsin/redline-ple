"""redline: an agent harness for engineering deliverables (PLE competition).

redline drives one model through a task in four phases:

1. brief    one tool-free call turns the task text into a checklist: every
            deliverable (path, format, required content), every stated
            requirement, and every action in the task's own systems.
2. work     the tool-calling loop of the custom-openai reference harness
            (agent_base.py, Apache-2.0, Google LLC), with an engineering
            practice prompt and the checklist attached to the task.
3. gate     when the model says it is done, the harness first asks it to check
            its files against the checklist, then itself opens every
            deliverable in the task container (exists, non-empty, parses as
            its format). A missing or broken file sends the model back to work.
4. redline  a second instance of the same model, with a fresh context and the
            role of an independent checking engineer, inspects the
            deliverables against the task and the checklist and returns
            defects with evidence. The worker fixes the real ones; the gate
            runs again.

Settings (env): BRIEF (1), AUDIT (1), NOTES (1), SELF_CHECK (1), GATE_ROUNDS (3), REVIEW_ROUNDS (1),
REVIEW_MAX_MIN (30), TASK_BUDGET_MIN (0 = the task's own limit), BUDGET_USD (0 = no spend cap), plus the
agent_base settings (REASONING_EFFORT, COMPACT_AT_TOKENS, MAX_OUTPUT_TOKENS).
"""

from __future__ import annotations

import asyncio
import base64
import json
import os
import re
import sys
import time
from typing import Any, Awaitable, Callable

import agent_base as base
import taskbridge

BRIEF = os.environ.get("BRIEF", "1") == "1"
SELF_CHECK = os.environ.get("SELF_CHECK", "1") == "1"
GATE_ROUNDS = int(os.environ.get("GATE_ROUNDS", "3"))
REVIEW_ROUNDS = int(os.environ.get("REVIEW_ROUNDS", "1"))
REVIEW_MAX_MIN = float(os.environ.get("REVIEW_MAX_MIN", "30"))
TASK_BUDGET_MIN = float(os.environ.get("TASK_BUDGET_MIN", "0"))
REVIEW_MIN_LEFT_MIN = 20  # skip the review when less time than this is left
AUDIT = os.environ.get("AUDIT", "1") == "1"  # a parallel read-only input audit, handed to the worker when done
AUDIT_MAX_MIN = float(os.environ.get("AUDIT_MAX_MIN", "25"))
WATCH_FROM = int(os.environ.get("WATCH_FROM", "40"))  # rounds before the deliverable watch starts
WATCH_EVERY = int(os.environ.get("WATCH_EVERY", "15"))
NOTES = os.environ.get("NOTES", "1") == "1"  # engineering practice notes in the worker's system prompt
# Per-task model spend cap in USD at list prices (0 = none). Near the cap the worker is told to finish; past it the
# task ends and the review is skipped. Prices per million tokens: uncached input, cached input, output.
BUDGET_USD = float(os.environ.get("BUDGET_USD", "0"))
PRICE = tuple(float(x) for x in os.environ.get("PRICE_USD_PER_M", "5,0.2,20").split(","))
BUDGET_WARN = 0.7  # share of the budget at which the worker is told to finish
FENCE = chr(96) * 3
THINK_CAP_RETRIES = int(os.environ.get("THINK_CAP_RETRIES", "6"))  # reasoning-only turns cut at the output limit
# Ride out model-endpoint outages (5xx, 429, dropped streams) for up to ~30 min instead of the base's ~4 min:
# a task should not be lost to a gateway blip. The base still stops waiting when the task's time runs out.
base.RETRY_WAITS = tuple(int(x) for x in os.environ.get(
    "RETRY_WAITS", "5,15,30,60,120,180,240,300,300,300,300").split(","))

PRACTICE = """

How engineering deliverables are judged here:
- Automated checks read the exact files, paths, formats, sheet and column names, field names and units the task \
names. Follow every naming and format instruction literally; when the task gives a template, schema or list of \
fields, reproduce it exactly.
- Expert reviewers read your documents and your final answer. They reward: the governing requirement or code clause \
cited for each check; every input traced to the document it came from (file, sheet, page or sheet number); \
calculations with units and the formula used; a clear conclusion or disposition; and conflicts, gaps or superseded \
information in the inputs flagged and resolved explicitly, never silently.
- Read every input that could matter: drawings, schedules, specifications, logs, emails, tracking systems. Decisive \
details hide in appendices, revision notes, footnotes and later messages that supersede earlier ones.
- Compute with code (python3), keep the scripts, and cross-check each key result a second way (hand check, bounds, \
another method). Check that numbers agree across all your files and your final answer.
- Decide what the record decides. When the documents settle a question, give the answer and say that no further \
ruling, waiver or escalation is needed; do not hand a settled question to someone "for confirmation". Refer to a named \
person only what the record cannot settle, and say exactly what is missing.
- Name the gaps: when a value the work needs is not recorded in any input, say so in those words (which file would \
hold it, and that it is absent) and state that the result depending on it cannot be evaluated from the files; do not \
fill it with an assumed value or carry an unchallenged value forward as if it were recorded.
- Dispositions follow the record: when the inputs show a non-conformance, an exceeded limit or an unresolved \
conflict, say so plainly, keep the affected item itself and any work that depends on it on hold until it is resolved, \
name who must be told and whether the required notices were given, and list what must be supplied to close it. Do not \
hedge: a basis that is superseded, unverified or not shown to apply is not used, not even "provisionally" or "unless \
shown otherwise". Nothing is released, accepted or closed on conditions: if nothing qualifies, say plainly that the \
release (or acceptance) list is empty and why. A corrective action covers every result, computed or planned, that \
depends on the defect, and nothing the defect does not touch. A breach of the adopted code, or a product used outside \
its listing, is by itself a reason to refuse or hold (energization, acceptance, occupancy, release), not merely a risk to \
a later approval. State each contractual or code obligation (inspections, notices, approvals) that applies and whether \
it was met.
- Check every component against its listing and the code's permitted uses where it is installed (cable and conductor \
types, enclosure and equipment ratings, materials and coatings, exposure such as sunlight, wet or above-ground use); \
each mismatch is a non-conformance with its own corrective action and owner.
- Give out no figure that the party responsible for it has not confirmed, even labelled "indicative" or "for planning", \
and draw no feasibility conclusion from rough netting or nameplate arithmetic: say which study or confirmation is \
needed, who provides it, and keep the dependent disposition pending.
- Use quantities as measured and round only where a governing document says how; state derived figures (durations, \
lead times, differences, totals) explicitly rather than leaving them to be inferred.
- When the task asks for an action in one of its systems (create a record, send a message, update a status, file a \
document), do it with the task's tools and confirm it took effect; name the responsible party (role or department) in \
the record itself, and file the exact final version of the document you deliver.
- Never end with a deliverable missing or half-written. If something cannot be finished, deliver the best complete \
version and state the limitation inside it.
- Final answer: the files you delivered (full paths), the key numbers and decisions, and how each requirement is met."""

BRIEF_PROMPT = """You turn an engineering task into a checklist for the engineer who will do it. Read the task and \
answer with ONLY a JSON object, no prose:
{"deliverables": [{"path": "<the exact path or name the task gives, as written>", "format": "<docx|xlsx|csv|md|txt|\
pdf|json|zip|ifc|dxf|py|other>", "must_contain": ["<each content item the task requires in this file>"]}],
 "requirements": ["<each explicit requirement, constraint, check, limit or acceptance criterion the task states, one \
per item, in the task's words>"],
 "actions": ["<each action the task requires in its own systems or apps, e.g. create a work package, reply to an \
email, close a case>"],
 "final_answer": ["<what the task says the final answer must state, if anything>"]}
Include everything the task states and nothing it does not."""

REVIEW_SYSTEM = """You are a senior checking engineer. A colleague has just finished the task below, working in a \
Linux container; you are doing the independent check before the work is issued. Your tools act in the same container: \
bash (it starts in {workdir}) and read_file{mcp_note}. Do NOT change, move or delete any deliverable or input file; \
put any scratch work under /tmp/redline-check/.

Find the defects that would make an expert reviewer or an automated checker mark the work down:
- a deliverable missing, empty, unreadable, at the wrong path, in the wrong format, or with wrong names, fields, \
sheets, columns or units;
- a stated requirement, constraint or action not met (check the task's systems too, if it asked for actions there);
- calculation errors: recompute the key numbers yourself from the inputs, with code;
- inputs ignored or misread (later revisions, footnotes, superseding emails), numbers that disagree between files or \
with the final answer, claims without support, a missing conclusion;
- a register, checklist or compliance table that leaves out an applicable numbered clause of the governing documents;
- a question the record settles left open or referred to someone, a missing value filled with an assumption instead of \
being named as absent, or anything released, accepted or closed on conditions.
Report only defects you have evidence for; no style preferences. You have about {minutes} minutes.

When done, answer without calling a tool, with ONLY a JSON object:
{{"verdict": "pass" or "fix", "defects": [{{"severity": "high|medium|low", "where": "<file and section>", \
"problem": "<what is wrong>", "evidence": "<what you checked and found>", "fix": "<what to change>"}}]}}

THE TASK (as given to your colleague):
{instruction}
{checklist}"""

GATE_SCRIPT = r'''
import base64, glob, json, os, re, sys, zipfile
paths = json.loads(base64.b64decode(sys.argv[1]).decode())
wd = sys.argv[2]
out = []
ZIPPED = set()  # entries of the zip deliverables found, so files promised inside a zip are not called missing
MARK = re.compile(r"placeholder|skeleton|\bTBD\b|\bTODO\b|to follow|lorem ipsum|values pending", re.I)
def stub(text):
    """A deliverable that is only a placeholder: little text and a placeholder marker."""
    words = len(re.findall(r"[A-Za-z0-9]+", text))
    return words < 150 and bool(MARK.search(text))
def zip_stubs(z):
    bad = []
    for n in z.namelist()[:200]:
        e = os.path.splitext(n)[1].lower()
        try:
            if e in (".md", ".txt", ".csv"):
                t = z.read(n)[:200000].decode("utf-8", "replace")
            elif e == ".docx":
                import io
                t = re.sub(r"<[^>]+>", " ", zipfile.ZipFile(io.BytesIO(z.read(n))).read("word/document.xml").decode("utf-8", "replace"))
            else:
                continue
        except Exception:
            continue
        if stub(t):
            bad.append(n)
    return bad
def check(p, fmt):
    ext = (fmt or os.path.splitext(p)[1].lstrip('.')).lower()
    size = os.path.getsize(p)
    if size == 0:
        return "empty file"
    try:
        if ext in ("docx", "xlsx", "pptx", "zip"):
            z = zipfile.ZipFile(p)
            bad = z.testzip()
            if bad:
                return "corrupt zip member " + bad
            names = z.namelist()
            need = {"docx": "word/document.xml", "xlsx": "xl/workbook.xml", "pptx": "ppt/presentation.xml"}.get(ext)
            if need and need not in names:
                return "not a valid ." + ext + " (no " + need + ")"
            if ext == "docx":
                t = re.sub(r"<[^>]+>", " ", z.read("word/document.xml").decode("utf-8", "replace"))
                if stub(t):
                    return "PLACEHOLDER: the document is only a stub (%d bytes); write the real content" % size
            if ext == "zip":
                ZIPPED.update(n.rstrip("/") for n in names)
                ZIPPED.update(os.path.basename(n.rstrip("/")) for n in names)
                s = zip_stubs(z)
                if s:
                    return "PLACEHOLDER: %s inside the zip %s only a stub; write the real content" % (", ".join(s), "is" if len(s) == 1 else "are")
                return "ok, %d bytes, %d entries: %s" % (size, len(names), ", ".join(names[:30]))
            return "ok, %d bytes" % size
        if ext == "pdf":
            with open(p, "rb") as f:
                return "ok, %d bytes" % size if f.read(5) == b"%PDF-" else "not a PDF (no %PDF- header)"
        if ext == "json":
            json.load(open(p, encoding="utf-8"))
            return "ok, %d bytes" % size
        if ext == "ifc":
            with open(p, "rb") as f:
                head = f.read(64)
            return "ok, %d bytes" % size if head.startswith(b"ISO-10303-21") else "not an IFC STEP file"
        if ext == "py":
            compile(open(p, encoding="utf-8").read(), p, "exec")
            return "ok, %d bytes, compiles" % size
        if ext in ("md", "txt", "csv") and size < 20000:
            if stub(open(p, encoding="utf-8", errors="replace").read()):
                return "PLACEHOLDER: the file is only a stub (%d bytes); write the real content" % size
        return "ok, %d bytes" % size
    except Exception as e:
        return "cannot be opened as ." + ext + ": " + str(e)[:200]
for item in paths:
    raw, fmt = item.get("path", ""), item.get("format")
    if not raw:
        continue
    alts = []
    if " (or " in raw:  # "report.md (or .pdf / .docx)": the stem with any of the extensions named
        raw, rest = raw.split(" (or ", 1)
        stem = os.path.splitext(raw.strip())[0]
        alts = [stem + e for e in re.findall(r"\.[A-Za-z0-9]+", rest)]
        raw = raw.strip()
    p = raw if raw.startswith("/") else os.path.join(wd, raw)
    hits = sorted(glob.glob(p)) if any(c in p for c in "*?[") else ([p] if os.path.exists(p) else [])
    if not hits and not raw.startswith("/") and not any(c in raw for c in "*?["):
        # the brief may name a path relative to a folder other than the workdir: look for it by its tail
        tail, seen = raw.strip("./"), 0
        for root in [wd, "/filesystem", "/app", "/output", "/outputs", "/workspace", "/root"]:
            if not os.path.isdir(root) or hits:
                continue
            base_depth = root.rstrip("/").count("/")
            for r, ds, fs in os.walk(root):
                seen += 1
                if seen > 5000 or r.count("/") - base_depth >= 4:
                    ds[:] = []
                ds[:] = [d for d in ds if d not in (".git", "node_modules", "__pycache__", ".venv", "site-packages")]
                cand = os.path.join(r, tail)
                if os.path.exists(cand):
                    hits = [cand]
                    break
    for a in alts:
        if hits:
            break
        ap = a if a.startswith("/") else os.path.join(wd, a)
        hits = [ap] if os.path.exists(ap) else []
    if not hits:
        out.append({"path": raw, "status": "MISSING", "alts": [os.path.basename(a) for a in alts]})
        continue
    for h in hits[:50]:
        if os.path.isdir(h):
            files = [os.path.join(r, f) for r, _, fs in os.walk(h) for f in fs]
            out.append({"path": h, "status": ("folder with %d files" % len(files)) if files else "EMPTY folder"})
        else:
            st = check(h, fmt if fmt not in (None, "", "other") else None)
            out.append({"path": h, "status": st if st.startswith("ok") else "BROKEN: " + st})
for o in out:  # promised inside a zip deliverable that exists: the zip holds it
    if o["status"] == "MISSING":
        names = [o["path"].strip("./"), os.path.basename(o["path"])] + o.get("alts", [])
        if any(n in ZIPPED for n in names):
            o["status"] = "ok, inside the zip deliverable"
    o.pop("alts", None)
print(json.dumps(out))
'''

AUDIT_SYSTEM = """You are the document controller on an engineering team. A colleague is starting the task below right now; you audit its inputs in parallel so that nothing in them is missed. Your tools act in the same Linux container: bash (it starts in {workdir}) and read_file{mcp_note}. Do NOT create, change, move or delete any file outside /tmp/redline-audit/.

Open every input the task provides or points to (documents, drawings, spreadsheets, logs, emails, records in the task's systems), including appendices, revision blocks, notes sheets and footnotes. Extract text from docx, xlsx and pdf with code. Then list what an expert checker would expect the deliverable to raise:
- values that disagree between documents, or a test result outside the range a narrative or specification states;
- dates, revisions or document numbers cited in one place that do not match the document itself;
- superseded inputs (an older revision, an email or log entry that changes an earlier instruction);
- obligations the inputs trigger: notices that had to be sent, to whom, and whether the record shows they were; hold points, limits and acceptance criteria that apply;
- information that is missing and must be requested.
Quote exact values and where each came from (file, sheet or page). Report only what you found in the files. You have about {minutes} minutes.

When done, answer without calling a tool, with ONLY a JSON object:
{{"findings": [{{"topic": "<short>", "sources": "<file and location of each side>", "finding": "<what disagrees, is superseded or is required, with the exact values>", "implication": "<what the deliverable must say or do about it>"}}]}}

THE TASK (as given to your colleague):
{instruction}"""

SELF_CHECK_PROMPT = """Before you finish, check your work against the checklist, using the files themselves, not \
memory: open each deliverable and confirm every required item is in it, that its numbers agree with your \
calculations and with each other, and that each required action in the task's systems took effect. Fix anything \
missing or wrong. Then give your final answer."""


def extract_json(text: str) -> Any:
  """Returns the first JSON object found in text, or None."""
  text = text.strip().replace(FENCE + "json", "").replace(FENCE, "")
  start = text.find("{")
  while start != -1:
    depth = 0
    for i in range(start, len(text)):
      if text[i] == "{":
        depth += 1
      elif text[i] == "}":
        depth -= 1
        if depth == 0:
          try:
            return json.loads(text[start:i + 1])
          except ValueError:
            break
    start = text.find("{", start + 1)
  return None


def checklist_text(brief: dict[str, Any] | None) -> str:
  """Renders the brief as a short numbered checklist."""
  if not brief:
    return ""
  lines = ["", "CHECKLIST (extracted from the task by the harness; the task text governs):"]
  for n, d in enumerate(brief.get("deliverables") or [], 1):
    if not isinstance(d, dict):
      continue
    items = "; ".join(str(x) for x in (d.get("must_contain") or [])[:25])
    lines.append(f"D{n}. {d.get('path')} [{d.get('format')}]" + (f": {items}" if items else ""))
  for n, r in enumerate(brief.get("requirements") or [], 1):
    lines.append(f"R{n}. {r}")
  for n, a in enumerate(brief.get("actions") or [], 1):
    lines.append(f"A{n}. {a}")
  for n, f in enumerate(brief.get("final_answer") or [], 1):
    lines.append(f"F{n}. final answer: {f}")
  return "\n".join(lines)


def worker_finish_margin(session: taskbridge.Session) -> float:
  left = session.time_left()
  return base.FINISH_MARGIN_SEC if left is None else min(base.FINISH_MARGIN_SEC, max(left, 0) / 4)


class Worker(base.Agent):
  """The base agent with a deadline of its own and a hook where it stops."""

  def __init__(self, session: taskbridge.Session, deadline: float | None):
    super().__init__(session)
    self.deadline = deadline  # a time.monotonic() value, or None
    self.speaks = True  # whether its answers become the task's final message
    self.thought_out = 0  # turns whose whole output budget went to hidden reasoning
    self.final_ask = ""  # what to ask for when time is up (default: the base summary)

  async def finish(self, why: str) -> str:
    if not self.final_ask:
      return await super().finish(why)
    saved = self.session.final_message
    self.messages.append({"role": "user", "content": why + " " + self.final_ask})
    try:
      text = base.visible((await self.complete(tool_choice="none", head="")).text)
    except Exception:  # pylint: disable=broad-except
      text = ""
    if not self.speaks:
      self.session.final_message = saved
    return text

  def over_budget(self) -> bool:
    spend = getattr(self.session, "redline_spend", None)
    return BUDGET_USD > 0 and spend is not None and spend.spent >= BUDGET_USD

  def minutes_left(self) -> int | None:
    left = self.session.time_left()
    if self.deadline is not None:
      own = self.deadline - time.monotonic()
      left = own if left is None else min(left, own)
    return None if left is None else int(max(left, 0) // 60)

  async def loop(self, on_stop: Callable[[str], Awaitable[str | None]], until: float | None = None,
                 on_turn: Callable[[int], Awaitable[str | None]] | None = None) -> str:
    """The base tool loop; on_stop(text) returns a message to continue with, or None to end;
    on_turn(n) may return a note to append after the n-th round of tool results."""
    nudges, head, turns, think_caps = 0, "", 0, 0
    while True:
      left = self.session.time_left()
      if left is not None and left < self.finish_margin:
        return await self.finish("Time is almost up.")
      if until is not None and time.monotonic() > until:
        return await self.finish("Your time for this step is up.")
      if self.over_budget():
        return await self.finish("The compute budget for this task is spent.")
      try:
        reply = await self.complete(head=head)
      except base.OutOfTime:
        return await self.finish("Time is almost up, and the model is not answering.")
      except base.CutOff:
        return await self.finish("Time is almost up.")
      arguments = [base.parse_arguments(call) for call in reply.calls.values()]
      if reply.text or reply.calls:
        self.messages.append(reply.message())
      text = base.visible(head + reply.text)
      if text and self.speaks:
        self.session.final_message = text
      if not reply.calls:
        if base.visible(reply.text) and reply.finish == "length":
          nudges, head = 0, head + reply.text
          self.messages.append({"role": "user", "content": (
              f"Your reply was cut off at the {self.max_output}-token output limit. Continue where it stopped,"
              " and put long content in files with write_file rather than in a reply.")})
          continue
        if not base.visible(reply.text) and reply.finish == "length" and think_caps < THINK_CAP_RETRIES:
          # the whole output budget went to hidden reasoning: nothing was said or done.
          # Not an empty turn; ask for action in smaller steps.
          think_caps += 1
          self.thought_out += 1
          self.messages.append({"role": "user", "content": (
              f"Your reasoning used the whole {self.max_output}-token output limit before you acted, so nothing"
              " was written or run. Do not work the whole problem out in your head: act now with a tool call."
              " Write a first working version of the deliverable (or a script that builds it) and refine it in"
              " small steps, checking each with the tools.")})
          continue
        if base.visible(reply.text) or nudges >= 2:
          final = text or self.session.final_message
          more = await on_stop(final)
          if more is None:
            return final
          nudges, head = 0, ""
          self.messages.append({"role": "user", "content": more})
          continue
        nudges += 1
        self.messages.append({"role": "user", "content": (
            "Continue the task; when it is done, answer with your summary of the deliverables.")})
        continue
      nudges, head = 0, ""
      for call, args in zip(reply.calls.values(), arguments):
        result = await self.run_tool(call["name"], args) if isinstance(args, dict) else args
        if reply.finish == "length" and isinstance(args, str):
          result += f" Your reply hit the {self.max_output}-token output limit; write large files in parts."
        self.messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
      minutes = self.minutes_left()
      if until is not None:
        step = int(max(until - time.monotonic(), 0) // 60)
        minutes = step if minutes is None else min(minutes, step)
      if minutes is not None:
        self.messages[-1]["content"] += f"\n[{minutes} minutes left]"
      turns += 1
      if on_turn is not None:
        note = await on_turn(turns)
        if note:
          self.messages[-1]["content"] += "\n" + note
      if self.prompt_tokens > self.compact_at():
        await self.compact()


class Redline:
  """One task: brief, work, gate, independent check, fix."""

  def __init__(self, session: taskbridge.Session):
    self.session = session
    self.start = time.monotonic()
    left = session.time_left()
    budget = TASK_BUDGET_MIN * 60 if TASK_BUDGET_MIN > 0 else None
    if left is not None and budget is not None:
      budget = min(budget, left)
    self.deadline = None if budget is None else self.start + budget
    self.spent = 0.0  # model spend so far at list prices (USD), from the usage the agents report
    self.budget_warned = False
    report = session.usage

    async def usage(model: str, input_tokens: int = 0, output_tokens: int = 0, cache_read_tokens: int = 0) -> None:
      self.spent += (max(input_tokens - cache_read_tokens, 0) * PRICE[0] + cache_read_tokens * PRICE[1]
                     + output_tokens * PRICE[2]) / 1e6
      await report(model, input_tokens, output_tokens, cache_read_tokens)
    session.usage = usage
    session.redline_spend = self  # read by Worker.over_budget
    self.brief: dict[str, Any] | None = None
    self.gates = 0
    self.self_checked = False
    self.stats: dict[str, Any] = {"brief": False, "self_check": 0, "gate_fail": 0, "review": []}
    self.findings: list[dict[str, Any]] = []
    self.audit_task: asyncio.Task | None = None
    self.audit_given = False

  async def log(self, kind: str, data: Any) -> None:
    await self.session.log("redline " + kind + " " + json.dumps(data)[:20000])

  def left(self) -> float | None:
    vals = [v for v in (self.session.time_left(),
                        None if self.deadline is None else self.deadline - time.monotonic()) if v is not None]
    return min(vals) if vals else None

  async def make_brief(self) -> None:
    probe = base.Agent(self.session)
    probe.messages = [{"role": "system", "content": BRIEF_PROMPT},
                      {"role": "user", "content": self.session.instruction}]
    try:
      reply = await probe.complete(tool_choice="none")
      self.brief = extract_json(base.visible(reply.text))
    except Exception as exc:  # the brief is an aid; it never stops the task
      await self.log("brief_error", str(exc)[:500])
      self.brief = None
    if self.brief is not None and not isinstance(self.brief, dict):
      self.brief = None
    self.stats["brief"] = self.brief is not None
    await self.log("brief", self.brief)

  async def gate(self) -> list[dict[str, Any]]:
    """Opens each deliverable in the container; returns the problems found."""
    items = [d for d in (self.brief or {}).get("deliverables") or [] if isinstance(d, dict) and d.get("path")]
    if not items:
      return []
    arg = base64.b64encode(json.dumps(items).encode()).decode()
    script = base64.b64encode(GATE_SCRIPT.encode()).decode()
    cmd = (f"echo {script} | base64 -d > /tmp/redline_gate.py && "
           f"(python3 /tmp/redline_gate.py {arg} {self.session.workdir} || python /tmp/redline_gate.py {arg} "
           f"{self.session.workdir})")
    try:
      res = await self.session.exec(cmd, 120)
      out = json.loads((res.get("output") or "").strip().splitlines()[-1])
    except Exception as exc:
      await self.log("gate_error", str(exc)[:500])
      return []
    await self.log("gate", out)
    return [o for o in out if not str(o.get("status", "")).startswith(("ok", "folder"))]

  def audit_note(self) -> str | None:
    """The input audit's findings, once, as soon as they are ready."""
    if self.audit_given or self.audit_task is None or not self.audit_task.done():
      return None
    self.audit_given = True
    if not self.findings:
      return None
    return ("[harness: a colleague audited the task's inputs in parallel. Verify each finding against the files; "
            "for each one that holds, make sure your deliverables raise it and handle it:\n" + self.findings_text() + "]")

  async def on_turn(self, turns: int) -> str | None:
    """Hands over the input audit when ready; every WATCH_EVERY rounds after the first WATCH_FROM, checks that
    the deliverables exist."""
    note = self.audit_note()
    if note:
      return note
    if BUDGET_USD > 0 and not self.budget_warned and self.spent >= BUDGET_WARN * BUDGET_USD:
      self.budget_warned = True
      self.stats["budget_warn"] = turns
      return (f"[harness: {int(100 * self.spent / BUDGET_USD)}% of this task's compute budget is spent. Write or"
              " finish every deliverable now with the results you have, check the files once, then give your final"
              " answer. Start no new analyses.]")
    if turns < WATCH_FROM or turns % WATCH_EVERY or not self.brief:
      return None
    problems = [p for p in await self.gate() if p.get("status") in ("MISSING", "EMPTY folder", "BROKEN: empty file")
                or "PLACEHOLDER" in str(p.get("status"))]
    if not problems:
      return None
    self.stats["watch_nudge"] = self.stats.get("watch_nudge", 0) + 1
    paths = "; ".join(f"{p['path']} ({p['status']})" for p in problems)
    return (f"[harness: after {turns} rounds of tool calls, these deliverables are missing or only stubs: {paths}. Only"
            " files on disk are graded. Write a real first version of each now, with the results you have so far,"
            " then keep improving it in place.]")

  async def on_stop(self, final: str) -> str | None:
    if self.audit_task is not None and not self.audit_given:
      left = self.left()
      try:  # wait for the audit (it is time-boxed) rather than finish without it
        await asyncio.wait_for(asyncio.shield(self.audit_task), None if left is None else max(left / 4, 1))
      except (asyncio.TimeoutError, Exception):
        pass
      note = self.audit_note()
      if note:
        return note + "\nThen give your final answer."
    if SELF_CHECK and not self.self_checked and self.brief:
      self.self_checked = True
      self.stats["self_check"] += 1
      return SELF_CHECK_PROMPT
    if self.gates < GATE_ROUNDS:
      problems = await self.gate()
      if problems:
        self.gates += 1
        self.stats["gate_fail"] += 1
        lines = "\n".join(f"- {p['path']}: {p['status']}" for p in problems)
        return ("The harness opened your deliverables and found these problems:\n" + lines +
                "\nIf a path differs from the task's wording only because the task allows it, say so; otherwise"
                " create or repair the files at the paths the task requires, then give your final answer.")
    return None

  async def reader(self, system: str, minutes: float, **fmt: Any) -> Worker:
    """A read-only colleague (bash, read_file and the task's tools for looking) with its own time box."""
    rev = Worker(self.session, self.deadline)
    rev.speaks = False
    rev.tools = [t for t in base.TOOLS if t["function"]["name"] in ("bash", "read_file")]
    mcp_note = ""
    if self.session.mcp_servers:
      mcp = await rev.connect_mcp()
      mcp_note = " plus the task's own tools (use them only to look, never to change anything)" + mcp
      rev.tools = [t for t in rev.tools if t["function"]["name"] not in ("write_file", "edit_file")]
    rev.finish_margin = worker_finish_margin(self.session)
    rev.messages = [{"role": "system", "content": system.format(
        workdir=self.session.workdir, mcp_note=mcp_note, minutes=int(minutes),
        instruction=self.session.instruction, **fmt)}]
    return rev

  async def audit(self) -> None:
    left = self.left()
    minutes = AUDIT_MAX_MIN if left is None else min(AUDIT_MAX_MIN, left / 60 * 0.15)
    if minutes < 5:
      return
    try:
      aud = await self.reader(AUDIT_SYSTEM, minutes)
      aud.final_ask = "Stop now and answer with ONLY the JSON object of the findings so far."
      aud.messages.append({"role": "user", "content": "Audit the inputs now."})

      async def done(_: str) -> str | None:
        return None
      text = await aud.loop(done, until=time.monotonic() + minutes * 60)
    except Exception as exc:
      await self.log("audit_error", str(exc)[:500])
      return
    found = extract_json(text or "")
    if isinstance(found, dict) and isinstance(found.get("findings"), list):
      self.findings = [f for f in found["findings"] if isinstance(f, dict)][:40]
    self.stats["audit"] = len(self.findings)
    await self.log("audit", self.findings)

  def findings_text(self) -> str:
    return "\n".join(f"- {f.get('topic')}: {f.get('finding')} [{f.get('sources')}] -> {f.get('implication')}"
                     for f in self.findings)

  async def review(self, worker_final: str) -> dict[str, Any] | None:
    left = self.left()
    minutes = REVIEW_MAX_MIN if left is None else min(REVIEW_MAX_MIN, left / 60 * 0.35)
    if minutes < 5 or (left is not None and left / 60 < REVIEW_MIN_LEFT_MIN):
      return None
    if BUDGET_USD > 0 and self.spent >= BUDGET_WARN * BUDGET_USD:
      return None
    rev = await self.reader(REVIEW_SYSTEM, minutes, checklist=checklist_text(self.brief))
    rev.final_ask = "Stop checking now and answer with ONLY the JSON object of the defects you have found."
    audit = ""
    if self.findings:
      audit = ("\n\nAn input audit before the work found these points; check that each one that holds is raised and"
               " handled in the deliverables:\n" + self.findings_text())
    rev.messages.append({"role": "user", "content": "Your colleague's final answer:\n\n" + (worker_final or "(none)") +
                         audit + "\n\nCheck the work now."})
    saved = self.session.final_message
    until = time.monotonic() + minutes * 60

    async def done(_: str) -> str | None:
      return None
    try:
      text = await rev.loop(done, until=until)
    except Exception as exc:
      await self.log("review_error", str(exc)[:500])
      text = ""
    self.session.final_message = saved  # the reviewer never speaks for the work
    verdict = extract_json(text or "")
    if not isinstance(verdict, dict):
      verdict = {"verdict": "unparsed", "raw": (text or "")[:4000]}
    await self.log("review", verdict)
    return verdict

  async def run(self) -> str:
    if BRIEF:
      await self.make_brief()
    if AUDIT:
      self.audit_task = asyncio.create_task(self.audit())
    worker = Worker(self.session, self.deadline)
    mcp = await worker.connect_mcp()
    worker.finish_margin = worker_finish_margin(self.session)
    minutes = worker.minutes_left()
    worker.messages = [
        {"role": "system", "content": base.SYSTEM.format(
            workdir=self.session.workdir, mcp=mcp,
            minutes=minutes if minutes is not None else "unlimited") + (PRACTICE if NOTES else "")},
        {"role": "user", "content": self.session.instruction + "\n" + checklist_text(self.brief)},
    ]
    final = await worker.loop(self.on_stop, until=self.deadline, on_turn=self.on_turn)
    for _ in range(REVIEW_ROUNDS):
      verdict = await self.review(final)
      if not verdict:
        break
      defects = [d for d in verdict.get("defects") or [] if isinstance(d, dict)]
      self.stats["review"].append({"verdict": verdict.get("verdict"), "defects": len(defects),
                                   "high": sum(1 for d in defects if d.get("severity") == "high")})
      if verdict.get("verdict") == "pass" or not defects:
        break
      left = self.left()
      if left is not None and left < 300:
        break
      self.gates = 0
      worker.messages.append({"role": "user", "content": (
          "An independent checking engineer reviewed your deliverables and reported these defects:\n" +
          json.dumps(defects, indent=1)[:30000] +
          "\n\nVerify each one against the files and inputs. Fix every defect that is real; for any you are sure"
          " is wrong, leave the work as it is. Then re-open the changed files to confirm, and give your final"
          " answer (it replaces your previous one, so make it complete).")})
      final = await worker.loop(self.on_stop, until=self.deadline)
    self.stats["thought_out"] = worker.thought_out
    self.stats["usd"] = round(self.spent, 3)
    if not (final or "").strip():
      final = await worker.finish("Your work time is over.")
    await self.log("stats", self.stats)
    return final


async def solve(session: taskbridge.Session) -> str:
  print(f"redline: workdir {session.workdir}, model {base.MODEL}, {len(session.mcp_servers)} MCP server(s)",
        file=sys.stderr)
  return await Redline(session).run()


if __name__ == "__main__":
  taskbridge.run(solve)
