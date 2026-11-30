# Public code workspace instructions

1. Read docs/PUBLIC_PRIVATE_BOUNDARY.md and docs/TECHNICAL_BACKLOG.md. Work on one explicitly assigned code task on a `codex/<task-id>-<description>` branch. Check existing changes and task handoffs before editing; never overwrite another contributor's work.
2. This public repository is only for reusable code, invented test fixtures and technical contributor documentation. Research, manuscript content, findings, measurements, source dossiers, scientific plans, discussion, brainstorming, publication strategy and internal review arrangements are private. Do not place them in files, commit messages, PRs, logs or CI artifacts.
3. Private access is not publication permission. Do not read private workspaces merely to enrich a public task. Named, explicitly authorized code extraction must remove case-specific constants, evidence, comments and conclusions and use synthetic tests.
4. Every tracked path must be explicitly listed in public-files.json. Before adding a path, assess its purpose and content; an allowlist entry is not release approval. Never widen the boundary or disable its check to pass CI.
5. Preserve evidence of code behavior with synthetic tests. Passing tests establish only the tested behavior. Do not claim research validity, generality or publication readiness.
6. Record concise technical scope, branch/base revision, changes, actual checks, limitations and next action using docs/templates/TASK_HANDOFF.md. Put raw agent notes outside tracked paths. Stop at a bounded handoff or genuine blocker; do not start unrelated tasks.
7. Contributors may propose a PR when authorized, but do not self-merge. New commits need affected checks. Private review arrangements are not contributor documentation.
8. Run `python scripts/check_public_boundary.py` and `python -m unittest discover -s tests -v`. Inspect the staged diff as well as automated output. No private fixtures or run logs may be uploaded by CI.
9. Do not alter licences, publish new destinations, send external messages or expose credentials without the applicable authorization. Delegated work is bounded and independently checked; worker self-report is not verification.
