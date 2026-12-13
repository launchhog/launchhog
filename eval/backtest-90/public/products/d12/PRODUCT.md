# Quillvault — a personal memex for people whose job is thinking: your markdown knowledge, made searchable and kept alive by your AI agent

## Makers
One person: Dara Wennick, a very well-known figure in the startup world with a large public following. Quillvault started as a personal project while setting up an AI agent, grew out of daily personal use, and is being open-sourced under MIT. A hosted commercial version is being started separately. The project is based in the United States. Contributions are welcomed (see "What we have ready").

## What it is
Quillvault is a thin CLI, MCP server and TypeScript library that sits on top of Postgres + pgvector and turns a git repo of markdown files (your "brain") into a fast, hybrid-searchable knowledge base that AI agents read from and write to.

The idea came from setting up an OpenClaw agent and starting a markdown brain repo: one page per person, one page per company, "compiled truth" on top, an append-only timeline on the bottom. The agent got smarter the more it knew, so the maker kept feeding it meetings, emails, tweets, Apple Notes, calendar data and original ideas. Within about a week the maker's own brain held:
- 10,000+ markdown files indexed and searchable
- 3,000+ people with compiled dossiers and relationship history
- 13 years of calendar data (21,000+ events)
- 5,800+ Apple Notes going back to 2009
- 280+ meeting transcripts with AI analysis
- 300+ captured original ideas organised by thesis
- 500+ media pages (video transcripts, books, articles)
- Company profiles, food guides, travel logs

Positioning: a working version of the Vannevar Bush memex idea. The markdown repo is the source of truth; Quillvault makes it searchable; your AI agent makes it live. Core thesis ("compounding"): most tools help you find things; this one is meant to make you smarter over time, because every interaction reads from the brain first and writes new knowledge back.

You do not need Postgres to start. The knowledge model (schema + skills + compiled-truth/timeline pattern) is just markdown in a git repo and works with any agent that can read and write files. Postgres is added when `grep` stops being enough — the maker's experience is that this happens at roughly 1,000–10,000 long markdown docs.

Example questions it is meant to answer:
- "Who should I invite to dinner who knows both <person A> and <person B>?" — cross-references the social graph across thousands of people pages.
- "What have I said about <topic>?" — searches your own thinking, not the internet.
- "What changed with the Series A since Tuesday?" — diffs timeline entries across deal and company pages.
- "Prep me for my meeting with <person> in 30 minutes" — pulls dossier, shared history, recent activity, open threads.

## Who it is for
"People who think for a living" — heavy knowledge workers (founders, investors, operators) with large volumes of meetings, contacts, notes and ideas, who already run (or want to run) a personal AI agent such as OpenClaw or Hermes Agent, or use MCP clients like Claude Code, Cursor, Windsurf, Claude Desktop or Perplexity. Comfortable with a terminal, git, environment variables and a Postgres/Supabase account. Also people with existing Obsidian, Notion, Logseq or Roam collections who want them agent-accessible.

## Features
1. **Environment discovery.** Scans your machine for markdown repos and reports each one with size, .md count, binary count and type (e.g. "Plain markdown (ready for import)", "Obsidian vault (wikilink conversion available)"). No demo data ships; it works only on your own files.
2. **Import.** `qv import <dir>` imports a markdown directory into Postgres, auto-chunks and auto-embeds. `--no-embed` imports fast and embeds later; `qv embed --stale` backfills. Idempotent: unchanged files are skipped by SHA-256 content hash. Progress bar. Stated speed: ~30 s for text import of 7,000 files, ~10–15 min for embedding.
3. **Hybrid search.** `qv search` = keyword only (Postgres tsvector). `qv query` = full hybrid pipeline: multi-query expansion with Claude Haiku → vector search (HNSW cosine) + keyword search (tsvector + ts_rank) → Reciprocal Rank Fusion (score = sum(1/(60 + rank))) → 4-layer dedup (best chunk per page; cosine similarity > 0.85; type diversity with a 60% cap; per-page chunk cap) → stale alerts when a page's compiled truth is older than its latest timeline entry. Semantic search becomes live once embeddings finish.
4. **Knowledge model: compiled truth + timeline.** Each page has YAML frontmatter (type, title, tags), a "compiled truth" section (current best understanding, rewritten when evidence changes) and, below a `---` separator, an append-only timeline (evidence trail, never edited). "The compiled truth is the answer. The timeline is the proof." A recommended schema doc describes MECE directories and a resolver decision tree. Page types include person, company, deal, civic, project, concept, source, media (plus a type specific to the maker's own organisation).
5. **Pages CLI.** get (with fuzzy slug matching), put (auto-versions), delete, list with type/tag/count filters.
6. **Links and graph.** Typed links (knows, invested_in, works_at, founded, references, etc.), unlink, backlinks, and graph traversal (recursive CTE, default depth 5).
7. **Tags and timeline commands.** Add/remove/list tags; view timeline entries; add a dated timeline entry.
8. **Version history.** Snapshot history of compiled truth; `history` and `revert <slug> <version-id>`.
9. **Git sync.** `qv sync --repo <path>` does incremental git-to-brain sync (only changed files); `qv sync --watch` polls the repo. Recommended chaining: `sync && embed --stale`, via cron, watch mode or webhook. Humans can always edit markdown directly and sync picks it up ("human always wins"). `qv export` round-trips back to markdown.
10. **Binary file storage and migration.** Three-stage lifecycle for images, PDFs, audio and raw API responses: `files mirror` (cloud copy, local untouched) → `files redirect` (local files replaced by tiny YAML `.redirect` breadcrumbs) → `files clean` (breadcrumbs removed, cloud is the only copy; irreversible). Every stage before clean is reversible (`files restore`); `--dry-run` previews. Example claim: a git repo dropping from 2 GB to 50 MB. Backends: S3-compatible (AWS S3, Cloudflare R2, MinIO), Supabase Storage, or local filesystem. Also list/upload/sync/verify/status/unmirror. A file resolver transparently falls back from local file → breadcrumb → storage marker → cloud URL so path references keep working.
11. **Chunking.** Three strategies by content type: Recursive (timeline, bulk import; 5-level delimiter hierarchy; 300-word chunks with 50-word sentence-aware overlap); Semantic (compiled truth; embeds each sentence, adjacent cosine similarities, Savitzky-Golay smoothing to find topic boundaries, falls back to recursive); LLM-guided (on request for high-value content; 128-word candidates, Claude Haiku identifies topic shifts in sliding windows, 3 retries per window; most expensive, best results).
12. **Local MCP server.** `qv serve` exposes 30 MCP tools over stdio (get_page, put_page, search, query, add_link, traverse_graph, sync_brain, file_upload and 22 more) for Claude Code, Cursor, Windsurf, etc. CLI, MCP and a `--tools-json` discovery output are generated from one contract-first operations definition, with parity tests. `qv call <tool> '<json>'` for raw invocation.
13. **Remote MCP server.** Deploy as a serverless endpoint on your own Supabase instance (Supabase Edge Functions) via a deploy script; create/list/revoke/test bearer tokens. Works with Claude Code (HTTP transport), Claude Desktop (Settings > Integrations), Perplexity Computer (Connectors). Per-client setup guides. ChatGPT support requires OAuth 2.1 and is "coming in v0.7" (not available at launch). Self-hosted alternatives (Tailscale Funnel, ngrok) documented.
14. **Admin and health.** `doctor` (pgvector, RLS, schema, embeddings; JSON output), `stats`, `health` dashboard (embed coverage, stale pages, orphans), `config get/set`, `check-update`, self-upgrade.
15. **Skills ("fat markdown", no skill logic in the binary).** Standalone instruction files you copy into your agent's context: ingest (updates compiled truth by rewriting, appends timeline, cross-links all mentioned entities), query (3-layer search with synthesis and citations; says "the brain doesn't have info on X" rather than hallucinating), maintain (contradictions, stale compiled truth, orphans, dead links, tag inconsistency, missing embeddings, overdue threads), enrich (from external APIs; raw data stored separately, distilled highlights into compiled truth), briefing (daily: meetings with participant context, active deals with deadlines, time-sensitive threads, recent changes), migrate (Obsidian wikilinks, Notion stripped UUIDs, Logseq block refs, plain markdown, CSV, JSON, Roam), setup (auto-provision Supabase via CLI, AGENTS.md injection, import, sync; target time-to-hello-world under 2 min).
16. **Skillpack (the "most important doc").** A reference architecture from the maker's real deployment describing how a production agent uses the brain: the brain-agent read/write loop, entity detection spawned on every message (people, companies, original ideas), a 7-step enrichment pipeline with tiered API spend, meeting ingestion with entity propagation, source attribution (every fact traceable), "iron law" back-linking, and a reference cron schedule of 20+ recurring jobs. Includes a "dream cycle": a nightly job that scans every conversation from the day, enriches missing entities, fixes broken citations and consolidates memory (OpenClaw ships this natively as DREAMS.md; Hermes Agent can do it via nightly cron). Original ideas from conversations go into an `originals/` folder.
17. **TypeScript library.** `PostgresEngine` with connect, initSchema, searchKeyword, getPage, putPage, etc. The `BrainEngine` interface is pluggable.

## How it works
- **Three layers:** Brain repo (git, markdown = system of record, human-editable) → Quillvault (retrieval layer: Postgres + pgvector, hybrid search) ↔ AI agent (reads/writes; skills define how to use the brain: entity detect, enrich, ingest, brief). Intelligence lives in markdown skills, not application code.
- **Relation to agent memory:** Quillvault holds "world knowledge" (people, companies, deals, meetings, concepts, your original thinking). OpenClaw's own agent memory (`memory_search`) holds operational state (preferences, decisions, config). Session context is the current conversation. Agents are told to check all three.
- **Runtime:** Bun (TypeScript). Installed from the GitHub repo via bun; compiled binaries also offered.
- **Database:** Postgres with pgvector and pg_trgm; Supabase Pro recommended, connected directly to Postgres via the Shared/Session Pooler connection string (not the REST API or anon key), connection pooling via Supavisor. Any Postgres with pgvector works via a connection URL. 10 tables: pages, content_chunks, links, tags, timeline_entries, page_versions, raw_data, files, ingest_log, config. Indexes: B-tree on slug/type, GIN on frontmatter and search vector, HNSW on embeddings, pg_trgm on title for fuzzy slug resolution. Trigger-based tsvector.
- **Engines:** PostgresEngine ships now. A SQLiteEngine is designed (plan doc with FTS5 and vector options) but not implemented — community PRs welcome. Embedding, chunking, fusion, expansion and dedup run above the engine; only raw keyword and raw vector search are engine-specific.
- **Models / third parties:** OpenAI text-embedding-3-large for embeddings (1536-dim); Anthropic Claude Haiku for multi-query expansion and LLM chunking. Without an OpenAI key: keyword-only search. Without an Anthropic key: no multi-query expansion, no LLM chunking.
- **Where data goes:** Your markdown stays in your git repo. Page text, chunks and embeddings are stored in your own Postgres/Supabase database. Text is sent to OpenAI for embedding and to Anthropic for expansion/chunking. Binaries optionally go to your chosen storage (S3/R2/MinIO, Supabase Storage, or local). Enrich skills call external APIs (specific providers not stated in launch material). Config saved to `~/.quillvault/config.json` with 0600 permissions. Remote MCP runs on your own Supabase instance with bearer tokens. An ingest_log table is an audit trail of imports. Encryption, telemetry and the hosted version's data handling: not stated in launch material.

## Getting started
**Requirements (with Postgres):** Bun; a Supabase account (Pro tier, $25/mo for 8 GB) or any Postgres with pgvector; an OpenAI API key; an Anthropic API key (both optional with degraded search). Set `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` as environment variables. **Without Postgres:** just use the schema and skills docs with any file-capable agent.

**Recommended path (OpenClaw or Hermes Agent):** install via `openclaw skills install quillvault`, or paste a provided 9-step setup prompt into the agent, which then: installs Bun and the package from GitHub; runs `qv init --supabase` and walks you through connecting Supabase; scans ~/git/ and ~/Documents/ for markdown repos, picks the best one and imports it with `--no-embed`; runs a query to prove search works; reads the recommended schema and offers to restructure your knowledge base; reads the skillpack and updates its own skills; sets up a daily `check-update` cron (notify on new features only, never auto-install); sets up automatic sync (cron, --watch or webhook) and verifies a pushed change appears in search; runs a verification runbook. Afterwards you talk to the brain in plain language ("Ingest my meeting notes from today", "Give me a briefing for my meetings tomorrow").

**Standalone CLI:** `bun add -g <repo>` → `qv init --supabase` (or `--url postgresql://...`) → `qv import ~/git/brain/` → `qv query "..."`. The init wizard checks for the Supabase CLI and offers auto-provisioning, falls back to a manual connection URL, runs the full schema migration, and verifies the connection. Re-running init after upgrades applies migrations idempotently.

**MCP:** add `{"command": "qv", "args": ["serve"]}` to the MCP client config. For remote: copy the production env example and fill in 3 values, run the deploy script, create a token, add the HTTP endpoint to the client. Then paste relevant skillpack sections into the agent's system prompt — "the tools are not enough."

**Supabase gotcha we call out:** you need the Shared Pooler connection string (Get Connected → Direct Connection String → Session Pooler), not the project URL or anon key.

**Time to first result:** pitched as "your files, searchable in 90 seconds"; setup skill targets under 2 minutes; keyword/hybrid results immediately after text import, semantic search about 30 seconds later on a ~340-file example (10–15 min embedding for 7,000 files).

## Pricing and licence
- Open source, MIT licence, free to self-host.
- Running costs are your own: Supabase Pro $25/mo (8 GB) is the recommended starting point — the free tier (500 MB) won't fit a large brain; OpenAI embedding ~$4–5 one-time for ~7,500 pages; Anthropic Haiku usage for expansion/chunking (amount not stated).
- A hosted commercial version exists/is being started separately; its pricing is not stated in launch material.

## Claims and numbers we will make at launch
- The maker's own brain: 10,000+ markdown files, 3,000+ people, 21,000+ calendar events over 13 years, 5,800+ Apple Notes since 2009, 280+ meeting transcripts, 300+ original ideas, 500+ media pages — built within a week.
- "Your files, searchable in 90 seconds"; setup target under 2 minutes.
- Import ~30 s for 7,000 files text-only; embedding ~10–15 min.
- `grep` is fine at ~500 files and falls apart at thousands; Quillvault finds things "in milliseconds, not 30 seconds of grepping."
- Storage for ~7,500 pages: ~750 MB total (page text ~150 MB, frontmatter + indexes ~70 MB, ~22K chunks ~80 MB, embeddings ~134 MB, HNSW overhead ~270 MB, links/tags/timeline/versions ~50 MB).
- Initial embedding ~$4–5 for 7,500 pages.
- Binary migration can shrink a repo from ~2 GB to ~50 MB.
- 30 MCP tools; 20+ reference cron jobs; 7-step enrichment pipeline.
- "Most tools help you find things. Quillvault makes you smarter over time." "The brain is smarter when I wake up than when I went to sleep."
- Query skill says when the brain lacks information rather than hallucinating.

## Known limitations
- Postgres + pgvector is required for the search layer; only the Postgres engine ships. SQLite engine is designed but not built.
- Supabase free tier (500 MB) won't fit a large brain; Pro ($25/mo) is the starting point.
- No OpenAI key → keyword-only search; no Anthropic key → no multi-query expansion or LLM chunking.
- Semantic search is unavailable until background embedding completes.
- ChatGPT remote MCP not supported yet (needs OAuth 2.1; planned for v0.7).
- Claude Desktop must be added via Integrations UI, not JSON config.
- `files clean` is irreversible — cloud becomes the only copy.
- No demo data ships; you need your own markdown.
- LLM-guided chunking is the most expensive strategy.
- The MCP tools alone are not enough; the agent needs the skillpack instructions pasted into its context.
- Self-hosted Postgres via Docker Compose is not yet provided (listed as a wanted contribution).

## What we have ready for launch
- Public GitHub repo (MIT) with a long README, CLI, local and remote MCP server, TypeScript library, compiled binary releases, upgrade path (bun, ClawHub, binary).
- Docs: Skillpack (reference agent architecture), Recommended Schema, full V0 product spec, Engines doc, SQLite engine plan, verification runbook, per-client MCP deploy guides and self-hosted alternatives.
- Skill files: ingest, query, maintain, enrich, briefing, migrate, setup.
- OpenClaw skill install and a copy-paste setup prompt for OpenClaw / Hermes Agent.
- Tests: unit tests (`bun test`), E2E tests against Postgres + pgvector via Docker Compose, CLI/MCP parity tests. CONTRIBUTING guide; wanted PRs: SQLite engine, new enrichment API integrations, performance, Docker Compose for self-hosted Postgres.
- Launch posts on Hacker News and X. Demo video or hosted website: not stated in launch material.
