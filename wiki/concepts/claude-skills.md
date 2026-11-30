---
tags: [data-n-ai, concept, agents, prompt-engineering]
sources: ["raw/data-n-ai/articles/2026-06-03-how-anthropic-enables-self-service-data-analytics-with-claude.md", "raw/data-n-ai/articles/2026-09-11-wikiskill-agent-skill-evolution.md", "wiki/sources/harness-engineering-agentic-data-engineering.md", "wiki/sources/rrsi-regularized-recursive-self-improvement.md", "raw/data-n-ai/articles/2026-08-27-audit-your-agent-files.md"]
updated: 2026-10-09
---

# Claude Skills

A **skill** in Claude Code is a folder of markdown the agent reads **on demand**. Where [sources of truth](semantic-layer.md) are an agent's *declarative* knowledge (what a metric *means*), a skill is its **procedural** knowledge: which sources to consult in what order, how to navigate ambiguous data, and what a finished piece of work looks like.

Skills are the single biggest accuracy lever in Anthropic's [agentic analytics](agentic-analytics.md) stack — they attack the **retrieval-failure** mode by narrowing a million-field warehouse to a few dozen curated files *before* a query is ever written.

> **Without skills, Claude's analytics accuracy didn't exceed 21%. With skills: consistently >95% in aggregate, ~99% in some domains.**

A skill's frontmatter carries an explicit invocation trigger — `IF the user asks to query the warehouse for [domains] — THEN invoke; DO NOT invoke for [adjacent tasks]` — so the agent loads the right procedural knowledge for the task and nothing else.

---

## The pairwise pattern

Anthropic builds most skills as a **pair**:

- **Knowledge skill** — a thin top-level **router**. "Try the semantic layer first; if there's no coverage, here are ~30 reference files for this domain describing the relevant tables, columns, joins, and gotchas." This router *is* the answer to retrieval failure: it collapses the search space to a curated shortlist instead of letting the agent grep a vast warehouse.
- **Unbook skill** — encodes the **process a senior analyst follows**: clarify the question → find sources (via the knowledge skill) → run the query → loop the result through adversarial-review sub-agents. It bundles ~a dozen reusable analysis patterns (retention curves, rate decomposition, funnel analysis) so common requests aren't reinvented.

---

## Reference docs written for LLM retrieval

The knowledge skill points at reference docs whose job is to be *found and correctly used by an LLM*, not read front-to-back by a human. They describe:
- **Tables** — grain, scope, exclusions.
- **Gotcha mechanics** — "exclude known free-email domains, but keep custom ones like anthropic.com."
- **Explicit routing triggers** — "IF the question is about experiment lift… DO NOT use for raw event counts."

…and deliberately avoid prescriptive recipes that go stale. The article's reference-doc skeleton: Quick Reference (business context, entity grain, standard hygiene filter) → Dimensions → Key Tables (grain/scope/usage) → Gotchas → Best Practices / Common Query Patterns → Cross-References.

The warehouse-skill skeleton layers the same idea: a "Semantic Layer (REQUIRED first step)" section with a *["Don't bail early"](semantic-layer.md#dont-bail-early)* list, a MUST-KNOW part (red flags, out-of-scope escalation, entity disambiguation, data-integrity NEVER/ALWAYS), a HOW-TO part (mandatory adversarial SQL-review sub-agent, provenance footer), and a DATA-REFERENCES part (one entry per domain, field-naming gotchas).

---

## Maintenance is the hard part

Skill docs describe a data model that changes daily, so **without active maintenance they're wrong within weeks.** Anthropic watched offline accuracy **drift from ~95% at launch to ~65% over a month** before treating drift as an engineering problem. The fixes:

- **Colocate** skill markdown in the same repo as the transformation models, so the PR that changes a model is the PR that updates the doc describing it.
- A **code-review hook** flags any reporting-model change that doesn't touch a skill file. **~90% of data-model PRs now include a skill change in the same diff.**
- **Prune** scaffolding as models improve and old failure modes stop applying.

This is the same **drift / colocation** problem named in [AGENTS.md](agents-md.md) and [Context Engineering](context-engineering.md) — except skills solve it with tooling (the hook + same-repo colocation) rather than leaving it as the "unsolved problem" that AGENTS.md docs cite.

---

## What a skill costs, and when to prune

A common claim — every installed skill dumps its body into every prompt — is wrong. Only skill **names and descriptions** are always loaded, inside a listing budget that defaults to 1% of the context window (descriptions are shortened first when over budget). The **body** loads on invocation and stays for the rest of that session.

So the cost of an unused skill is confusion rather than tokens: longer lists make the model pick worse, overlapping skills trigger unpredictably (which of six anti-slop skills wins?), and everything installed is something you now maintain. Skills accumulate fast when experimenting with community packs (one reported audit went 250 → 25). The periodic fix — `/doctor`, then testing a real task with no local skills — is on [Agent Configuration Audit](agent-configuration-audit.md).

### Generic vs personalized skills

A 2026 study (arXiv:2608.10319; 206 sessions, 13 developers, LLM-based developer simulator) distilled each developer's interaction history into a personal skill. It performed about as well as a skill borrowed from *another* developer, and a pooled generic skill beat both. Personalization looked better only when the same preference recurred across similar tasks. Practical reading: start from a strong generic skill, add personal rules gradually, and favour concrete task-specific examples over stylistic preferences. This is the human-side counterpart of the WikiSkill transfer result below — in both, where a skill came from matters less than expected. Team- and org-level skills (compliance rules, internal tooling quirks, review process) are where enterprises report compounding value, though that evidence is anecdotal.

---

## One source, every surface

The same skill *must* give the same answer in Slack, the IDE, a dashboard tool, and standalone sessions. Anthropic keeps one canonical source (the data repo); on merge the skill **auto-syncs** to a plugin marketplace (for IDE users), to cloud-storage blobs (for hosted apps reading a single file), and is served directly as resources over **MCP**. They designed for portability up front — no hardcoded repo paths, no surface-specific namespaces.

---

## Skill vs Prompt vs Tool API

[Harness Engineering](harness-engineering.md) supplies a third axis beyond the AGENTS.md comparison below: a **Prompt** shapes how an agent responds; a **Tool API** exposes a raw operation and leaves failure handling to the caller; a **Skill** is the structured unit — Input, Context, Policy, Execution, Validation, Rollback, Output — that determines whether an action can execute *safely*. Anthropic's knowledge/unbook skill pairs qualify as Skills in this stricter sense precisely because they carry context-injection behavior (route to the semantic layer, apply adversarial review) and not just instructions a model could ignore.

## Skills vs AGENTS.md

Both are markdown context for agents, both live by progressive disclosure and reference docs, both die from drift. The differences:

| | **Skill** | **[AGENTS.md](agents-md.md)** |
|---|---|---|
| Domain | Analytics / any task domain | Coding |
| Loading | On-demand, trigger-gated by frontmatter | Auto-discovered (100%) up the dir tree |
| Shape | Router + process pair + reference folder | Single file + module overrides |
| Knowledge type | Procedural (how to work) | Mostly constraints + non-inferable facts |
| Drift fix | CI hook + repo colocation (largely solved) | Discipline + trimming (unsolved) |

---

## Automated Skill Evolution (WikiSkill)

Anthropic's approach above is **human-maintained**: engineers write skills, and a CI hook keeps them from drifting out of sync with the code. Google Research's WikiSkill (2026) proposes the fully-automated counterpart — a framework that discovers and refines skills itself, with a structural twist that validates the maintenance strategy above from a different angle.

WikiSkill inserts a **persistent wiki layer between raw execution traces and the evolving skills**: a `raw/` layer of immutable execution traces, a `wiki/` layer of structured, compounding patterns (an evolution log plus an audit trail of every proposed skill diff and its accept/reject outcome), and a `skills/` layer of the active procedural skills actually injected into the agent's prompt. An ablation isolates the wiki's contribution precisely: giving the skill-proposing agent access to this persistent wiki raised average benchmark score by +15 points over an otherwise-identical setup with no persistent knowledge layer at all — recurring failure modes that a single iteration's traces can't resolve get resolved once the pattern has been seen and recorded across several iterations.

One result reframes what "skill quality" even means: skills evolved by one model **transferred to and sometimes outperformed** the skills a different model evolved for itself (e.g. a 9B model reached 50.5% on a spreadsheet benchmark using a 27B model's skills, vs. 33.6% with its own). The paper's conclusion — *skill discovery and skill execution are distinct capabilities* — cuts against the assumption that an agent's own experience is the best source of its own procedural knowledge.

The design rule that most directly echoes this knowledge base's own architecture: the **inference/execution agent is deliberately denied wiki access during training rollouts** — only the maintenance and skill-proposal agents read it. Letting the executing agent shortcut through the wiki directly (rather than through skills) made its traces *less* informative for skill development. This is the automated-loop analogue of "LLM reads raw/, never writes it" and "the wiki is LLM-owned curated knowledge, not a dumping ground the working agent free-associates into."

[Harness Evolution](harness-evolution.md)'s RRSI result generalizes the risk this pairing (and the drift-fix CI hook above) is implicitly guarding against: unconstrained self-evolution of agent scaffolding — skills, prompts, or the whole harness — reliably overfits to whatever feedback set produced it unless something plays the role of a regularizer (a human-owned CI gate here; leakage screening + a noise floor + cost-aware acceptance in RRSI).

## Related Pages

- [Agentic Analytics](agentic-analytics.md) — the 21%→95% result in context
- [Semantic Layer](semantic-layer.md) — what skills route to first
- [AGENTS.md](agents-md.md) — the coding cousin
- [Context Engineering](context-engineering.md) — progressive disclosure, drift, structure-not-access
- [Iterative Repair Loops](iterative-repair-loops.md) — the adversarial-review sub-agent loop
- [Anthropic](../entities/anthropic.md)
- [Session Continuity](session-continuity.md) — the same persistent-knowledge-layer pattern applied to skill evolution instead of task handoff
- [Harness Engineering](harness-engineering.md) — Skill vs Prompt vs Tool API, and Skills as the Harness's unit of controlled capability
- [Harness Evolution](harness-evolution.md) — the general, regularized account of why unconstrained skill/harness self-evolution overfits
- [Agent Configuration Audit](agent-configuration-audit.md) — pruning installed skills; what an unused skill actually costs
- [Source: My DuckDB + AI Workflow](../sources/duckdb-ai-workflow.md) — counterpoint: skill files "not all that useful" for solo analytics over clean gold tables; a short CLAUDE.md sufficed
- [Source: How Anthropic Enables Self-Service Data Analytics with Claude](../sources/anthropic-self-service-analytics.md)
- [Source: WikiSkill — Compiling Agent Experience into Persistent Knowledge for Skill Evolution](../sources/wikiskill-agent-skill-evolution.md)
- [Source: Rebuilding Data Engineering with Harness Engineering](../sources/harness-engineering-agentic-data-engineering.md)
- [Source: RRSI — Regularized Recursive Self-Improvement of Agent Harnesses](../sources/rrsi-regularized-recursive-self-improvement.md)
- [Source: Audit Your Agent Files](../sources/audit-your-agent-files.md)
- [Agentic Verification](agentic-verification.md) — a maintained skill/CLI that launches, drives and observes the app plus a user-POV feature map, so the agent can verify for itself
