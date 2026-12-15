---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before auditing, address outstanding PR comments, fix known issues, and run
checks (skip fixes to code being replaced).

Run three read-only delegates in parallel at high reasoning effort. Use the
members the user names or default to Claude Opus, GPT Sol, and GPT Astra.
Use at least two providers. Report unavailable members instead of substituting.

In T3 Code, use `orchestrator_capabilities` to resolve the models and
`delegate_task` to start each delegate. Elsewhere, use the harness's
subagent tools or authenticated provider CLIs.

For code reviews or `council N`, ask each delegate for a score out of 10. Tell
them to flag low-value or redundant tests and not deduct points for missing
permanent tests on narrow fixes or UI polish when proof is provided.

## Running rounds

- Verify each delegate's findings against the code as results arrive, but do
  not edit files until all delegates finish the round.
- When reviewing the user's own change, fix confirmed bugs and run fresh
  rounds until every delegate reaches the requested score or, if no target
  was set, is satisfied.
- Fight scope creep: never add tests or helpers just to chase nits or higher
  scores. If the PR size starts to grow meaningfully from review changes, stop
  immediately and check with the user.

## After review

For the user's own change, once the review passes, push only the reviewed
change as new commits to its branch and update a stale PR description.
Ask first if you have a real concern, a fix changes agreed scope or needs
the user's decision, delegates disagree and the code does not settle it,
or the request is unclear. Never force-push. Merge, apply infrastructure,
or push to the default branch only on the user's go-ahead.

## Reporting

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

Write `no score` if a delegate omits one; never invent a score.
