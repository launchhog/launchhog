# Launch review: Keepstone

## In one paragraph
Keepstone is a free, MIT-licensed, local memory system for AI assistants (CLI, Python API, MCP server). It stores conversations and files verbatim in ChromaDB, organises them in a "building" of wings, rooms and drawers, and ships a compressed notation called Glyph. It is for developers who live in Claude/ChatGPT/Cursor sessions and for local-LLM users. The idea will land: "keep everything verbatim, make it findable" is an approach comparables' commenters liked, and free + local + no key is exactly what this crowd praises. The launch as planned will be attacked first, and hardest, on its own numbers. "100% on LongMemEval" depends on a paid Claude Haiku rerank. "30x compression, zero information loss" sits next to a worked example labelled "8x fewer tokens". A "+34% boost" is really 33.9 percentage points from filtering by metadata. Then a famous non-engineer co-creator, a "thanks to Anthropic even a non-programmer can code" credit and a 3.0.0 version on day one give haters a ready story: celebrity vibe-coded benchmark hype. Expect a mood split. X will be warm: praise and reposts of the video, as it was for every comparable. Hacker News and Reddit will lead with "I smell bullshit" about the headline number. That is exactly what happened to claude-mem, the closest comparable, whose top Reddit reply (233 points) was "95%? I smell bullshit". Most of the skeptics' case is fixable before launch, because it is about claims, not about the product.

## What I read
- Your project: `PRODUCT.md` (the only file; there is no code, so everything below about the product rests on that doc and nothing was verified against a repo).
- Comparable breakouts (HN + Reddit threads read, plus case files):
  - **claude-mem**: persistent memory for Claude Code, free/open source, spread through X influencer posts, with a headline token claim that Reddit shredded. Closest match. 148 comments.
  - **context-mode**: free local plugin, SQLite FTS5 index, "98% less context", Show HN then HN write-up. 156 comments.
  - **codebase-memory-mcp**: local knowledge-graph MCP server for Claude Code, benchmarked token claims, r/LocalLLaMA then r/ClaudeAI. 164 comments.
  - **caveman**: compressed "caveman English" to save tokens; the closest thing in the data to Glyph. HN 904 points. 361 comments.
  - **rtk**: token-compression proxy with an "89%" headline; drew the TOON "strangeness tax" argument. 231 comments.
  - **entire**: used only for the famous-founder angle (ex-GitHub CEO launching an agent-context tool; 577-comment HN thread). 348 comments.
  - Roughly 1,400 comments scanned through the checklist and targeted greps; about 250 read closely. I also grepped the whole corpus for Mem0/Zep/Letta/LongMemEval and for "md file / CLAUDE.md as memory".
- Data limits that matter here:
  - The loaded snapshot only runs to early April 2026 (about 16,900 comments in all), so later memory-tool launches are missing.
  - No comparable in the data published a LongMemEval score. The benchmark objections are predicted from how threads treated other headline numbers (95%, 98%, 120x, 75%), not from a memory-benchmark thread.
  - Every product in the data succeeded. The data shows what breakouts were criticised for, not what sank others.

## The product itself
- **Who it is for, and what they do today:** developers who want an assistant to remember decisions across sessions. Today they keep a `CLAUDE.md`/notes file, tell the agent to document as it goes, resume old sessions, use the assistant's built-in memory, or run a memory product (claude-mem, Mem0, Zep, Letta, Supermemory). Local-LLM users mostly paste context by hand.
- **Is the need real? Mixed, leaning strong.**
  - A regex pass over the HN/Reddit threads of the three memory/context comparables found 13 comments in the "I need / I use / been waiting" family against 6 in the "I already do this with an md file / resume / CLAUDE.md" family. This is a rough count.
  - For: "Nice work! This has been on my to-do list for months." ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8g6wh5/), codebase-memory-mcp). "I am a happy user of this and have recommended my team also install it." ([HN](https://news.ycombinator.com/item?id=47197578), context-mode).
  - Against: "How is this different  to just letting the agent create an md file to review later?" ([Reddit, 76 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4bwx0/), claude-mem, the top question in that thread).
- **Already out there:**
  - **claude-mem**: ahead on distribution (huge X reach) and Claude Code integration. You are ahead on "no paid tier" (claude-mem sells Cloud Sync at $12/month per its case file) and on verbatim recall by design.
  - **A CLAUDE.md / notes file** (the do-nothing alternative): zero install, zero tokens beyond the file, fully legible. You are ahead only once history outgrows one file.
  - **Mem0, Zep/Graphiti, Letta, Supermemory**: the doc compares against them on price.
    - (From general knowledge, not in the data:) Mem0 and Graphiti both have open-source, self-hostable versions, so "Self-hosted: Enterprise only" and price-only rows will be challenged.
    - You are ahead on fully local + free. You are behind on maturity, docs history and team features. [check: each rival's current self-host and pricing terms before publishing the table]
  - **Assistants' built-in memory** (from general knowledge): behind on control and portability, ahead on zero setup.
- **What got comparables picked up** (from their case files):
  - A single concrete pain plus a quantified headline: context-mode's "315 KB of MCP output becomes 5.4 KB"; codebase-memory-mcp's "120x fewer tokens across 35 repos". You have this, but your headline number is the one most exposed to attack.
  - The maker answering in the thread and fixing bugs live (context-mode). This is partly in your hands: you have the engineer and a Discord, and the plan for thread replies is not stated.
  - KOL reposts on X (claude-mem, rtk, codebase-memory-mcp later). You have a stronger version of this: a famous co-creator's video.
  - An independent credibility artefact (codebase-memory-mcp's arXiv paper). You partly have it: runner scripts and a methodology doc, but no outside replication.
- **What would stop a willing user:**
  - Trust in the numbers (see objections 1–3).
  - Install friction: Python 3.9+ and ChromaDB. OS support is "not stated in launch material".
  - Unknown time and disk cost of mining a large history ("not stated").
  - Storing every word verbatim, secrets included, with no stated redaction.
  - Whether the assistant will actually call the tools on its own, which comparables repeatedly found it does not.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Headline benchmark claims don't survive a careful read (100% needs ~500 Haiku calls; R@5 retrieval recall set against rivals' figures; "+34%" is 33.9 points from metadata filtering) | `PRODUCT.md` "Claims and numbers"; claude-mem's 95% and codebase-memory-mcp's 120x were both publicly cut down | Hurts (credibility of the whole launch) | Rewrite claims and tables; one-command repro of the 96.6% (1–2 days). Objections 1, 3 |
| ★ Glyph's "30x, zero information loss" is contradicted by your own "8x" example, and there is no test that an LLM answers as well from Glyph as from plain text | `PRODUCT.md` Features §7 and Claims; caveman and rtk threads | Hurts | Drop "lossless" and "30x"; publish a QA-accuracy comparison, plain vs Glyph (2–3 days). Objection 2 |
| ★ First run depends on the assistant choosing to call 19 MCP tools, plus shell hooks; OS support and time-to-first-result not stated | `PRODUCT.md` Getting started, MCP §11, hooks §12 | Blocks adoption for those it fails for | Clean-machine test on macOS/Linux/Windows; state OS; show the exact CLAUDE.md line and a "did it call me?" check (2–4 days). Objection 5 |
| Verbatim storage of everything, including keys and passwords pasted into chats; no stated redaction, size or retention control | `PRODUCT.md` "stores everything verbatim", drawers "never summarised" | Hurts (blocks team use) | Secret-scrubbing on mine, plus a documented delete/forget path (2–3 days). Objection 7 |
| Rival comparison table likely to be fact-checked (self-hosting, prices, mixed metrics) | `PRODUCT.md` comparison tables | Hurts | Cut to same-metric rows with sources, or remove (half a day). Objection 3 |
| Provenance unclear: first public release labelled 3.0.0; Glyph's origin "a whole story of its own" | `PRODUCT.md` "What we have ready", Known limitations | Cosmetic, but feeds objection 4 | Explain the version in a changelog line; tell the Glyph story in two sentences (an hour) |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "100% on LongMemEval? I smell bullshit. And it needs Claude Haiku, so it's not 'no API' at all."
- **How likely:** Very likely. 4 of 5 core comparables drew claim doubt, and the top reply on the closest one was exactly this. Your headline is a perfect score whose fine print contradicts the "no API" pitch.
- **Seen on comparables:**
  - claude-mem: "95%? I smell bullshit" ([Reddit, 233 pts](https://www.reddit.com/comments/1pn0h0h/_/nu49rll/)). The thread's auto-summary concluded: "The consensus in this thread is that the 95% token reduction claim is massive bullshit." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5lh59/)).
  - context-mode's case file records the main split as the marketing claim of over 90% savings against HN's doubts about the benchmark assumptions and reliability.
  - codebase-memory-mcp's "120x" was "questioned by independent benchmarks from several users".
- **Does it apply to you?** Yes, and more than for any comparable.
  - `PRODUCT.md` says 100% is "hybrid mode with Claude Haiku rerank, about 500 API calls", while the pitch says "without using any external API or services" and "No cloud".
  - It is R@5, a retrieval metric. (General knowledge, not in the data:) many published LongMemEval figures are end-to-end answer accuracy, so the comparison table may mix metrics. [check: which metric each rival row reports]
  - A 500/500 score invites "did you tune the reranker on the test set?" [check: whether any part of the hybrid pipeline was developed against the same 500 questions]
- **Do before launch:**
  - Lead with the 96.6% raw, zero-API number. Move the 100% to a clearly labelled "with Claude Haiku rerank (~500 API calls)" line.
  - Rename "highest-scoring AI memory system ever benchmarked" to a claim that names the metric (R@5 retrieval on LongMemEval).
  - Ship a single command that reproduces 96.6% from a clean install, and state its runtime and hardware.
- **Prepared answer:** "Fair challenge. The number to judge us on is 96.6% R@5 on LongMemEval with zero API calls; the 100% uses an optional Claude Haiku rerank and we label it that way. Both are retrieval recall, not end-to-end QA accuracy. You can reproduce it with [fill in: exact command] in [fill in: runtime] on [fill in: hardware]. [fill in: whether the rerank prompt was tuned on the test questions]."

### 2. "'Lossless 30x compression' for truncated English is impossible, and your own example says 8x. Also, tokens are how the model thinks."
- **How likely:** Very likely. Two close comparables (caveman, rtk) drew this exact fight, and your claim is stronger than theirs and contradicted by your own example.
- **Seen on comparables:**
  - caveman: "Someone didn't get the memo that for LLMs, tokens are units of thinking." ([HN, 26 replies, the head of the thread](https://news.ycombinator.com/item?id=47647907)).
  - rtk: "There's a strangeness tax with LLMs, and it can be substantial." The commenter cites a TOON paper where models "spent even **more** tokens trying to decipher it" ([Reddit, 30 pts](https://www.reddit.com/comments/1r2tt7q/_/o4zze0q/)).
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - Glyph is "compressed, truncated-English notation", claimed at "30x compression with zero information loss".
  - The worked example goes ~1,000 → ~120 tokens and is "labelled '8x fewer tokens'".
  - "Nothing else like it exists" will be answered with caveman (124K stars per its case file).
  - Glyph is "not yet applied to the cabinets".
- **Do before launch:**
  - Delete "lossless", "30x" and "nothing else like it exists".
  - Publish a small test: same questions answered from plain text vs from Glyph, with accuracy and total tokens (including any extra tokens the model spends reading it).
- **Prepared answer:** "You're right that 'lossless' was the wrong word; Glyph is lossy shorthand, and our own example is about 8x. Drawers always keep the original text, so search results come back verbatim; Glyph is only used for the small always-loaded layer. Here is how a model answers from Glyph versus plain text: [fill in: accuracy and token numbers]."

### 3. "How is this different from a CLAUDE.md file, or Mem0 / Zep / Letta / claude-mem?"
- **How likely:** Very likely. why_not_x appeared on 5 of 5 core comparables (10.1% of comments on average) and was the top question on claude-mem. Your doc invites it by tabling rivals.
- **Seen on comparables:**
  - claude-mem: "How is this different  to just letting the agent create an md file to review later?" ([Reddit, 76 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4bwx0/)).
  - codebase-memory-mcp: "How does this compare to Serena mcp?" ([Reddit, 17 pts](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/)).
- **Does it apply to you?** Yes. Named alternatives:
  - claude-mem (in the data), "just tell it to document what it is doing" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4duhu/)), resuming the session, and Letta and Mem0 (named in the corpus).
  - Zep/Graphiti and Supermemory, which you name yourselves.
  - The assistants' built-in memory (from general knowledge, not in the data).
  - Your table's "Self-hosted: Enterprise only" for Zep and price-only rows for Mem0 are the first things a fan of those tools will correct.
- **Do before launch:**
  - Add a three-line "vs a CLAUDE.md" section to the README: when a notes file is enough, and when verbatim search wins (history larger than a file, "why did we decide X" with the original reasoning and date).
  - Fix or remove the rival rows you cannot source.
- **Prepared answer:** "If your project fits in one CLAUDE.md, keep using it. Keepstone is for when it doesn't: it keeps the original exchanges, not a summary, and finds them by search scoped to a project and topic, locally and with no key. Against [rival], the difference is [fill in: one sourced, specific difference]."

### 4. "A celebrity and a 'non-programmer' vibe-coded this with Claude, it's 'v3.0.0' on day one, and the post thanks Anthropic. This is hype."
- **How likely:** Likely. Launch-post complaints hit 2 of 5 core comparables (5.1% of claude-mem's thread), and the famous-founder comparable's thread was dominated by halo scepticism. Your exposure is unusually high.
- **Seen on comparables:**
  - claude-mem: "It's a vibe coded app from someone who probably has no basic understanding of programming." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu58nez/)).
  - entire, the famous-founder launch: "Just say what your thing does. Or, better yet, show it to me in under 60 seconds." ([HN, 11 replies](https://news.ycombinator.com/item?id=46961803)), plus a thread its case file calls dominated by doubts about the founder's halo.
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - One maker is "a famous public figure from outside the software world" who "says they came up with the concept and the architecture".
  - It was "built together over several months using an AI coding assistant".
  - The post credits Anthropic for letting "even a non-programmer" code.
  - Package metadata says 3.0.0.
- **Do before launch:**
  - Have the engineer post and answer as the technical owner. Lead with the method and the reproducible number, not the co-creator.
  - Say plainly who wrote what and that AI tools were used.
  - Drop or tone down the vendor thank-you in the technical post (keep it for X).
  - Explain the 3.0.0 in a changelog line.
- **Prepared answer:** "Yes, we built it with an AI coding assistant and we say so. [co-creator] designed the memory structure; I [fill in: engineer's role and background]. Don't take the names as evidence: the benchmark runner is in the repo, here's the command, and we'd rather you break it than trust us."

### 5. "Tried it: the hooks didn't fire and Claude never actually called the memory tools."
- **How likely:** Likely. doesnt_work was the single biggest bucket (12% average, 5 of 5 comparables), with tool-not-called reports on two memory/context comparables. You rely on the same mechanism.
- **Seen on comparables:**
  - claude-mem: "When it works, it's cool, but it RARELY works. The worker doesn't start reliably" ([Reddit, 24 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4bzh0/)).
  - codebase-memory-mcp: "After a week I looked back at it and it never once actually used it." ([Reddit](https://www.reddit.com/r/ClaudeAI/comments/1ve7gmy/comment/p1ex7lx/)).
  - context-mode: "its tools don't seem to trigger reliably" ([HN](https://news.ycombinator.com/item?id=47150132)).
- **Does it apply to you?** Likely. `PRODUCT.md` says "your AI is meant to call Keepstone for you". It also relies on two shell-script hooks (`Stop`, `PreCompact`), and OS support and time to first result are "not stated". ChromaDB installs are a known friction point (general knowledge, not in the data).
- **Do before launch:**
  - Test `pip install` → `init` → `mine` → MCP add → a recall question on clean macOS, Linux and Windows machines.
  - State the supported OS.
  - Document the exact instruction that makes the assistant call search.
  - Publish time-to-first-result and mining time for a sample history.
- **Prepared answer:** "If the assistant isn't calling it, add [fill in: exact CLAUDE.md line] and check with [fill in: command that shows recent tool calls or memory reads]. Supported today: [fill in: OS list]. Please file the error in [fill in: issue tracker or Discord channel]; we're fixing first-run issues same day."

### 6. "Your 96.6% is just ChromaDB embeddings, and the 'palace' boost is a metadata filter. 60.9 → 94.8 is 34 points, not 34%."
- **How likely:** Likely. Claim doubt and "how does it actually work" questions together ran on 5 of 5 comparables. Your own table makes this easy to spot.
- **Seen on comparables:**
  - claude-mem: "Is this not basically a RAG but for its own context? Kinda like a 'meta-RAG'?" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5lmvg/)).
  - caveman: "I have no clue if this claim holds … An explanation that explains nothing is not very interesting." ([HN](https://news.ycombinator.com/item?id=47648171)).
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - Labels 96.6% "raw (ChromaDB only, zero API calls)".
  - The structure table goes from 60.9% (all cabinets) to 94.8% (wing + room), a 33.9-point gain presented as "+34%".
  - Scoping to a room requires knowing the room, and the doc does not say how a query picks the wing and room. [check: whether the LongMemEval run uses the wings/rooms at all]
- **Do before launch:**
  - Write "+34 points" (or the relative figure).
  - Add one paragraph on how a query is routed to a wing and room.
  - Say whether the benchmark score uses the building structure.
- **Prepared answer:** "Correct, the raw score is ChromaDB retrieval over verbatim text: our claim is that not summarising is what makes it work. The structure figure is percentage points from scoping the search to a wing and room; the router picks them by [fill in: mechanism]."

### 7. "So it stores every word I've ever pasted, API keys included, forever?"
- **How likely:** Possible. Privacy/security hit 3 of 5 comparables, and the memory comparable drew exactly this jab. You are exposed by design.
- **Seen on comparables:**
  - claude-mem: "Don't forget to push your ~/.claude-mem/ folder so you can share with everyone your passwords and api keys." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu6ob7r/)).
  - context-mode: "masking sensitive data in these calls for security and privacy. Is that something you considered as a feature?" ([HN](https://news.ycombinator.com/item?id=47148902)).
- **Does it apply to you?** Yes. Drawers hold "the original verbatim files, never summarised"; `mine` ingests Slack and chat exports. The MCP has "delete drawer", but no redaction or retention setting is stated.
- **Do before launch:** add secret scrubbing on mine (or at least a warning plus an exclude list), and document where the store lives and how to forget something.
- **Prepared answer:** "Everything stays on your machine under [fill in: default store path]; nothing is sent anywhere unless you opt into the Haiku rerank benchmark mode. [fill in: whether secrets are redacted on mine]. To remove something: [fill in: command]."

### 8. "19 MCP tools plus a save hook every 15 messages: you're eating the context you claim to save."
- **How likely:** Possible. Raised on context-mode and claude-mem. Your tool count and auto-save cadence make it concrete.
- **Seen on comparables:**
  - context-mode: "Context is gold and the more you put into it unrelated to the problem at hand the worse your outcome is." ([HN](https://news.ycombinator.com/item?id=47198998)).
  - claude-mem: "While this does burn tokens, the most reliable way I've found…" ([Reddit, 23 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4duhu/)).
- **Does it apply to you?** Partly. `PRODUCT.md` lists 19 MCP tools, and a hook that "triggers a structured save … every 15 messages". Your cost table counts only loaded memory, not tool definitions or save turns.
- **Do before launch:** measure and publish the token overhead of the tool definitions and of one auto-save, and add them to the cost table.
- **Prepared answer:** "Tool definitions cost [fill in: tokens]; an auto-save costs [fill in: tokens] every 15 messages. Net of that, a typical session [fill in: measured result]."

## Also likely to come up
1. "Why does memory need a 'method of loci' building metaphor? This is folders and tags with a fancy name." (The premise: "nothing new". claude-mem drew "Basicly an RAG"; your doc names wings, corridors, rooms, cabinets, drawers and passages.)
2. "How does contradiction detection actually decide something is a conflict? And what is 'emotional context' classification?" (Under the hood; both are named in `PRODUCT.md` without a mechanism.)
3. "Why ChromaDB and not SQLite FTS/BM25 or pgvector? And what's the embedding model?" (Why this component; context-mode's thread argued FTS5 vs Tantivy vs hybrid retrieval. Your doc does not name the embedding model. [check])
4. "Your cost table is a straw man. Nobody pays $507/yr for summaries, and pasting everything isn't the alternative, a notes file is." (The sums; from your "Cost per year" table.)
5. "Codex/OpenCode support? Obsidian vault import? A Windows guide?" (Wishes. codebase-memory-mcp and context-mode were asked about other agents and platforms; Obsidian came up in context-mode's thread.)
6. "Mined my 2 GB ChatGPT export: it took [hours] and the store is huge." (Day-one breakage; mining time and storage size are "not stated".)
7. "Does injecting wake-up context break prompt caching?" (Asked twice on context-mode: [HN](https://news.ycombinator.com/item?id=47200169).)
8. "LoCoMo 60.3% is mediocre. Why lead with the one benchmark you aced?" (Your numbers used against you; from your own claims list.)
9. "Is 'Keepstone' already taken?" (The name. [check: PyPI, GitHub, trademark search before launch])
10. "Local models don't speak MCP, so for the 'no cloud' crowd this is copy-paste?" (Will it work for me; your Known limitations says so.)
11. "Who maintains this in six months? There's no company." (Who is behind it; `PRODUCT.md` states no company or funding.)
12. "Is the README AI-written too?" (The post; launch-post complaints hit claude-mem and caveman.)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and "trying it tonight" | codebase-memory-mcp: "I'm trying this out with opencode & vibe against Step 3.5 Flash running locally" ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)) | Yes |
| The approach: keep the full record, not a summary (also the defenders' answer to objection 3) | claude-mem: "cache the context in a sql db, and grab the full results when you need it- it’s better than a summary." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4of8h/)) | Yes |
| The idea itself / long-wanted | "This has been on my to-do list for months." ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8g6wh5/)) | Yes |
| Free, local, no key | codebase-memory-mcp: "This is the right approach. Thx for sharing!" on its local-graph pitch ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8gbbzp/)); context-mode's maker led with "No LLM calls, purely algorithmic" ([HN](https://news.ycombinator.com/item?id=47193074)) | Yes |
| Works when tried / measurable savings | "It's made a sizable reduction in my token use." ([HN](https://news.ycombinator.com/item?id=47197578)) | Partly (only if first run works; objection 5) |
| Defenders of compression: "code doesn't need much language" | caveman: "code doesn't need much language" ([HN](https://news.ycombinator.com/item?id=47650217)) | Partly (Glyph, if claims are toned down) |
| Personal use: picking up where you left off across projects | claude-mem: "Seems to me that it’s for the vibecoder who has adhd and starts something on Monday, resumes it slightly Tuesday night" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5nbtv/)) | Yes |
| Searching "why did we decide X" and getting the original reasoning with a date | Inferred from your product (`keepstone search` returns verbatim reasoning and date) | Yes |
| Temporal knowledge graph in SQLite with `as_of` queries, local | Inferred from your product (Features §9) | Yes |
| Wake-up output for local models in ~170 tokens | Inferred from your product (Features §6) | Yes |

## Launch route
- **How the closest comparables spread:**
  - **claude-mem**: GitHub → X influencer posts ("🚨BREAKING: Someone just solved Claude Code's biggest problem", 10,207 likes, 1.66M views, [X](https://x.com/hasantoxr/status/2017989926428778985)). Every post repeated the 95% claim. The Reddit thread then tore it apart, and the maker had to post that "Claude-Mem itself DOES NOT reduce token usage by 95%" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu86z4l/)). This is your most likely path, including the backlash.
  - **context-mode**: Show HN (84 points, [HN](https://news.ycombinator.com/item?id=47148025)) to collect feedback and fix bugs live. Three days later an architecture write-up, "MCP server that reduces Claude Code context consumption by 98%", took 570 points ([HN](https://news.ycombinator.com/item?id=47193064)). Ignited by the maker.
  - **codebase-memory-mcp**: r/LocalLLaMA, "120x token reduction benchmarked across 35 repos" (62 pts, [Reddit](https://www.reddit.com/comments/1rjt4hh/)). Eight days later r/ClaudeAI, reframed for Claude Code users (307 pts, [Reddit](https://www.reddit.com/comments/1rp6pkr/)).
  - **caveman**: GitHub → HN, 904 points and 366 comments ([HN](https://news.ycombinator.com/item?id=47647455)) → a YouTube reaction with 655K views.
  - **Pattern:** reach came from X; credibility came from HN or Reddit, where the maker defended specifics.
- **Recommended order:**
  1. Fix the claims first (★ gaps). The co-creator's video and X reposts will carry the 100%/30x lines into exactly the threads that punish them.
  2. Then go out on X with the engineer's post and the video; you have the audience there, so start there.
  3. Within a day or two, have the engineer post a method-first Show HN, then r/ClaudeAI and r/LocalLLaMA (with the local-model angle), once per community.
  4. If someone else posts it to HN first, the engineer should be in that thread within the hour with the repro command.
- **First post title options (modelled on what worked):**
  - Show HN: "Keepstone – local memory for Claude/ChatGPT that stores every word verbatim (96.6% R@5 on LongMemEval, no API)"
  - r/ClaudeAI: "I built a local memory MCP for Claude Code that keeps the original conversations instead of summaries — here's the benchmark and how to reproduce it"
  - r/LocalLLaMA: "Fully local AI memory (ChromaDB + SQLite): 170-token wake-up for any local model, no MCP needed"
- **First comment should say:**
  - Who built it and how (including the AI assistant).
  - What the 96.6% measures and the one command to reproduce it.
  - That 100% needs the Haiku rerank.
  - What Glyph is and isn't.
  - Supported OS.
  - What you want broken.

## Pre-launch checklist
1. ★ Rewrite the benchmark claims:
   - Lead with 96.6% R@5 zero-API.
   - Label 100% as Haiku-reranked (~500 calls).
   - Name the metric.
   - Answer the tuning-on-test question.
   - Ship a one-command repro with runtime and hardware.
2. ★ Remove "lossless", "30x" and "nothing else like it exists" from Glyph copy. Publish a plain-vs-Glyph answer-accuracy and token test. Fix the 30x/8x contradiction.
3. ★ Clean-machine test of install → init → mine → MCP → first recall on macOS, Linux and Windows. State the supported OS, time to first result and the exact CLAUDE.md line that makes the assistant use it.
4. Change "+34%" to "+34 points" and explain how queries are routed to wings and rooms.
5. Source or cut every rival row (Zep/Graphiti and Mem0 self-hosting and prices; Supermemory's metric).
6. Add secret scrubbing or an exclude list for `mine`, and document the store path and how to forget something.
7. Measure the token overhead of 19 tool definitions and the 15-message save hook; add it to the cost table.
8. Decide roles: the engineer writes and answers the technical posts himself. Disclose AI-assisted development; explain v3.0.0.
9. Check that "Keepstone" is free on PyPI, GitHub and as a trademark. [check]
10. Credit any project Glyph or the building structure builds on, if any. [check: Glyph's origin, currently "a whole story of its own"]
11. Test every README link, the PyPI install and the Discord invite on launch morning.

Follow-ups I can do: draft the Show HN post and first comment, or go deeper on any objection (for example, a full read of the caveman thread for the Glyph defence).
