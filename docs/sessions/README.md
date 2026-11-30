# Durable session handoffs

Store one concise reviewed-work handoff per bounded packet using the [template](../templates/SESSION_RECORD.md). These records preserve pickup and continuation context for ephemeral sessions; they do not replace the task queue, scientific records or acceptance receipts.

Name files `<task-id>-<YYYY-MM-DD>-<short-name>.md`. Update the same record while revising the same packet. Keep raw transcripts and scratch material in ignored `agent_artifacts/`. Link durable public evidence rather than relying on local-only outputs. The PR discussion may hold final review/merge references to avoid a follow-up commit solely to record its own merge.

See [agent workflow](../AGENT_WORKFLOW.md) for assignment ownership, serial owner/coordinator review and stopping rules.
