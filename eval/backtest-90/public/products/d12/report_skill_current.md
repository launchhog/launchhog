# Launch review: Quillvault

## In one paragraph
Quillvault is an MIT-licensed CLI, MCP server and TypeScript library. It turns a git repo of markdown (one page per person, company or deal, with "compiled truth" on top and an append-only timeline below) into a hybrid-searchable store in Postgres + pgvector that a personal AI agent reads from and writes to. It is for heavy knowledge workers who already run an agent (OpenClaw, Hermes Agent, Claude Code, Cursor) and have thousands of notes, contacts and meetings. **Is there a real market? Yes, but it is narrow.** Agent users with big markdown collections clearly want persistent, searchable memory: comparables in this exact niche (MemPalace, graphify, codebase-memory-mcp) drew tens of thousands of stars and threads of people describing their own set-ups. The broader "second brain" crowd is openly sceptical ("why not just use my notes app", "just read the files"). Fit is strong for people like the maker and weak for the median Hacker News reader. That reader does not have 1,000+ long documents, will not pay $25/month for Supabase to try it, and will not send their whole life to OpenAI and Anthropic. **What will land:** the idea, the markdown-as-source-of-truth stance, the scale of the maker's own brain, and the free MIT licence. **What gets attacked first** (on HN, where criticism concentrates; X will be warm and repost-heavy): "why not grep / Obsidian / plain files", where all that personal data goes (including dossiers on 3,000 other people), "would this be here without the famous maker", and the cloud-only, Postgres-only set-up. The three product gaps to close before launch: a local/no-cloud path, a way to try it without your own large brain, and proof that the retrieval actually beats the plain way.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. The product is unreleased and there is no code to inspect. Every product fact below comes from that document. Where it is silent I leave `[fill in: …]` or `[check: …]`.
- **Comparable breakouts:**
  - **MemPalace**: open-source AI memory for agents, MCP, famous co-maker, launched on X. The closest on launch dynamics.
  - **Littlebird**: "the AI assistant that already knows your work", a personal memory of meetings, docs and contacts. Closest on audience and on privacy exposure.
  - **graphify**: turns a raw folder into a queryable knowledge graph for Claude Code, explicitly built on Karpathy's LLM-knowledge-base workflow. Closest on concept.
  - **codebase-memory-mcp**: a local index served over MCP so agents stop re-reading files. Closest on the "agent memory across sessions" pitch and the "vs grep" argument.
  - **context-mode**: a local SQLite FTS5 index behind an MCP server. Same retrieval-for-agents argument, and its HN thread argued BM25 vs hybrid.
  - **Trails**: Claude Code finds connections across 100 books. Closest on the "AI makes you smarter / finds connections" claim and the de-skilling backlash.
  - Supporting threads: the OpenClaw r/ClaudeCode thread "What do people actually use openclaw for?", which names "second brain" directly, and scattered HN/Reddit comments found with `comments all --grep`.
- **Volume:** the checklist scanned 655 HN/Reddit replies across five comparables. I read about 250 comments in full or in long excerpt, plus targeted greps across all 18,249 HN/Reddit comments for second brain / Obsidian / memex / Postgres / grep / MCP-tool bloat / privacy.
- **Data limits that matter here:**
  - Every product in the dataset succeeded, so the data shows how breakouts were received, not why others failed.
  - No comparable has Quillvault's exact shape: a Postgres-backed, cloud-key-dependent personal CRM-like brain.
  - MemPalace is the only comparable with a famous maker, and its fame came from outside tech. Yours is famous inside the startup world, which HN treats differently: expect more "who is this for, VCs?" and less "is it really theirs".
  - The checklist found no named alternatives automatically. The alternatives below come from my reading of the comments, plus general knowledge where marked.

## The product itself
- **Who it is for, and what they do today:** founders, investors and operators with large volumes of meetings, contacts and notes who run a personal agent. Today they use (a) an Obsidian/Notion/Logseq vault plus the agent reading files with grep, (b) an Obsidian MCP server, (c) the agent's built-in memory (OpenClaw `memory_search`, CLAUDE.md), or (d) a memory MCP such as MemPalace or claude-mem. All of these appear in the data. A commenter describes the Obsidian MCP set-up: "Obsidian MCP - connects Claude Code directly to my knowledge vault. Game changer for projects where context lives in markdown notes rather than code files." ([Reddit](https://www.reddit.com/comments/1s0u2ms/_/obzi5a6/)). The do-nothing alternative is a notes app plus search.
- **Is the need real? Mixed: strong inside the agent-power-user niche, weak outside it.** In the comparables' threads I counted 7 comments that say some form of "I need this / I already do this and it matters", against 8 that say "who wants this / I already do it with X / it is not worth the upkeep". This is from targeted reading, not an exhaustive count.
  - For: "The session reset problem is the one that actually gets me. It's not just the tokens and it's that every new Claude Code session you're essentially re-teaching it the same structural facts" ([Reddit, codebase-memory-mcp](https://www.reddit.com/comments/1rp6pkr/_/o9l1lau/)). Also: "Memory. I have built up so many scripts and crons and integrated little programs and memories with open claw it would be difficult to migrate to some other system." ([HN](https://news.ycombinator.com/item?id=47030090)).
  - Against: "second brain/todo tracking/calendar, why not just use the exiting notes/todo apps its much faster and doesn't cause you \"tokens\"." ([Reddit, 116 pts, 108 replies](https://www.reddit.com/comments/1rcx9di/)). Also: "Reality is, a project wikis is another thing to maintain - I tried it myself and found spending too much time on maintenance vs building." ([Reddit, graphify, 78 pts](https://www.reddit.com/comments/1sdaakg/_/oeh85py/)).
  - Demand signal (data): graphify's "built from Karpathy's workflow" post took 902 points on r/ClaudeCode. MemPalace reached about 36K stars in 5 days. A follow-up post combining "Karpathy's LLM Wiki with Milla Jovovich's MemPalace" drew 67 replies ([Reddit](https://www.reddit.com/comments/1sh48b4/)). People want agent memory. They disagree about whether it needs a database.
- **Already out there:**
  - **Plain files + grep / the agent reading files.** Ahead: Quillvault scales past a few thousand docs, has hybrid ranking, typed links and stale alerts. Behind: needs no database, no keys and no money. Commenters defend it hard: "Just read the code bro is the best play for repos you work on. It works." ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oeiv14y/)).
  - **Obsidian + an Obsidian MCP server** (from the data). Ahead: graph traversal, timeline/compiled-truth model, version history, remote MCP. Behind: Obsidian has a UI, mobile apps and a huge user base, and its MCP needs no Postgres.
  - **MemPalace** (data). Local-first on ChromaDB, "zero API calls", free. Ahead: the knowledge model, git as system of record, the people/company graph. Behind: MemPalace runs locally with no cloud keys, which is the one thing HN praised it for.
  - **graphify / Karpathy's LLM-wiki pattern** (data). Ahead: database-backed search, sync, versioning. Behind: one `pip install` and a slash command, with no database.
  - **claude-mem, codebase-memory-mcp, context-mode** (data). These are local SQLite-style tools. They are ahead of Quillvault on zero set-up and behind on personal-knowledge modelling.
  - **Hosted "knows your work" assistants** like Littlebird and Rewind/Limitless (data). They are ahead on zero set-up (no integrations, no files to curate). Quillvault is ahead on ownership: your markdown, your database, MIT.
  - **Mem0, Letta, Supermemory, Notion AI, Obsidian Smart Connections** (from general knowledge, not in the data). Expect them named as "why not X".
- **What got comparables picked up:**
  - Famous-maker announcement on X (MemPalace, `ignited_by: maker_famous`, 0 days to ignite). You: **have**.
  - A concrete number in the title: context-mode's "315 KB of MCP output becomes 5.4 KB" and "98%" (570 HN points), codebase-memory-mcp's "120x", graphify's "71.5x". You: **partly**. You have scale numbers (10,000 files, 3,000 people) but no outcome number (retrieval quality, time saved, tokens saved).
  - Free and local, no data leaves the machine (MemPalace praise, context-mode). You: **missing**. Data goes to OpenAI and Anthropic, and the store is Supabase by recommendation.
  - Riding a named moment, Karpathy's LLM knowledge base (graphify). You: **partly**. The compiled-truth/markdown pattern is the same idea, but the doc does not frame it that way.
  - Zero-set-up first result: Littlebird's "ask it what you've been working on this week", graphify's one command. You: **partly**. The "90 seconds" claim exists, but it needs Bun, Supabase, two keys and your own corpus.
- **What would stop a willing user:**
  - **Money:** Supabase Pro at $25/mo is the recommended start, and the free 500 MB tier will not fit a large brain. Your own storage estimate is ~750 MB for 7,500 pages.
  - **Keys:** an OpenAI key and an Anthropic key. Without them you get keyword-only search.
  - **Trust:** all page text is sent to OpenAI for embedding and to Anthropic for expansion and chunking. Telemetry, encryption and the hosted version's data handling are "not stated".
  - **Set-up friction:** the Supabase Session Pooler gotcha, Bun, and pasting the skillpack into the agent's prompt ("the tools are not enough").
  - **No sample data:** a new user without 1,000+ long docs cannot see the value. By your own doc, grep is fine below that.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No local / no-cloud path: Postgres + pgvector is required, SQLite is "designed but not implemented", embeddings are OpenAI-only, and there is no Docker Compose for self-hosted Postgres | PRODUCT.md "Known limitations", "Models / third parties". Littlebird's top HN thread asked for local-first ([HN](https://news.ycombinator.com/item?id=47494634)). MemPalace was praised for "memory portability that's managed locally" ([HN](https://news.ycombinator.com/item?id=47682192)). Objections #2 and #4 | Blocks adoption for the HN / r/LocalLLaMA audience | At minimum, ship the Docker Compose Postgres + pgvector you already use for E2E tests (small). Add a local embedding option `[fill in: which provider/model]` (medium). The SQLite engine with FTS5 + vector is large; announce a date if it will not make launch |
| ★ No way to see the value without your own big brain: "No demo data ships", and value starts at ~1,000–10,000 docs | PRODUCT.md "Features" 1 and "Known limitations". Littlebird's pickup came from a concrete first task ("ask it what you've been working on this week", case file). graphify's was one command | Blocks adoption: most readers cannot reproduce your result | Ship a sample brain (synthetic people/companies/meetings, a few thousand pages) plus a 2-minute video or GIF of `qv query` and a meeting-prep briefing on it. Medium |
| ★ No proof that it beats the plain way: no retrieval benchmark versus grep / the agent reading files, and no evidence for "makes you smarter over time" | PRODUCT.md "Claims" lists only scale, speed and cost numbers. MemPalace's benchmark was audited within a day ([HN](https://news.ycombinator.com/item?id=47674200)). Trails was asked "What meaningful connections did it uncover?" ([HN](https://news.ycombinator.com/item?id=46570547)). Objections #1 and #5 | Hurts: the headline claim gets turned against you | A small reproducible eval on the sample brain: N questions with known answers; keyword vs hybrid vs agent-with-grep; hit rate, latency, tokens. Publish the script. Medium |
| No plain statement of what data leaves the machine, including other people's personal data (3,000 dossiers, emails, calendar) | PRODUCT.md "Where data goes" leaves encryption, telemetry, enrich providers and hosted handling as "not stated". Littlebird drew 24% privacy comments, context-mode 11% (checklist). Objection #2 | Hurts | A one-page DATA.md: every outbound call (OpenAI, Anthropic, enrich APIs `[fill in: which]`), telemetry `[fill in: yes/no]`, encryption at rest `[fill in]`, how to run keyword-only with zero outbound calls. Small |
| First run is heavy and the "90 seconds" claim is fragile: Bun + Supabase CLI + the pooler-string gotcha + two env keys + a 9-step agent prompt + skillpack pasted by hand | PRODUCT.md "Getting started". Day-one install failures were 13.7% of codebase-memory-mcp and 12.1% of context-mode comments (checklist `doesnt_work`) | Hurts | Time the path on a clean machine and publish the honest number. Make `qv init` detect a non-pooler URL and fail with the fix. Ship a keyword-only mode that needs no keys. Small–medium |
| Open-core ambiguity: a hosted commercial version "is being started separately", with no pricing and no word on what stays MIT | PRODUCT.md "Pricing and licence" | Cosmetic–hurts | One paragraph in the README: what the hosted version adds, and a commitment that the engine, skills and MCP stay MIT `[fill in]`. Small |

This describes how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest. The main launch platforms you name are HN and X. HN will set the critical tone. X will be mostly praise and reposts, with criticism arriving as quote-posts about the maker and the hype.

### 1. "Why do I need Postgres and embeddings for my notes? Grep / Obsidian / letting Claude read the files works fine. This is just RAG again."
- **How likely:** Very likely. 4 of 6 comparables drew "why not X" or "just read the files" (codebase-memory-mcp 17.9%, context-mode 12.1%), and you are fully exposed: your own doc says grep is fine up to ~1,000 docs.
- **Seen on comparables:**
  - graphify: "Honestly we get a 'new' rag pipeline almost every day, but agents are genuinely good at finding their way through if you point them in the right region." ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oeiihdz/))
  - graphify: "Just read the code bro is the best play for repos you work on. It works." ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oeiv14y/))
  - codebase-memory-mcp's second-most-upvoted reply was "How does this compare to Serena mcp?" ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/)).
- **Does it apply to you?** Yes. PRODUCT.md: "Postgres is added when `grep` stops being enough … roughly 1,000–10,000 long markdown docs". The claim "in milliseconds, not 30 seconds of grepping" has no published measurement behind it.
- **Do before launch:** Publish the small eval from gap ★3 (grep vs keyword vs hybrid on the same questions). Lead the README with the no-Postgres path ("the knowledge model is just markdown"), so the answer to "just use files" is "yes, start there".
- **Prepared answer:** "Agreed: below roughly a thousand long docs, use the schema and skills with plain files; no database needed. Quillvault is for when the brain gets big enough that grep returns too much or too little. On our sample brain, hybrid search found `[fill in: x/N]` answers vs `[fill in: y/N]` for grep, at `[fill in]` ms. The eval script is in the repo."

### 2. "So every note, email, meeting transcript and a dossier on 3,000 people goes to OpenAI and Anthropic? Did those people consent?"
- **How likely:** Very likely. Privacy was the top bucket on Littlebird (24%) and second overall (4 of 5 comparables with 3+ comments), and your exposure is larger than theirs: you hold third parties' personal data, and embedding sends all text out.
- **Seen on comparables:**
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a cloud solution, regardless of any claims you make about encryption." ([HN](https://news.ycombinator.com/item?id=47494634))
  - Littlebird: "If you thought Slack logs were damning in discovery, wait til someone suing or prosecuting you figures out that everything you typed and looked at, etc., is in the cloud" ([HN](https://news.ycombinator.com/item?id=47494592))
- **Does it apply to you?** Yes. PRODUCT.md "Where data goes": "Text is sent to OpenAI for embedding and to Anthropic for expansion/chunking". Enrich skills call external APIs ("specific providers not stated"). Encryption and telemetry are "not stated". The flagship use case is "3,000+ people with compiled dossiers and relationship history".
- **Do before launch:** Write DATA.md (gap row 4). Make "zero outbound calls" a documented mode (keyword-only, no keys). Add a local embedding option if at all possible. Drop or soften the word "dossier" in launch copy.
- **Prepared answer:** "Your markdown stays in your git repo and the index lives in your own Postgres. Nothing goes to us. Embedding and query expansion do send text to OpenAI and Anthropic under their API terms. If that is a deal-breaker, run without keys: keyword search makes no outbound calls. Local embeddings: `[fill in: status/date]`. Telemetry: `[fill in]`."

### 3. "Would this be on the front page if <maker> hadn't posted it? Did they even write it, or is it vibe-coded with an AI-written README?"
- **How likely:** Likely. On MemPalace, the only famous-maker comparable, it was the head of the thread. Trails was hit on LLM-voice text. You are exposed through the maker's fame and a very long README and spec.
- **Seen on comparables:**
  - MemPalace: "The project user makes me suspicious, unless it is actually the actress (like why use her name for your GitHub acct?)" ([Reddit, 579 pts](https://www.reddit.com/comments/1sexr5v/_/oet79b0/))
  - MemPalace: "It \"works\" because it's a standard vibe-coded stack. It doesn't do what's claimed in the README, however." ([Reddit](https://www.reddit.com/comments/1sexr5v/_/oetvlli/))
- **Does it apply to you?** Partly. The maker is "a very well-known figure in the startup world". The project "started as a personal project while setting up an AI agent". Whether it was largely agent-written is not stated `[fill in]`.
- **Do before launch:** Write the HN post and your replies yourself, in your own voice. Say plainly how it was built (by hand, with an agent, or both). Make sure the commit history and contributors are visible and real. Post once per community.
- **Prepared answer:** "I built this for myself while setting up my own agent and have used it daily since `[fill in: date]`. `[fill in: how much was written with an AI agent]`. Judge it on the eval and the code; criticism of either is welcome."

### 4. "$25/month Supabase plus two API keys just to search my notes? Why not SQLite / pgvector in Docker / a local embedding model?"
- **How likely:** Likely. Local-first demand appeared on Littlebird, MemPalace and context-mode. context-mode's HN thread argued storage engines (SQLite FTS5 vs tantivy). You are exposed: SQLite is not built and Docker Compose is not provided.
- **Seen on comparables:**
  - Littlebird: "I wonder if it could be local storage and you could provide your own Open Router endpoint? That way it could be a local model" ([HN](https://news.ycombinator.com/item?id=47495962))
  - Littlebird: "Um, dismissing the tech as \"the local LLMs are dumb\" seems shortsighted. I can run some pretty impressive models on my local Mac" ([HN](https://news.ycombinator.com/item?id=47495877))
- **Does it apply to you?** Yes. PRODUCT.md "Known limitations": "only the Postgres engine ships. SQLite engine is designed but not built". "Supabase free tier (500 MB) won't fit a large brain; Pro ($25/mo) is the starting point". "Self-hosted Postgres via Docker Compose is not yet provided."
- **Do before launch:** Ship the Docker Compose file you already use for E2E tests as the documented "free, local Postgres" path. That one file turns "$25/month" into "free".
- **Prepared answer:** "Any Postgres with pgvector works. Here is a `docker compose up` for a local one, so Supabase is optional. Supabase is the recommendation only because remote MCP runs on Edge Functions. SQLite is designed (see the plan doc) and PRs are welcome. Local embeddings: `[fill in]`."

### 5. "'Makes you smarter over time' and 'smarter when I wake up' — show me. What did it actually find that grep wouldn't?"
- **How likely:** Likely. Claim doubt was 3+ comments on 3 of 5 comparables (MemPalace 7.9%, context-mode 7.8%), and Trails' head of thread was exactly this question. You are exposed: no outcome number backs the core thesis.
- **Seen on comparables:**
  - Trails: "Feeding a dataset into an LLM and getting it to output something is rather trivial. How is this particular output insightful or helpful?" ([HN](https://news.ycombinator.com/item?id=46570547))
  - context-mode: "One moment you're speaking about context but talking in kilobytes, can you confirm the token savings data?" ([HN](https://news.ycombinator.com/item?id=47148209))
- **Does it apply to you?** Yes. PRODUCT.md "Claims": "Most tools help you find things. Quillvault makes you smarter over time." and "The brain is smarter when I wake up than when I went to sleep." Nothing measures either.
- **Do before launch:** Cut or soften the "smarter" lines in the HN post. Replace them with two or three concrete, checkable examples from your own use, such as a meeting-prep briefing (redacted) showing what came from which page. Keep the scale numbers, and state how they were produced. "Built within a week" will be read as "LLM-generated dossiers".
- **Prepared answer:** "Fair. 'Smarter' means the agent reads the brain before answering and writes new facts back, so the next answer has more to draw on. Here is a redacted example of a briefing with its source pages `[fill in]`. The 3,000 people pages were `[fill in: generated by the agent from calendar/email / written by hand]`."

### 6. "Who maintains the wiki? The agent will rewrite 'compiled truth' with something wrong and I won't notice."
- **How likely:** Possible. graphify drew the maintenance objection, and Trails drew "the AI mislabelled the connections". You are exposed because the agent rewrites compiled truth by design. The safeguards (version history, timeline, `revert`) exist but need explaining.
- **Seen on comparables:**
  - graphify: "a project wikis is another thing to maintain - I tried it myself and found spending too much time on maintenance vs building." ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oeh85py/))
  - Trails: "It kinda seems like the AI found a bunch of loosely related things and mislabeled the group." ([HN](https://news.ycombinator.com/item?id=46570568))
- **Does it apply to you?** Partly. PRODUCT.md: the ingest skill "updates compiled truth by rewriting". Mitigations exist: the append-only timeline, `history`/`revert`, the maintain skill, "human always wins" on sync.
- **Do before launch:** Show one compiled-truth rewrite with its timeline evidence and the `revert` command in the README. Consider a "propose, don't write" mode for compiled truth `[fill in: whether it exists]`.
- **Prepared answer:** "Compiled truth is rewritable, the timeline is not, and every rewrite is versioned: `qv history <slug>` and `qv revert`. The maintain skill flags compiled truth that is older than its newest evidence. If you edit the markdown yourself, sync takes your version."

### 7. "This is outsourcing your thinking — and an AI briefing me on my friends before dinner is dystopian."
- **How likely:** Possible. Trails drew it strongly on HN, and the waste/dystopia bucket was 3+ comments on 1 of 5. You invite it with "Who should I invite to dinner…" and "Prep me for my meeting with <person>".
- **Seen on comparables:**
  - Trails: "But perhaps you are outsourcing too much critical thought to a statistical model." ([HN](https://news.ycombinator.com/item?id=46571393))
  - Trails: "it's saving you from having to think about things where thinking about them is the point." ([HN](https://news.ycombinator.com/item?id=46574423))
- **Does it apply to you?** Partly. The use is personal recall, not replacing judgement, but the people-dossier examples are the ones that will be quoted.
- **Do before launch:** Lead the launch copy with "What have I said about <topic>?" and "what changed in this deal", not the dinner-guest example.
- **Prepared answer:** "It's a memory aid. It surfaces what I wrote and when, with the source page. The thinking stays mine; the timeline is the evidence for every claim."

## Also likely to come up
1. "Second brain? Why not just use the notes app — it's faster and doesn't cost tokens." (premise; the OpenClaw "what do people actually use it for" post, 116 pts / 108 replies)
2. "20+ cron jobs, entity detection on every message and a nightly 'dream cycle' — what does that cost per day in tokens?" (overkill; "Clawdbot/Moltbot Is Now An Unaffordable Novelty", 220 pts on r/ClaudeAI; your doc gives no Haiku or enrichment cost: `[fill in]`)
3. "How is this different from MemPalace / claude-mem / graphify / Karpathy's LLM wiki?" (named alternatives from the data; MemPalace + "LLM Wiki" combo posts already exist)
4. "How does hybrid actually rank — RRF with k=60, then which dedup wins when vector and keyword disagree?" (under the hood; context-mode's thread argued BM25 vs hybrid at length)
5. "Why OpenAI text-embedding-3-large truncated to 1536 dims, and not a local model like nomic/bge via Ollama?" (why this component. From general knowledge, the model's native size is 3072 dims: `[check: how the 1536 dims are produced]`)
6. Wishes: "SQLite engine", "Docker Compose for local Postgres", "ChatGPT connector (you say v0.7 — when?)"
7. "30 MCP tools is going to eat my context window on every message." (a r/ClaudeAI post on MCP tool schemas filling context; your doc: "exposes 30 MCP tools")
8. "Followed the setup, init failed — used the project URL instead of the pooler string; '90 seconds' took me half an hour." (day-one breakage; your own doc calls out the gotcha)
9. "Windows?" (asked on Littlebird; your doc names no OS support: `[check: Windows/Linux/macOS for binaries and Bun path]`)
10. "Quillvault — 'vault' makes me think Obsidian vault / HashiCorp Vault." (name; one HN commenter misread "vault" as an Obsidian vault; `[check: name availability on npm, GitHub, trademark]`)
11. "Free and MIT now, but there's a hosted version coming — which features end up paid-only?" (price/licence; 3+ comments on 3 of 5 comparables)
12. "`files clean` deletes my local copies and the cloud becomes the only copy — what if I lose the bucket?" (what happens when; your doc: "irreversible")

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The idea: a markdown/graph brain the agent walks | "Some form of graph markdown system is definitely the way." (graphify, [Reddit](https://www.reddit.com/comments/1sdaakg/_/oeh8piz/)) | Yes |
| Fixing the "every session starts from zero" problem | "every new Claude Code session you're essentially re-teaching it the same structural facts" (codebase-memory-mcp, [Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9l1lau/)) | Yes |
| Free and open source | The MemPalace launch post that went viral: "free open-source AI memory system" ([Reddit, 5,923 pts](https://www.reddit.com/comments/1sexr5v/)) | Yes (MIT) |
| Portable memory you control | "I'll be implementing mempalace for a few small agents to have memory portability that's managed locally." (MemPalace, [HN](https://news.ycombinator.com/item?id=47682192)) | Partly: markdown in git is portable, but search runs through cloud keys |
| Hybrid retrieval over pure keyword (the defenders' answer to objection #1) | "pure BM25 underperforms on tool outputs … I built a hybrid retriever" (context-mode, [HN](https://news.ycombinator.com/item?id=47203790)). Also "RAG is definitely preferable once your memory size grows above a few hundred lines of text" ([HN](https://news.ycombinator.com/item?id=46899597)) | Yes |
| Works when tried: a cross-source answer from one short query | "typed three words, got back a full breakdown that pulled from three different tools i'd had open." (Littlebird, [HN](https://news.ycombinator.com/item?id=47493173)) | Partly: only for users who already have a big corpus |
| Plain goodwill toward a known maker sharing their own set-up | "This really shows how ideas are worth more than the code itself nowadays." (MemPalace, [HN](https://news.ycombinator.com/item?id=47675117)) | Yes |
| "Human always wins": edit the markdown, sync picks it up; export round-trips | Inferred from your product (PRODUCT.md "Git sync") | Yes |
| Real-scale dogfooding: 13 years of calendar, 5,800 Apple Notes, 3,000 people | Inferred from your product (PRODUCT.md "Claims") | Yes |
| The compiled-truth + timeline pattern ("The compiled truth is the answer. The timeline is the proof.") | Inferred from your product (PRODUCT.md "Features" 4) | Yes |

## Launch route
- **How the closest comparables spread:**
  - MemPalace: X → ignited on X in 0 days, by the famous maker. The X announcement went first, then press and a Show HN titled "MemPalace, the highest-scoring AI memory system ever benchmarked" (67 points, [HN](https://news.ycombinator.com/item?id=47672792)). The big Reddit thread was by a third party (5,923 pts).
  - context-mode: HN → HN in 3 days, by the maker. A first Show HN (84 points), then a write-up titled "MCP server that reduces Claude Code context consumption by 98%" (570 points, 107 comments, [HN](https://news.ycombinator.com/item?id=47193064)).
  - Trails: HN → HN in 0 days. "Show HN: I used Claude Code to discover connections between 100 books" (524 points, [HN](https://news.ycombinator.com/item?id=46567400)).
  - codebase-memory-mcp: Reddit → Reddit in 8 days (r/ClaudeAI, 307 points on the "120x" post).
  - graphify: GitHub → r/ClaudeCode, "71.5x token reduction by compiling your raw folder into a knowledge graph … Built from Karpathy's workflow" (902 pts, [Reddit](https://www.reddit.com/comments/1sdaakg/)).
  - Littlebird: Show HN first (47 points), then ignited on Product Hunt through a top hunter.
- **Recommended order:** you have a large audience, so start on X (the MemPalace pattern). Post your own story and a short screen recording on the sample brain, not on your real one. Expect warm reception there, with criticism arriving as quote-posts about hype and the maker. Post the Show HN within a day, written by you and leading with the free/local path and the eval. HN is where the objections above will be decided. Then r/ClaudeCode and r/ClaudeAI, where graphify and codebase-memory-mcp caught fire. Hold r/LocalLLaMA until the local Postgres and local embedding path works, or it will be the cloud-keys thread. If the Docker Compose and sample brain are not ready, delay HN rather than launch with "Supabase Pro required".
- **First post titles**, modelled on what carried the comparables (a concrete claim, the personal experiment, or the named moment):
  - "Show HN: Quillvault – my 10,000-file markdown brain, searchable by my AI agent (MIT)"
  - "Show HN: I gave my agent 13 years of calendar and 5,800 Apple Notes – here's the open-source retrieval layer"
  - "Show HN: Quillvault – Karpathy-style markdown knowledge base, with hybrid search over MCP" (only if you credit the pattern in the README)
- **First comment** should say:
  - who you are and why you built it, in one paragraph in your own words;
  - what leaves the machine and how to avoid it;
  - the free local path (Docker Compose, keyword-only without keys);
  - the eval result, with a link to the script;
  - that the hosted version is separate, and what stays MIT.

Follow-ups I can do: draft the X thread and the Show HN post, or dig deeper into any objection above.

## Pre-launch checklist
1. ★ Ship a free, local path: document the Docker Compose Postgres + pgvector you already use in E2E tests, and a keyword-only mode with no keys and no outbound calls. State the local-embedding status `[fill in]`.
2. ★ Ship a sample brain plus a 2-minute video/GIF, so people can see value without 1,000+ docs of their own.
3. ★ Publish a small reproducible retrieval eval: grep vs keyword vs hybrid on the sample brain, with the script.
4. Write DATA.md: every outbound call (OpenAI, Anthropic, enrich APIs `[fill in: which]`), telemetry `[fill in]`, encryption `[fill in]`. Soften the "dossier" framing in launch copy.
5. Rewrite or cut "makes you smarter" and "smarter when I wake up"; replace them with one redacted, sourced example. Explain how the 3,000 people pages were made.
6. Say in the README what the hosted version is and what stays MIT.
7. Credit the patterns this builds on: OpenClaw (the doc already names it and DREAMS.md), and Karpathy's LLM-knowledge-base idea if it influenced you `[check]`.
8. Test the quickstart end to end on a clean machine (macOS and `[check: Linux/Windows]`). Time it honestly against "90 seconds". Make `qv init` catch the non-pooler Supabase URL.
9. Check the 1536-dim claim for text-embedding-3-large `[check]`, and any other number a reader can verify (import speed, storage, $4–5 embedding cost).
10. Check the name "Quillvault" for collisions (npm, GitHub, trademark) `[check]`.
11. Write the HN post and replies yourself, disclose how much was agent-written, and post once per community.
12. Have answers ready for "how many MCP tools load into context" and "what does the cron/enrichment loop cost per day" `[fill in]`.
