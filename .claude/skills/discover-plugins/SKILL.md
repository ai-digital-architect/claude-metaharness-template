---
name: discover-plugins
description: Discover and recommend ruflo plugins based on your workflow, installed MCP tools, and current task
argument-hint: "[search-query]"
allowed-tools: mcp__claude-native__transfer_plugin-search mcp__claude-native__transfer_plugin-info mcp__claude-native__transfer_plugin-featured mcp__claude-native__transfer_plugin-official mcp__claude-native__transfer_store-search mcp__claude-native__transfer_store-featured mcp__claude-native__transfer_store-trending mcp__claude-native__transfer_store-info mcp__claude-native__guidance_discover mcp__claude-native__guidance_recommend mcp__claude-native__guidance_capabilities mcp__claude-native__mcp_status Bash Read
---

# Discover Plugins

Find and recommend ruflo plugins for your workflow.

## When to use

When starting a new project, exploring ruflo capabilities, or wondering which plugins would help with your current task.

## Steps

1. **Check installed** — run `ls plugins/` to see what's already installed
2. **Browse marketplace** — call `mcp__claude-native__transfer_plugin-featured` for recommended plugins
3. **Search by need** — call `mcp__claude-native__transfer_plugin-search` with keywords matching your task
4. **Get recommendations** — call `mcp__claude-native__guidance_recommend` with your current task description for personalized suggestions
5. **Check capabilities** — call `mcp__claude-native__guidance_capabilities` to see what each plugin enables
6. **Show details** — call `mcp__claude-native__transfer_plugin-info` for full plugin details

## Plugin Catalog (32 plugins)

### Core & Coordination — Start here

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-core** | Always — base layer for all Claude work | MCP server, status, doctor, coder/researcher/reviewer agents |
| **claude-swarm** | Multi-agent tasks (3+ files, features, refactors) | Swarm topologies (hierarchical, mesh), Monitor streaming, worktree isolation |
| **claude-autopilot** | Autonomous task completion without manual steering | /loop-based autonomous execution, progress prediction, learning |
| **claude-loop-workers** | Recurring background work (audits, optimization, mapping) | 12 background workers via /loop or CronCreate scheduling |
| **claude-workflows** | Repeatable multi-step processes | Workflow templates, parallel execution, conditional branching |

### Memory & Intelligence — Cross-session learning

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-agentdb** | Semantic search over code patterns, telemetry, decisions | AgentDB with HNSW vector search (150x-12,500x faster), RuVector embeddings |
| **claude-rag-memory** | Simple key-value memory with search | Store/search/recall without full AgentDB setup |
| **claude-rvf** | Portable memory export/import across machines | RVF format, session persistence, cross-platform transfer |
| **claude-ruvector** | Vector embedding operations, HNSW indexing, clustering | ONNX 384-dim embeddings, hyperbolic Poincare ball, k-means/DBSCAN clustering |
| **claude-knowledge-graph** | Entity extraction, relation mapping, graph traversal | Pathfinder algo on AgentDB causal edges, code entity graphs |
| **claude-intelligence** | Task routing optimization, learning from outcomes | SONA neural patterns, trajectory learning, model routing with confidence |
| **claude-daa** | Self-adapting agents that evolve behavior | Dynamic Agentic Architecture, cognitive patterns, knowledge sharing |

### Architecture & Methodology — Build right

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-adr** | Document architecture decisions, check compliance | ADR create/index/supersede, code-to-ADR linking, compliance checking on diffs |
| **claude-ddd** | Domain modeling, bounded context scaffolding | Context wizard, aggregate roots, domain events, anti-corruption layers, boundary validation |
| **claude-sparc** | Structured development methodology | Specification-Pseudocode-Architecture-Refinement-Completion with quality gates |

### Quality & Security — Ship safely

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-security-audit** | Before merging, after dependency changes | CVE scanning, dependency vulnerability checks, security reports |
| **claude-aidefence** | Processing user input, handling untrusted data | Prompt injection detection, PII scanning, adversarial defense |
| **claude-testgen** | After implementing features, during refactors | Test gap detection, TDD London School workflow, coverage routing |
| **claude-browser** | UI testing, web scraping, visual validation | Playwright automation — navigate, click, screenshot, validate |

### Development Tools — Build faster

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-jujutsu** | PR review, merge decisions, diff risk scoring | Diff analysis, risk classification, reviewer recommendations |
| **claude-docs** | After API changes, before releases | Doc generation, drift detection, API documentation |
| **claude-ruvllm** | Local LLM inference, custom model configs | RuVLLM integration, MicroLoRA fine-tuning, chat formatting |
| **claude-agent** | Sandboxed code execution, untrusted workloads | WASM agent sandboxing, community gallery |
| **claude-plugin-creator** | Building new ruflo plugins | Scaffold structure, validate frontmatter, test MCP references |
| **claude-migrations** | Database schema changes | Sequential migration numbering, up/down pairs, dry-run, rollback validation |
| **claude-observability** | Logging, tracing, metrics correlation | Structured JSON logging, distributed tracing, agent-to-app telemetry correlation |
| **claude-cost-tracker** | Token budget management | Per-agent cost attribution, model pricing, budget alerts, optimization recommendations |

### Domain-Specific — Specialized workloads

| Plugin | When to use | What it adds |
|--------|-------------|-------------|
| **claude-goals** | Long-horizon planning, multi-session research | GOAP algorithm, deep research orchestration, horizon tracking, synthesis |
| **claude-federation** | Cross-installation agent coordination | Zero-trust peer discovery, mTLS auth, consensus routing, compliance audit |
| **claude-iot-cognitum** | Cognitum Seed hardware device management | 5-tier device trust, telemetry anomaly detection (Z-score), fleet firmware rollouts, witness chain verification, SONA + AgentDB integration |
| **claude-neural-trader** | Trading strategy development and backtesting | Z-score market anomalies, SONA trajectory strategies, walk-forward backtesting, portfolio optimization |
| **claude-market-data** | Market data ingestion and pattern matching | OHLCV vectorization, candlestick pattern detection, HNSW-indexed historical search |

## Decision Guide

**"I need to..."** → Use this plugin:

- Build a feature → `claude-core` + `claude-swarm` + `claude-testgen`
- Fix a bug → `claude-core` + `claude-jujutsu` (for diff analysis)
- Audit security → `claude-security-audit` + `claude-aidefence`
- Run background tasks → `claude-loop-workers` + `claude-autopilot`
- Search past decisions → `claude-agentdb` + `claude-rag-memory`
- Plan a multi-week effort → `claude-goals` (horizon tracking)
- Manage IoT devices → `claude-iot-cognitum`
- Coordinate remote agents → `claude-federation`
- Test UI changes → `claude-browser`
- Generate docs → `claude-docs`
- Create a new plugin → `claude-plugin-creator`
- Document architecture decisions → `claude-adr`
- Scaffold domain models → `claude-ddd`
- Follow SPARC methodology → `claude-sparc`
- Develop trading strategies → `claude-neural-trader` + `claude-market-data`
- Work with vector embeddings → `claude-ruvector`
- Build knowledge graphs → `claude-knowledge-graph`
- Manage database migrations → `claude-migrations`
- Add observability → `claude-observability`
- Track token costs → `claude-cost-tracker`

## Install any plugin

```
/plugin marketplace add ruvnet/ruflo
/plugin install <plugin-name>@ruflo
```
