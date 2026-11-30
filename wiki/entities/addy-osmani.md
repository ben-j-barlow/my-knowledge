---
tags: [data-n-ai, entity, agents, prompt-engineering]
sources: ["raw/data-n-ai/articles/2026-08-27-audit-your-agent-files.md", "raw/data-n-ai/articles/2026-11-03-critical-thinking-when-agents-do-the-work.md", "raw/data-n-ai/articles/2026-03-14-comprehension-debt-hidden-cost-of-ai-generated-code.md", "raw/data-n-ai/articles/2025-11-21-critical-thinking-during-the-age-of-ai.md", "raw/data-n-ai/articles/2026-10-14-agentic-verification.md"]
updated: 2026-11-30
---

# Addy Osmani

Software engineer and writer who blogs at addyosmani.com on AI-assisted development. Maintainer of **[Agent Skills](https://github.com/addyosmani/agent-skills)**, an SDLC-focused skills pack for coding agents.

## Positions (from sources in this wiki)

- **Agent configuration has a half-life.** Context files, skills, plugins, MCP servers, hooks, and memory accumulate by ratchet and should be audited every few weeks. See [Agent Configuration Audit](../concepts/agent-configuration-audit.md).
- **Pro-skills, but accepts the critiques.** Sees skills as a good abstraction for turning a generalist agent into a specialist, while conceding that skill packs often have thin descriptions and vague workflows and that evidence of net benefit is hard to produce for every workflow.
- **Archive before deleting.** Softens the "delete everything and rebuild" advice into archive → `/doctor` → remove → test without → decide.
- **Generic first, personal later.** Start from a strong community skill; don't promote a one-off preference into permanent memory.
- **Hard rules go in tests, hooks, or permissions**, not prose.
- **Pro-agent, but humans keep accountability.** Argues critical thinking must be deliberately built into agent workflows (hypothesis first, define "verified", read evidence before summaries, review decisions not just diffs, no-agent practice). See [Cognitive Surrender](../concepts/cognitive-surrender.md).
- **Comprehension debt is the hidden cost of AI code.** Tests and specs are necessary but insufficient; understanding is "the job". See [Comprehension Debt](../concepts/comprehension-debt.md).
- **Verification is the bottleneck.** Build self-verifying loops (E2E, property, differential tests; fast and deterministic) and review evidence not diffs; "a much better feedback loop beats a slightly better model". See [Agentic Verification](../concepts/agentic-verification.md).

## Related Pages

- [Agent Configuration Audit](../concepts/agent-configuration-audit.md)
- [Claude Skills](../concepts/claude-skills.md)
- [AGENTS.md](../concepts/agents-md.md)
- [Cognitive Surrender](../concepts/cognitive-surrender.md)
- [Comprehension Debt](../concepts/comprehension-debt.md)
- [Agentic Verification](../concepts/agentic-verification.md)
- [Source: Agentic Verification](../sources/agentic-verification.md)
- [Source: Critical Thinking During the Age of AI](../sources/critical-thinking-during-the-age-of-ai.md)
- [Source: Comprehension Debt](../sources/comprehension-debt.md)
- [Source: Critical Thinking When Agents Do the Work](../sources/critical-thinking-when-agents-do-the-work.md)
- [Source: Audit Your Agent Files](../sources/audit-your-agent-files.md)
