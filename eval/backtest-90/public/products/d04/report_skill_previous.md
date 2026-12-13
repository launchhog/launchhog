# Launch review: Keepstone

## In one paragraph
Keepstone is a free, MIT-licensed, local memory layer for AI assistants. It stores conversations and files verbatim in ChromaDB, organises them with a "memory palace" structure (wings, corridors, rooms, cabinets, drawers), and adds a SQLite knowledge graph, a 19-tool MCP server, Claude Code hooks and a compressed notation called Glyph. It is for developers who live in Claude, ChatGPT, Cursor or local models. Harsh verdict: the product idea will land. "Keep the original text, not an LLM's summary of it" is the exact approach skeptics praised on the closest comparable. The launch *claims* will get attacked first, and most of those attacks are correct. "Highest-scoring AI memory system ever benchmarked", "100%", "30x lossless" and "+34%" are each contradicted or weakened by your own launch material. On top of that comes a celebrity co-creator plus a "even a non-programmer can code now" post, which hands Hacker News and Reddit a ready-made hype story. Expect a warm reception on X, where the engineer's post and the co-creator's video will collect praise and reposts. Expect a hostile reception on HN and r/ClaudeAI / r/LocalLLaMA, where the head of the thread will be about your numbers and your co-creator, not your architecture. Almost everything that will hurt you can be fixed in the launch copy before you post.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. There is no code, README or repo to inspect, so every statement below about the product comes from that doc. Where the doc is silent I leave `[fill in: …]` or `[check: …]`.
- **Comparable breakouts:**
  - **claude-mem**: persistent memory for Claude Code, SQLite plus semantic search, free and open source. It is the closest match on job and audience, and it drew a brutal r/ClaudeAI thread over a "95% fewer tokens" headline.
  - **caveman**: makes Claude talk in compressed "caveman" English to save tokens. It is the closest match to Glyph. It reached 904 points and 366 comments on HN.
  - **rtk**: a token-reduction proxy with an "89% / 60–90%" headline, on r/ClaudeAI.
  - **context-mode**: a free, local Claude Code plugin with a SQLite FTS5 index and a "98% less context" headline. It reached 570 points on HN.
  - **codebase-memory-mcp**: a local knowledge-graph MCP server with a "120x token reduction" headline, on r/ClaudeAI and r/LocalLLaMA.
  - For the famous-maker angle: **entire** (ex-GitHub CEO, 577 HN comments) and **autoresearch** (Karpathy, an X-first launch).
- About 835 HN/Reddit replies were scanned by `yb.py checklist` across the five main comparables. I read roughly 250 directly, plus cross-corpus searches for memory benchmarks (LongMemEval, Mem0, Zep, Letta, Supermemory), celebrity makers, vibe-coding and AI-written posts.
- **Data limits that matter here:**
  - The corpus barely discusses memory benchmarks. LongMemEval and LoCoMo never appear in HN/Reddit comments, and Mem0, Zep, Letta and Graphiti appear only in passing. Predictions about how benchmark people will attack your numbers rest on how comparables' *token-saving* numbers were attacked, plus general knowledge, marked as such.
  - No comparable has a co-creator who is famous outside software. The closest are famous-in-tech founders (entire, autoresearch), whose fame is a credential in that crowd. Yours will not be.
  - Every product in the data succeeded, so this shows what breakouts were criticised for, not what sank launches.

## Likely objections, most likely first

### 1. "100% on LongMemEval? I smell bullshit." (the headline number)
- **Seen on comparables:** On 4 of 5 comparables a doubt about the headline number appeared, and on claude-mem it became the thread's top reply.
  - claude-mem: "95%? I smell bullshit" ([Reddit, 233 pts](https://www.reddit.com/comments/1pn0h0h/_/nu49rll/)), and "My snake oil senses are tingling but I’m not smart enough to debunk this approach" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4h3pk/)). The claude-mem maker later conceded in the thread that "the negative comments are about false claims, not false abilities" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu885si/)).
  - context-mode on HN: "can you confirm the token savings data?" ([HN](https://news.ycombinator.com/item?id=47148209)).
  - On a different benchmark-style claim (autoresearch): "just industrialized overfitting on a particular (model, dataset, hardware) tuple" ([HN](https://news.ycombinator.com/item?id=47447779)).
- **Does it apply to you?** Yes, and worse than for the comparables, because your own doc undercuts the headline.
  - "Highest-scoring … ever benchmarked. And it's free" rests on the 100% hybrid mode. Per `PRODUCT.md` (Known limitations), that mode needs about 500 Claude Haiku API calls. So the "free, no API" system scores 96.6%, and your own comparison table lists Supermemory ASMR at ~99%, above it.
  - A perfect 500/500 on a public benchmark will be read as tuned to the test set until you show otherwise (inference). In particular, readers will ask whether the rerank prompt or any heuristics were developed while looking at LongMemEval questions.
  - R@5 is a retrieval-recall metric. Whether the Mem0 (~85%), Zep (~85%) and Mastra (94.87%) figures in your table measure the same thing (R@5) or end-to-end answer accuracy is not stated. From general knowledge, not in the data: published numbers for these systems are often QA accuracy, and benchmark-literate commenters will check this first. `[check: metric and source for every row of the comparison table]`
  - The "~" on competitor numbers reads as estimated.
- **Do before launch:**
  - Lead with the defensible number, 96.6% R@5 raw with zero API calls, and present the 100% as a clearly labelled optional rerank result, not the headline.
  - Drop "highest-scoring ever" unless every row compares like with like.
  - Add a footnote under the table naming each competitor number's metric, split and source URL.
  - In the methodology doc, state whether anything was tuned on LongMemEval and whether a held-out split exists. `[fill in: was any tuning done on the test questions?]`
  - Publish the exact command that reproduces 96.6% on a clean machine, with expected runtime.
- **Prepared answer:** "Fair challenge. The number we stand behind is 96.6% R@5 with no API calls, ChromaDB only. The 100% uses an optional Haiku rerank (~500 calls), so it is not free and we shouldn't have led with it. Competitor numbers are from [fill in: sources], and [fill in: whether they are the same metric]. The runner is in `[fill in: path]`. Please run it and tell us if you get something different."

### 2. "Glyph is '30x lossless' but your own example says 8x, and compressed English makes the model dumber"
- **Seen on comparables:** Three comparables drew this.
  - caveman's HN head of thread (26 replies): "Someone didn't get the memo that for LLMs, tokens are units of thinking." ([HN](https://news.ycombinator.com/item?id=47647907)), and from hands-on use, "Claude seems answer less good. We have more misunderstandings." ([HN](https://news.ycombinator.com/item?id=47647930)).
  - rtk: "There's a strangeness tax with LLMs, and it can be substantial." ([Reddit, 30 pts](https://www.reddit.com/comments/1r2tt7q/_/o4zze0q/)), citing a paper finding LLMs spent more tokens deciphering an unfamiliar compact format. Also on rtk: "it definitely changes the output in some cases" ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o544mfy/)).
  - context-mode: "Compressing 153 git commits to 107 bytes means the LLM has to write the perfect extraction script…" ([HN](https://news.ycombinator.com/item?id=47204480)).
- **Does it apply to you?** Yes, and the doc contradicts itself three times:
  - The 30x claim against the worked example of ~1,000 → ~120 tokens, labelled "8x fewer tokens" in your own material.
  - "Zero information loss" against "truncated-English notation". Truncation is lossy by definition unless a decoder exists, and you say no decoder is needed.
  - Glyph is "not yet applied to the cabinets", so it is unclear where 30x is achieved today.
  - "Nothing else like it exists" will meet caveman (HN 904 points) in the first hour.
  - "The AI learns Glyph automatically from the MCP server's status response" means a Glyph spec is loaded into every session. Nothing in the doc measures whether models answer as well from Glyph as from plain text.
- **Do before launch:**
  - Remove "30x" and "zero information loss". Say "~8x on our example", or measure it properly: a round-trip test where a model reconstructs facts from Glyph versus from the original, with accuracy reported.
  - Remove "nothing else like it exists".
  - Explain in one paragraph what Glyph keeps and drops, and why the verbatim drawers make that acceptable: Glyph is an index, and the original is always one call away.
- **Prepared answer:** "You're right that '30x lossless' was overstated. Our worked example is ~8x. Glyph is lossy shorthand used only for the always-loaded layer and agent diaries; the original text is kept verbatim in drawers and is what search returns. We haven't yet measured answer quality from Glyph versus plain text [fill in: or link the measurement]. Happy to see results from anyone who tries."

### 3. "How is this different from just letting the agent write an md file / resuming the session / Serena / built-in memory?"
- **Seen on comparables:** "Why not X" appeared on 5 of 5 comparables, and it was the #2 most-upvoted reply on claude-mem.
  - claude-mem: "just letting the agent create an md file to review later?" ([Reddit, 76 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4bwx0/)). Also: "Or just resume the session after it exits. Usually your chats are stored locally" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4lf5q/)), and "How is this different than the memory now built into claude or the memory db in Serena mcp or Claude-flow?" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5iwfs/)).
  - codebase-memory-mcp: "How does this compare to Serena mcp?" ([Reddit, 17 pts](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/)).
  - A claude-mem commenter even pointed to Claude Code's built-in "Magic Docs" ([Reddit, 23 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4d5ib/)).
- **Does it apply to you?** Yes. Your pitch compares you to Mem0, Zep, Mastra, Supermemory and Letta, which are paid or hosted services. The objection will instead come from the do-nothing side: CLAUDE.md files, Claude's own memory, session resume, grep over exported chats. It will also come from free neighbours: claude-mem, Serena, Graphiti self-hosted (from the data). Basic Memory and plain Obsidian+MCP are from general knowledge, not in the data.
- **Do before launch:** Add a "vs. what you already have" section to the README with one row each for: CLAUDE.md/markdown notes, session resume, Claude's built-in memory, claude-mem and Serena. Say plainly what Keepstone does that they don't: verbatim recall across months and across tools (Claude, ChatGPT and Slack exports), plus as-of queries in the knowledge graph.
- **Prepared answer:** "A markdown file is a summary someone chose to write; Keepstone keeps the whole exchange and finds it later, including chats from ChatGPT and Slack exports. If a CLAUDE.md is enough for you, keep using it. This is for when you need the reasoning from six weeks ago that nobody wrote down. Compared with claude-mem: [fill in: honest one-line difference]."

### 4. "A celebrity and a 'non-programmer' vibe-coded this with Claude. Why is this on the front page?"
- **Seen on comparables:**
  - On the famous-founder comparable entire, the top-voted launch_promotion reply was "Just say what your thing does. Or, better yet, show it to me in under 60 seconds." ([HN](https://news.ycombinator.com/item?id=46961803)), and the thread also asked "Is that worth 60 million?" ([HN](https://news.ycombinator.com/item?id=46968841)).
  - Vibe-coding is a standing charge on high-profile AI launches: "We also have someone who vibecoded without reading any of the code." ([HN, OpenClaw](https://news.ycombinator.com/item?id=47031422)).
  - AI-formatted posts are distrusted on sight: "I inherently distrust every post with clear formatting, emphasis and bullets" ([Reddit, planning-with-files](https://www.reddit.com/comments/1q8fera/_/nyn7nyq/)).
  - On claude-mem, the launch post itself drew 5.1% of replies.
- **Does it apply to you?** Yes, strongly. Per `PRODUCT.md`:
  - One co-creator is a public figure from outside software who claims the concept and architecture.
  - The launch post credits Anthropic for letting "even a non-programmer" code. That reads as an ad, and as an admission that the code was not written by an experienced engineer.
  - The package is at version 3.0.0 on day one.
  - Distribution leans on the celebrity's personal video.
  - Inference: HN readers will ask whether the stars and upvotes are organic, and whether the benchmark claims are marketing from someone who cannot evaluate them.
- **Do before launch:**
  - Let the engineer post, in the engineer's own words (not AI-formatted), saying who did what.
  - Drop the Anthropic credit line from the launch post. Keep it in a blog or README "how we built it" section if you want it.
  - Say plainly whether the code was reviewed by the engineer and what the tests cover. `[fill in: test coverage]`
  - Explain the 3.0.0 version number (internal iterations?) or reset it. `[fill in]`
- **Prepared answer (engineer):** "[Co-creator] came up with the palace structure from [fill in: their actual background with memory techniques]; I wrote/reviewed [fill in] of the code. We used an AI coding assistant heavily and we say so. Judge it on the benchmark runner and the code, both are public."

### 5. "Tried it, it doesn't work / Claude never actually calls it"
- **Seen on comparables:** "Tried it and it failed" appeared on 5 of 5 comparables, at 12% of replies on average, the largest bucket.
  - claude-mem: "When it works, it's cool, but it RARELY works." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4bzh0/)) and "Doesn't work; on ubuntu." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5iufo/)).
  - context-mode: "its tools don't seem to trigger reliably" ([HN](https://news.ycombinator.com/item?id=47150132)).
  - codebase-memory-mcp's case-file critique: "After a week I looked back at it and it never once actually used it." ([Reddit](https://www.reddit.com/r/ClaudeAI/comments/1ve7gmy/comment/p1ex7lx/)).
- **Does it apply to you?** Yes. Your core promise is "your AI is meant to call Keepstone for you, so you don't run commands by hand" (`PRODUCT.md`, Feature 1, Getting started step 4). That is exactly the behaviour that failed for comparables. The doc also leaves several first-run facts unstated:
  - OS support (Windows in particular) is "not stated".
  - Time to first result and mining time for large histories are "not stated".
  - The ChromaDB dependency is pinned only as `>=0.4.0`. From general knowledge, not in the data: ChromaDB has had breaking changes across versions and native-build issues on some platforms.
  - 19 MCP tools is a lot of tool surface for a model to choose from.
- **Do before launch:**
  - Test `pip install keepstone` → `init` → `mine` → `claude mcp add` on clean macOS, Ubuntu and Windows machines, and publish the tested matrix.
  - Pin the ChromaDB versions you have tested.
  - Write the exact CLAUDE.md line or system-prompt snippet that makes the assistant reliably call search, and show a transcript of it doing so.
  - State mining time and disk size for a stated history size. `[fill in: e.g. N conversations → X minutes, Y MB]`
- **Prepared answer:** "Tested on [fill in: OS list]. If the assistant doesn't call search on its own, add [fill in: the line] to CLAUDE.md; that's the most common fix. Please open an issue with your OS, Python and ChromaDB version."

### 6. "Your '+34% retrieval boost' is just a metadata filter, and you told it which room the answer is in"
- **Seen on comparables:** This mechanism-level doubt shows up as "what is it really":
  - claude-mem: "Is this not basically a RAG but for its own context?" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5lmvg/)) and "\"semantic search to inject relevant memories\" is just fancy RAG" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nuoouy8/)).
  - rtk: "your site gives me absolutely no idea how to reason about the behaviour." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o5g32lm/)).
- **Does it apply to you?** Yes.
  - Your table goes from 60.9% (all cabinets) to 94.8% (wing + room). That is +33.9 *percentage points*, not "+34%"; relative to the baseline it is about +56%. Both a pedant and a fan will point out the mislabel.
  - More importantly, scoping search to a wing and room assumes the right wing and room are known at query time. A skeptic will say the gain comes from narrowing the candidate set with labels, which any vector DB does with metadata filters. Your doc doesn't say how the room is chosen during the benchmark, or whether rooms are auto-detected or hand-labelled for those 22,000 memories.
- **Do before launch:**
  - Relabel the gain as "+34 points".
  - State how wing and room were selected in that evaluation: oracle, auto-detected from the query, or chosen by the assistant. `[fill in]`
  - If it was oracle, say so and add the number with auto-selected rooms.
- **Prepared answer:** "Yes, wings and rooms are metadata filters on ChromaDB; the point is that the structure is built for you at mining time so the assistant can filter. In that benchmark the room was [fill in: how chosen]. With auto-selected rooms the number is [fill in]."

### 7. "This burns tokens: a save every 15 messages, a Glyph spec in every session"
- **Seen on comparables:**
  - claude-mem: "While this does burn tokens, the most reliable way I've found … is to just tell it to document what it is doing as it does it." ([Reddit, 23 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4duhu/)).
  - context-mode: "Does your technique break the cache?" ([HN](https://news.ycombinator.com/item?id=47200169)).
  - caveman: "On a scale of things the benefits are almost worthless and arguably cost you more - readability." ([Reddit, 44 pts](https://www.reddit.com/comments/1sczass/_/oeew8t9/)).
- **Does it apply to you?** Partly.
  - The save hook "triggers a structured save of topics, decisions, quotes and code changes" every 15 messages (Feature 12). If the assistant writes that save, it spends tokens and interrupts the flow. `[check: does the hook make the model write, or is it a local script only?]`
  - The cost table ($507/yr for "LLM summaries" against $0.70/yr) has no stated method or price per token. Readers will call it a strawman.
- **Do before launch:**
  - Measure and publish tokens spent per hook save and the size of the status/Glyph spec loaded each session.
  - Put the assumptions under the cost table (model, price per million tokens), or cut the table.
- **Prepared answer:** "Each auto-save costs about [fill in] tokens; you can turn the hook off and save manually. The cost table assumes [fill in: model and price]."

### 8. "You're mining Slack exports and every chat verbatim. Where do my secrets and my colleagues' messages go?"
- **Seen on comparables:** This appeared on 3 of 5 comparables, at 11% of context-mode's replies.
  - claude-mem: "Don't forget to push your ~/.claude-mem/ folder so you can share with everyone your passwords and api keys." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu6ob7r/)).
  - codebase-memory-mcp: "I was hesitant to install without reviewing it" ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9lt091/)).
- **Does it apply to you?** Partly. Local-only is a strength (no API key, no internet after install, per `PRODUCT.md`). But storing *everything verbatim* means API keys and passwords pasted into chats are kept and made searchable. "Team leads search Slack exports" means storing colleagues' messages, and the `general` miner extracts "emotional context". The doc mentions no secret redaction and no exclusion rules.
- **Do before launch:** Add a redaction pass for obvious secrets, or at minimum a warning plus an exclude option. `[fill in: whether one exists]` Say where the store lives (default path), that it is not encrypted `[check]`, and that it should not be committed or synced. Reconsider marketing "emotional context" extraction.
- **Prepared answer:** "Nothing leaves your machine unless you turn on the optional Haiku rerank. Verbatim means verbatim, though: if you pasted a key into a chat, it's in the store. [fill in: redaction/exclude behaviour]."

## Also likely to come up
1. "What are you guys working on that you need persistent memory?" This is the premise, asked by a claude-mem commenter ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4snu4/)).
2. "When does the assistant decide to search, and how deep?" claude-mem was asked "When CC should call SQLite do semantic searching?" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu46cw2/)). Yours makes that choice through 19 tools.
3. "What happens when a decision changes? Does it surface the stale one?" Your contradiction detection and `invalidate` exist, but how a conflict is resolved at search time is not described.
4. "Why ChromaDB and not SQLite-vec/LanceDB/pgvector, given you already use SQLite for the graph?" From general knowledge, not in the data.
5. "Why not just run Graphiti or Letta self-hosted?" A claude-mem commenter already suggested "maybe graphiti" ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/o3p36cp/)). Your table says Graphiti self-hosting is "Enterprise only", and Graphiti people will dispute that. `[check]`
6. "Nothing new: RAG plus metadata plus a fancy metaphor. The big vendors will ship this." This is the "is this not basically a RAG" line above, plus the moat question asked of entire ([HN](https://news.ycombinator.com/item?id=46970697)).
7. "Indecipherable machine to machine language", the caveman reaction ([Reddit](https://www.reddit.com/comments/1sczass/_/oeetfwb/)), aimed at Glyph diaries that a human can't audit.
8. Wish: "Support Codex / OpenCode / Gemini CLI hooks, not just Claude Code." Comparables' users ran opencode and local models ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)).
9. Wish: "Import Cursor and Copilot chat history." These are named in your audience but not among your conversation formats. `[check: which 5 formats]`
10. Wish: "A small local UI to browse wings and rooms and delete things." Today there is only CLI, MCP and Python.
11. "Ran it on my 2-year chat export: mining took forever / room auto-detection put everything in one room." This is the day-one quality complaint, predicted from the unstated mining time and the auto-detection.
12. "Your 'emotional context' classifier tagged my debugging session as 'frustration'." Expect a screenshot of a wrong auto-classification (inference).
13. "Version 3.0.0 on launch day, a celebrity video, and the README reads like Claude wrote it." This is about the post and the makers. Write the post yourself.
14. "Keepstone: is that name taken?" `[check: PyPI, GitHub, trademark search before launch]`. rtk drew "Extremely poor choice for naming. Rtk is already a thing." ([HN](https://news.ycombinator.com/item?id=47191276)).

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and excitement on X | claude-mem's X reposts: "Claude-Mem just released a free open source memory plugin" ([X, 3,270 likes](https://x.com/LiorOnAI/status/2008161724902355118)) | Yes, and amplified by the co-creator's audience |
| Keeping the original instead of a summary (defenders' answer to objection 3) | "cache the context in a sql db, and grab the full results when you need it- it’s better than a summary." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu4of8h/)); "The md is a summary, this is more akin a retrievable log history." ([Reddit, 52 pts](https://www.reddit.com/comments/1pn0h0h/_/nu4lsoc/)) | Yes: verbatim drawers are your core |
| Free, open source, local | claude-mem's spread on X was built on "free open-source plugin" posts (above); context-mode: "Free, local plugin" in its positioning | Yes: MIT, no cloud, no key |
| The pain is real (session reset) | "The session reset problem is the one that actually gets me." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9l1lau/)) | Yes |
| Works when tried, better outcomes in real use | "really love the ADR portion. It’s saved quite a few tokens already and I’ve noticed better outcomes." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/oa5notv/)); "I am a happy user of this and have recommended my team also install it." ([HN](https://news.ycombinator.com/item?id=47197578)) | Partly: only if objection 5 is fixed |
| Works with local models | "I'm trying this out with opencode & vibe against Step 3.5 Flash running locally" ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)) | Partly: wake-up paste workflow, no MCP for local models |
| The compression joke and idea itself (for Glyph) | "Me think why say lot word when few word do trick." ([Reddit, 80 pts](https://www.reddit.com/comments/1sczass/_/oeerplk/)); "code doesn't need much language." ([HN](https://news.ycombinator.com/item?id=47650217)) | Partly: only if you drop "lossless" |
| Temporal knowledge graph with as-of queries | A claude-mem commenter recommended exactly this: "Try RAG on temporal graphs." ([Reddit](https://www.reddit.com/comments/1pn0h0h/_/nu5b0i5/)) | Yes |
| The memory-palace structure as a memorable idea | Inferred from your product | Yes |
| Reproducible benchmark runners in the repo | Inferred from your product. Benchmark people reward this if the numbers survive a rerun | Partly |

## Launch route
- **How the closest comparables spread:**
  - claude-mem: launched on GitHub, then carried by influencer reposts on X ("🚨BREAKING: Someone just solved Claude Code's biggest problem", [X, 10,207 likes, 1.66M views](https://x.com/hasantoxr/status/2017989926428778985)). Its r/ClaudeAI thread meanwhile turned on the 95% claim.
  - context-mode: Show HN (84 points), then an architecture write-up three days later, "MCP server that reduces Claude Code context consumption by 98%" ([HN, 570 points, 107 comments](https://news.ycombinator.com/item?id=47193064)). It ignited on HN, by the maker.
  - codebase-memory-mcp: r/LocalLLaMA (62 pts), then r/ClaudeAI, "I built an MCP server that gives Claude Code a knowledge graph of your codebase — in average 20x fewer tokens…" ([Reddit, 307 pts, 99 replies](https://www.reddit.com/comments/1rp6pkr/)). It ignited on Reddit after 8 days, by the maker.
  - caveman: GitHub, then [HN, 904 points, 366 comments](https://news.ycombinator.com/item?id=47647455), plus a ThePrimeagen reaction video.
  - The famous-maker launches ignited on day 0: autoresearch on X, and entire from a blog post to HN ([611 points, 577 comments](https://news.ycombinator.com/item?id=46961345)). entire's thread was dominated by "is the famous name worth it" and the manifesto tone.
- **Recommended order:**
  1. **X first** (engineer's post plus the co-creator's video), as planned. That is where your existing audience is, and comparables show X will be warm. Do not lead with "100%" or "30x" there: X reposts will strip your caveats, and the HN/Reddit thread that follows will be judged on the most extreme repost (this happened to claude-mem).
  2. **Reddit r/ClaudeAI and r/LocalLLaMA within the first few days**, posted by the engineer, written by hand, with the mining-time numbers and the local-model workflow. Post once per community.
  3. **Show HN by the engineer only after objections 1, 2 and 6 are fixed in the README.** Do not submit the celebrity's video or a celebrity-angled article as the HN link; the entire thread shows where that goes. If someone else submits it first, have the engineer post the first comment with the corrected numbers.
  - If the co-creator's audience is large and non-technical, expect a star spike and an "astroturf / bought stars" accusation on HN. Pre-empt it by stating the source of traffic in your first comment.
- **First post (HN/Reddit), title options modelled on the comparables:**
  - "Show HN: Keepstone – local memory for Claude/ChatGPT that keeps every word (96.6% LongMemEval R@5, no API)"
  - "I built a local MCP memory server that stores chats verbatim instead of summarising them — 96.6% R@5 on LongMemEval with zero API calls"
  - First comment: who you both are and who did what; the one-paragraph mechanism (verbatim store + metadata structure + optional rerank); what is *not* claimed (the 100% needs Haiku; Glyph is lossy, ~8x); the tested OS matrix; the reproduce-the-benchmark command.
- Follow-ups I can do: draft the X post, the Show HN text and first comment, or go deeper on any objection (for example, a benchmark-table footnote).

## Pre-launch checklist
- Rewrite the headline. Lead with 96.6% R@5 raw, label the 100% as the Haiku-rerank result, and drop "highest-scoring ever" unless every comparison is like-for-like.
- Add metric, split and source URL for every row of the comparison table; replace "~" estimates with sourced numbers or remove them.
- State whether anything was tuned on LongMemEval; give a one-command reproduction with expected runtime.
- Glyph: remove "30x" and "zero information loss", make the 8x example consistent, remove "nothing else like it exists" (caveman exists), and add a quality-from-Glyph measurement or say none exists yet.
- Relabel "+34%" as "+34 percentage points" and state how wing/room were chosen in that evaluation.
- Add a "vs. what you already have" section: CLAUDE.md/markdown, session resume, Claude memory, claude-mem, Serena, Graphiti.
- Test install → init → mine → MCP on clean macOS, Ubuntu and Windows; publish the matrix; pin tested ChromaDB versions.
- Publish the exact instruction that makes the assistant call search, with a transcript of it working.
- State mining time and storage size for a stated history size.
- Measure tokens per auto-save hook and per-session status/Glyph load; let users disable the hook.
- Add a method (model, price) to the cost table or remove it.
- Add secret redaction or an exclude list for mining; document where the store lives and that it should not be committed. Reconsider "emotional context".
- Launch post written by the engineer in their own words; disclose roles; move the "thanks to Anthropic even a non-programmer can code" line out of the launch post.
- Explain or reset version 3.0.0.
- Check that the name "Keepstone" is free on PyPI, GitHub and trademark registers.
- Credit: if the knowledge graph or any component follows Graphiti or another project closely, credit it prominently in the README `[check]`.
- Demo, links and quickstart tested end to end on a clean machine on launch day; Discord link works.
