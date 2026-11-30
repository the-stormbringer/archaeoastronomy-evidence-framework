# Bounded agent sessions and serial review

This workflow governs fresh agent sessions. Repository evidence carries continuity; chat memory and worker confidence do not. The owner and coordinating agent in the originating project session review **one pull request at a time**. Workers do not merge, approve their own work, or close scientific gates on their own authority.

## Authority and pickup

1. Read root `AGENTS.md`, this workflow, `PROJECT_STATE.json`, and `PROJECT_PLAN.md`. Use `COMPLETION_PLAN.md` for phase/step criteria, `work_packages/WORK_QUEUE.json` for existing task prerequisites, and the assigned package/protocol for execution detail. Read the applicable acceptance rules and latest relevant audit before proposing closure.
2. Inspect branch, base revision, working-tree changes and existing PRs/handoffs. Never overwrite another session's changes. Use an isolated worktree where sessions overlap. Start a `codex/<task-id>-<short-description>` branch from the coordinator-designated base; do not work directly on main. If remote access is unavailable, state that the base is unverified rather than claiming it is current.
3. Take the explicitly assigned task. If instructed to choose, propose the next dependency-ready packet to the coordinator; do not launch several unrelated tasks. A package may contain several actions that produce one reviewable deliverable.
4. Check whether the task is already delivered, in review or blocked. An open PR owns its task until disposition. Read its handoff before continuing. Do not duplicate experiments or treat a branch's proposed acceptance as merged authority.
5. Instantiate the [session record template](templates/SESSION_RECORD.md) under `docs/sessions/<task-id>-<date>-<short-name>.md`. Record scope, baseline, prerequisites, input versions, expected outputs, acceptance criteria and stop conditions **before** substantive execution. Planning a packet does not advance its scientific status.
6. Verify required source access and inherited evidence. A public clone includes contextual records, not all primary publications. Missing PDFs, extraction failures and unavailable survey data are limitations, never negative evidence. Follow source access policy; do not copy restricted texts into Git.

Conflicting instructions, stale evidence hashes or unmet prerequisites must be resolved before dependent work. Preserve unaffected progress. The current state, not a historical handoff or static example prompt, determines what is next.

## Execute one bounded packet

- Keep changes within the assigned scope. Record newly found problems as follow-up items; fix a necessary prerequisite only within the authorized packet, otherwise return a concrete scope decision.
- Record input hashes, revision, settings and execution commands before interpreting results. Preserve negative, failed, inconclusive and uncomputable outcomes.
- Changes to locked methods after exposure require an explicit amendment and post-exposure label. Never silently replace the frozen baseline, widen tolerances or choose favorable source alternatives.
- Put scratch notes, delegate packets and raw transcripts under ignored `agent_artifacts/`; generated runs under ignored `runs/`. Promote only inspectable, rights-cleared evidence. Durable records must not depend solely on ignored local paths or expiring CI artifacts.
- A session record is an evidence-backed handoff, not scientific acceptance. Workers may propose claim dispositions and acceptance receipts, but must label them proposals and keep canonical accepted statuses unchanged until coordinator review. Do not place provisional receipts in locations where validators would treat them as accepted records.
- Use bounded mechanical delegation only where authorized; record what was checked independently. No complex planning or scientific acceptance is delegated to leaf workers.
- Stop at the deliverable, a true blocker, a scope/permission boundary or an explicit pause. Do not start the next package merely because time remains.

## Validation and handoff

Run repository checks for every change. Run relevant tests for code/schema changes and the full numerical runner for scientific code, inputs, numerical contracts or execution infrastructure. Documentation-only changes need link/state/record checks; do not describe an unrun suite as passing. Check public artifacts for credentials, personal material, restricted full text and accidental generated files.

Complete the session record with exact changed paths, results, checks and their exit status, evidence hashes/receipts, unresolved objections and the next executable action. Distinguish observed results from interpretations. For interruption, include the last completed operation, live processes/workers and whether they were stopped, partial output locations, and safe resume instructions. Stop owned workers when pausing; do not kill unrelated work.

Commit a coherent packet on its task branch. If authorized to push/open a PR, create a **draft PR** using the repository template; otherwise return the local branch/commit and prepared PR text. Existing authorization to publish this repository does not automatically authorize every future worker to publish to other destinations. Never force-push shared branches, merge, delete another branch or rewrite accepted history.

The final session reply should contain task ID, branch/commit, PR link if any, deliverable paths, exact validation outcome, blockers and next action. Avoid saying “complete” without specifying whether implementation, review or scientific acceptance is meant.

## One-at-a-time pull-request review

1. Workers hand off a draft PR and stop. Other authorized packets may be prepared independently, but their PRs wait; no concurrent review or dependent acceptance is assumed.
2. The coordinator selects one PR and records its base and reviewed head SHA. The owner and coordinator both review that same revision in the originating project session. Automated checks and worker self-review do not replace either review.
3. Coordinator review checks scope, source evidence, method fidelity, numerical effects, provenance, rights, acceptance criteria and the strongest alternative explanation. It also checks that the handoff suffices for a fresh session. Record concrete findings and disposition; do not rely only on the PR summary.
4. Classify findings as blocking or follow-up with reasons. Required fixes stay in the same PR. Any new commit invalidates approval of the prior head for affected content; review the new diff and rerun affected checks. Acceptance records must bind the final evidence, not an earlier version.
5. Before merge, require explicit owner approval of the reviewed head, coordinator acceptance, resolved blockers, required checks, and synchronization with the current base. Any merge authorization must be explicit; silence is not approval. A stale/conflicting base requires reconciliation and revalidation. A task author must not invent an external reviewer identity.
6. After an authorized merge, verify the resulting main revision and CI outcome. Update canonical state/queue only for scientifically accepted work with valid receipts and closed dependencies; a documentation PR can merge without advancing science. Include these proposed state updates in the reviewed PR where feasible. Record the merge/disposition and only then select the next PR for review.

Review dispositions: changes requested; accepted for merge; merged; deferred; rejected. These describe PR handling, not experiment outcomes. Scientific receipts and external-attestation requirements remain governed by `ACCEPTANCE_CRITERIA.md`.

These are repository process rules, not a claim that GitHub branch protection has been configured. Do not describe merges as technically prevented unless the remote settings were verified. If this coordinating chat becomes unavailable, hand off review authority explicitly with the owner; a worker cannot silently replace it.

## Minimal assignment prompt

> Read AGENTS.md and docs/AGENT_WORKFLOW.md. Execute only [task ID] against the designated base, following its prerequisites and criteria. Work on a task branch, keep a durable session record, and return a draft PR if authorized. Do not merge or advance accepted scientific status. Stop after handoff or at a genuine blocker. The owner and coordinating agent review PRs one at a time in the originating session.

## Minimal review prompt

> Review PR [number] at head [SHA] against its task criteria and original evidence. Independently verify critical claims and inspect the diff and checks. Report blocking findings, limitations and a disposition. Do not merge or review another PR until this review has a recorded outcome and the owner has participated.
