# Session record: workflow — fresh-session and serial PR rules

Status: handed off for owner/coordinator review; not scientific acceptance.

## Assignment and pickup

Owner requested repository instructions for bounded ephemeral sessions, pickup/handoff rules and PRs reviewed one at a time by owner and coordinator in the originating session.

- Branch: codex/agent-session-workflow
- Base: 2e2e221fe8f5a30f2fe2a4ffede69946abd57b2b; clean local main at pickup. Remote freshness is checked at push, not asserted from local state.
- Scope: workflow documentation, navigation and templates only.
- Prerequisites: existing project plan and acceptance rules inspected; no scientific prerequisites changed.
- Expected output: actionable pickup, execution, interruption, handoff and revision-specific serial review instructions.
- Acceptance: each transition has explicit ownership and evidence; workers cannot self-merge or advance scientific gates; templates expose criteria, validation and next action.
- Stop: deliver this packet for review; do not begin research execution.

## Deliverables and evidence

AGENTS.md and CONTRIBUTING.md link the detailed docs/AGENT_WORKFLOW.md. README.md and docs/HANDOFF.md surface it at pickup. docs/templates/SESSION_RECORD.md and docs/sessions/README.md define durable handoffs; .github/pull_request_template.md defines reviewable PR packets.

Lead reviewed consistency with existing scientific acceptance rules. No protocols, scientific inputs, reference outputs or accepted statuses changed. No third-party source text, credentials or raw transcripts added. These rules are documentary; remote branch protection was not configured.

## Validation and handoff

Repository integrity/link/state/record checks passed. Numerical reproduction and scientific tests were not rerun because this packet changes documentation/templates only. No delegated work.

Next action: owner and coordinator review this single PR at its final head revision, resolve findings, then explicitly authorize merge. PR discussion records the final SHA, approval and disposition. Research work remains paused at this packet boundary; the canonical queue determines the first scientific task afterward.
