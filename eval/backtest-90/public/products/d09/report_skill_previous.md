# Launch review

Product: DisasmDeck MCP

## In one paragraph
DisasmDeck MCP is a free, MIT-licensed Python MCP server that sits in front of Hopper 6's official `HopperMCPServer`. It passes the official 31 tools through and adds 8 higher-level ones (Swift/ObjC class views, batch decompile, recursive call graph, xrefs by name) for reverse engineers on macOS who drive Hopper from Claude Desktop, Cursor and similar clients. Expect a sceptical, technical Show HN thread. The closest HN comparables (Agent Safehouse, Apfel, context-mode) all drew the same thing at the top: "this is just a wrapper around <the platform's own thing>", "why not just use <built-in / other tool>", and questions about what the agent can touch. Your headline ("no Python injection, no plugins") is a property of Hopper's official server, not something DisasmDeck adds, so the first replies will probably turn it against you. What will land: the Swift/ObjC structure tools, the plain local-only setup, and MIT. What will get attacked first: wrapper/value, Hopper being paid and Mac-only (so "why not Ghidra/IDA"), and zero proof (no demo, no example session). Most of tonight's fixes are about the post and the README, not the code.

## What I read
- Your project: `PRODUCT.md` (the only file; no source code is in the project folder, so everything about the product below comes from that doc and is marked `[check: …]` where the doc doesn't settle it).
- Comparable breakouts (none in the dataset is a reverse-engineering tool; I matched on shape instead):
  - **Agent Safehouse** (solo, macOS-only, open source, openly "a wrapper around a built-in macOS facility", 823 pts on HN)
  - **Apfel** (solo Show HN, macOS-only, a wrapper around Apple's own on-device model API, 743 pts)
  - **context-mode** (solo MCP server for Claude Code, launched with Show HN and then a write-up, 84 and 570 pts)
  - **codebase-memory-mcp** (solo MIT MCP server giving agents structural code views such as call graphs; launched on Reddit)
  - **GitNexus** (graph and call-graph code intelligence over MCP)
  - **RTK** (a proxy in front of existing tools, used for the checklist only)
- About 950 replies scanned by the pushback checklist (HN+Reddit, then HN only), plus targeted searches over all 18.5k HN/Reddit comments for disassembler, decompiler, Ghidra/IDA/Hopper, "wrapper", MCP-vs-CLI and prompt injection. About 150 comments read in full.
- Data limits: the dataset has **no Hopper, Ghidra-MCP or IDA-MCP launch**, and only a handful of comments mention decompilation at all. Objections about RE tooling come from the comparables' *shape* (a wrapper over an official facility, macOS-only, MCP for agents). Alternatives specific to the RE world are marked "(from general knowledge, not in the data)". Every comparable succeeded, so this shows what breakouts were criticised for, not why launches fail.

## Likely objections, most likely first

### 1. "Hopper already ships an MCP server. This is a thin wrapper that adds 8 helper functions the model could chain itself."
- **Seen on comparables:** 3 of 3 close HN comparables were called a wrapper of a built-in, and it was the head-of-thread reply on two. Agent Safehouse: "This is just a wrapper around sandbox-exec." ([HN](https://news.ycombinator.com/item?id=47301342), 5 replies). Agent Safehouse: "But why use this over editing the CLI's settings file directly" ([HN](https://news.ycombinator.com/item?id=47304797), 4 replies). Apfel: "Looks like a nice wrapper around the APIs." ([HN](https://news.ycombinator.com/item?id=47627387)). context-mode drew the do-nothing version: "I think telling it to run those in a subagent should accomplish the same thing" ([HN](https://news.ycombinator.com/item?id=47204125)).
- **Does it apply to you?** Yes, directly. `PRODUCT.md` says 31 of 39 tools are "passed through unchanged", and the 8 additions "combine several official calls in Python" (e.g. `swift_classes` = `list_procedures` + parsing `_TtC` names). Agent Safehouse is the model to follow here: its author "admitted it is essentially a policy generator for sandbox-exec" (case file), and the thread still gave it 823 points.
- **Do before launch:** (1) Lead the README and post with the 8 additions, not with "39 tools". Say plainly in line one that it wraps the official server. (2) For each added tool, show what it saves: one before/after example, e.g. "`get_call_graph(addr, 'callers', 3)` = 1 call vs N `procedure_callers` round-trips" `[fill in: real numbers from one binary]`. (3) Say why these belong in a server and not in a prompt: they run deterministic parsing in Python, outside the model's context.
- **Prepared answer:** "Yes, it's a wrapper, deliberately. Hopper's official server gives you primitives; these 8 tools are the compositions I kept asking the model to do by hand. Doing them in Python means one tool call instead of dozens, and the mangled-name parsing is deterministic instead of being done by the LLM. On `[fill in: binary]` that was `[fill in: calls/tokens before vs after]`. If Hopper adds these upstream, great: I'd drop them."

### 2. "Why Hopper? Ghidra is free and cross-platform, and IDA/Binary Ninja already have MCP servers."
- **Seen on comparables:** platform support was the second-largest HN bucket (Agent Safehouse 22%, Apfel 18% of comments). Apfel: "Is this for Tahoe only? I'm still clutching onto Sequoia" ([HN](https://news.ycombinator.com/item?id=47626455)). Agent Safehouse: "So it's completely pointless / useless for MacOS or iOS development" ([HN](https://news.ycombinator.com/item?id=47301496)). The data names no RE alternatives. From general knowledge, not in the data, readers will cite: GhidraMCP, IDA Pro MCP servers, Binary Ninja's MCP integration, and radare2's MCP server.
- **Does it apply to you?** Yes. It requires Hopper 6+, "a commercial macOS app", and an XPC link, so it is "effectively macOS-only". `PRODUCT.md` notes the README "implies this but do[es] not state it as a platform list".
- **Do before launch:** Put a "Requirements / platforms" line at the top of the README: macOS only, Hopper 6+ (paid), Python 3.10+. Add a short "Why Hopper" paragraph: you target people who already use Hopper for Apple binaries, and the Swift/ObjC tools are the point. Don't claim you're better than Ghidra/IDA MCPs unless you've compared them.
- **Prepared answer:** "It's for people who already use Hopper, mostly for macOS/iOS binaries. If you're on Ghidra or IDA, use their MCP servers. The part I think is worth porting is the Swift/ObjC structure tools, and I'd welcome that. It's macOS-only because Hopper's official MCP server talks to Hopper over XPC."

### 3. "'No Python injection, no plugins' — that's just how Hopper's official server works. That's not your feature."
- **Seen on comparables:** headline claims that turned out to be trivially true or inherited were picked apart on 2 of 3 HN comparables. Apfel: "Cool tool but I don't get why these websites make idiotic claims > $0 cost No kidding." ([HN](https://news.ycombinator.com/item?id=47625508)). Agent Safehouse: "Agent CLIs already use sandbox-exec, and you can configure granular permissions." ([HN](https://news.ycombinator.com/item?id=47304797)).
- **Does it apply to you?** Yes. `PRODUCT.md` calls this "the main selling point", but it also says the official server connects over XPC and ships with Hopper 6. Anyone using the official server directly also needs no injection or plugins. The real comparison is with older community Hopper/Ghidra bridges that did inject scripts `[check: which projects you mean, if any]`.
- **Do before launch:** Rewrite the headline. Either drop "no injection" or credit it correctly: "Built on Hopper 6's official MCP server, so no script injection or plugins." Remove "beefed-up"/"enhanced" from the title.
- **Prepared answer:** "Fair. The no-injection part comes from Hopper's official server, and I should have worded it that way. What DisasmDeck adds is the 8 higher-level tools on top, in the same single server entry."

### 4. "Show me it working. Does the model even call your tools, and does it do better than the raw tools?"
- **Seen on comparables:** 3 of 5 drew it. GitNexus: "Looks cool but unless you can show it improving a model's performance on a benchmark like SWE-Bench-Lite, I'm not going to test it out." ([Reddit](https://www.reddit.com/comments/1r8j5y9/_/o65gefv/), 11 pts, top reply). context-mode: "I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132)). codebase-memory-mcp: "claude would never use it" ([Reddit](https://www.reddit.com/r/ClaudeAI/comments/1ve7gmy/comment/p1ex7lx/)).
- **Does it apply to you?** Yes. "No performance benchmarks are claimed." There is "No website, demo video, hosted docs or launch post text" (`PRODUCT.md`). With 39 tools exposed and 31 of them lower-level duplicates, the model may well pick `list_procedures` over `swift_classes` `[check: test this]`.
- **Do before launch:** Tonight, record one real session on a public binary (a stock macOS app or an open-source app; `[fill in: binary]`): the prompt, which tools the model called, and the output. Put it in the README as a transcript or GIF. Make sure the tool descriptions tell the model when to prefer the added tools over the pass-through ones.
- **Prepared answer:** "No benchmark, honestly. Here's an unedited session on `[fill in]` showing which tools got called. In my use the model reaches for `[fill in]` when `[fill in]`. If you see it ignoring the added tools, please post the prompt."

### 5. "39 tools in my context window, and `list_procedures` on a real binary dumps megabytes. Just use a CLI."
- **Seen on comparables:** context-mode's whole thread was about MCP output and tool-schema bloat. Its maker: "They install 5-6 servers and suddenly have 80 tools loaded by default." ([HN](https://news.ycombinator.com/item?id=47200338)). Also: "A lot of this token usage can be avoided by using CLI apps instead of MCPs." ([HN](https://news.ycombinator.com/item?id=47205866)). An r/ClaudeAI MCP thread had: "Token cost is the elephant in the room. MCP sends the full schema on every round-trip." ([Reddit](https://www.reddit.com/comments/1s0u2ms/_/od02l1h/)).
- **Does it apply to you?** Partly. 39 tool schemas are a lot to load. `swift_classes`, `analyze_swift_types` and `binary_overview` work over the full procedure/name lists, and `batch_decompile` returns up to 20 pseudo-code bodies at once. `PRODUCT.md` says nothing about output size, truncation or pagination `[check]`.
- **Do before launch:** Add an option to expose only the 8 added tools (or a chosen subset), if that's easy `[fill in: whether fastmcp setup allows it]`. Make sure the `pattern` filters and any limits are on by default for large binaries. State in the README what a call returns on a big binary.
- **Prepared answer:** "The 8 added tools exist partly to cut that: one `swift_classes(pattern)` call returns grouped class names instead of the model paging through `list_procedures`. `[fill in: typical output size on a large app]`. `[fill in: whether you can disable pass-through tools]`."

### 6. "You're feeding attacker-controlled strings from a malware sample straight into an agent that can rename and comment my database. Prompt injection?"
- **Seen on comparables:** privacy/security was the largest HN bucket across the HN comparables (14% on average: Agent Safehouse 51%, context-mode 13%, Apfel 8%). Agent Safehouse: "prompt injection doesn't care about your filesystem permissions. the malicious instruction comes from a file the agent is allowed to read." ([HN](https://news.ycombinator.com/item?id=47318542)). Also: "Prompt injection attacks are very much a thing." ([HN](https://news.ycombinator.com/item?id=47302014)).
- **Does it apply to you?** Yes, more than for most tools. Reverse engineers open hostile binaries. `list_strings`, `search_strings` and the decompiler output come from the binary, and the pass-through set includes write tools (`set_comment`, `set_address_name`, `set_addresses_names` batch rename). Code and strings also go to whatever LLM the client uses. `PRODUCT.md`: "The material says nothing more about data handling."
- **Do before launch:** Add a short "Security notes" section: the server itself sends nothing over the network `[check]`, the LLM client sees everything the tools return, and binary contents are untrusted input. If it's cheap, add a read-only mode that hides the 31 tools' write operations `[fill in: feasible?]`.
- **Prepared answer:** "Right: treat everything from the binary as untrusted input to the model. DisasmDeck makes no network calls itself `[check]`; what leaves your machine depends on your MCP client and model. Writes go through Hopper's own rename/comment tools, so `[fill in: how to undo — Hopper undo / don't save the .hop]`. For malware I'd use a local model or read-only mode `[fill in if it exists]`."

### 7. "Doesn't start: `python3` in Claude Desktop is 3.9 / can't find fastmcp / where is HopperMCPServer?"
- **Seen on comparables:** "tried it and it failed" was the top bucket on the HN+Reddit set (10% on average; 3+ comments on 4 of 5). Agent Safehouse's install path was attacked too: "Come on man, give me a tarball :)" ([HN](https://news.ycombinator.com/item?id=47303837), 3 replies). context-mode's day-one report is above (tools not triggering).
- **Does it apply to you?** Likely. The config is `"command": "python3"` with a placeholder path, plus a bare `pip install fastmcp` with no pinned version, requirements file or venv step in `PRODUCT.md`. From general knowledge, not in the data: GUI MCP clients often get a different PATH than your shell, and the `python3` shipped with Apple's Command Line Tools is older than 3.10. How DisasmDeck finds the `HopperMCPServer` binary isn't stated `[fill in]`.
- **Do before launch:** On a clean Mac account, follow the README exactly in Claude Desktop and Cursor. Use an absolute interpreter path in the example config (or a `uv`/venv-based command). Pin `fastmcp`. Document where it looks for `HopperMCPServer` and what error the user sees when Hopper isn't running or has no document open.
- **Prepared answer:** "Use the absolute path to a Python 3.10+ interpreter in the config. Claude Desktop doesn't use your shell's PATH. `python3 hopper_client.py` checks the Hopper link. If Hopper isn't running with an analysed document, you'll see `[fill in: error]`."

## Also likely to come up
1. "Why does listing ObjC classes need an LLM at all? class-dump/dsdump and `swift-demangle` do this deterministically." (premise; alternatives from general knowledge, not in the data. Prepare one line on how the tools feed the agent's later steps.)
2. "`_TtC` is only the ObjC-runtime name for Swift classes. What about structs, enums and protocols under `$s` mangling? Do you actually demangle?" (how it works. `PRODUCT.md` only names `_TtC` for `swift_classes`; `analyze_swift_types` says "every Swift mangled name" `[fill in: which prefixes, demangler used]`)
3. "LLMs are shaky at decompiled code. It'll confidently rename `sub_1000` to something wrong." Apfel thread: "Models also differ wildly in tasks like decompilation for reverse engineering." ([HN](https://news.ycombinator.com/item?id=47632368)) (weak spot of the model, not your code; prepare the undo answer)
4. "My agent batch-renamed 300 functions. Can I preview or undo that?" (what happens when it's wrong; `set_addresses_names` is passed through)
5. "Call graph depth 5 from a hub like `objc_msgSend` callers: how many nodes, are cycles deduped, what comes back when it hits the limit?" (how does it decide)
6. "Why are batch_decompile 20 and depth 5 hardcoded? Let me set them." (wish: a knob; `PRODUCT.md` gives the limits, not the reason `[fill in]`)
7. "Can it return ObjC methods, ivars and protocol conformances, not just class names?" (wish: next step in the job)
8. "Export the call graph as DOT/JSON so I can look at it myself." (wish: hand the result back to the human)
9. "Why Python + fastmcp in front of a native server? Why not contribute these upstream to Hopper?" (why this component)
10. "Hopper's developer will just add these in 6.x and this is dead." (not new / platform feature; answer: fine, they're 8 small tools)
11. "Anonymous account shipping a tool that touches my RE workspace. Who are you?" (makers; rare on comparables, but your doc calls you anonymous and this is a security-adjacent tool. Say a line about yourself in the first comment)
12. "README/post reads AI-written; 'beefed-up', 'enhanced'." Apfel: "I feel like shit after being slopped on by a landing page" ([HN](https://news.ycombinator.com/item?id=47627387)) (the post; write it yourself, plainly)
13. "So I need a paid Hopper licence plus a Claude/Cursor subscription to try a free tool?" (the sums; don't quote Hopper's price, just say it's required)
14. "Is this affiliated with or endorsed by Hopper's developer?" (trust; state "independent, not affiliated" in the README `[check]`)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill, "trying it tonight" | codebase-memory-mcp: "I'm trying this out with opencode & vibe against Step 3.5 Flash running locally" ([Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)) | Yes |
| Being a competent wrapper with sensible presets (the defenders' answer to objection 1) | Agent Safehouse: "It's nice that there are a ton of presets that have been thought out" and "I like that it's just a shell script." ([HN](https://news.ycombinator.com/item?id=47301342)) | Yes: 8 thin, readable compositions |
| Local, nothing in the cloud | Apfel: "I like the approach of running everything locally." ([HN](https://news.ycombinator.com/item?id=47625979)) | Partly: the server is local, but the LLM client may not be |
| Free and open source | codebase-memory-mcp's case lists "Free and open source" among its why-tags; Agent Safehouse likewise | Yes: MIT |
| The idea: an agent driving a disassembler | get-shit-done thread: "I provided it tools like Ghidra and x64dbg and pywinauto." ([HN](https://news.ycombinator.com/item?id=47436699)) shows people already wire RE tools to agents | Yes |
| Works when tried / "this is so amazing" | codebase-memory-mcp: "This is so amazing." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9lt091/)) | Partly: only if objection 7 is fixed tonight |
| Quick setup | Apfel's case credits its one-command install | Partly: one pip install plus one config entry |
| Swift class hierarchy from mangled names | Inferred from your product: the feature most specific to Apple-platform RE | Yes |
| Call graph and xrefs-by-name in one call | Inferred from your product; codebase-memory-mcp and GitNexus were praised for structural views | Yes |
| Maker answering candidly in the thread | Agent Safehouse's case: "Was candid about the technical nature, avoiding being 'exposed' in the comments" | Yes, if you do it |

## Launch route
- **How the closest comparables spread:**
  - Apfel: posted directly as "Show HN: Apfel – The free AI already on your Mac" and ignited on HN the same day (743 pts, 157 comments, [HN](https://news.ycombinator.com/item?id=47624645)). The maker volunteered the limits (4K context, guardrails) in the comments.
  - context-mode: "Show HN: Context Mode – 315 KB of MCP output becomes 5.4 KB in Claude Code" got 84 pts ([HN](https://news.ycombinator.com/item?id=47148025)). Three days later an architecture write-up got 570 pts ([HN](https://news.ycombinator.com/item?id=47193064)).
  - Agent Safehouse: someone else submitted it 27 days after the repo went up (823 pts, [HN](https://news.ycombinator.com/item?id=47301085)).
  - codebase-memory-mcp: Reddit first; r/ClaudeAI with a concrete number reached 307 pts.
  - Pattern: all of them were solo makers on HN, and every successful title carried one concrete, checkable thing.
- **Recommended order:** Show HN tomorrow as planned. Post it yourself and stay in the thread for the first few hours. If it stalls, context-mode's second shot is the model: a short write-up on *how* the Swift/ObjC reconstruction works, posted a few days later. Then the RE communities (r/ReverseEngineering, r/iOSProgramming; from general knowledge, not in the data), one post each, written for that audience. If you have no audience on X, skip it at first.
- **Title options:** use a concrete verb and say what it is built on, with no "enhanced" or "beefed-up":
  - "Show HN: DisasmDeck – Swift/ObjC class maps and call graphs on top of Hopper's MCP server"
  - "Show HN: DisasmDeck – 8 reverse-engineering tools layered on Hopper 6's official MCP server"
- **First comment (write it yourself):** who you are (one line, even pseudonymous); that it wraps Hopper's official server and what the 8 tools add; macOS + Hopper 6 only; the limits (20 procedures, depth 5) and why; that the server itself makes no network calls `[check]` and that binary content is untrusted input to your LLM; a link to the example session.

## Pre-launch checklist
- [ ] Rewrite the headline: credit "no injection/no plugins" to Hopper's official server, and drop "beefed-up/enhanced".
- [ ] Put "wraps Hopper 6's official MCP server" and "independent, not affiliated with Hopper's developer" `[check]` in the README's first lines (credit to what it builds on).
- [ ] Add a platform line: macOS only, Hopper 6+ (paid), Python 3.10+.
- [ ] Record one unedited session on a public binary and add it to the README (transcript or GIF).
- [ ] Give one before/after number for at least one added tool (calls or tokens) `[fill in]`.
- [ ] Test the quickstart end to end on a clean macOS account in Claude Desktop and Cursor: absolute Python path in the example config, pinned `fastmcp`, documented `HopperMCPServer` location, and a clear error when Hopper or the document is missing.
- [ ] Add a "Security notes" section: no network calls from the server `[check]`, binary contents are untrusted model input, write tools are exposed, and how to undo them.
- [ ] Check tool descriptions so the model prefers the 8 added tools where they apply. Consider an option to hide the pass-through tools.
- [ ] Prepare answers for "Why Hopper and not Ghidra/IDA", "_TtC vs $s mangling" and "why the 20/5 limits".
- [ ] Re-read the post and README for AI-sounding phrasing; write the replies yourself.

Happy to draft the Show HN text and first comment, or go deeper on any of these objections.
