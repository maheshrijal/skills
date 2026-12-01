---
name: no-comments
disable-model-invocation: true
description: "Remove comments that don't earn their place from a diff or set of files, using a fresh-context reviewer subagent, then fix the code problems those comments were covering for. Use only when the user runs /no-comments or $no-comments."
---

# No comments

A reviewer with fresh context deletes comments. You check its work and fix
the code it flags.

## Scope

Use the files or diff the user names. Otherwise use the current branch's diff
against the default branch (usually `main`), including uncommitted changes.
For a diff, only comments on added or changed lines are in scope.

## Steps

1. **Run the reviewer.** Start one subagent with fresh context. Give it the
   scope and the full text of [references/reviewer.md](references/reviewer.md).
   Don't add your own opinions about which comments should stay.
   - Claude Code: `Agent` tool, `general-purpose` type, in the foreground.
   - Codex: `spawn_agent`, then wait for it.
   - No subagent tool: do the review yourself from `reviewer.md` and say so
     in the report.

2. **Check its work** with `git diff` and its report.
   - Undo any change to a non-comment line or outside the scope.
   - Restore a deleted comment only if it meets an exception in
     `reviewer.md` and you can show the claim is true today. If unsure,
     leave it deleted.
   - Delete a kept comment if its exception doesn't hold or can't be shown.
   - Check every `MUST KILL` reason is accurate, and look for lint or
     scanner suppressions it missed.
   - If the report is wrong, undo its edits and rerun it once, naming the
     mistake. If the second run is also wrong, stop and report that
     `/no-comments` failed.

3. **Fix `MUST KILL` flags.** Make the smallest root-cause fix inside the
   scope: delete the dead path, drop the unused parameter or value, use the
   real API, rename, or extract. Don't add guards around the symptom. If the
   fix needs a redesign or lies outside the scope, don't make it. Sketch it
   and report it as open.

4. **Constraint comments** (`do not remove`, `do not change`, `ask X before
   changing`) about our own code: offer the cheapest in-scope check that
   enforces the rule. That can be a type, a runtime check, a test, a CI lint,
   a Gatekeeper policy, or an Argo CD sync option. Wait for the user's
   approval. If approved, add the check and delete the comment. Otherwise,
   delete the comment and report the constraint as unenforced.

5. **Validate.** Run the repo's normal checks for the touched files, as its
   `AGENTS.md` or `CLAUDE.md` describes, and `git diff --check`. In GitOps
   repos, render each touched kustomization or chart before and after. Pure
   comment deletions should render the same. Explain any rendered difference.

Don't commit, push, apply, or sync. Leave the changes in the working tree.

## Report

- Comments deleted, and comments restored.
- Reviewer reruns.
- Fixes made.
- Open `MUST KILL` flags, with sketches.
- Constraint check offers, what was added, and unenforced constraints.
- Reasons from deleted comments worth putting in the commit or PR message.
- Validation results.
