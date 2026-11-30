---
tags: [data-n-ai, source, agents, prompt-engineering, harness-engineering]
sources: ["raw/data-n-ai/articles/2026-11-03-critical-thinking-when-agents-do-the-work.md"]
updated: 2026-11-30
---

# Source: Critical Thinking When Agents Do the Work

**Author:** [Addy Osmani](../entities/addy-osmani.md) · **Published:** 2026-11-03 (X article) · **Raw:** `raw/data-n-ai/articles/2026-11-03-critical-thinking-when-agents-do-the-work.md`

An opinion/practice essay by a committed agentic-workflow user (explicitly *not* arguing for less agent use). Core claim: as agent output gets better, obvious errors fall, so outputs are "well-written and mostly correct" and stop demanding a second look. Nothing in the workflow forces critical thinking any more — you must build it in. Mostly practitioner heuristics; the few cited findings (Wharton "cognitive surrender", Anthropic's "paradox of supervision") are referenced, not reproduced.

## Key claims

- **Spectrum: offloading → deferral → surrender.** Offloading keeps ownership; deferral treats the tool output as your new input; surrender means the output silently becomes yours unchecked. Drift is gradual, each step reasonable. See [Cognitive Surrender](../concepts/cognitive-surrender.md).
- **Debt vocabulary:** cognitive debt (team loses its shared system theory), comprehension debt (code nobody understands; looks pristine, tests pass), intent debt (unstated goals/constraints). Recoverable if you can rebuild understanding locally on demand (Claude Code team asks Claude to explain a slice) and "know what you don't have".
- **Delegate where wrong is cheap; keep reasoning where others bear consequences.** Hotel pick = fine; investing, careers, what to build, whether it's safe to ship = not.
- **Verification is the new bottleneck.** Give agents a way to verify (e2e, property tests, app interaction); define "verified" up front; finish line must be tangible (test, screenshot, log/trace); read the command and its output before the summary. A green check proves one property — "ask what it proved, then what it didn't." Same-mistake test and feature both pass.
- **Review beyond the diff:** read it as if AI didn't write it; ask the agent to list decisions/assumptions it made; quiz yourself on random lines; quiz-gated merge ("only merge after I pass the quiz perfectly").
- **Orchestration tax:** when output outpaces what you'd put your name on, "you're no longer reviewing, you're hoping" — tighten checks or slow down.
- **Quality in:** prompt = reflection of your understanding; write your own brief (audience, out-of-scope, definition of done); rewrite rather than keep tweaking after two failed corrections; have the agent interview you; don't pass summaries down agent chains (third agent never sees the original).
- **Taste compounds:** record why output failed your bar in shared config, a hook or a test.
- **Accountability can't be offloaded** even if models out-detect you; supervising requires skills that atrophy (Anthropic: "paradox of supervision").
- **Everyday practices:** hypothesis before asking; ask for a blind-spot pass; "what would have to be true for this to be wrong?"; counter-argument from a second model; weekly no-agent coding; monthly "what have I stopped doing?"; schedule checking as a line item.

## Notable quotes

- "You may offload the work and much of the auditing, but not the accountability."
- "When a check goes green, ask what it proved. Then ask what it didn't."
- "Your prompt is a reflection of your understanding of the problem."

## Caveats

- Experience-based essay; no new measurements. Rules of thumb (quiz-gated merges, weekly no-agent coding) are the author's habits, not tested interventions.
- Cites other pieces (Shaw & Nave, Storey, Twei, Cherny, Shihipar) via links; not read here.

## Related Pages

- [Cognitive Surrender](../concepts/cognitive-surrender.md)
- [Comprehension Debt](../concepts/comprehension-debt.md) · [Source](comprehension-debt.md)
- [Agentic Verification](../concepts/agentic-verification.md) · [Source](agentic-verification.md)
- [Source: Critical Thinking During the Age of AI](critical-thinking-during-the-age-of-ai.md) — the earlier 5W1H framing
- [The Expensive-Loop Problem](../concepts/expensive-loop-problem.md)
- [Human-in-the-Loop](../concepts/human-in-the-loop.md)
- [Premature Completion Declaration](../concepts/premature-completion-declaration.md)
- [Agent Configuration Audit](../concepts/agent-configuration-audit.md)
- [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md)
