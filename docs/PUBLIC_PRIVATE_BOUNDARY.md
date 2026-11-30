# Public and private workspace boundary

## PUBLIC_CODE

Allowed: reusable implementation, interface contracts, build configuration, synthetic test cases, technical limitations, code-development tasks and concise contributor handoffs. Synthetic examples must be invented, not disguised copies of research values. The public repository contains no scientific case dossier.

## PRIVATE_RESEARCH

Keep local: all research evidence and findings, actual measurements and outputs, scientific objectives and experiment plans, literature dossiers, manuscripts and figures, draft specifications, publication details, discussions, brainstorming, personal information and internal operating arrangements. These must not appear in tracked files, history, PR descriptions/comments, screenshots, CI logs or artifacts.

Private workspace locations and contents are not public continuation instructions. A task requiring them must be handled separately in an authorized local workspace. Do not upload private data to make a public example reproducible.

## Controlled transfer

1. Classify the assignment before work: PUBLIC_CODE or PRIVATE_RESEARCH. Ambiguous material stays private.
2. Export only explicitly authorized reusable code. Never mirror a private directory or auto-promote a worker output.
3. Remove real values, study names, citations/passages, inferred findings, paper-specific comments and local paths. Build synthetic fixtures independently.
4. Inspect the complete candidate diff, file metadata, filenames and generated outputs. Update public-files.json only with deliberately reviewed paths.
5. Run the boundary check and tests from a clean checkout. Public validation must work without private assets. PRs contain only technical scope, evidence and limitations.

## Enforcement and limits

public-files.json lists exact public paths; the checker rejects unlisted tracked/staged files, forbidden artifact types/directories, symlinks, oversized files, selected private-content markers and broken local Markdown links. CI runs only public checks and synthetic tests and uploads no artifacts. A local pre-commit hook runs the boundary check when enabled.

These checks catch common mistakes, not every possible disclosure. Prose in an allowed file can still reveal private information. Human/agent diff inspection is mandatory. Changes to the checker or allowlist do not authorize new disclosure. Private artifacts remain excluded even when an agent considers them helpful context.

Use `git config core.hooksPath .githooks` to enable the supplied local hook. Hooks are not installed automatically for other clones; CI is an additional check, not a guarantee of hosted branch protection.
