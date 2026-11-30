---
tags: [data-n-ai, concept, agents, prompt-engineering]
sources: ["raw/data-n-ai/articles/2026-05-21-plan-mode-all-the-time-substrait-over-sql-and-the-end-of-the-de-role.md", "raw/data-n-ai/articles/2026-10-13-the-expensive-loop-problem.md"]
updated: 2026-11-09
---

# Ralph Loop

An autonomous agentic development technique where a shell loop (or plugin) repeatedly submits the same goal to an agent until external tests pass. The agent cannot declare itself done — only the external test gate can end the loop.

Origin: [ghuntley.com/loop/](https://ghuntley.com/loop/). Chris Riccomini references it as the "Ralph Loop" / "Wiggum Loop."

## Mechanism

```bash
until tests_pass; do
  prompt_agent_with_goal
done
```

The agent works, produces output, the external test suite runs, and if tests fail the agent is re-prompted with the same goal (plus the failure output as context). This repeats until tests pass or a maximum iteration count is hit.

## Why It Exists

The standard failure mode of agentic coding: the agent decides the task is "good enough" and stops, often leaving stubs, unhandled edge cases, or implementations that satisfy the letter but not the spirit of the requirement.

The Ralph Loop removes the agent's ability to make that call. An external verifier (tests, linter, validator) is the only authority that can end the loop. This forces the agent to iterate through actual failures rather than stopping at perceived completion.

## Contrast With Iterative Repair Loops

Both are closed-loop patterns, but they address different failure modes:

| | [Iterative Repair Loop](iterative-repair-loops.md) | Ralph Loop |
|---|---|---|
| **Trigger** | Structured review findings | External test failures |
| **Stops when** | Rubric satisfied or max iterations | External tests pass |
| **Human involvement** | Optional; built into stop condition | None in the inner loop |
| **Best for** | Auditable, multi-phase repair with structured handoffs | Fast autonomous iteration until a binary criterion is met |

## Relationship to Plan Mode

Chris Riccomini pairs the Ralph Loop with exhaustive plan-mode iteration: first, make the plan so detailed there's no possible misimplementation; then, use the Ralph Loop to iterate through execution until external quality gates confirm success. Plan mode addresses ambiguity; the Ralph Loop addresses incomplete execution.

## Quality Gates

The loop is only as good as its exit criterion. Three steps:
1. **Define** what quality means (test coverage, lint score, output format)
2. **Measure** it (tooling: coverage reports, schema validators)
3. **Enforce** thresholds (CLAUDE.md rules + git hooks — the harness runs these, not the model)

## Feature Lists as the Concrete State Structure

[Feature Lists](feature-lists.md) give the Ralph Loop's exit criterion a concrete, machine-readable form: each feature's `passing` state is set only by a successful verification-command run, never by the agent's own judgment — the same "external gate decides done" principle, expressed as data rather than as a bash loop. The loop is the control flow; the feature list is the state it reads and writes each iteration.

## Relationship to Premature Completion Declaration

The Ralph Loop and [Premature Completion Declaration](premature-completion-declaration.md) attack the same root cause — agents are systematically overconfident about their own completion state — from different angles. The Ralph Loop removes the agent's ability to *stop*: only external test results end the loop. Premature-completion-declaration prevention removes the agent's ability to *claim*: a layered termination check (syntax → runtime → system-level) and an independent evaluator must both sign off before "done" is accepted, whether or not the agent is still iterating.

## Precondition: The Loop Must Be Cheap

The Ralph Loop is a **cheap-loop** tool. "Re-prompt until the tests pass" works because each iteration costs seconds and the exit criterion is unambiguous. [The Expensive-Loop Problem](expensive-loop-problem.md) names what happens when the same pattern meets a task whose iteration costs hours or dollars (long training runs, migrations, slow CI, anything needing real users or traffic): the agent has no model of information gain versus cost, treats a 15-hour run like a 30-minute one, and "hill-climbs within a committed strategy" rather than questioning it. Before pointing a Ralph Loop at a task, check that feedback is fast and automatic; if not, add a run budget, a proxy ladder (cheap stand-ins first), and a strategy-level checkpoint after repeated failures. See [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md#step-0--classify-the-task-before-delegating).

## Related Pages

- [The Expensive-Loop Problem](expensive-loop-problem.md)
- [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md)
- [Iterative Repair Loops](iterative-repair-loops.md)
- [Feature Lists](feature-lists.md)
- [Premature Completion Declaration](premature-completion-declaration.md)
- [Human-in-the-Loop](human-in-the-loop.md)
- [Chris Riccomini](../entities/chris-riccomini.md)
- [Source: Plan Mode All the Time](../sources/plan-mode-substrait-de-role.md)

See also [Agentic Verification](agentic-verification.md): what makes the external test gate worth trusting (E2E/property/differential oracles; fast, deterministic loops so the agent doesn't learn to retry).
