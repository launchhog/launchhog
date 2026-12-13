# Launch review

## Launch review: Quillvault

## In one paragraph
Quillvault is an MIT-licensed CLI, MCP server and TypeScript library. It puts Postgres + pgvector hybrid search over a git repo of markdown "brain" pages, and it ships a set of markdown skills (ingest, query, maintain, enrich, briefing) that tell a personal AI agent how to read from that brain and write back to it. It is aimed at founders, investors and operators who are comfortable in a terminal and already run, or want to run, an agent such as OpenClaw, Hermes Agent or Claude Code. **Is there a real market?** Yes, but it is narrower than the "people who think for a living" pitch suggests. The need is real and widely felt: "my agent forgets everything, and my notes are too big to grep" is a common complaint. The people who will actually install this, though, are the slice of that group who will pay for Supabase Pro, keep two API keys and maintain cron jobs. **How good is the fit?** For that slice it is strong. The compiled-truth + timeline model, the skillpack and the maker's real deployment are the genuinely new parts, and they are more convincing than yet another vector-search wrapper. For the wider audience the headline invites, the fit is weak: there is no demo data, no local or SQLite option, a $25/mo database plus two cloud LLMs are needed for the full experience, and a very personal corpus (dossiers on thousands of people) gets sent to OpenAI and Anthropic. **What will land:** the knowledge model, the honesty about where `grep` stops scaling, the reversible binary migration and the contract-first CLI/MCP parity. **What will get attacked first:** "why does a markdown notes tool need hosted Postgres and two API keys," "you're sending dossiers on 3,000 people to OpenAI," "this is an open-core funnel for the hosted version," and attention that comes from the maker's fame rather than the product.

## What I read
- **Your project:** `PRODUCT.md` only. There is no code, README, demo or docs in the folder, so every statement about behaviour below comes from what the doc claims. None of it has been verified.
- **Comparable products I know of (from training knowledge, no web access, possibly out of date by late 2026):** Obsidian with AI plugins (Smart Connections, Copilot for Obsidian), Khoj, Reor, Basic Memory (markdown-backed MCP memory), the many Obsidian/filesystem MCP servers, Mem, Notion AI / Notion Q&A, Logseq/Tana AI features, Rewind/Limitless-style personal recall, agent memory layers (mem0, Letta/MemGPT, Zep/Graphiti, Cognee, Supermemory), personal CRMs (Clay, Dex), and the general pattern of "RAG over my notes" weekend projects. I cannot see current pricing, adoption or recent launches for any of these, and newer entrants almost certainly exist that I don't know about. I have no comment dataset. Every objection below is my reasoning about how launches like this are usually received. None of them are quotes.

## The product itself
- **Who it is for, and what they do today:** A heavy knowledge worker with thousands of notes, contacts and meetings who wants a personal agent to answer "who / what / what changed / prep me" questions over their own history. Today they get by with Obsidian + grep or an AI plugin, Notion/Mem search, a personal CRM, a calendar, an agent's built-in memory, or a home-made RAG script over a notes folder.
- **Is the need real?** **Strong for the core job, Mixed for this form factor.** Agent memory and "chat with my notes" are among the most built and most requested categories in personal AI, so the pull is not in doubt. The doubt is whether the people who feel it most will accept this particular stack: Bun + Postgres/pgvector + Supabase Pro + OpenAI + Anthropic + a 20-job cron schedule. Founders and investors with 3,000-person networks exist and care a lot, but most of them won't run `qv init --supabase`. The users who will are developer-founders and agent hobbyists. That is a real, vocal, early-adopter market, and it is exactly the Hacker News / X audience you plan to launch to. It is not the mass knowledge-worker market the positioning implies.
- **Already out there:**
  - **Obsidian + Smart Connections / Copilot:** ahead on zero infrastructure, local-first embeddings, a GUI and an existing user base. Behind on agent write-back, a typed graph, timeline/compiled-truth discipline, MCP-first design and scale past ~10k docs.
  - **Basic Memory and other markdown MCP servers:** ahead on setup (local files, no database, often SQLite). Behind on hybrid search quality, dedup, chunking strategies, binary handling and the skillpack's operational playbook.
  - **Khoj / Reor:** ahead on self-hosted and local-model options and an app-like UI. Behind on the agent-centric knowledge model and remote MCP.
  - **mem0 / Letta / Zep / Supermemory:** ahead on being a drop-in memory API for agent builders, with hosted tiers. Behind on human-editable markdown as the source of truth and "human always wins."
  - **Mem / Notion AI:** ahead on no setup and polish. Behind on ownership, portability, git and agent access.
  - **Clay / Dex (personal CRM):** ahead on automatic contact enrichment with a UI. Behind on unifying people with ideas, meetings and media in one agent-readable store.
  - **A DIY script (pgvector + embeddings over a notes folder):** this is the "I built this in a weekend" substitute. Quillvault is ahead on everything around retrieval (sync, versions, dedup, parity tests, skills) and must make that visible fast.
- **What gets products like this picked up:**
  - Local-first, own-your-data story: **partly**. The markdown is yours, but full search needs a cloud database and two cloud LLMs.
  - Try it in a minute on something real: **missing**. No demo data, and "90 seconds" assumes Supabase and keys are already in place.
  - A clear, opinionated model people can copy even without the tool: **have**. Compiled truth + timeline, schema doc and skillpack, and it works without Postgres.
  - Works with the agent/editor I already use: **have / partly**. Claude Code, Cursor, Windsurf, Claude Desktop and Perplexity work. ChatGPT does not until v0.7.
  - Proof from real use: **have**. The maker's 10k-file brain is a strong story, provided it is shown and not only stated.
  - A visible result (screenshot, video, before/after query): **missing**. No demo video or website is stated.
  - Free to run small: **partly**. MIT and free to self-host, but the recommended path costs $25/mo, and the free tier "won't fit a large brain."
- **What would stop a willing user:** Postgres/Supabase account and the Pro tier cost; two API keys before semantic search works; text from very private notes going to OpenAI and Anthropic; installing Bun; the Supabase pooler-string gotcha; having to paste skillpack sections into the agent before the tools are useful; no ChatGPT support; uncertainty about where the hosted commercial version leaves the open-source one.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No zero-infrastructure path to *search*. Full value requires Postgres + pgvector (Supabase Pro recommended) plus OpenAI and Anthropic keys. | "Postgres + pgvector is required for the search layer; only the Postgres engine ships. SQLite engine is designed but not built." Free tier "won't fit a large brain." Without OpenAI: keyword-only. No Docker Compose for self-hosted Postgres yet. | Blocks adoption (Obj. 1, 2) | Short term (days): ship the Docker Compose file you already use for E2E tests as the documented local path, with Supabase free tier for small brains. Medium term (1–3 weeks): build the SQLite engine yourself rather than leaving it to "community PRs welcome", because it is the adoption unlock, not a nice-to-have. |
| ★ Private, high-sensitivity data goes to third-party LLMs, and the data story is incomplete. | Text goes to OpenAI for embedding and to Anthropic for expansion/chunking. Enrich skills call unnamed external APIs. "Encryption, telemetry and the hosted version's data handling: not stated." The corpus includes 3,000+ people dossiers, emails and meeting transcripts. | Blocks adoption for the target user (Obj. 3, 4) | Days: a plain "what leaves your machine" table in the README. State telemetry (ideally none) and name the enrich providers. 1–2 weeks: pluggable embedding provider with one local option (e.g. an Ollama / local embedding model), and an `--offline` mode that disables all outbound LLM calls. |
| ★ No way to try it without your own large corpus, and nothing to see before installing. | "No demo data ships; it works only on your own files." Demo video / website: not stated. "90 seconds" excludes Supabase and key setup. | Blocks adoption (Obj. 5) | Days: a small public sample brain repo (fictional people, companies and meetings in your schema) plus a 2-minute screen recording of import → `qv query` → an agent answering "prep me for my meeting." Reword the time claim to what's measured from a clean machine. |
| The MCP tools are not useful on their own. The agent needs the skillpack pasted in. | "The MCP tools alone are not enough; the agent needs the skillpack instructions pasted into its context." | Hurts (Obj. 6) | Days–1 week: expose skills as MCP prompts/resources (or a `get_skill` tool) so MCP clients can load them without copy-paste. Ship one recommended minimal system-prompt block, not "relevant sections." |
| Open-core trust: a hosted commercial version is "being started separately," with no pricing and no data handling stated. | Pricing and data handling of the hosted version: not stated. | Hurts (Obj. 4) | Hours: one README paragraph saying what stays MIT forever, whether any feature will be hosted-only, and that the hosted version is optional. |
| Maker-specific leftovers and operational sprawl: a page type for the maker's own organisation, a 20+ job cron schedule, a 7-step tiered-spend enrichment pipeline, an irreversible `files clean`. | Feature 4 lists "a type specific to the maker's own organisation." Skillpack has 20+ cron jobs. `files clean` is irreversible. | Cosmetic to Hurts (Obj. 7) | Days: remove or generalise the org-specific type. Split the skillpack into a "starter" (ingest + query + daily sync) and an "advanced" tier. Make `files clean` require `verify` to pass plus an explicit confirmation flag. |

This is a read of how people are likely to see the need and the product. It is not a forecast of success.

## Likely objections, most likely first

### 1. "Why not just use Obsidian with Smart Connections, or Basic Memory / a filesystem MCP server? Those work on my markdown with no database."
- **How likely:** Very likely. Every notes-plus-AI launch gets measured against Obsidian's plugin ecosystem and against simpler local MCP memory servers.
- **Why I expect it:** The README positions the markdown repo as the source of truth, and that invites a direct comparison with tools that already index markdown locally. The Postgres + Supabase + two keys requirement looks heavy next to them.
- **Does it apply to you?** Partly. Your real differences are the compiled-truth/timeline model, typed links and graph traversal, write-back skills, dedup/RRF hybrid search, versioning, binary migration, and scale past ~10k docs. None of that is obvious from the headline.
- **Do before launch:** Add a short, fair "When to use something else" section. Say plainly that under ~1,000 files you should use the schema + skills with grep or an Obsidian plugin. Say that Quillvault is for when an agent writes to a brain daily and you are past several thousand pages. **Prepared answer:** "If you're under a thousand notes, you don't need this. Use the schema and skills with plain files, which work with any agent. Quillvault is for when an agent is writing into the brain every day and you're at many thousands of pages, where you need hybrid search, typed links, versions and sync from git. It also isn't an Obsidian replacement: point it at your vault and keep editing in Obsidian."

### 2. "A notes tool that needs Supabase Pro, Postgres, Bun, an OpenAI key and an Anthropic key? That's not 90 seconds."
- **How likely:** Very likely. The requirements list and the headline time claim sit next to each other.
- **Why I expect it:** Launches with a "seconds to first result" claim usually get the claim tested in the comments. Database plus multiple keys is a common reason people bounce.
- **Does it apply to you?** Yes. The 90 seconds is only true once Supabase and keys exist. Supabase Pro is "the starting point." The SQLite engine and Docker Compose aren't shipped.
- **Do before launch:** Ship Docker Compose for local Postgres, and say the free tier works for brains under a stated size. Restate the time claim as "90 seconds from `qv import` to results, once the database is connected." Better still, time the full path on a clean machine and publish that number. Keyword search works with zero keys, so lead with that.

### 3. "You're sending dossiers on 3,000 people, emails and meeting transcripts to OpenAI and Anthropic."
- **How likely:** Very likely. This is the people this product is for (investors, founders), and the example data is unusually personal and involves third parties who never consented.
- **Why I expect it:** Privacy is the standard first-page objection to personal-knowledge AI tools. Building "compiled dossiers" on people adds a creepiness angle beyond ordinary note-taking.
- **Does it apply to you?** Yes. Embeddings and expansion go to third-party APIs by design. Enrich skills call unnamed APIs. Encryption and telemetry are unstated.
- **Do before launch:** Publish a data-flow table (what goes where, by command). Name the enrich providers. State that there is no telemetry, if true. Add a local embedding option, or at least document how to swap the provider through the pluggable layer. **Prepared answer (if no local option yet):** "Today embeddings use OpenAI and query expansion uses Anthropic, both under their API data terms. Your markdown and database stay in your own repo and your own Postgres. Keyword search needs no keys at all. A local embedding provider is the next thing I'm adding, and the engine layer was built so that's a small change."

### 4. "This is a funnel for the hosted version. Open source until it isn't."
- **How likely:** Likely. MIT plus a separately-started commercial hosted version plus a famous maker is the exact pattern that draws this.
- **Why I expect it:** Open-core launches routinely get asked what will stay free, especially when the hosted pricing is undisclosed.
- **Does it apply to you?** Partly. The licence is MIT and everything is self-hostable. The hosted version's scope, pricing and data handling are not stated.
- **Do before launch:** Put a "Quillvault and the hosted version" paragraph in the README with commitments you can keep: nothing in the repo moves behind a paywall, self-hosting stays first-class, and the hosted version's data handling will be published before it takes users.

### 5. "There's nothing to try. I'm not pointing this at my real notes to find out if it's any good."
- **How likely:** Likely. Trying it first means trusting it with private data and setting up infrastructure.
- **Why I expect it:** Tools that only work on your own data and ship no sample or demo tend to get "screenshot? video?" comments and low try-rates.
- **Does it apply to you?** Yes. No demo data ships, and no demo video or website is stated.
- **Do before launch:** A public sample brain (say 300–500 fictional pages in your schema, with people, companies, meetings and a deal with a timeline), the command to import it, and a short video showing the four example questions answered. This also answers objection 1, because it shows what compiled truth + timeline buys you.

### 6. "So the 30 MCP tools don't actually work until I paste a wall of instructions into my system prompt?"
- **How likely:** Likely, among Claude Code / Cursor users who come in through MCP.
- **Why I expect it:** MCP users expect add-server-and-go. The doc itself says "the tools are not enough."
- **Does it apply to you?** Yes.
- **Do before launch:** Serve the skills over MCP (prompts/resources) so a client can pull them, and ship one short copy-paste block for clients that can't. Make `qv serve` print where that block lives.

### 7. "This is one famous person's personal setup open-sourced. Cool for them, but it's not a product."
- **How likely:** Likely. The maker's profile will bring attention and also scepticism about upvotes coming from the name. Maker-specific details (an org-specific page type, a 20-job cron, a "dream cycle") feed it.
- **Why I expect it:** High-profile maker launches commonly split into "this is great" and "this only got attention because of who posted it." Highly personal reference architectures read as idiosyncratic.
- **Does it apply to you?** Partly. The engineering (parity tests, idempotent import, reversible migration, doctor/health) is product-grade. The defaults and skillpack are tuned to one person.
- **Do before launch:** Remove the maker-specific page type. Provide a "starter" skillpack (ingest, query, nightly sync) next to the full one. Credit OpenClaw and others clearly. In the first comment, talk about the tool and the model rather than yourself.

### 8. "Does 'compounding' mean the agent silently rewrites my notes? What happens when it's wrong?"
- **How likely:** Possible. More likely from careful readers than the first wave.
- **Why I expect it:** Agents rewriting compiled truth automatically, enrichment from external APIs and a nightly dream cycle all raise accuracy and drift concerns.
- **Does it apply to you?** Partly. Compiled truth is rewritten by the agent, but the timeline is append-only, every fact is meant to be source-attributed, versions are snapshotted with `revert`, the markdown is in git, and "human always wins."
- **Prepared answer:** "Yes, the agent rewrites the compiled-truth section. That's the point. But every rewrite is versioned and revertible, the timeline underneath is append-only evidence with sources, and it's all markdown in git, so you can diff it. If you edit a page yourself, sync takes your version."

## Also likely to come up
- "Local embeddings / Ollama support?" This is a feature request, and it is a strong one.
- "ChatGPT support?" The answer is v0.7 with OAuth 2.1. Say so up front.
- "Why Bun and not Node/npm?" Have one line on why, and point to the compiled binaries.
- "Is 1536-dim from text-embedding-3-large intentional?" Note that it is the shortened-dimension setting, and say why.
- "What does it cost per month at 10k pages, all in?" Give one worked example: database, embedding, Haiku.
- "Can I use it with Obsidian / Logseq / Notion exports without restructuring everything?" Point to the migrate skill, and say what's lossy.
- "How does this compare to mem0 / Letta / Zep for agent memory?" Answer: world knowledge in human-editable markdown, versus opaque agent memory.
- "The `files clean` step scares me." Explain the safeguards and the verify step.

## What people will likely praise, and whether you have it
| Praised for | Why | You |
|---|---|---|
| Markdown in git as the source of truth, "human always wins" | Ownership and portability are what this audience values most | Have |
| Compiled truth + append-only timeline model | Simple and copyable, solves the "notes rot" problem, and works even without the tool | Have. Lead with it |
| Honest scaling guidance ("grep is fine until ~1k–10k docs") | Reads as candid, not salesy | Have. Keep it prominent |
| Real-world proof from daily use at 10k+ files | Shows it survives contact with a messy corpus | Have, but only as numbers. Show a redacted screenshot or video |
| Engineering quality: contract-first CLI/MCP parity, idempotent import, `doctor`, E2E tests | Developers reward visible rigour | Have. Mention it briefly |
| Reversible binary migration with dry-run | Solves a real git-bloat pain | Have (watch the irreversible last step) |
| Fully local / private | Top praise for personal-knowledge tools | Missing until local embeddings and a local database path exist |
| Try-in-a-minute demo | Converts curious readers into users | Missing |

## Launch route
- **How products like this usually spread:** Developer-facing personal-AI tools usually spread through a Show HN or GitHub-trending moment, then posts in agent and MCP communities (OpenClaw/agent forums, Claude Code and Cursor users, MCP server directories, r/ObsidianMD and r/LocalLLaMA if a local option exists). After that comes word of mouth from people sharing their own brain setups. Templates and patterns (here: the schema and skillpack) often travel further than the tool itself.
- **Recommended order for this product, and why:**
  1. Before any public post, close the three ★ gaps at least minimally: Docker Compose local path, data-flow table plus no-telemetry statement, sample brain plus short video. Ask 5–10 developer-founders to install from a clean machine and fix what breaks.
  2. **X first**, since you have a large following there. Post the knowledge model and a video of real queries, and lead with the idea (compiled truth + timeline, the memex) rather than the stack.
  3. **Show HN a day or two later**, from the repo, with the honest first comment below. The X wave will already have surfaced the setup and privacy questions, and your README answers will be ready.
  4. Then submit to MCP server directories and the OpenClaw skill listing, and post in Obsidian/Logseq communities focused on the migrate skill.
  5. Ship local embeddings or SQLite as the "week two" update, which gives you a second, legitimate reason to post.
- **First post. Title options:**
  - "Show HN: Quillvault – hybrid search and agent write-back for a markdown brain in git"
  - "Show HN: Quillvault – a markdown knowledge base your AI agent reads and writes (MCP, pgvector)"
  - "Show HN: Quillvault – compiled truth + timeline pages for an agent-maintained second brain"
  (Avoid the follower count, "smarter when I wake up," and memex grandeur in the title. Keep them for the body.)
- **What the first comment should say:** Why you built it (setting up an agent, notes outgrew grep). The knowledge model in three lines. Who it's for and who should not bother (under ~1k files: use the schema + skills with plain files). Exactly what it needs (Postgres/pgvector, optional keys, and what works with none). What data leaves the machine. What is and isn't coming (local embeddings, SQLite, ChatGPT in v0.7). The relationship to the hosted version. Credit to OpenClaw and other projects it builds on. A link to the sample brain and video.

## Pre-launch checklist
- [ ] Docker Compose for local Postgres + pgvector documented as a first-class path, with the stated brain size that fits Supabase free tier.
- [ ] Zero-key quickstart: import + `qv search` working with no OpenAI/Anthropic keys, shown first in the README.
- [ ] "What data leaves your machine" table, by command (import, embed, query, chunk, enrich, files). Enrich providers named. Telemetry stated.
- [ ] Local or pluggable embedding provider, or a dated commitment to one.
- [ ] Public sample brain repo (fictional data in your schema) and a 2-minute video of the four example questions.
- [ ] Time-to-result claim re-measured from a clean machine, and the "90 seconds" wording made accurate.
- [ ] Skills available over MCP, or one minimal copy-paste system-prompt block, linked from `qv serve` output.
- [ ] README paragraph on the hosted version: what stays MIT, data handling, optional.
- [ ] "When to use something else" section (Obsidian plugins, plain files under ~1k docs).
- [ ] Maker-specific page type removed. "Starter" skillpack split from the full 20-cron reference.
- [ ] `files clean` gated on a passing `verify` and an explicit confirmation flag.
- [ ] Worked monthly cost example at ~10k pages (database + embedding + Haiku).
- [ ] ChatGPT status (v0.7, OAuth 2.1) stated up front in the MCP section.
- [ ] Credit to OpenClaw, Hermes Agent and any project this builds on, in the README and the first comment.
- [ ] Demo, links, install (bun, ClawHub, binaries), OpenClaw setup prompt and quickstart tested end to end on a clean machine.
