---
tags: [data-n-ai, concept, agents, testing, harness-engineering]
sources: ["raw/data-n-ai/articles/2026-10-14-agentic-verification.md", "raw/data-n-ai/articles/2026-11-03-critical-thinking-when-agents-do-the-work.md"]
updated: 2026-11-30
---

# Agentic Verification

Giving an agent independent, cheap, repeatable ways to check its own work, so quality comes from the write → check → read → retry loop rather than from a human reading diffs. The constructive counterpart to [Premature Completion Declaration](premature-completion-declaration.md) (agents over-claim done) and the complement to [Cognitive Surrender](cognitive-surrender.md) (humans stop checking what the checks mean).

## Oracle types

| Oracle | Says | Best for | Watch out |
|---|---|---|---|
| **End-to-end test** | What a real user can do works | Defining "done"; hard to trick | Slow/flaky; keep few; need failure explanations (screenshots, traces) |
| **Property-based test** | What must never happen, over generated inputs | Parsers, pricing, idempotent migrations; cases humans don't imagine | Needs good properties; save minimized counterexamples |
| **Differential test** | New system matches old on same inputs | Rewrites, migrations, optimisations | Normalize noise; keep approved-changes list with reasons |
| **Formal model** (TLA+/Lean) | State machine/concurrency correctness | Hairy concurrency and data flow | Specialised; reported as a Claude Code team practice |
| **Example/unit test** | What should happen for chosen cases | Fast inner loop | Agent and test can share a misunderstanding (esp. with mocks) |

## Loop design principles

- **Fast and deterministic**: seeded randomness, frozen clocks, isolated state; sub-second core loop; quarantine flakes. Agents adapt to incentives — flakiness teaches retry, slowness teaches batching.
- **Informative, terse failure output**: say *what* failed; passing-test noise costs attention every turn.
- **Two tiers**: quick inner loop each cycle; heavy E2E/diff before integrating.
- **Check before code**: define the success oracle first; ask for properties rather than examples; have the agent restate success criteria.
- **Scrutinise the checks**: fresh-context reviewer; ask whether a generated test distinguishes correct from plausible-wrong.
- **Compound**: encode misses as tests, hooks or shared config.

## Limits (cross-source)

- A green check proves one property ([Cognitive Surrender](cognitive-surrender.md)); tests can't cover unthought-of behaviour and mass test rewrites need human judgment ([Comprehension Debt](comprehension-debt.md)).
- Cheap-loop assumption: these loops work when feedback is fast; on expensive loops see [The Expensive-Loop Problem](expensive-loop-problem.md).
- Connects to existing harness ideas: [Ralph Loop](ralph-loop.md) (external test gates), [Write-Audit-Publish](write-audit-publish.md) and [Data Contracts](data-contracts.md) (properties/invariants as contract assertions for pipelines — **inference**: round-trip, idempotency and old-vs-new diffs map directly onto data-pipeline migrations, e.g. Hive → Iceberg).

## Related Pages

- [Source: Agentic Verification](../sources/agentic-verification.md)
- [Premature Completion Declaration](premature-completion-declaration.md)
- [Harness Engineering](harness-engineering.md)
- [Comprehension Debt](comprehension-debt.md) · [Cognitive Surrender](cognitive-surrender.md)
- [Feature Lists](feature-lists.md) · [Iterative Repair Loops](iterative-repair-loops.md)
- [Data Contracts](data-contracts.md) · [Write-Audit-Publish](write-audit-publish.md) · [Correctness Layer](correctness-layer.md)
- [Claude Skills](claude-skills.md) · [Data Quality Observability](data-quality-observability.md)
- [Expensive-Loop Problem](expensive-loop-problem.md)
- [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md)
