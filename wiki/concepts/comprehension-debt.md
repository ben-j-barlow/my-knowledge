---
tags: [data-n-ai, concept, agents, testing, harness-engineering]
sources: ["raw/data-n-ai/articles/2026-03-14-comprehension-debt-hidden-cost-of-ai-generated-code.md", "raw/data-n-ai/articles/2026-11-03-critical-thinking-when-agents-do-the-work.md"]
updated: 2026-11-30
---

# Comprehension Debt

The growing gap between how much code (or any artifact) exists and how much of it any human genuinely understands. A hidden cost of agentic engineering; the artifact-level form of [cognitive surrender](cognitive-surrender.md).

## Why it's different from technical debt

| | Technical debt | Comprehension debt |
|---|---|---|
| Visibility | Friction: slow builds, tangled modules | None: clean code, green tests, healthy dashboards |
| Origin | Usually a conscious shortcut | Accrues from many reviews where code "looked fine" |
| Detection | You know where it lives | Surfaces when someone must change the system |

Metrics (velocity, DORA, PR count, coverage) all improve while it grows — the measurement system rewards what it counts.

## Mechanisms

1. **Speed asymmetry.** Generation outpaces auditing; review stops forcing comprehension and spreading knowledge.
2. **Surface correctness ≠ systemic correctness.** Clean formatting historically triggered merge confidence.
3. **Usage mode matters.** Anthropic RCT (52 engineers, as quoted): AI-assisted scored 50% vs 67% on comprehension, same speed; passive delegation <40% vs inquiry-style use >65%.

## Limits of the usual fixes

- **Tests:** can't cover unthought-of behaviour; mass test rewrites by the same AI shift the question to "were those changes necessary?" — only comprehension answers it. Connects to proxy-cheating in the [how-to guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md) Step 4.
- **Specs:** a spec detailed enough to replace review is the program; implicit decisions remain.

## What to do (claims + inference)

- State what a change should do *before* it's written; treat verification as structural.
- Use AI for inquiry (explain, compare tradeoffs) rather than pure delegation. **[claimed]**
- Keep a few people with system-level context; rebuild understanding locally on demand (ask the agent to explain a slice) and know what you lack ([Osmani](../sources/critical-thinking-when-agents-do-the-work.md)). **[claimed]**
- Add a comprehension signal to review: decision lists, spot quizzes, "can I defend this?" **[claimed in Critical Thinking; as a metric, inferred]**
- Track something beyond velocity (e.g. incidents needing original-author context, time-to-explain a module). **[inference]**

## Related Pages

- [Source: Comprehension Debt](../sources/comprehension-debt.md)
- [Cognitive Surrender](cognitive-surrender.md)
- [Agentic Verification](agentic-verification.md)
- [Session Continuity](session-continuity.md)
- [AGENTS.md](agents-md.md)
- [Source: Critical Thinking When Agents Do the Work](../sources/critical-thinking-when-agents-do-the-work.md)
- [Premature Completion Declaration](premature-completion-declaration.md)
- [Human-in-the-Loop](human-in-the-loop.md)
- [Agentic Engineering: A General How-To Guide](../../outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md)
