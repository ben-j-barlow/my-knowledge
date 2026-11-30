---
tags: [data-n-ai, source, agents, testing, harness-engineering]
sources: ["raw/data-n-ai/articles/2026-10-14-agentic-verification.md"]
updated: 2026-11-30
---

# Source: Agentic Verification

**Author:** [Addy Osmani](../entities/addy-osmani.md) · **Published:** 2026-10-14 (Substack) · **Raw:** `raw/data-n-ai/articles/2026-10-14-agentic-verification.md`

Practitioner essay: the bottleneck has moved from writing code to knowing it's correct. Agents make checks cheap, so the work shifts from "review every line" to "build loops the agent can run itself" and review the evidence. No measurements; claims are experience-based, with attributions to Lauren (@poteto) and Boris Cherny for the notes.

## Key claims

- **Self-verifying agents beat human-in-the-loop feedback.** An agent that can't verify is guessing, and a wrong guess ends up "verified" by your slow human loop. "I would always prefer a much better feedback loop to a slightly better model." Tests are now also how the agent *senses the world and knows it's done*.
- **E2E tests (if you pick one).** Mirror a real user flow, ignore internals, hard to trick (a mock-based unit test can pass while agent and test share a misunderstanding). Good for agents because they cover only meaningful flows, explain *what* failed (screenshots, traces, failing step — not "timeout after 30s"), run locally and deployed, and define "done" ("make this E2E pass"). Trade-off: slower and flakier, so keep a small high-value set. Note: give the agent hands and eyes on the running app via a maintained launch/drive/observe skill or CLI plus a user-POV **feature map**.
- **Property-based tests** (fast-check, Hypothesis, proptest): "example tests say what should happen; properties say what must not." Cover cases humans don't think of and force the agent to handle generated inputs, not self-chosen ones. Common properties: round-trip, invariants, idempotency, equivalence to a simple reference. Start with a small pure function, write the property in English first, save minimized counterexamples as regressions, ask the agent for properties not examples. Note: Cherny uses Lean/TLA+ models on state machines, concurrency and data flow.
- **Differential tests for rewrites/migrations:** the old system is the oracle; run both on random or replayed inputs. Normalize irrelevant differences, keep an approved-changes list with reasons so "different" isn't acceptable by default, and retire the old system once the diff is clean.
- **Fast, deterministic loops:** agents learn from loop incentives — flaky tests teach retrying instead of fixing; slow suites teach batching changes and losing causal attribution. Both degrade quality invisibly. Seeded randomness, frozen clocks, isolated state, quarantine flakes immediately (a flaky test in the main suite is worse than none), short specific failure output, quick inner loop with heavy E2E/diff before integration, treat test infra as a dependency that compounds.
- **Write the check before the code.** Define success (workflow, property, or comparison to old system) first. Extra habits: have the agent restate success criteria, use fresh-context reviewer agents, and scrutinise generated tests (do they separate correct from plausible-incorrect?).
- **Make taste compound:** record agent mistakes in shared config, a hook or a test.

## Caveats

- Opinion piece; "teams tell me" evidence is anecdotal. Some claims (agent "learns" to retry) are plausible behavioural observations, not measured.
- Pairs with Osmani's caution in [Critical Thinking When Agents Do the Work](critical-thinking-when-agents-do-the-work.md) and [Comprehension Debt](comprehension-debt.md) that tests prove only what they check.

## Related Pages

- [Agentic Verification](../concepts/agentic-verification.md)
- [Premature Completion Declaration](../concepts/premature-completion-declaration.md)
- [Ralph Loop](../concepts/ralph-loop.md)
- [Cognitive Surrender](../concepts/cognitive-surrender.md)
- [Comprehension Debt](../concepts/comprehension-debt.md)
- [Feature Lists](../concepts/feature-lists.md) · [Iterative Repair Loops](../concepts/iterative-repair-loops.md) · [Harness Engineering](../concepts/harness-engineering.md)
- [Data Contracts](../concepts/data-contracts.md) · [Write-Audit-Publish](../concepts/write-audit-publish.md)
- [Claude Skills](../concepts/claude-skills.md)
- [The Expensive-Loop Problem](../concepts/expensive-loop-problem.md)
- [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md)
