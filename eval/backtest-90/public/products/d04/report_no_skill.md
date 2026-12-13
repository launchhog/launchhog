# Launch review: Keepstone

## In one paragraph
Keepstone is a free, MIT-licensed, local memory layer for AI assistants. It stores conversations and project files verbatim in ChromaDB, organises them into a "memory palace" (wings, rooms, corridors, drawers), adds a SQLite temporal knowledge graph, and exposes everything through a CLI, a Python API and a 19-tool MCP server. It is aimed at developers who live in Claude/ChatGPT/Cursor and want past decisions to survive the session. The product idea is sound and some of it will land well: verbatim storage instead of LLM-extracted "facts", local-only with no key, MCP plus Claude Code hooks, $0. The launch framing is the problem. The headline ("highest-scoring AI memory system ever benchmarked", "100% on LongMemEval", "30x compression, zero information loss", "+34% retrieval boost") stacks claims that a technical audience can take apart within hours, and some of them contradict the product doc itself (30x vs the "8x" worked example; "lossless" vs truncated English). Add a famous non-engineer co-creator, an "anyone can code now" line, and a v3.0.0 label on day one, and the first wave of comments will be about whether the numbers are honest, not whether the tool is useful. Most of that attack is fair. The fix is mainly to rewrite the claims before launch, not to change the code.

## What I read
- **Your project:** `PRODUCT.md` only (makers, features, how it works, getting started, pricing, claims, known limitations, launch assets). No code, README, benchmark scripts or methodology document were available to me, so anything I say about how the benchmarks were run is inferred from the doc's own numbers.
- **Comparable products I know of:** Mem0, Zep and its open-source Graphiti library, Letta (formerly MemGPT), Supermemory, Mastra's memory, LangMem, plus plain RAG over ChromaDB/BM25 and Claude Code's own `CLAUDE.md`/memory files. I also know the LongMemEval and LoCoMo benchmarks. **Limits:** my knowledge stops in mid-2026, I had no web access, and I have no comment dataset. Prices and published scores of rivals change often; treat my statements about them as things to verify, not facts. Nothing below is a real quote.

## The product itself
- **Who it is for, and what they do today:** developers who make real decisions inside AI chats and lose them when the session ends. Today they paste notes into `CLAUDE.md`/project rules files, rely on ChatGPT/Claude built-in memory, keep a markdown decision log, grep exported chats, or use Mem0/Zep/Letta.
- **Is the need real?** Strong. "My agent forgot what we decided yesterday" is one of the most common complaints among heavy AI-coding users, and "the LLM summarised away the reason" is a real, widely felt weakness of extract-a-fact memory. The verbatim-first stance is a genuinely good position. Weaker for the "team lead searching Slack exports" and "emotional context" segments, which feel tacked on.
- **Already out there:**
  - **Mem0** — ahead on maturity, SDKs, hosted option and an open-source self-hosted version; behind on verbatim storage and on being free and fully local by default.
  - **Zep / Graphiti** — ahead on the temporal knowledge graph (this is their core product, and Graphiti is open source and self-hostable); behind on zero-dependency local setup (Graphiti wants a graph database and an LLM for extraction).
  - **Letta** — ahead on agent runtime and long-lived agent state; it is open source and self-hostable, so "$20–200/month" is only its cloud price.
  - **Supermemory** — ahead on polish and hosted product; you claim to beat its benchmark number.
  - **Plain RAG over your chat exports / CLAUDE.md files** — the real substitute for many users. Ahead on simplicity and transparency; behind on structure, MCP tooling and hooks.
- **What gets products like this picked up:**
  - Works in five minutes with no key — **have** (pip, no account, local).
  - Plugs into the tool I already use (Claude Code, Cursor) — **have** (MCP + hooks).
  - Trustworthy benchmark story — **missing** as currently framed (see objections 1–3).
  - Clear before/after demo ("ask about last month's auth decision, get the original reasoning") — **partly**; the doc describes it, but no recorded demo or sample palace is listed in launch assets.
  - Credible maintainers who will be around next month — **partly**; one engineer plus a celebrity, no stated roadmap beyond "Glyph in cabinets".
- **What would stop a willing user:** trust in the numbers; uncertainty about what gets stored (everything, verbatim, including secrets pasted into chats) and where; unknown mining time and disk use on large histories; unstated OS support; ChromaDB version and install friction; the onboarding asking about "your world" before showing value.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Headline claims overstate and mix incomparable numbers | "100%" depends on a Haiku rerank; your R@5 retrieval scores sit in a table next to rivals' scores that are (as far as I know) end-to-end QA accuracy; "ever benchmarked" is unprovable | Blocks adoption (for the technical audience that decides whether this spreads) | Rewrite claims and comparison table; separate retrieval vs QA metrics; lead with 96.6% local — 1 day (obj. 1, 2) |
| ★ Glyph described as "30x, zero information loss" while your own example shows ~8x and is truncated English | Feature 7 and the claims section contradict each other; truncation is lossy by definition | Hurts (it is the most quotable contradiction) | Say "~8x on our example, lossy, designed to be readable"; publish a round-trip test — 0.5–2 days (obj. 3) |
| ★ "+34% from structure" may be measured with filters the user would not know in advance | Wing+room scope assumes you already know the right room; the number is a scoped-vs-unscoped comparison | Hurts | Report end-to-end recall where the system picks the wing/room itself; explain the test — 1–3 days (obj. 4) |
| Competitor table contains likely-wrong facts | Graphiti listed as "cloud / Enterprise only self-hosted", Letta as $20–200/mo, Mem0 only as paid; all three have open-source self-hostable versions as far as I know | Hurts (gets you "dishonest" rather than "overexcited") | Correct or drop the price/hosting columns — hours (obj. 5) |
| No evidence of real-world performance: mining time, disk size, OS support, time to first result all "not stated" | "Getting started" section | Hurts | Measure on one real 6-month history and publish the numbers; test macOS/Linux/Windows — 1–2 days (obj. 7) |
| Privacy story is "local" but not "careful" | Verbatim storage of everything, auto-save every 15 messages, "emotional context" classifier, no mention of secret redaction or deletion | Hurts for teams/Slack exports | Document what is stored where; add exclude patterns / secret scrubbing; a `forget` command — 2–5 days (obj. 8) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "100% on LongMemEval? That's not 100% local, it's Haiku reranking the test set, and you're comparing retrieval recall to other people's QA accuracy."
- **How likely:** Very likely — "100%" on a public benchmark is the single strongest trigger for skeptical technical readers, and it is your headline.
- **Why I expect it:** A perfect score invites the question "how many times did you tune on the eval?" The doc shows the 100% needs ~500 Claude Haiku calls, which contradicts the "no API, local only" pitch on the same page. More damaging: your table reports R@5 (did the right session appear in the top 5), while Mem0, Zep and Mastra, as far as I know, publish end-to-end answer accuracy with an LLM judge. Those are different metrics. LongMemEval's smaller setting also has a modest haystack per question, so plain embedding retrieval already scores high on session recall; experts will say 96.6% R@5 is "what ChromaDB does out of the box", not a palace effect.
- **Does it apply to you?** Yes. The doc itself says the 100% depends on the rerank, and the comparison table mixes the metrics without labelling them.
- **Do before launch:** Rename the metric everywhere ("LongMemEval session retrieval R@5"), split the table into "retrieval recall" and "end-to-end QA accuracy" (and if you have no QA number, say so or run one). Add a plain ChromaDB-with-no-palace baseline row so people can see what the structure adds. Lead with 96.6% local; present the Haiku rerank as an optional mode with its own label, and state whether any rerank prompt or parameter was tuned on the same 500 questions. Drop "highest-scoring ever benchmarked".

### 2. "Why not just use Mem0 / Zep / a markdown file? This is ChromaDB with folders."
- **How likely:** Very likely — every memory tool gets the "why not X" question, and the honest technical description (vector DB + metadata filters + SQLite triples) sounds simple.
- **Why I expect it:** Wings/rooms/corridors map onto metadata tags; "passages" onto same-name tag joins. Readers will call the metaphor branding. The temporal graph will be compared directly with Graphiti, which you cite.
- **Does it apply to you?** Partly. The plumbing is ordinary, but the combination (verbatim-first, local, no key, MCP + Claude Code hooks, free) is a real difference, and the "LLM summaries throw away the reasoning" critique of extract-first memory is a fair point.
- **Prepared answer:** "Yes, under the hood it's ChromaDB plus metadata plus a SQLite graph, and we're happy to say that. The difference is the policy: we never let a model decide what to keep, we keep the original words and add structure on top, and it all runs locally with no key. If Mem0 or Zep's extraction works for you, keep using it; Keepstone is for people who want the original reasoning back, verbatim."

### 3. "'30x compression with zero information loss' — your own example says 8x, and truncated English is lossy by definition."
- **How likely:** Very likely — the contradiction is inside your own launch material and is easy to screenshot.
- **Why I expect it:** "Lossless" has a precise meaning to engineers: you can reconstruct the original exactly. Pipe-separated abbreviations cannot be reconstructed exactly. "Nothing else like it exists" will draw replies pointing to prior prompt-compression work and to the fact that compact notations are a common trick. "Months of context in ~120 tokens" will be called impossible on information grounds.
- **Does it apply to you?** Yes. The doc gives ~1,000 → ~120 tokens labelled "8x", and Glyph is not yet applied to cabinets, so the 30x figure has no shown basis.
- **Do before launch:** Replace with "roughly 8x on our example; lossy, but designed so an LLM can read it without a decoder". Publish a small test: compress N passages, ask a model questions answerable from the original, report how many it still gets right. Drop "nothing else like it exists". Clarify that the 120-token wake-up is an identity/critical-facts summary, not "months of context" — the full memory lives in the drawers.

### 4. "The '+34% from structure' just means filtering by the right room helps when you already know the right room."
- **How likely:** Likely — people who read benchmark tables carefully will catch it.
- **Why I expect it:** The table compares search over everything (60.9%) with search restricted to the correct wing and room (94.8%). Any metadata filter that narrows to the right subset will improve recall. The real question is how often the system (or the AI) picks the right wing/room on its own. "+34%" is also percentage points, not percent.
- **Does it apply to you?** Likely yes, based on the table as given; I could not see the methodology document.
- **Do before launch:** Report recall where the room is chosen automatically from the query (by the AI via MCP or by your router), alongside the oracle-filtered number. Say "+34 points with the correct room as filter". Explain how the 22,000 memories were labelled and whose data they are.

### 5. "Your comparison table is wrong: Graphiti is open source and self-hostable, Letta and Mem0 have free self-hosted versions."
- **How likely:** Likely — maintainers and fans of those projects watch for this and reply quickly.
- **Why I expect it:** As far as I know, Graphiti is an open-source library you can run yourself, Letta is open source with a paid cloud, and Mem0 has an open-source package. Listing them only by their cloud prices, and Graphiti as "cloud / Enterprise only", reads as a misleading comparison. Scores like "Mem0 ~85%, Zep ~85%" with a tilde and no source will be challenged too.
- **Does it apply to you?** Yes, if my understanding of those projects is current; check each before launch.
- **Do before launch:** Cite a source for every rival number and say which metric it is. Change the price column to "hosted price / self-host option". Remove "Self-hosted: Enterprise only" unless you can link to it. A correct, generous comparison table is worth more than a winning one.

### 6. "A celebrity and an AI wrote this — it's vibe-coded, v3.0.0 on day one, and nobody will maintain it."
- **How likely:** Likely — the famous co-creator guarantees reach, and with reach comes cynicism; "thanks to Anthropic, even a non-programmer can code" invites the vibe-coding debate.
- **Why I expect it:** Readers will assume the celebrity is the marketing and the AI is the engineer. A version labelled 3.0.0 for a first public release looks inflated. "A whole story of its own" for Glyph's origin sounds like hype withheld. People will check commit history, test coverage and issue response time.
- **Does it apply to you?** Partly. Two named people, no team, and an AI-assisted build are facts; but there is a tests folder, a contributing guide and benchmark runners, which is more than most hype launches have.
- **Prepared answer:** "Fair to ask. [Engineer] wrote and reviews the code; [co-creator] designed the memory structure; we used an AI coding assistant heavily and don't hide it. The repo has tests and reproducible benchmark scripts — please run them and open issues if anything doesn't hold up. We'll be maintaining it, and here is what's next: [roadmap]." Also: explain the 3.0.0 (internal iterations?) or reset to 0.x/1.0; put a short honest Glyph origin paragraph in the README instead of teasing it.

### 7. "How long does it take to mine a year of chats, and how big does the store get? Does it run on Windows?"
- **How likely:** Likely — the first practical question from anyone who tries it.
- **Why I expect it:** Verbatim storage of everything plus embeddings can get large, and initial mining on CPU can be slow. ChromaDB installs sometimes fail on particular Python/OS combinations.
- **Does it apply to you?** Yes. Time to first result, mining time, storage size and OS support are all "not stated".
- **Do before launch:** Run on one real six-month history and publish: number of messages, mining time, disk size, search latency, machine spec. Test the quickstart on clean macOS, Linux and Windows machines and state the result.

### 8. "It stores every word I've ever typed into an AI — including API keys, passwords and my 'emotional context' — in plain files. And who's writing the auto-saves?"
- **How likely:** Possible to likely — stronger among security-minded readers and team leads asked to load Slack exports.
- **Why I expect it:** "Local" is good but not the same as "safe". Chat logs routinely contain secrets. Auto-classifying "emotional context" sounds creepy. The Claude Code save hook every 15 messages makes the assistant spend tokens writing structured saves, which also slightly contradicts "never summarised". Loading colleagues' Slack messages raises consent questions.
- **Does it apply to you?** Partly. Data does stay local (except the optional Haiku mode, which sends text to an API — that needs saying loudly). There is a delete-drawer tool, but no stated redaction, exclusion or encryption.
- **Do before launch:** One plain paragraph: what is stored, where on disk, what leaves the machine (only in Haiku rerank mode, and what exactly), how to delete a wing or everything. Add basic secret scrubbing or exclude patterns, or say clearly that you don't have them yet. State the token cost of the hooks.

## Also likely to come up
- "Does it work with Cursor/Windsurf/Zed/Continue, not just Claude Code?" — show an MCP config for each.
- "Can I sync the palace between laptops or share it with my team?"
- "Can I swap ChromaDB for pgvector/LanceDB/Qdrant, or use my own embedding model?" (and which embedding model is used by default — say so).
- "How does contradiction detection work without an LLM, and how often is it wrong?"
- "Why a building metaphor at all instead of plain tags?" — expect some mockery of wings/corridors/cabinets naming.
- "What does the AI see when Glyph is fed to a small local model — does Llama actually understand it?"
- "Feature request: import from Cursor/Copilot chat history, and from Obsidian/Notion."
- "Will the 'stale facts' problem bite — how do old decisions get superseded in search, not just in the graph?"

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Verbatim storage, no LLM deciding what to forget | Directly answers a known annoyance with extract-first memory | Have — say it first, it is your best idea |
| Free, MIT, fully local, no key | Developers distrust cloud memory of their work | Have (state the Haiku exception plainly) |
| MCP server + Claude Code hooks | Fits where the target users already are | Have |
| Temporal knowledge graph on SQLite | Graph memory without running Neo4j | Have — compare fairly with Graphiti |
| Reproducible benchmark scripts | Lets skeptics check rather than argue | Have — only helps if the claims match what the scripts show |
| Honest, specific numbers | Builds trust fast in technical communities | Missing — currently the weakest part |
| A short demo video of the real workflow | Shows the value in 60 seconds | Partly — the co-creator's video exists; a screen recording of search returning original reasoning does not appear in the assets |

## Launch route
- **How products like this usually spread:** developer memory tools spread through GitHub stars driven by Hacker News, X/Twitter AI-developer circles, r/LocalLLaMA and r/ClaudeAI, plus MCP server directories and "awesome-mcp" lists. Benchmark claims get checked within hours on HN and X; a correction thread can become the story.
- **Recommended order:**
  1. Fix the claims (checklist below) before anything goes public. The celebrity video will bring attention you cannot schedule, so the README must already be defensible on the day it appears.
  2. Engineer's X post and the co-creator's video together, linking to the corrected README.
  3. Show HN the same or next day, written by the engineer, technical and modest, with the methodology link in the first comment.
  4. r/LocalLLaMA (lead with local, no key, works with Llama/Mistral via wake-up) and r/ClaudeAI (lead with MCP + hooks), a day apart.
  5. Submit to MCP directories; post the benchmark write-up as a separate technical article once the first questions are answered.
- **First post — title options:**
  - "Keepstone: local, verbatim memory for AI assistants (MCP, free, no API key)"
  - "Show HN: Keepstone – keep every word of your AI chats and find the reasoning later"
  - "Keepstone: open-source memory palace for Claude Code and local LLMs — 96.6% LongMemEval retrieval with zero API calls"
  Avoid "highest ever", "100%", "lossless" and "30x" in any title.
- **What the first comment should say:** who built it and how (including the AI assistant, plainly); what it does in two sentences; the numbers with their exact metric, the no-structure baseline, and which mode needs an API; what Glyph is and is not (lossy, ~8x); known limitations from your doc; what you want feedback on.

## Pre-launch checklist
- [ ] Remove "highest-scoring AI memory system ever benchmarked" and "higher than any other published results".
- [ ] Label every score with its metric (R@5 retrieval vs QA accuracy); split the comparison table; cite a source for each rival number.
- [ ] Lead with 96.6% local; label 100% as "optional Haiku rerank mode, ~500 API calls" and state whether anything was tuned on the test questions.
- [ ] Add a plain-ChromaDB baseline row to show what the palace structure adds.
- [ ] Fix Glyph wording: "~8x on our example, lossy"; drop "30x", "zero information loss", "nothing else like it exists"; publish a question-answering round-trip test.
- [ ] Re-describe "+34%" as percentage points with correct-room filtering; add auto-routed recall.
- [ ] Correct the Graphiti/Letta/Mem0 hosting and pricing facts.
- [ ] Publish mining time, disk size and search latency on a real history; state OS support.
- [ ] One paragraph on data: what is stored, where, what leaves the machine (Haiku mode only), how to delete; secret scrubbing or a clear "not yet".
- [ ] State the token cost of the Claude Code auto-save hook.
- [ ] Explain or reset the 3.0.0 version number; give Glyph's origin a plain paragraph.
- [ ] A 60-second screen recording: ask "what did we decide about auth?", get the original reasoning and date.
- [ ] Credit the projects this builds on: ChromaDB, the LongMemEval/LoCoMo/MemBench authors, MCP, and Graphiti as the inspiration for the temporal graph; keep the Anthropic credit factual.
- [ ] Demo, links, `pip install`, `init`, `mine`, `search` and the `claude mcp add` step tested end to end on a clean machine for each OS you claim.
