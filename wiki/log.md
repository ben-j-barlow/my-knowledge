# Operations Log

Append-only chronological record of all ingests, queries, and lint passes.

Each entry format: `## [YYYY-MM-DD] <operation> | <topic(s)> | <title>`

Useful greps:
```bash
grep "^## \[" wiki/log.md | tail -10           # last 10 operations
grep "^## \[" wiki/log.md | grep "investing"    # all investing operations
grep "^## \[" wiki/log.md | grep "ingest"       # all ingests
```

---

## [2026-05-14] init | all | Knowledge base initialized
## [2026-05-14] ingest | data-n-ai | AI for the Real World: A Conversation with Yann LeCun
## [2026-05-14] ingest | data-n-ai | Build Iterative Repair Loops with Codex
## [2026-05-19] ingest | investing | Buy TSMC stock as 'recent concerns are overdone' — BofA
## [2026-05-19] ingest | investing | Elon Musk Sees $15 Trillion Optimus Upside — Tesla Investors Could Get A Piece For 'Free'
## [2026-05-19] ingest | investing | HANMI Semiconductor Accelerates U.S. Expansion, Establishes Hanmi USA
## [2026-05-19] ingest | investing | Rocket Lab's Q1 Surge: Revenue Jumps 63% as Neutron Nears First Flight
## [2026-05-19] ingest | investing | Samsung Begins HBM4 Shipments as SK Hynix Lags and Strike Threatens AI Chip Supply
## [2026-05-19] ingest | investing | SK Hynix is about $50bn away from being a trillion-dollar company
## [2026-05-19] ingest | investing | SK Hynix Shares Hit All-Time High as Tech Giants Offer to Co-Finance New Chip Plants
## [2026-05-19] ingest | investing | Why Eos Energy Stock Jumped Over 20% Today (+ IonQ, Nebius bundled)
## [2026-05-19] ingest | data-n-ai | AI Economics Part 2 (@sriramkri) — training vs inference vs agentic inference hardware profiles
## [2026-05-19] ingest | data-n-ai | Apache Arrow as Data Interchange
## [2026-05-19] ingest | data-n-ai | The Modern Data Stack is Overcomplicated: Data Ingestion
## [2026-05-20] ingest | data-n-ai | Halodoc Self-Healing Data Pipelines
## [2026-05-20] ingest | data-n-ai | DuckDB Internals: Why is DuckDB Fast? (Part 1)
## [2026-05-20] ingest | data-n-ai | Lakehouse Statistics and Why Query Engines Get Lost
## [2026-05-20] ingest | data-n-ai | We're Missing Data: The Other Half of AI Transformation (Eric Weber)
## [2026-05-20] ingest | data-n-ai | Why Spark Joins Are Expensive — and What to Do About It
## [2026-05-20] ingest | investing | Treasury Yields Are Testing The AI Equity Rally (Agar Capital)
## [2026-05-28] ingest | data-n-ai | Exploring Agent-Assisted Qualitative Analysis
## [2026-05-28] ingest | data-n-ai | Plan Mode All the Time, Substrait over SQL, and the End of the DE Role ft. Chris Riccomini
## [2026-06-05] ingest | data-n-ai | A Good AGENTS.md Is a Model Upgrade. A Bad One Is Worse Than No Docs at All. (Augment Code)
## [2026-06-05] ingest | data-n-ai | How to Build Your AGENTS.md (2026) (Augment Code)
## [2026-06-05] ingest | investing | Kimi 2.6 Agent Swarm + Polymarket Weather Markets (@polydao)
## [2026-06-05] query | data-n-ai | How to write a good AGENTS.md — reusable guide + template
## [2026-06-05] ingest | data-n-ai | Debunking 8 Data Layout Myths — Why Liquid Clustering Outperforms Partitioning (Databricks)
## [2026-06-09] ingest | data-n-ai | How Anthropic Enables Self-Service Data Analytics with Claude
## [2026-07-21] ingest | data-n-ai | Code That Runs Is Not Code That's Correct — 4 Ways to Trust an AI-Written Data Pipeline (MotherDuck)
## [2026-07-21] ingest | data-n-ai | Where AI Agents Belong in Data Engineering — The Correctness Layer (Simon Späti)
## [2026-07-23] ingest | data-n-ai | Write-Ahead Intent Log — a Foundation for Efficient CDC at Scale (DoorDash)
## [2026-07-23] ingest | data-n-ai | Data Quality Traffic Lights (Nordnet)
## [2026-07-23] ingest | data-n-ai | Why We Moved from Hive-Style Data Lakes to Apache Iceberg (Naidu Rongali)
## [2026-07-23] ingest | data-n-ai | DuckDB's Agent Moment (Jordan Tigani, MotherDuck)
## [2026-07-23] ingest | data-n-ai | 7 Barriers Between Data Teams and Self-Healing Architecture (Hugo Lu)
## [2026-08-04] ingest | data-n-ai | Lecture 05: Keeping Context Alive Across Sessions (Learn Harness Engineering)
## [2026-08-04] ingest | data-n-ai | Lecture 08: Use Feature Lists to Constrain What the Agent Does (Learn Harness Engineering)
## [2026-08-04] ingest | data-n-ai | Lecture 9: Preventing Agents from Declaring Victory Too Early (Learn Harness Engineering)
## [2026-09-11] ingest | data-n-ai | Lecture 07: Draw Clear Task Boundaries for Agents (Learn Harness Engineering)
## [2026-09-11] ingest | data-n-ai | Lecture 11: Making the Agent's Runtime Observable (Learn Harness Engineering)
## [2026-09-11] ingest | data-n-ai | DuckDB Just Put a $400K/Year Skill on Your Laptop (DataExpert)
## [2026-09-11] ingest | data-n-ai | WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution (Google Research)
## [2026-09-14] query | data-n-ai | Where should agent-facing concept docs live relative to per-table notes in a data catalog?
## [2026-10-02] ingest | data-n-ai | Rebuilding Data Engineering with Harness Engineering (HackerNoon, Nie Lifeng)
## [2026-10-02] ingest | data-n-ai | RRSI: Regularized Recursive Self-Improvement of Agent Harnesses (Google, arXiv:2609.24972)
## [2026-10-02] ingest | data-n-ai | How We Engineer Safer Agents (Perplexity)
## [2026-10-02] query | data-n-ai | Shareable PDF: agent-driven approaches and their benefits over a typical Modern Data Stack
## [2026-10-09] ingest | data-n-ai | Audit your Agent files (Addy Osmani)
## [2026-10-09] query | data-n-ai | Guide: Enabling Longer Running Agentic Development for Data Ingestion
## [2026-10-16] ingest | data-n-ai | My DuckDB + AI Workflow (Hoyt Emerson)
## [2026-10-17] ingest | data-n-ai | Tech Review: DuckLake - From Parquet to Powerhouse (Hoyt Emerson)
## [2026-10-17] ingest | data-n-ai | DuckLake in Production: Maintenance Strategy (Hoyt Emerson)
## [2026-10-20] query | data-n-ai | How can agents be optimised to explore data by building DuckDB CLIs for the agent to call as tools?

## [2026-10-21] query | data-n-ai | Guide: everything an agent needs to build a DuckLake from scratch, and how it is read for dashboards

## [2026-10-28] ingest | data-n-ai | DuckDB Snapshots, Time Travel and Writable Branches (Tobias Müller)

## [2026-10-28] ingest | data-n-ai | Announcing DuckDB 2.0.0 LTS "Cinnamon Teal" (DuckDB team)

## [2026-10-28] ingest | data-n-ai | Why DuckDB 2.0 is faster (MotherDuck)

## [2026-10-28] ingest | data-n-ai | The Self-Organizing Data Stack (Ananth Packkildurai)

## [2026-10-28] ingest | data-n-ai | Parsing JSON at Tens of Gigabytes per Second… in Python (Daniel Lemire)

## [2026-10-28] ingest | data-n-ai | A File Format Claims to Be 100x Faster Than Parquet (Vu Trinh)

## [2026-10-28] ingest | data-n-ai | Lance v2: A New Columnar Container Format (LanceDB)

## [2026-11-05] ingest | data-n-ai | Best Practices for Single Row Lookups (Point Queries) - Apache DataFusion Blog (Nuno Faria)

## [2026-11-09] ingest | data-n-ai | The Inference Gap (@Lon) — incl. inferred implications for agentic software engineering

## [2026-11-09] ingest | data-n-ai | The Expensive-Loop Problem (frmsaul) — raw renamed to 2026-10-13-the-expensive-loop-problem.md; incl. inferred SWE implications; backlinks added to ralph-loop, iterative-repair-loops, premature-completion-declaration, human-in-the-loop, harness-evolution, harness-engineering, inference-gap

## [2026-11-09] query | data-n-ai | Guide: general agentic engineering how-to (merges Expensive-Loop + Inference Gap + established wiki practices) → outputs/data-n-ai/2026-11-09-agentic-engineering-how-to-guide.md

## [2026-11-30] ingest | data-n-ai | Critical Thinking When Agents Do the Work (Addy Osmani) — raw renamed to 2026-11-03-critical-thinking-when-agents-do-the-work.md; new concept cognitive-surrender; updated addy-osmani, human-in-the-loop, premature-completion-declaration, agentic-engineering how-to guide ([CT] tag, Step 6 items 6–11)

## [2026-11-30] ingest | data-n-ai | Comprehension Debt — the hidden cost of AI generated code (Addy Osmani) — raw renamed to 2026-03-14-comprehension-debt-hidden-cost-of-ai-generated-code.md; new concept comprehension-debt; updated cognitive-surrender, addy-osmani, how-to guide (Step 4 item 4, Step 6 item 11)

## [2026-11-30] ingest | data-n-ai | Critical Thinking during the age of AI (Addy Osmani) — raw renamed to 2025-11-21-critical-thinking-during-the-age-of-ai.md; source page only (generic, folded into cognitive-surrender as earlier framing); updated addy-osmani, how-to guide Step 2

## [2026-11-30] ingest | data-n-ai | Agentic Verification (Addy Osmani) — raw renamed to 2026-10-14-agentic-verification.md; new concept agentic-verification; updated premature-completion-declaration, ralph-loop, cognitive-surrender, addy-osmani, overview, how-to guide (Step 4 items 8-9)
