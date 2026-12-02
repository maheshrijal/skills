---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation; do not defer known
fixes until reviews return. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Bring in three delegates to help with the user's request, usually for review
or feedback. Use three strong models at high reasoning effort, from at least
two providers. If the user's instructions name council members, use those.
Otherwise use Claude Opus, GPT Sol, and GPT Astra.

In T3 Code, use `orchestrator_capabilities` to resolve the models, then
`delegate_task` to start one delegate per model in parallel. Elsewhere, use
the harness's subagent tools or authenticated provider CLIs.
If a council member is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

Put the review results in the final reply only, using this format.
Do not post PR comments or add review results to the PR description:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Sol | 8/10 | 10/10 |
| GPT Astra | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.

For a code review, fix the findings you agree with without asking, then
request a fresh review. Continue until all delegates are satisfied. Then
commit and push to the change's branch. Use a new commit; do not amend or
force-push. If the PR description no longer matches the change, update it.
Ask first only to push to the default branch.

Stop and ask instead of fixing or pushing only when:

- You have a real concern that the change or plan is wrong or unsafe.
- A finding would change the scope or plan the user agreed to, or needs a
  decision only the user can make.
- You cannot tell what the user meant.
- Delegates disagree and the code does not settle it.

State the concern in 1-2 lines. Otherwise do not ask "should I fix?" or
"should I push?". Never merge or apply infrastructure without the user's
go-ahead.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
