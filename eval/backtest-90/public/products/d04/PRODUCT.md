# Keepstone — free, local AI memory that keeps every word and claims the top LongMemEval score ever published

## Makers
Two people. One is an engineer who runs a small software company. The other is a famous public figure from outside the software world, who says they came up with the concept and the architecture. The two say they built it together over several months using an AI coding assistant. The launch-day post credits Anthropic, saying in effect that thanks to Anthropic even a non-programmer can now code. The engineer is launching it as "a project I've been building with my good friend" and tags the famous co-creator. That co-creator has posted their own video about the product on their personal social media account. No company, funding or team beyond these two is stated. Free and MIT-licensed.

## What it is
Keepstone is an open-source, free memory system for AI assistants and agents. It runs locally as a Python package with a CLI, a Python API and an MCP server.

The makers start from a simple problem: everything you discuss with an AI (decisions, debugging sessions, architecture debates) disappears when the session ends. They say other memory systems let an LLM decide what is worth remembering. Those systems extract a fact such as "user prefers Postgres" and throw away the reasoning behind it. Keepstone instead **stores everything verbatim and makes it findable through structure**.

The structure borrows the ancient "method of loci" memory technique, where orators placed ideas in the rooms of an imagined building. Keepstone files your conversations and files into a building metaphor:
- **wings**: people and projects
- **corridors**: memory types
- **rooms**: specific topics
- **cabinets**: compressed summaries
- **drawers**: the original text

The makers say this structure alone improves retrieval by 34%.

It also ships **Glyph**, which the makers call a "lossless shorthand dialect" for AI agents. It is a compressed, truncated-English notation that any text-reading LLM can read without a decoder. The makers claim 30x compression with zero information loss.

Headline claim: "The highest-scoring AI memory system ever benchmarked. And it's free."

## Who it is for
- Developers who do much of their work in conversations with Claude, ChatGPT, Copilot or Cursor and want those decisions kept.
- Solo developers working across several projects.
- Team leads who want to search Slack exports and AI conversations for who decided what and why.
- People running local/offline LLMs (Llama, Mistral) who want a memory stack with no cloud.
- Claude Code users, through auto-save hooks and specialist agents.
- The makers say it was tested on conversations, but it "can be adapted for different types of datastores", which is given as a reason for open-sourcing it.

## Features
1. **One-time setup: install → init → mine.** `keepstone init <dir>` runs guided onboarding. It sets up "your world" (who you work with, what your projects are), generates a wing config and bootstraps Glyph. After setup, your AI is meant to call Keepstone for you, so you don't run commands by hand.
2. **Three mining modes.**
   - `projects`: code, docs and notes.
   - `convos`: conversation exports from Claude, ChatGPT and Slack. A normaliser converts 5 chat formats into a standard transcript, and conversations are chunked by exchange pair.
   - `general`: auto-classifies content into decisions, preferences, milestones, problems and "emotional context".
   A `--wing` flag tags mined content with a wing name.
3. **Mega-file splitter.** `keepstone split <dir>` splits transcript exports that join several sessions into one file into per-session files. Options: `--dry-run` to preview first, and `--min-sessions N` to only split files with N or more sessions.
4. **Building structure.**
   - Wings are people or projects, as many as you need.
   - Rooms are named topics within a wing (e.g. `auth-migration`, `ci-pipeline`). The installer detects rooms automatically, and users can customise them.
   - Corridors connect related rooms within a wing. They are the same five memory types in every wing: facts (decisions locked in), events (sessions, milestones, debugging), discoveries (breakthroughs), preferences (habits, opinions) and advice (recommendations, solutions).
   - Passages connect rooms with the same name across different wings, and are created automatically. For example, a person's wing and a project's wing both having an "auth-migration" room.
   - Cabinets hold compressed summaries that point to drawers. Drawers hold the original verbatim files, never summarised.
5. **Semantic search.** `keepstone search "query"`, optionally filtered by `--wing` or `--room`. It is backed by ChromaDB, and results come back verbatim. Example: searching "database decision" inside a project wing returns the original reasoning and the date.
6. **Four-layer memory stack.**
   - L0 identity: about 50 tokens, from a plain-text identity file, always loaded.
   - L1 critical facts: team, projects and preferences, about 120 tokens in Glyph, always loaded.
   - L2 room recall: on demand, when a topic comes up.
   - L3 deep semantic search across all cabinets: when explicitly asked.
   `keepstone wake-up` (optionally `--wing X`) prints L0 + L1, about 170 tokens in total. You can paste this into a local model's system prompt.
7. **Glyph compression.** `keepstone compress --wing X`. The makers' example turns a roughly 1,000-token English paragraph about a team into about 120 tokens of pipe-separated codes. In that same example they describe the result as "8x fewer tokens". They say the AI learns Glyph automatically from the MCP server's status response.
8. **Contradiction detection.** New statements are checked against the knowledge graph, which flags attribution conflicts, wrong tenure and stale dates with red/yellow severity markers. Ages, dates and tenures are calculated dynamically rather than hardcoded.
9. **Temporal knowledge graph.** Entity–relationship triples with validity windows, stored in SQLite. It supports:
   - `add_triple` with `valid_from`
   - `invalidate` with an end date
   - `query_entity` with `as_of` for historical queries
   - `timeline`
   The makers position it as like Zep's Graphiti, but using SQLite instead of Neo4j, local and free.
10. **Specialist agents.** JSON agent definitions (e.g. reviewer, architect, ops) live in the user's Keepstone folder. Each gets its own wing and a diary written in Glyph that persists across sessions. A single line in CLAUDE.md tells the AI to list its agents, so the makers say "add 50 agents, your config stays the same size". They contrast this with Letta's $20–200/month agent memory.
11. **MCP server with 19 tools.**
    - Read: status (overview + Glyph spec + memory protocol), list wings, list rooms, get taxonomy, search, check duplicate, get Glyph spec.
    - Write: add drawer, delete drawer.
    - Knowledge graph: query, add, invalidate, timeline, stats.
    - Navigation: traverse, find passages, graph stats.
    - Agent diary: write, read.
12. **Claude Code auto-save hooks.**
    - A save hook runs every 15 messages. It triggers a structured save of topics, decisions, quotes and code changes, and regenerates the critical-facts layer.
    - A PreCompact hook makes an emergency save before context compression.
    Both are shell scripts wired into the Claude Code `Stop` and `PreCompact` hook settings.
13. **Python API**, e.g. `search_memories("auth decisions", store_path=...)`, for injecting results into any model's context.
14. **Global flag** `--store <path>` overrides the default storage location.

## How it works
- Pure Python package. The core modules cover CLI, config, normalise (5 chat formats), MCP server, project miner, conversation miner, searcher, the layers, the Glyph dialect, the knowledge graph, the room-navigation graph, onboarding, an entity registry, an entity detector (auto-detects people and projects from content) and the mega-file splitter.
- **Vector store:** ChromaDB, run locally. **Knowledge graph:** SQLite.
- Config files in the user's home folder:
  - a global config (storage path, collection name, a people map from names to short codes)
  - a wing config generated by init (wing types and keyword lists)
  - a plain-text identity file
- **Where data goes:** the makers say it "runs entirely on your machine, on any data you have locally, without using any external API or services". There is no API key and no internet after install. The one exception is the optional 100% benchmark mode, which reranks with Claude Haiku through the API (about 500 calls for 500 questions).
- **Model compatibility:** Glyph is plain structured text, so the makers say it works with Claude, GPT, Gemini, Llama and Mistral with no decoder, no fine-tuning and no cloud API. MCP-capable clients named are Claude, ChatGPT and Cursor. For local models that don't speak MCP, use wake-up output or CLI/Python search results pasted into the prompt.

## Getting started
Requirements: Python 3.9+, `chromadb>=0.4.0`, `pyyaml>=6.0`. No account, no API key, no GPU stated. OS support: not stated in launch material.

1. `pip install keepstone`
2. `keepstone init ~/projects/myapp`: guided onboarding about people and projects.
3. `keepstone mine ~/projects/myapp` for project files, and/or `keepstone mine ~/chats/ --mode convos` (add `--extract general` for auto-classification). Optionally run `keepstone split` on concatenated exports first.
4. Connect it to an MCP client once: `claude mcp add keepstone -- python -m keepstone.mcp_server`. After that, the assistant calls search on its own when you ask things like "What did we decide about auth last month?"
5. For local models, run `keepstone wake-up > context.txt` and paste the output into the system prompt, or pipe `keepstone search` results into prompts.
6. Optional: add the two hook scripts to Claude Code settings, and create specialist agent JSON files.

Time to first result: not stated in launch material. Mining time and storage size for large histories are also not stated.

## Pricing and licence
- Free. MIT licence. Open source on a public code host, with a Discord community.
- No paid tier, no subscription, no cloud service. The makers advertise "$0: No subscription. No cloud. Local only."

## Claims and numbers we will make at launch
- "The highest-scoring AI memory system ever benchmarked", with "100% on LongMemEval", which the makers say is "higher than any other published results, free or paid".
- LongMemEval R@5:
  - **96.6%** raw (ChromaDB only, zero API calls). Claimed as the highest published LongMemEval result needing no API key, no cloud and no LLM at any stage.
  - **100% (500/500)** in hybrid mode with Claude Haiku rerank, about 500 API calls.
- LoCoMo R@10: **60.3%** raw, session level, zero API calls.
- Personal-data benchmark R@10: **85%** (described as a heuristic bench).
- Effect of the building structure, measured on 22,000+ real conversation memories (R@10):

  | Search scope | R@10 |
  |---|---|
  | All cabinets | 60.9% |
  | Within a wing | 73.1% |
  | Wing + corridor | 84.8% |
  | Wing + room | 94.8% |

  The makers present this as a **"+34% retrieval boost"**.
- Comparison table, LongMemEval R@5:

  | System | Score | Price |
  |---|---|---|
  | Keepstone hybrid | 100% | |
  | Supermemory ASMR | ~99% | |
  | Keepstone raw | 96.6% | |
  | Mastra | 94.87% | GPT API costs |
  | Mem0 | ~85% | $19–249/mo |
  | Zep | ~85% | $25/mo+ |

- Knowledge-graph comparison vs Zep Graphiti:

  | | Keepstone | Zep Graphiti |
  |---|---|---|
  | Storage | SQLite, local | Neo4j, cloud |
  | Price | Free | $25/mo+ |
  | Self-hosted | Always | Enterprise only |
  | Privacy | Everything local | SOC 2/HIPAA |

- Glyph: "30x compression, zero information loss". "Your AI loads months of context in ~120 tokens." "Nothing else like it exists." The worked example shows about 1,000 → about 120 tokens, labelled "8x fewer tokens".
- Cost framing: six months of daily AI use is about 19.5M tokens.

  | Approach | Tokens loaded | Cost per year |
  |---|---|---|
  | Paste everything | 19.5M | Impossible: doesn't fit a context window |
  | LLM summaries | ~650K | ~$507/yr |
  | Keepstone wake-up | ~170 | ~$0.70/yr |
  | Keepstone + 5 searches | ~13,500 | ~$10/yr |

- Benchmarks described as "reproducible", with runner scripts for LongMemEval, LoCoMo and MemBench, plus a full results/methodology document in the repo.

## Known limitations
- In this first version, Glyph is **not yet applied to the cabinets** (the summary layer). The makers say adding it is "our next update", which they expect to make cabinets hold much more and read faster.
- Local models "generally don't speak MCP yet", so they need the manual wake-up or search-paste workflow.
- Tested on conversations. Other datastores would need adapting.
- The 100% score depends on the optional Claude Haiku rerank, which uses about 500 API calls. The zero-API figure is 96.6%.
- The makers describe Glyph's origin only as "a whole story of its own".

## What we have ready for launch
- Public open-source repo with a detailed README: quick start, building explanation, Glyph examples, benchmark tables, full command reference, config reference, file map. The package metadata is labelled version 3.0.0.
- Package on PyPI (`pip install`).
- Benchmark runners and a results/methodology document in the repo, plus an examples folder (basic mining, conversation import, MCP setup notes), a tests folder, a hooks setup guide and a contributing guide.
- A Discord server.
- A launch post on X from the engineer, inviting people to try, critique, fork and contribute.
- A video about the product by the famous co-creator on their personal social account.
- A logo and brand assets.
