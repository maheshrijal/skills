---
name: rename-thread
description: Rename the current T3 Code thread with its repository, issue number, PR number, and a short topic.
disable-model-invocation: true
---

Use the work discussed in this thread and its linked PRs. Ignore examples and
unrelated references. If needed, check the relevant PR with
`gh pr view <url> --json number,title,closingIssuesReferences`.
Ask one short question if the target is ambiguous.

Use a title like `widgets #123 / PR #456 — Fix retry backoff`. Omit missing
IDs and their separators. Qualify the issue with its own repo if it differs
from the PR's. If neither ID is known, ask for a PR or issue link.

Call `t3_thread_update` with `action: "rename"` and the title. Omit `threadId`
to target only the current thread. Confirm the title on success. If the tool
is unavailable or fails, give the proposed title for manual use and say the
rename could not be confirmed.
