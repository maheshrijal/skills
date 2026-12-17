---
name: rename-thread
description: Make this chat searchable by repo, issue, PR, and topic.
disable-model-invocation: true
---

Rename only the current conversation, following this pattern:
`widgets #123 / PR #456 — Fix retry backoff`.

Use the issue and PR this conversation worked on. Check linked PRs with
`gh` if needed. Omit missing IDs. Ask if the target is ambiguous.

Prefer the host's rename tool. In standalone Claude Code, the Agent SDK's
`rename_session` takes the current session ID (`${CLAUDE_SESSION_ID}`).
In Codex CLI, use `thread/name/set` via `codex app-server` with `CODEX_THREAD_ID`.

Confirm the saved title. If you can't rename it, give the user the title to copy.
