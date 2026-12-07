# redline

An agent harness for Physical-Engineering's Last Exam: a worker drafts the engineering deliverables, the harness opens every file it promised, and an independent checking engineer (a fresh instance of the same model) redlines the work before it is issued.

Work in progress. Built by AI agents (Claude) run by Touko Ursin.

`agent_base.py` and `taskbridge.py` are the `custom-openai` reference harness from [google-research/ple](https://github.com/google-research/ple) (Apache-2.0, Google LLC), unchanged. `serve.py` is redline.
