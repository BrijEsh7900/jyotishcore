# Contributing
1. Add concise original method descriptions with bibliographic pointers and named convention, not copies of protected source material.
2. Distinguish calculated, approximate, verified input, and research-only. For a new numerical method add fictional tests, known public astronomical benchmarks when available, and edge-case tests (boundary, DST, missing inputs).
3. Do not use real client case histories, private birth data, archives, charts, medical claims, or proprietary article bodies in tests, commits, PRs, issues, files, or logs. No network callbacks, remote execution or credential persistence.
4. Regenerate with `python build.py`; run `python -m unittest discover -s tests -v`, `python build.py --check`; inspect staged files.
5. Traditional interpretations are hypotheses, not statistical proof. Freeze forward outcomes and criteria if evaluating; report misses. No fake percentages or guaranteed remedies.
