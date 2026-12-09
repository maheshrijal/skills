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
Tell code-review delegates not to deduct points for missing permanent tests on
narrow fixes, UI polish, or exotic edges when the author provides verification
proof, and to flag low-value or redundant new tests in the diff.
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

For a code review of the user's own change, fix findings you agree with,
then request a fresh review. Repeat until all delegates are satisfied, then
push only the reviewed change, as new commits, to its branch. Update a
stale PR description. Do not ask first unless you
have a real concern, a fix changes agreed scope or needs the user's
decision, delegates disagree and the code does not settle it, or the
request is unclear. Never force-push.
Merge, apply infrastructure, or push to the default branch only on the
user's go-ahead.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited. Never add tests or extract helpers solely to satisfy
optional nits or chase a higher score once real bugs are fixed.
