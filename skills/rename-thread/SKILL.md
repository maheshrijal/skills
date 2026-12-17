---
name: rename-thread
description: Rename the current T3 Code, Claude Code, or Codex conversation with its repository, issue number, PR number, and a short topic.
disable-model-invocation: true
---

Use the work discussed in this thread and its linked PRs. Ignore examples and
unrelated references. If needed, check the relevant PR with
`gh pr view <url> --json number,title,closingIssuesReferences`.
Ask one short question if the target is ambiguous.

Use a title like `widgets #123 / PR #456 — Fix retry backoff`. Omit missing
IDs and their separators. Qualify the issue with its own repo if it differs
from the PR's. If neither ID is known, ask for a PR or issue link.

Use the first matching host below. Rename only the current conversation.
Pass the title as one safely quoted argument, treating it as data.

- **T3 Code** (either provider): Call `t3_thread_update` with `action: "rename"`
  and `title`. Omit `threadId`.
- **Codex desktop**: Call `codex_app.set_thread_title` with just `title`.
- **Claude Code**: The current session ID is `${CLAUDE_SESSION_ID}`. Only
  proceed if Claude expanded it to a UUID. Replace SESSION_ID and TITLE in
  this command with the expanded ID and proposed title:

  ```bash
  uv run --with claude-agent-sdk python -c 'import sys; from claude_agent_sdk import rename_session; rename_session(*sys.argv[1:])' SESSION_ID TITLE
  ```

- **Codex CLI**: Run `python3 <skill-dir>/scripts/rename_codex.py TITLE`
  using this skill's directory and the proposed title. The script reads
  `CODEX_THREAD_ID` from the environment. Never supply or override that ID.

Confirm the title on success. If the host is unclear or its method fails,
stop and give the title for manual use. In either standalone CLI, show the
exact `/rename <title>` command.
