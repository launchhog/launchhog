# Launch review: DisasmDeck MCP

## In one paragraph
DisasmDeck is a free, MIT-licensed Python MCP server for Hopper Disassembler 6+ on macOS. It sits in front of Hopper's own official MCP server, passes its 31 tools through unchanged, and adds 8 reverse-engineering tools (Swift/ObjC class views, batch decompile, call-graph walk, xrefs by name). It is for people who already pay for Hopper and already drive it from Claude Desktop or Cursor. Expect a sceptical, technical HN thread, not a hostile one. The first thing it will be hit on is the "wrapper" question: why install a second server in front of the official one to get 8 tools an agent could build out of the official calls itself? Next will come "why Hopper and not Ghidra/IDA/Binary Ninja", and the MCP-vs-CLI / context-bloat argument (39 tool schemas in context). After that, how `swift_classes` can rebuild a "class hierarchy" from `_TtC` names, and what happens to decompiled code once it reaches a cloud LLM. What will land: no plugins and no Python injection into Hopper, a one-line config, free and MIT, and a real focus on Swift/ObjC. Tonight's fixes, most important first: a demo that shows the 8 tools doing something the official server cannot do in one call, an honest "built on Hopper's official MCP server" line at the top of the README, a first run that cannot fail on macOS's own `python3`, and a way to turn the 31 pass-through tools off.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. There is no code in the folder, so every statement about behaviour below comes from that doc. Anything the doc does not say is marked `[fill in: …]` or `[check: …]`.
- **Comparable breakouts** (no product in the dataset is a disassembler or RE tool, so these match on shape, not on domain):
  - **Agent Safehouse**: solo, free, macOS-only, a thin layer over a built-in macOS facility (`sandbox-exec`). 823 points on HN. Closest match for the "just a wrapper" thread.
  - **Apfel**: solo, free/MIT, macOS-only, wraps a vendor's built-in capability (Apple's on-device model). Show HN, 743 points.
  - **context-mode**: solo MCP server for Claude Code, launched as a Show HN. Its thread argued about tool counts and context.
  - **codebase-memory-mcp**: solo, MIT, a local MCP server for structural code questions (call graphs, symbols). The nearest functional match.
  - **GitNexus**: an MCP server for code graphs that drew demands for benchmarks.
  - **Shannon**: an AI security tool. Only 17 comments, so I used it lightly.
- **Volume:** `checklist` scanned 681 HN/Reddit replies across these six. I read about 150 in full, plus corpus-wide `--grep` passes on Ghidra/Hopper/IDA/decompile, MCP-vs-CLI, tool-definition bloat and packaging.
- **Data limits that matter here:**
  - Only 6 of the ~18,500 comments in the searchable corpus mention Ghidra, Hopper, IDA or decompilation. RE-specific predictions (Ghidra/IDA comparisons, Swift mangling, NDA'd binaries) therefore come from general knowledge and are labelled that way.
  - Every comparable succeeded, so this shows what breakouts were criticised for, not why launches fail.

## The product itself
- **Who it is for, and what they do today:** macOS/iOS reverse engineers and security researchers who own Hopper 6+ and want an LLM client to drive it. Today they use either (a) Hopper's official MCP server directly and let the agent chain `list_procedures` → `procedure_pseudo_code` → `xrefs` itself, or (b) Hopper by hand with `class-dump`/`swift-demangle`/`otool`. Some use a different disassembler entirely: Ghidra plus a Ghidra MCP, IDA plus an IDA MCP, or Binary Ninja (general knowledge, not in the data).
- **Is the need real? Mixed.**
  - *For:* Wanting an agent to do the reverse engineering is real but sparse in the data. One HN user describes Claude Code working for days on a dead game's server: "I provided it tools like Ghidra and x64dbg and pywinauto. Progress is slow but incremental." ([HN](https://news.ycombinator.com/item?id=47436699)). Another put an agent on decompiling Wave Race 64 ([HN](https://news.ycombinator.com/item?id=47029673)).
  - *Against:* Nobody in the data asked for *this layer*. The open question is the delta over the official server. On the closest comparable, the top question was "But why use this over editing the CLI's settings file directly" ([HN](https://news.ycombinator.com/item?id=47304797)).
  - *Verdict:* The need for AI-driven RE is clear. The need for a second server in front of Hopper's own is the thing you have to prove.
- **Already out there:**
  - **Hopper's official MCP server (the do-nothing option).** Ahead: 8 composite tools, Swift/ObjC focus, fewer round trips. Behind: it is a second process, adds a dependency, and Hopper can ship the same tools in an update.
  - **Ghidra + GhidraMCP; IDA Pro + ida-pro-mcp; Binary Ninja MCP; radare2 MCP** (general knowledge, not in the data). Ahead: native Swift/ObjC helpers on a Mac-first tool. Behind: Ghidra is free and cross-platform, and IDA/Binja own the professional market.
  - **`xcrun swift-demangle`, `class-dump`, `nm`/`otool`** (general knowledge). Ahead: it runs inside the agent loop. Behind: these tools are deterministic and well known.
- **What got comparables picked up:**
  - *Candour about being a thin layer.* Agent Safehouse's maker opened with "Yes, it's just a policy-generator for sandbox-exec" ([HN](https://news.ycombinator.com/item?id=47301472)). You: **partly** (the doc says "wraps" but leads with "beefed-up"/"enhanced").
  - *A concrete before/after number in the title.* context-mode used "315 KB … becomes 5.4 KB", codebase-memory-mcp used "120x fewer tokens". You: **missing** (the doc says "No performance benchmarks are claimed").
  - *An uncut terminal recording and copyable one-liners.* Apfel did this. You: **missing** (no demo video).
  - *The limits stated up front.* Apfel did this. You: **partly** (the limits are in the doc, but macOS-only is only implied).
  - *Free, local, open.* You: **have**.
- **What would stop a willing user:**
  - A commercial Hopper 6+ licence (price not stated in the doc).
  - macOS only.
  - Python 3.10+ with `fastmcp` installed into whichever `python3` the MCP client launches.
  - Sending decompiled code to a cloud LLM client (the doc is silent on this).

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No proof of what the 8 tools add over the official server | PRODUCT.md: "No performance benchmarks are claimed", no demo; GitNexus was told "unless you can show it improving … I'm not going to test it out" (obj. 1, 4) | Blocks adoption | One reproducible task on a public binary, run with the official server only and then with DisasmDeck: count tool calls and tokens, record it uncut (an evening) |
| ★ First run can fail on stock macOS | Config uses bare `"command": "python3"` and the install is a bare `pip install fastmcp`; on many Macs `python3` is Apple's older CLT Python, below the stated 3.10+ `[check on a clean Mac]` (obj. 6) | Blocks adoption | Ship a `pyproject.toml` with a console entry point; document `uvx`/venv with an absolute interpreter path (1–2 h) |
| ★ All 39 tool schemas load into context, with no off switch | Feature 1 "passed through unchanged"; context-mode: "Do you need 80+ tools in context?" (obj. 3) | Hurts | `--extras-only` flag so users can run the official server alongside and load just the 8 (1–2 h) `[fill in: whether a filter exists]` |
| `swift_classes` promises a "hierarchy" from `_TtC` names | Feature 3; mangled class names encode module and nesting, not superclass (general knowledge) `[check]` (obj. 5) | Hurts credibility | Rename to "class list by module", or derive superclasses from metadata; document what modern `$s` symbols do (1 h docs / days code) |
| No statement on data flow or local-model use | PRODUCT.md: "says nothing more about data handling" (obj. 7) | Hurts with pros under NDA | README section: what goes where; tested with a local-model MCP client `[fill in]` (30 min) |
| Platform/version not stated | Doc: macOS-only is "implied … not stated"; Apfel was asked "Is this for Tahoe only?" | Cosmetic, avoids noise | Requirements line: macOS version, Hopper 6.x tested, Intel/Apple Silicon (15 min) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five appeared in the real thread, and about one in three of the rest.

### 1. "So it's a wrapper around Hopper's own MCP server. Why not use the official one and let the agent chain the calls?"
- **How likely:** Very likely. It was the head of the thread on 2 of the 3 closest comparables, and you are fully exposed, since the doc's own architecture is "DisasmDeck wraps that server".
- **Seen on comparables:**
  - Agent Safehouse: "This is just a wrapper around sandbox-exec." ([HN](https://news.ycombinator.com/item?id=47301342)) and "But why use this over editing the CLI's settings file directly" ([HN](https://news.ycombinator.com/item?id=47304797)).
  - Apfel: "Looks like a nice wrapper around the APIs. Extremely oversold landing page, very marketing heavy for what it is." ([HN](https://news.ycombinator.com/item?id=47627387)).
- **Does it apply to you?** Yes. All 31 tools are unchanged pass-throughs. The 8 new ones "combine several official calls in Python" (PRODUCT.md, How it works).
- **Do before launch:**
  - Put it in the first line of the README and the post: "built on Hopper's official MCP server".
  - Drop "beefed-up"/"enhanced" from the subtitle.
  - Show one concrete delta, e.g. "`get_call_graph` depth 3 = 1 call instead of N" or "`batch_decompile` of 20 procedures = 1 call instead of 20", with the measured number `[fill in]`.
- **Prepared answer:** "Yes, it's deliberately a thin layer: the official server does the real work over XPC, and I don't inject anything into Hopper. What it adds is 8 composite tools that collapse common RE loops (call-graph walks, batch decompiles, Swift/ObjC class listings) into one call each. On [fill in: task] that took the agent [fill in] calls with the official server alone and [fill in] with these. If Hopper ships these natively, great, I'll retire them."

### 2. "Why Hopper? Ghidra is free, and there are already Ghidra and IDA MCP servers."
- **How likely:** Very likely. "Why not X" came up on 5 of 6 comparables, and you are tied to one paid, Mac-only tool. The specific names come from general knowledge, since the data has almost no RE threads.
- **Seen on comparables:** codebase-memory-mcp's second most-upvoted reply was "How does this compare to Serena mcp?" ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/)). On Agent Safehouse: "But... why not just run macOS in a VM?" ([HN](https://news.ycombinator.com/item?id=47305005)).
- **Does it apply to you?** Yes. Hopper 6+ is required, and Hopper is "a commercial macOS app" (PRODUCT.md).
- **Do before launch:** Add a three-line "Why Hopper" note to the README: Hopper users on macOS, and Swift/ObjC focus. Also say whether the Swift/ObjC parsing could be reused for other backends `[fill in]`.
- **Prepared answer:** "If you live in Ghidra or IDA, use their MCP servers. This is for people who already use Hopper on macOS, mostly for Apple binaries, and now have an official MCP server to build on. The Swift/ObjC helpers are the part I care about most. [fill in: whether you'd port them]."

### 3. "39 tools in context is a lot. MCP bloats the context; just give the agent a CLI."
- **How likely:** Likely. Tool-schema bloat and MCP-vs-CLI came up on context-mode and across the corpus, and you add 8 schemas on top of 31.
- **Seen on comparables:**
  - context-mode: "Do you need 80+ tools in context? … Context is gold and the more you put into it unrelated to the problem at hand the worse your outcome is." ([HN](https://news.ycombinator.com/item?id=47198998)).
  - Agent Safehouse thread: "I like the idea but not the MCP part." ([HN](https://news.ycombinator.com/item?id=47322550)).
  - Elsewhere in the corpus: "Just use CLIs when possible and save these tokens" ([Reddit](https://www.reddit.com/comments/1s0u2ms/_/obwmcs5/)).
- **Does it apply to you?** Yes. All 31 official tools are re-exposed, plus 8, through "a single server entry" (PRODUCT.md).
- **Do before launch:**
  - Add an option to expose only the 8 added tools, or a chosen subset `[fill in: whether one exists]`.
  - Say plainly that the official server can run alongside.
- **Prepared answer:** "Fair. Pass-through is there so you only need one config entry. If context matters more, run [fill in: flag] to expose only the 8 composite tools next to the official server. The composite tools exist partly to save round trips and the tokens they cost."

### 4. "Does it even help? Show me it on a real binary."
- **How likely:** Likely. Doubt about the headline claim came up on 4 of 6 comparables, and you have no demo and no numbers.
- **Seen on comparables:**
  - GitNexus: "Looks cool but unless you can show it improving a model's performance on a benchmark like SWE-Bench-Lite, I'm not going to test it out." ([Reddit](https://www.reddit.com/comments/1r8j5y9/_/o65gefv/)).
  - Agent Safehouse: "What I really need is help figuring out which ones are trustworthy." ([HN](https://news.ycombinator.com/item?id=47303325)).
- **Does it apply to you?** Yes. "No website, demo video" and "No performance benchmarks are claimed" (PRODUCT.md).
- **Do before launch:**
  - Record one uncut session against a public, legally redistributable macOS binary: ask the agent for the Swift class map and the callers of one method.
  - Put the transcript or recording in the README, with call and token counts for official-only vs DisasmDeck `[fill in]`.
- **Prepared answer:** "Here's an uncut run on [fill in: binary]: [link]. Official server alone: [fill in] calls / [fill in] tokens. With DisasmDeck: [fill in]. No other benchmarks yet."

### 5. "Swift class *hierarchy* from `_TtC` names? Mangled names don't encode superclasses, and modern Swift uses `$s` mangling."
- **How likely:** Likely. It rests on one weaker pattern from the data (people dissecting how the headline mechanism works: how_it_works on 5 of 6, demo scrutiny on GitNexus/context-mode) plus a clear technical exposure. HN RE readers know Swift mangling (general knowledge).
- **Seen on comparables:**
  - context-mode: "can you confirm the token savings data? And when you say only returns summaries, does this mean there is LLM model calls happening in the sandbox?" ([HN](https://news.ycombinator.com/item?id=47148209)).
  - context-mode: "Compressing 153 git commits to 107 bytes means the LLM has to write the perfect extraction script before it can see the data." ([HN](https://news.ycombinator.com/item?id=47204480)).
- **Does it apply to you?** Partly, `[check]`. Feature 3 says it "rebuilds the Swift class hierarchy from mangled `_TtC` names" by parsing `list_procedures`. Whether that yields inheritance or only module/nesting, and whether symbols with the `$s` prefix and stripped binaries are covered, is not in the doc.
- **Do before launch:** Either describe it accurately ("groups Swift classes by module and nesting") or document how inheritance is derived. List what happens on stripped binaries `[fill in]`.
- **Prepared answer:** "It parses class names out of `_TtC…` symbols that Hopper lists. That gives module and nesting, [fill in: and superclass via …/not superclass]. Stripped binaries: [fill in]. PRs for `$s` metadata parsing welcome."

### 6. "Installed it, Claude Desktop says the server failed / tools never get called."
- **How likely:** Possible. Day-one failures came up on 5 of 6 comparables (9% of replies on average), and your install path has a known macOS trap.
- **Seen on comparables:** context-mode: "Interesting approach, I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132)). Apfel: "A serious project would do the work to be delivered via the native homebrew repository, not a “selfhosted” one." ([HN](https://news.ycombinator.com/item?id=47626202)).
- **Does it apply to you?** Likely `[check on a clean Mac]`. The config launches bare `python3` with a placeholder path, and `pip install fastmcp` goes into whatever interpreter `pip` points at. The doc does not say how the official `HopperMCPServer` binary is found, or what happens if Hopper is closed or has no document open.
- **Do before launch:**
  - Test from a clean macOS user account tonight.
  - Package with `pyproject.toml` so `uvx`/`pipx` works, and show an absolute-interpreter config.
  - Make startup errors say "Hopper 6+ not found at …" or "open a document in Hopper" `[fill in: current behaviour]`.
- **Prepared answer:** "Most failures are the MCP client picking a different `python3` than the one you installed fastmcp into. Use [fill in: uvx command / absolute path]. If Hopper isn't running with a document open, you'll see [fill in]."

### 7. "So my decompiled code goes straight to Anthropic/OpenAI? Not with client binaries under NDA."
- **How likely:** Possible. Privacy/security was the largest bucket on comparables (12.7%, on 5 of 6). RE-specific NDA worries are from general knowledge.
- **Seen on comparables:**
  - Apfel: "I like the approach of running everything locally. I'm strongly of the opinion that the privacy angle for local models is going to keep getting stronger" ([HN](https://news.ycombinator.com/item?id=47625979)).
  - Agent Safehouse: "An agent inside sandbox-exec still has your AWS keys, GitHub token, whatever's in the environment." ([HN](https://news.ycombinator.com/item?id=47302760)).
- **Does it apply to you?** Partly. The server is local (STDIO/XPC), but "What the connected AI client does with returned code is up to that client" (PRODUCT.md). Also, `set_address_name`/`set_comment` let the agent write into your Hopper document.
- **Do before launch:** Add a README "Data flow" section: nothing leaves the machine except through your MCP client. Say whether it works with local-model clients `[fill in: tested client]`. Note which tools modify the Hopper document.
- **Prepared answer:** "DisasmDeck itself makes no network calls. It talks to Hopper over STDIO/XPC. What your client sends to its model is up to the client; for sensitive binaries use [fill in: a local-model MCP client you've tested]."

### 8. "Anonymous account, 'beefed-up', reads like a vibe-coded weekend wrapper."
- **How likely:** Possible. Comments about the post itself were rare on comparables (1.2%, Apfel's landing page drew most of them), but you have no named maker and promotional wording.
- **Seen on comparables:** Apfel: "Extremely oversold landing page, very marketing heavy for what it is." ([HN](https://news.ycombinator.com/item?id=47627387)). Agent Safehouse thread: "Every post from this two day old account starts with about 8 words and then an em-dash." ([HN](https://news.ycombinator.com/item?id=47305898)).
- **Does it apply to you?** Partly. "One anonymous independent developer". The tagline is "beefed-up".
- **Do before launch:** Write the Show HN text and every reply yourself, in plain words. Say in one line who you are and what you reverse (no real name needed). Name the limits in the first comment, as Apfel did.
- **Prepared answer:** "Solo side project. I reverse [fill in] on macOS and got tired of the agent making 20 calls to see one class. Limits: Hopper 6+, macOS only, 20 procedures per batch, depth 5."

## Also likely to come up
1. "Hopper already gives the agent `procedure_callees`/`procedure_callers`; an LLM can walk a call graph itself. This is nothing new, and Hopper will add it next release." (Premise: nothing new. Same wrapper theme as #1, but this one is about the moat.)
2. "Which macOS and Hopper versions? Apple Silicon and Intel? Does it need Tahoe?" (Apfel drew "Is this for Tahoe only?" ([HN](https://news.ycombinator.com/item?id=47626455)). Your doc says macOS-only is "implied … not stated".)
3. "How does it talk to Hopper: does it spawn `HopperMCPServer` itself, and what if I already have the official server configured too?" (Under the hood. PRODUCT.md says it launches it as a subprocess. Two instances `[check]`.)
4. "Why fastmcp/Python and not just extend the official server, or ship a single binary?" (Why this component. codebase-memory-mcp was praised for a single binary plus one-line install.)
5. "Why the 20-procedure and depth-5 caps? Can I raise them?" (Doc: hard limits, reason not stated `[fill in]`.)
6. Wishes: "Binary Ninja/IDA/Ghidra backend; Linux via Hopper's Linux build; a `find_strings_xrefs`/vtable or ObjC selector-to-impl tool." (Named asks, general knowledge.)
7. "I tried `swift_classes` on a stripped/obfuscated app and got an empty list." (Day-one wrong result `[check]`.)
8. "How many tokens does one `batch_decompile` of 20 functions dump into context?" (Cost to run. context-mode drew "can you confirm the token savings data?")
9. "Can the agent rename and comment for me? Is there undo if it renames 500 symbols wrong?" (What happens when it's wrong. `set_addresses_names` batch rename exists. Undo `[fill in]`.)
10. "Is it legal to point an AI at App Store binaries?" (Trust/legal. legal_ethics showed up only on Apfel, 1.3%, so low.)
11. "Does it work with Claude Code/Codex CLI, not only Claude Desktop and Cursor?" (Client coverage. context-mode was asked whether it "only work[s] with MCPs" ([HN](https://news.ycombinator.com/item?id=47200893)).)
12. "Is 'DisasmDeck' related to [existing product]?" (Name `[check: search GitHub/PyPI/trademarks for DisasmDeck tonight]`. I could not verify this offline.)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill / "trying it tonight" | codebase-memory-mcp: "I'm trying this out with opencode & vibe against Step 3.5 Flash running locally" ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)) | Yes |
| Local, nothing hosted | Apfel: "I like the approach of running everything locally." ([HN](https://news.ycombinator.com/item?id=47625979)) | Yes: STDIO/XPC only |
| Simple and thin, no magic (the defenders' answer to #1) | Agent Safehouse: "I like that it's just a shell script." ([HN](https://news.ycombinator.com/item?id=47301342)) | Yes: no plugins, no injection |
| Saves the agent round trips/tokens on structural questions | codebase-memory-mcp: "The token math alone makes this worth using for any non-trivial codebase." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9k58wf/)) | Partly: only once you publish a number |
| Free and open source | Agent Safehouse: "Also personally I’d rather not pay monthly fees for stuff if it can be avoided." ([HN](https://news.ycombinator.com/item?id=47303453)) | Yes: MIT |
| The idea: AI doing tedious RE | "Progress is slow but incremental. Each day new bits work that didn't before." ([HN](https://news.ycombinator.com/item?id=47436699)) | Yes |
| Swift/ObjC class views out of the box | Inferred from your product | Yes |
| `find_xrefs_to_name` / `batch_decompile` as the singled-out convenience | Inferred from your product | Yes |
| Uses Hopper's official, supported interface instead of hacks | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - Apfel: Show HN → HN the same day, maker-posted. "Show HN: Apfel – The free AI already on your Mac", 743 pts / 157 comments ([HN](https://news.ycombinator.com/item?id=47624645)).
  - context-mode: Show HN with a number in the title, "Show HN: Context Mode – 315 KB of MCP output becomes 5.4 KB in Claude Code", 84 pts ([HN](https://news.ycombinator.com/item?id=47148025)). Then an architecture write-up 3 days later, 570 pts ([HN](https://news.ycombinator.com/item?id=47193064)).
  - Agent Safehouse: on GitHub first; ignited on HN after 27 days when a user submitted it (823 pts).
  - codebase-memory-mcp: r/LocalLLaMA (62 pts), then r/ClaudeAI reframed for that audience (307 pts) a week later.
- **Recommended order:** Show HN tomorrow, as planned. Be in the thread for the first 3–4 hours fixing install issues and posting versions, as context-mode did. If it doesn't catch, do what context-mode did and post a short technical write-up a few days later: how the official server's NDJSON/XPC chain works and what the composite tools save, with numbers. Then post once per community, rewritten for each: r/ReverseEngineering and r/iOSProgramming (general knowledge, not in the data), then r/ClaudeAI. If you have any audience in the RE community on X/Mastodon, post the demo clip there the same morning.
- **Title options** (plain, with the delta):
  - "Show HN: DisasmDeck – Swift/ObjC reverse-engineering tools on top of Hopper's MCP server"
  - "Show HN: DisasmDeck – One-call call graphs and batch decompiles for Hopper's official MCP"
  - With a number, once you have it: "Show HN: DisasmDeck – map an app's Swift classes in 1 MCP call instead of [N]"
- **First comment:**
  - Who you are, in one line.
  - That it is built on Hopper's official MCP server and why you wrapped it.
  - The 8 tools in one sentence.
  - The limits: macOS, Hopper 6+, 20/5 caps, what `swift_classes` does and does not recover.
  - The data-flow line.
  - The link to the uncut demo.

## Pre-launch checklist
1. ★ Record an uncut demo on a public binary, with the official-only vs DisasmDeck call/token counts `[fill in]`. Link it at the top of the README.
2. ★ Test the install from a clean macOS account. Add `pyproject.toml`/`uvx` or an absolute-interpreter config, and clear errors when Hopper or `HopperMCPServer` is missing.
3. ★ Add an `--extras-only` (or tool filter) mode, and document running it alongside the official server.
4. Credit at the top of the README: "Built on Hopper's official MCP server (HopperMCPServer, ships with Hopper 6+)". Drop "beefed-up"/"enhanced".
5. Fix or reword the `swift_classes` "hierarchy" claim. State the `$s`/stripped-binary behaviour.
6. Add a Requirements line: macOS version, Hopper version tested, Apple Silicon/Intel.
7. Add a "Data flow" paragraph and a note on which tools write to the Hopper document (rename/comment/bookmark).
8. Write a "Why Hopper / vs Ghidra-IDA MCPs" note, three lines.
9. Explain the 20-procedure and depth-5 caps, and whether they are configurable `[fill in]`.
10. Check that the name "DisasmDeck" is free on GitHub, PyPI and the web.
11. Check that every README link, the config snippet path and `python3 hopper_client.py` work end to end.
12. Write the post and every reply yourself.

Next steps I can take: draft the Show HN text and first comment, or dig deeper into any objection.
