---
tags: [data-n-ai, source, agents, prompt-engineering]
sources: ["raw/data-n-ai/articles/2025-11-21-critical-thinking-during-the-age-of-ai.md"]
updated: 2026-11-30
---

# Source: Critical Thinking During the Age of AI

**Author:** [Addy Osmani](../entities/addy-osmani.md) · **Published:** 2025-11-21 (Substack) · **Raw:** `raw/data-n-ai/articles/2025-11-21-critical-thinking-during-the-age-of-ai.md`

General-purpose essay applying the who/what/where/when/why/how framework to engineering decisions in an AI-assisted team. The earliest of three Osmani pieces in the wiki; its question list is the one the later [Critical Thinking When Agents Do the Work](critical-thinking-when-agents-do-the-work.md) refers to as "absurdly child-like" but useful. Mostly generic engineering-judgment advice with AI examples; no new data.

## The framework

| Q | Guidance |
|---|---|
| **Who** | Treat AI as an inexperienced intern, not an oracle; review its output like a junior's. Accountability stays with humans; ask who maintains it and who bears failure. Avoid groupthink; bring diverse reviewers. |
| **What** | Define the real problem before solving ("How do we know we're solving the right problem?"). Treat any answer (AI or human) as a hypothesis; seek *falsifying* evidence. LLM answers are plausible-sounding with no guarantee of being correct. |
| **Where** | Context/scope: where does it occur, where will the fix apply, where are our knowledge gaps, what downstream side effects? Lab results give false confidence vs messy real conditions. |
| **When** | Ask "when did it last work / what changed?"; stress and deadlines raise error rates (NASA); know when a heuristic/triage suffices vs root-cause work; label band-aids as band-aids; avoid analysis paralysis. |
| **Why** | Five Whys to reach root cause (e.g. model accuracy drop → data drift → missing distribution validation → monitoring gap). Beware confirmation bias and "plunging-in" bias; if you can't explain why a decision was made, that's a red flag. |
| **How** | Specific open questions; list known/unknown; validate evidence and look for contradicting data; premortems; communicate problem → solution → evidence → trade-offs; invite scrutiny; run mini-retrospectives on decisions. |

## Notable claims

- "A plausible answer isn't necessarily a true one." Cognitive laziness (accept good-enough results) is a general human weakness that AI exploits.
- Quick fixes without critical thought resurface or fix the wrong thing; asking upfront saves time.
- Cited (not read here): HBR on problem definition, NASA cognitive-bias note, Harley-Davidson 1980s misdiagnosis, plunging-in bias studies.

## Caveats

- Generic; little agent-specific content and no evidence base beyond cited anecdotes. Value is as a checklist ancestor to the later essays.

## Related Pages

- [Cognitive Surrender](../concepts/cognitive-surrender.md)
- [Source: Critical Thinking When Agents Do the Work](critical-thinking-when-agents-do-the-work.md)
- [Source: Comprehension Debt](comprehension-debt.md)
- [Comprehension Debt](../concepts/comprehension-debt.md) · [Agentic Verification](../concepts/agentic-verification.md)
- [Human-in-the-Loop](../concepts/human-in-the-loop.md)
- [Iterative Repair Loops](../concepts/iterative-repair-loops.md) (root-cause vs band-aid in loops)
