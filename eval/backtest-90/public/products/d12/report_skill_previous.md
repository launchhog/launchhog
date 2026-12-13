# Launch review

**Product:** Quillvault (unreleased; reviewed from `PRODUCT.md`, no code in the project folder)

## In one paragraph

Quillvault is an MIT-licensed CLI, MCP server and TypeScript library. It turns a git repo of markdown (a "brain" of people, companies, meetings and ideas) into a hybrid-searchable knowledge base on Postgres + pgvector that AI agents read from and write to. The target user is a technical founder, investor or operator who already runs an agent (OpenClaw, Hermes Agent, Claude Code, Cursor). **There is real demand for this.** Agent memory and knowledge layers were among the biggest indie breakouts of early 2026 in this dataset: MemPalace has 60.8K GitHub stars, codebase-memory-mcp 49.6K and context-mode 34.8K. The pattern keeps coming back too: people post Obsidian MCP setups, forks of Karpathy's "LLM wiki" idea, and Claude Code memory plugins. **The fit is narrower than the pitch, though.** The pitch says "people who think for a living". The people who can actually run it today are people who think for a living *and* are comfortable with Bun, git, environment variables, a Supabase Pro account and two API keys, and who already have thousands of markdown notes. **What will land:** the compiled-truth + timeline pattern, MIT licence, plain markdown as the source of truth, hybrid search over MCP, and the maker answering in person. **What gets attacked first:** the maker's fame ("this would not be on the front page otherwise", "it's a pile of markdown files"). Next come "why not Obsidian + an MCP server, or just grep", the heavy stack, and the fact that your notes, calendar and dossiers on 3,000 other people all go to OpenAI and Anthropic. Expect a mixed-to-hostile Hacker News thread and a warm X thread.

## Market fit and the biggest product gaps

This is the part you asked about, so here it is before the thread-by-thread detail.

**Is there a market? Yes, and the data shows it.** Data first, then my inference.
- Five of the closest comparables broke out on memory, context or retrieval for agents: MemPalace (60,810 stars), codebase-memory-mcp (49,588), context-mode (34,775; 570-point HN post), claude-mem (X posts at 1.66M views) and Littlebird (#1 on Product Hunt, 711 votes). graphify and several "LLM wiki compiler" projects rode the same wave after Karpathy's knowledge-base post.
- People already wire this up by hand. One example: "Obsidian MCP - connects Claude Code directly to my knowledge vault. Game changer for projects where context lives in markdown notes rather than code files." ([Reddit](https://www.reddit.com/comments/1s0u2ms/_/obzi5a6/))
- Limits of that evidence: every product in the dataset succeeded, so it shows what demand looks like, not how many similar launches failed. Almost all of the demand in the comments comes from developers who want memory for *coding agents*. Demand from non-coding knowledge workers who want a personal memex is thin in the data. Littlebird is the closest case, and it won by *removing* setup (screen reading, no integrations). The threads also date from January to April 2026 (the snapshot note says "Data as of 2026-04-10"), and you launch in December. Expect the shelf to be more crowded now than these threads show.

**How good is the fit? (my inference)** It is strong for one group: technical founders and operators already running OpenClaw/Hermes or Claude Code who have outgrown grep over a notes repo. It is weak for the broader group in the headline: non-technical investors and operators, Obsidian or Notion users who don't use a terminal, and anyone on ChatGPT. The product's value grows with the size of the brain (the doc itself says Postgres helps "at roughly 1,000–10,000 long markdown docs"), but the first-run experience gives nothing to anyone who doesn't already have that brain ("No demo data ships"). That is the core fit gap: the payoff comes after a week of feeding it, and the cost comes on day one.

**The biggest gaps in the product itself, and how to close them before launch**

| # | Gap (from `PRODUCT.md`) | Why it matters (comparables) | Close it before launch |
|---|---|---|---|
| 1 | **No zero-infra way to try the search layer.** Postgres + pgvector required; SQLiteEngine "designed but not implemented"; Docker Compose for self-hosted Postgres "not yet provided"; Supabase Pro ($25/mo) recommended | "Sledgehammer to put in a screw" was said of a memory setup on the MemPalace thread; MemPalace itself was praised for being free and local | Ship *one* zero-account path: either the SQLite engine, or a `docker compose up` with Postgres + pgvector (you already run E2E tests against this, per "What we have ready"). Put the markdown-only path (no Postgres) first in the README |
| 2 | **No demo data, so the first run is empty** | Littlebird's PH launch asked people to use it for days and then ask "what have I been working on" — a long time-to-value is a known launch risk | Ship a sample brain (e.g. a few hundred public-domain or synthetic people/company/meeting pages) so `qv import sample && qv query "..."` works in the "90 seconds" you promise |
| 3 | **Everything goes to cloud model APIs, with no local option.** Text goes to OpenAI for embeddings and to Anthropic for expansion and chunking; telemetry and encryption are "not stated" | Privacy was raised on 5 of 5 comparables; Littlebird's top HN question was a local-first version | Add an OpenAI-compatible embedding endpoint setting (so Ollama or other local embedders work) `[fill in: whether the embedding call can be pointed at another base URL today]`; write a "What leaves your machine" section; state telemetry plainly (yes/no) |
| 4 | **No proof the retrieval beats grep or agent-native file search** | Claim doubt hit 3 of 5 comparables hard (MemPalace's benchmark was audited; codebase-memory-mcp's and graphify's multipliers were challenged) | Publish a small, reproducible retrieval eval on a public corpus: grep vs `qv search` vs `qv query`, with latency and recall. Drop or soften "makes you smarter" as a claim; keep it as a stance |
| 5 | **The agent may not use it.** "The MCP tools alone are not enough; the agent needs the skillpack instructions pasted into its context" | "claude would never use it" (codebase-memory-mcp); "tools don't seem to trigger reliably" (context-mode) | Make the setup write the needed AGENTS.md/CLAUDE.md block automatically for every supported client, not only OpenClaw/Hermes; ship a `qv doctor` check that a test question actually triggered a `query` call |
| 6 | **Hosted commercial version, terms unstated** | "Free now, and later?" and the who-benefits question were raised on gstack (telemetry) | Say in the README what the hosted version is, that the MIT repo stays complete, and what (if anything) is held back `[fill in]` |
| 7 | **ChatGPT unsupported at launch** (OAuth 2.1 "coming in v0.7") | The platform/client question was raised on 4 of 5 comparables | Say it on the first screen, with a date or "no date yet" |

## What I read
- Your project: `PRODUCT.md` (the only file; no code, README, landing page or package config to verify against, so every product fact below comes from that doc).
- Comparable breakouts:
  - **MemPalace**: open-source AI memory system, MIT, famous co-author, X-first.
  - **gstack**: an MIT pack of markdown skills from a famous founder, X-first; the closest match for *how* this launch will be received.
  - **codebase-memory-mcp**: indexes a corpus into a queryable store over MCP.
  - **context-mode**: an MCP retrieval layer with search over an index; won on HN with an architecture write-up.
  - **Littlebird**: "the AI assistant that already knows your work", personal memory for knowledge workers.
  - Plus targeted passes over OpenClaw, claude-mem and graphify threads. OpenClaw is the agent you build on; claude-mem and graphify show memory and LLM-wiki demand.
- About 850 comments read: the `checklist` scanned 695 HN/Reddit replies; the rest came from greps for Obsidian, the LLM wiki, privacy and local models, grep, "never used it", and productivity theater.
- Data limits that matter here:
  - The threads run January–April 2026, eight months before your launch.
  - No comparable is a personal-CRM or memex product for non-developers.
  - Postgres and Supabase heaviness was barely discussed on comparables, because none of them required it. So objection 4 rests on general "sledgehammer" and setup reactions plus your clear exposure, not on many direct quotes.
  - gstack's maker name is redacted in the data ("[another project]") but appears in some quotes.

## Likely objections, most likely first

The main launch platforms are HN and X (per `PRODUCT.md`). On X, expect praise and reposts. The threads below are written for HN and Reddit, where the criticism concentrates.

### 1. "If a famous founder hadn't posted this, it wouldn't be on the front page. And it's a folder of markdown files."
- **Seen on comparables:** 2 of 2 famous-maker comparables. Fame and who-is-behind-it drew 12% of gstack's replies and the whole head of MemPalace's Reddit thread.
  - gstack: "If he weren't the CEO of YC, this wouldn't be on PH, and it wouldn't be on HN." ([HN](https://news.ycombinator.com/item?id=47418849))
  - gstack: "It's a documentation repo of well organized job descriptions." ([Reddit](https://www.reddit.com/comments/1s7jdof/_/od9smr9/), 55 pts)
  - MemPalace: "I’m saying the marketing is bullshit." ([Reddit](https://www.reddit.com/comments/1sexr5v/_/oeulpl3/))
- **Does it apply to you?** Yes. The maker is "a very well-known figure in the startup world with a large public following". The skills are, in your own words, "fat markdown, no skill logic in the binary". The "most important doc" is a reference architecture document.
- **Do before launch:**
  - Lead with the engineering that is *not* markdown (the hybrid pipeline, RRF, dedup, chunking strategies, git sync, the binary file lifecycle, CLI/MCP parity tests) so "it's text files" is visibly false.
  - Keep personal-brand numbers (3,000 people, 13 years of calendar) out of the headline.
  - Write the post and every reply yourself. gstack's README was called "too linkedin-ey" and AI-written.
- **Prepared answer:** "Fair to be sceptical about who posted it. The skills *are* markdown on purpose, so you can read and change them. The part that isn't is the retrieval layer: [one sentence on hybrid search + RRF + dedup]. Here are the eval numbers against plain grep: [fill in: link]. Judge it on those."

### 2. "Why not just Obsidian + an MCP server, or grep, or Karpathy's LLM wiki, or MemPalace?"
- **Seen on comparables:** "why not X" drew 3+ comments on 4 of 5 comparables (17.9% of codebase-memory-mcp's, 12.1% of context-mode's).
  - codebase-memory-mcp: "How does this compare to Serena mcp?" ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/), 17 pts)
  - context-mode: "This sounds a little bit like rkt?" ([HN](https://news.ycombinator.com/item?id=47198888))
- **Does it apply to you?** Yes. Your README itself says the knowledge model "works with any agent that can read and write files" without Postgres, so readers will ask what the database adds.
- **Alternatives to name and answer:**
  - Obsidian with an Obsidian MCP server (in the data, above)
  - Karpathy's LLM wiki pattern and its compilers, such as llm-wiki-compiler and graphify (in the data)
  - MemPalace (in the data)
  - claude-mem (in the data)
  - OpenClaw's own `memory_search` (in your doc)
  - From general knowledge, not in the data: Khoj, Reor, Mem0, basic-memory MCP, Smart Connections for Obsidian
  - The do-nothing option: ripgrep over the repo by the agent itself
- **Do before launch:** Add a short comparison table to the README with three rows: grep over the repo; Obsidian + MCP; MemPalace or LLM-wiki-style memory. Say plainly what Quillvault adds: hybrid ranking, typed links and graph traversal, stale-truth alerts, version history, git sync, remote MCP. Also say when *not* to use it ("under ~1,000 docs, use the markdown-only path").
- **Prepared answer:** "Under a few thousand docs, grep plus the schema is fine — that's the markdown-only path, no Postgres. Quillvault is for when grep stops finding things: it ranks keyword and vector hits together, dedups, follows typed links, and flags pages whose summary is older than their newest evidence. Obsidian stays a fine editor; Quillvault indexes the same files."

### 3. "So my notes, calendar, meeting transcripts and dossiers on 3,000 people all get sent to OpenAI and Anthropic?"
- **Seen on comparables:** 5 of 5 (Littlebird 24% of replies, context-mode 11.3%).
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a cloud solution" ([HN](https://news.ycombinator.com/item?id=47494634))
  - Littlebird: "If you thought Slack logs were damning in discovery, wait til someone suing or prosecuting you figures out that everything you typed and looked at, etc., is in the cloud" ([HN](https://news.ycombinator.com/item?id=47494592))
- **Does it apply to you?** Yes, strongly. "Text is sent to OpenAI for embedding and to Anthropic for expansion/chunking." The pages live in a cloud Supabase database, and the setup prompt "scans ~/git/ and ~/Documents/". Encryption and telemetry are "not stated". Third-party people pages ("3,000+ people with compiled dossiers") add a consent angle readers will notice (my inference; not seen in the comparables).
- **Do before launch:** Ship local or configurable embeddings, or at least an OpenAI-compatible base URL `[fill in: what exists today]`. Add a "What leaves your machine" table: markdown → stays in git; text → OpenAI (embeddings), Anthropic (expansion, chunking); pages → your Postgres. State telemetry and encryption explicitly. Make the `~/Documents` scan show what it found and ask before importing (the doc says it "picks the best one and imports it").
- **Prepared answer:** "Right now, yes: embeddings go to OpenAI and query expansion to Anthropic; without the keys you get keyword-only search, entirely in your own Postgres. Your markdown never leaves your git repo, and the database is yours. Telemetry: [fill in]. Local embeddings: [fill in: shipped / planned with date]."

### 4. "Postgres, Supabase Pro, Bun and two API keys, for my notes? That's a sledgehammer."
- **Seen on comparables:** 1 close comparable thread plus a clear exposure. Comparables were praised for the opposite: MemPalace was called "free, local", and context-mode chose FTS5 because it is "zero-config, single-file".
  - MemPalace (on a memory setup): "this solution is using a sledgehammer to put in a screw." ([Reddit](https://www.reddit.com/comments/1sh48b4/_/ofa4izv/), 18 pts)
  - context-mode maker defending SQLite: "FTS5 is zero-config, single-file, <1ms startup, and good enough." ([HN](https://news.ycombinator.com/item?id=47153527))
- **Does it apply to you?** Yes:
  - "Postgres + pgvector is required for the search layer"
  - Supabase free tier "won't fit a large brain"
  - the Shared Pooler connection-string gotcha needs its own callout
  - no Docker Compose
  - SQLite not built
  - your own storage estimate is ~750 MB for 7,500 pages
- **Do before launch:** Gap 1 above: SQLite engine or `docker compose up`. Rename the markdown-only mode so it reads as a first-class tier, not a fallback.
- **Prepared answer:** "Fair. You don't need Postgres to start: the schema and skills work as plain markdown with any agent. Postgres is for when you're past a few thousand long docs. For local use, `docker compose up` gives you Postgres + pgvector with no account [fill in: if shipped]; SQLite is designed and PRs are welcome."

### 5. "Show me the numbers. 'Makes you smarter', 'milliseconds not 30 seconds of grepping', '10,000 files in a week'?"
- **Seen on comparables:** 3+ claim-doubt comments on 3 of 5 comparables. MemPalace's launch was dominated by an audit of its score.
  - MemPalace: "so the 100% LongMemEval score is a bit misleading if you actually look at whats going on." ([HN](https://news.ycombinator.com/item?id=47674200))
  - graphify: "clickbait. which benchmark marked the 71.5x?" ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oelhtv4/))
  - gstack: "LOC will never be a good metric of software engineering." ([HN](https://news.ycombinator.com/item?id=47421785))
- **Does it apply to you?** Yes. The launch claims include "makes you smarter over time" and "The brain is smarter when I wake up than when I went to sleep". They also say "milliseconds, not 30 seconds of grepping", and that the brain was "built within a week" from 10,000+ files. There is no retrieval benchmark in the launch material, and the volume numbers will read like gstack's line counts.
- **Do before launch:** Publish a reproducible eval (gap 4). Measure grep's "30 seconds" on a named corpus and machine, or drop it. Present the personal numbers as "what my repo holds", not as proof of quality.
- **Prepared answer:** "'Smarter' is the design goal, not a measured result. What we measured: [fill in: recall@k and latency, grep vs search vs query, on corpus X, machine Y, script in repo]. The 10,000 files are mostly imports (Apple Notes, calendar, transcripts); the count says nothing about quality."

### 6. "This is productivity theater: a beautifully organised notes pile you never get value from."
- **Seen on comparables:** OpenClaw, claude-mem and gstack threads.
  - OpenClaw: "This is all starting to feel like the productivity theater rabbit hole people (myself included) went down with apps like Notion/Obsidian." ([HN](https://news.ycombinator.com/item?id=46760574))
  - claude-mem: "Just use Claude? Just use the tool as a tool." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5hfvo/))
- **Does it apply to you?** Partly. The pitch ("a personal memex", 20+ cron jobs, a nightly "dream cycle", a 7-step enrichment pipeline) invites it. The example questions (meeting prep, "what changed with the Series A since Tuesday") are the concrete answer.
- **Do before launch:** Lead with two or three before/after examples of real questions answered, with the cited sources shown. Push the cron and dream-cycle detail further down.
- **Prepared answer:** "The test I use is whether it changes what I do in the next hour: meeting prep in 30 seconds with shared history, 'what did I say about X', who knows both A and B. If organising notes is the goal, skip this; it's for answering questions from notes you already have."

### 7. "I installed it and the agent never actually calls it."
- **Seen on comparables:** codebase-memory-mcp and context-mode.
  - codebase-memory-mcp: "I just tried codebase memory and found that claude would never use it." ([Reddit](https://www.reddit.com/r/ClaudeAI/comments/1ve7gmy/comment/p1ex7lx/))
  - context-mode: "I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132))
- **Does it apply to you?** Yes. "The MCP tools alone are not enough; the agent needs the skillpack instructions pasted into its context." There are 30 MCP tools, and tool-schema bloat is a known complaint ("every mcp you add dumps its entire tool schema into your context window", [Reddit](https://www.reddit.com/comments/1s2e37n/)).
- **Do before launch:** Auto-inject the instructions for Claude Code, Cursor and Claude Desktop, not only for OpenClaw. Offer a slim tool profile (e.g. get/put/query/search only) `[fill in: whether a subset can be exposed]`. Add a verification step that checks a query was actually routed through Quillvault.
- **Prepared answer:** "The tools need the skill instructions in context — setup writes them for OpenClaw/Hermes and [fill in: other clients]. If your agent isn't calling it, run `qv doctor` / [fill in: check] and paste the query skill into your system prompt."

### 8. "What's the hosted version, and what's the catch with the free one?"
- **Seen on comparables:** 1 direct case, gstack: "Noone seems to have mentioned that Gstack has \"Telemetry\" on your usage data." ([HN](https://news.ycombinator.com/item?id=47523530)). price_license drew 3+ comments on 4 of 5 comparables, mostly about licence and business model.
- **Does it apply to you?** Partly. "A hosted commercial version is being started separately", pricing and data handling not stated. A famous investor's tool that ingests founders' deal notes invites the who-benefits question.
- **Do before launch:** One paragraph in the README on the hosted version, the open-core boundary `[fill in]`, and telemetry.
- **Prepared answer:** "The open repo is the whole product under MIT, and it will stay that way [fill in: commitment]. A hosted version is for people who don't want to run Postgres; pricing [fill in]. No usage data is collected by the CLI [fill in: confirm]."

## Also likely to come up
1. "Why does a notes search need an LLM at all? tsvector + a good index would not make things up." (premise; your `qv search` is keyword-only, so say so)
2. "How does the 'compiled truth' get rewritten, and what stops the agent overwriting a true fact with a wrong one?" (how it decides; `PRODUCT.md` describes rewriting and version history, not a review step)
3. "A compiled wiki drifts fast once you're past ~20 articles." Seen on graphify ([Reddit](https://www.reddit.com/comments/1sdaakg/_/oen8mef/)); you have a `maintain` skill, so show it.
4. "Why text-embedding-3-large at 1536 dims and not a local model like nomic or bge?" (why this component; the alternatives come from general knowledge, not the data)
5. "How is this different from MemPalace, which does it locally with zero API calls?" (named alternative; MemPalace's README says "96.6% R@5, zero API calls" per its case file)
6. "ChatGPT support?" (not at launch, "coming in v0.7")
7. "Windows?" (asked on Littlebird: "Any plans for Windows ? It's my main workstation." [HN](https://news.ycombinator.com/item?id=47493173); `[check: Windows support for the Bun build and binaries]`)
8. "Can it ingest Gmail / Slack / Granola directly, without me exporting markdown?" (wish: the next step in the job; the enrich providers are "not stated")
9. "Can I see which pages an answer came from?" (asked on Littlebird's PH launch; your query skill cites sources, so show it in the demo)
10. "The setup prompt installs software and scans ~/Documents on its own? That's how prompt injection reaches my agent." (trust; OpenClaw's security history makes this a live topic)
11. "Supabase pooler string error / init fails on a clean machine." (day-one breakage; the doc already calls out the pooler gotcha, so test the wizard on a fresh account)
12. "Non-English notes?" Asked on MemPalace ("curious how it would handle non-latin script input such as Japanese", [HN](https://news.ycombinator.com/item?id=47670034)); tsvector language config `[check]`
13. "Isn't 'vault' Obsidian's word? Is Quillvault related to Obsidian?" (the name; `[check: name availability on npm, GitHub and trademark search]`)
14. "Your README reads AI-written." Seen on gstack ("It’s not exactly reassuring when the sales pitch is AI-generated as well.", [Reddit](https://www.reddit.com/comments/1s7jdof/_/od9vajc/), 42 pts)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and people trying it | gstack: "I've been using gstack for the last few days, and will probably keep it in my skill toolkit." ([HN](https://news.ycombinator.com/item?id=47418915)) | Yes |
| Free, open, data you control | MemPalace: "I'll be implementing mempalace for a few small agents to have memory portability that's managed locally." ([HN](https://news.ycombinator.com/item?id=47682192)) | Partly (MIT, your own DB; but cloud embeddings) |
| Beats grep for agent retrieval | codebase-memory-mcp: "grep-based exploration isn't just slow, it pulls in a lot of irrelevant context that crowds out what Claude actually needs." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9k58wf/), 26 pts) | Yes, if you show the eval |
| Works when tried, used daily | context-mode: "I am a happy user of this and have recommended my team also install it." ([HN](https://news.ycombinator.com/item?id=47197578)) | Yes, if setup holds |
| The idea itself ("I have wanted this") | Littlebird: "Feels obvious in hindsight - cool stuff" ([HN](https://news.ycombinator.com/item?id=47496392)) | Yes |
| A design stance worth discussing | MemPalace: "The 'store everything vs. synthesize' axis is the interesting design question here." ([HN](https://news.ycombinator.com/item?id=47698376)) | Yes: compiled truth + append-only timeline is your answer |
| Auto-update and practical plumbing | gstack: "I appreciate how he implemented auto-update." (same [HN](https://news.ycombinator.com/item?id=47418915)) | Yes (`check-update`, self-upgrade) |
| Markdown stays the source of truth, "human always wins" | inferred from your product | Yes |
| Reversible binary migration (mirror → redirect → restore, `--dry-run`) | inferred from your product | Yes |
| Defenders' answer to the fame objection: "judge the code" | MemPalace: "I wish society as a whole would chill the fuck out when people known for certain things, try to tackle personal projects." ([Reddit](https://www.reddit.com/comments/1sexr5v/_/oetezj4/)) | Yes |

## Launch route
- **How the closest comparables spread:**
  - **MemPalace:** X → X, same day, ignited by a famous maker. The X announcement came first, then a GitHub surge (~36K stars in 5 days) and two small HN posts (67 pts / 17 comments, [HN](https://news.ycombinator.com/item?id=47672792)). The score audit became the second wave.
  - **gstack:** X → X, same day, famous maker. The setup was posted on X. HN came days later as a discussion post, "Claude Code Setup" (74 pts / 79 comments, [HN](https://news.ycombinator.com/item?id=47418576)), followed by a parody post (115 pts). Product Hunt trending followed, then TechCrunch.
  - **context-mode:** HN → HN in 3 days, maker-driven. Show HN "Context Mode – 315 KB of MCP output becomes 5.4 KB in Claude Code" (84 pts, [HN](https://news.ycombinator.com/item?id=47148025)), then an architecture write-up, "MCP server that reduces Claude Code context consumption by 98%" (570 pts / 107 comments, [HN](https://news.ycombinator.com/item?id=47193064)).
  - **Littlebird:** Show HN with a founder and engineer AMA (47 pts), then Product Hunt #1 three days later via a top hunter.
- **Recommended order for this product:**
  1. Start with your audience on X. Both famous-maker comparables ignited there the same day. Post a short demo video: a real question answered from the brain with the sources shown. The launch material does not mention a video yet, so make one.
  2. The same day or the next, post a **Show HN by you, personally**, with a concrete technical title and an eval link, and stay in the thread. Expect objection 1 near the top whatever you do. The comparables show it gets louder when the post leads with the maker's name or productivity numbers, and quieter when the thread has something technical to argue about (context-mode).
  3. Later, post a technical write-up (the hybrid pipeline and the compiled-truth pattern) as a second HN post. That is how context-mode turned 84 points into 570.
  4. Reddit (r/ClaudeAI, r/LocalLLaMA only if you have local embeddings) once per community, written by you.
- **First post titles**, modelled on context-mode's concrete-number title. Avoid "memex" and "smarter" in the title:
  - "Show HN: Quillvault – hybrid search over a git repo of markdown, as an MCP server"
  - "Show HN: Quillvault – 10k markdown notes, searchable by your agent (Postgres + pgvector, MIT)"
  - "Compiled truth + append-only timeline: how I structure a markdown brain for agents" (for the write-up post)
- **First comment:**
  - who you are, in one line
  - what it is and what it is not (not a notes app)
  - the markdown-only path for small repos
  - exactly what leaves the machine
  - the eval link
  - the hosted-version paragraph
  - that you'll answer questions in the thread

I can draft the X post, the Show HN text and first comment, or go deeper on any objection.

## Pre-launch checklist
- [ ] Zero-account path: SQLite engine or `docker compose up` Postgres + pgvector; markdown-only mode promoted to a first-class tier (gap 1)
- [ ] Sample brain shipped, so "searchable in 90 seconds" is true for someone with no notes (gap 2)
- [ ] Configurable or local embedding endpoint `[fill in]`; "What leaves your machine" table; telemetry and encryption stated (gap 3)
- [ ] Reproducible retrieval eval vs grep, with corpus, machine and script; drop or measure "30 seconds of grepping"; "smarter" framed as a goal (gap 4)
- [ ] Skill instructions auto-injected for every documented client; slim tool profile; a check that the agent actually calls `query` (gap 5)
- [ ] One README paragraph on the hosted version and what stays MIT (gap 6)
- [ ] ChatGPT and Windows status on the first screen `[check]`
- [ ] Comparison section: grep, Obsidian + MCP, MemPalace / LLM-wiki style, OpenClaw `memory_search`
- [ ] `~/Documents` scan made opt-in, with a preview before import
- [ ] Credit prominently what this builds on: OpenClaw and Hermes Agent (setup path, DREAMS.md), Vannevar Bush's memex framing, and any prior compiled-truth / LLM-wiki pattern you drew from `[check]`
- [ ] Name check: npm/GitHub/trademark for "Quillvault"; is "vault" read as Obsidian-related? `[check]`
- [ ] Demo video, README quickstart, Supabase init wizard (pooler string), remote MCP deploy and binary downloads tested end to end on a clean machine and a fresh Supabase account
- [ ] Post, README and replies written by you, not generated; one post per community
