# Bounded agent sessions and contribution handoff

This workflow governs fresh agent sessions. Repository evidence carries continuity; chat memory and worker confidence do not. Workers do not merge, approve their own work, or close scientific gates on their own authority.

## Authority and pickup

1. Read root `AGENTS.md`, this workflow, `PROJECT_STATE.json`, and `PROJECT_PLAN.md`. Use `COMPLETION_PLAN.md` for phase/step criteria, `work_packages/WORK_QUEUE.json` for existing task prerequisites, and the assigned package/protocol for execution detail. Read the applicable acceptance rules and latest relevant audit before proposing closure.
2. Inspect branch, base revision, working-tree changes and existing PRs/handoffs. Never overwrite another session's changes. Use an isolated worktree where sessions overlap. Start a `codex/<task-id>-<short-description>` branch from the designated base; do not work directly on main. If remote access is unavailable, state that the base is unverified rather than claiming it is current.
3. Take the explicitly assigned task. If instructed to choose, propose the next dependency-ready packet to the maintainer; do not launch several unrelated tasks. A package may contain several actions that produce one reviewable deliverable.
4. Check whether the task is already delivered, in review or blocked. An open PR owns its task until disposition. Read its handoff before continuing. Do not duplicate experiments or treat a branch's proposed acceptance as merged authority.
5. Instantiate the [session record template](templates/SESSION_RECORD.md) under `docs/sessions/<task-id>-<date>-<short-name>.md`. Record scope, baseline, prerequisites, input versions, expected outputs, acceptance criteria and stop conditions **before** substantive execution. Planning a packet does not advance its scientific status.
6. Verify required source access and inherited evidence. A public clone includes contextual records, not all primary publications. Missing PDFs, extraction failures and unavailable survey data are limitations, never negative evidence. Follow source access policy; do not copy restricted texts into Git.

Conflicting instructions, stale evidence hashes or unmet prerequisites must be resolved before dependent work. Preserve unaffected progress. The current state, not a historical handoff or static example prompt, determines what is next.

## Execute one bounded packet

- Keep changes within the assigned scope. Record newly found problems as follow-up items; fix a necessary prerequisite only within the authorized packet, otherwise return a concrete scope decision.
- Record input hashes, revision, settings and execution commands before interpreting results. Preserve negative, failed, inconclusive and uncomputable outcomes.
- Changes to locked methods after exposure require an explicit amendment and post-exposure label. Never silently replace the frozen baseline, widen tolerances or choose favorable source alternatives.
- Put scratch notes, delegate packets and raw transcripts under ignored `agent_artifacts/`; generated runs under ignored `runs/`. Promote only inspectable, rights-cleared evidence. Durable records must not depend solely on ignored local paths or expiring CI artifacts.
- A session record is an evidence-backed handoff, not scientific acceptance. Workers may propose claim dispositions and acceptance receipts, but must label them proposals and keep canonical accepted statuses unchanged until acceptance is recorded. Do not place provisional receipts in locations where validators would treat them as accepted records.
- Use bounded mechanical delegation only where authorized; record what was checked independently. No complex planning or scientific acceptance is delegated to leaf workers.
- Stop at the deliverable, a true blocker, a scope/permission boundary or an explicit pause. Do not start the next package merely because time remains.

## Validation and handoff

Run repository checks for every change. Run relevant tests for code/schema changes and the full numerical runner for scientific code, inputs, numerical contracts or execution infrastructure. Documentation-only changes need link/state/record checks; do not describe an unrun suite as passing. Check public artifacts for credentials, personal material, restricted full text and accidental generated files.

Complete the session record with exact changed paths, results, checks and their exit status, evidence hashes/receipts, unresolved objections and the next executable action. Distinguish observed results from interpretations. For interruption, include the last completed operation, live processes/workers and whether they were stopped, partial output locations, and safe resume instructions. Stop owned workers when pausing; do not kill unrelated work.

Commit a coherent packet on its task branch. If authorized to push/open a PR, create a **draft PR** using the repository template; otherwise return the local branch/commit and prepared PR text. Existing authorization to publish this repository does not automatically authorize every future worker to publish to other destinations. Never force-push shared branches, merge, delete another branch or rewrite accepted history.

The final session reply should contain task ID, branch/commit, PR link if any, deliverable paths, exact validation outcome, blockers and next action. Avoid saying “complete” without specifying whether implementation, review or scientific acceptance is meant.

## Pull-request delivery

Submit one coherent task per PR with its session record, evidence, checks, limitations and proposed state changes. Keep the branch synchronized with its designated base without overwriting others' work. Respond to requested changes in the same PR and rerun affected checks. Record the final revision and evidence; do not claim acceptance from passing checks alone.

Contributors must not merge their own work without authorization. Scientific acceptance remains governed by `ACCEPTANCE_CRITERIA.md`; a merged documentation or implementation change does not itself close a scientific gate. These instructions do not claim that remote branch protection is configured.

## Minimal assignment prompt

> Read AGENTS.md and docs/AGENT_WORKFLOW.md. Execute only [task ID] against the designated base, following its prerequisites and criteria. Work on a task branch, keep a durable session record, and return a draft PR if authorized. Do not merge or advance accepted scientific status. Stop after handoff or at a genuine blocker.

