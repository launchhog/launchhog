# Launch review

**Product:** DisasmDeck MCP (wrapper around Hopper Disassembler's official MCP server)

## In one paragraph
DisasmDeck MCP is a free, MIT-licensed Python server. It sits between an MCP client (Claude Desktop, Cursor) and Hopper 6's official `HopperMCPServer`. It passes Hopper's 31 tools through and adds 8 composite tools for Apple-platform reverse engineering: a binary overview, Swift and Objective-C class listings, batch decompilation, recursive call graphs and xrefs by name. It is for macOS reverse engineers who already own Hopper and want an LLM to drive it. The verdict for HN: the audience is small but real, and people will like the local-only, no-plugin, no-key setup. The first attack will be "this is a thin wrapper". Every added tool is built from official calls an agent can already make. The headline selling point, "no Python injection, no plugins", is also true of Hopper's own server, so it does not set DisasmDeck apart. The thread will be won or lost on showing that the 8 tools do something the official server alone does badly: better Swift output, fewer round trips, smaller context. Right now nothing in the launch material shows that.

## What I read
- **Your project:** `PRODUCT.md` only. That covers the features, architecture, setup, claims, limitations and what is ready for launch. I did not see the README, the code or the tests, so anything about how the code behaves is inferred from the doc.
- **Comparable products, from my own knowledge (no web access, so this may be out of date):** GhidraMCP and similar Ghidra bridges; IDA Pro MCP servers (e.g. the widely used community `ida-pro-mcp`); Binary Ninja MCP plugins; earlier community Hopper MCP bridges that ran through Hopper's Python scripting; and Hopper 6's own MCP server. I can't confirm what Hopper's official server added most recently, how many stars or users the rivals have, or whether someone has already published a similar Hopper wrapper. I have no dataset of HN comments. The objections below are reasoned predictions, not quotes.

## The product itself
- **Who it is for, and what they do today:** macOS/iOS reverse engineers with a Hopper 6 licence who want an AI agent to explore a binary. Today they wire Hopper's official MCP server straight into their client and let the agent chain `list_procedures`, `procedure_pseudo_code`, `procedure_callers` and so on. Others use IDA or Ghidra with an MCP bridge, or run `swift-demangle`, `class-dump`/`dsdump` and `nm` by hand.
- **Is the need real?** Mixed. LLM-assisted RE is clearly an active interest; MCP bridges for Ghidra and IDA drew attention when they launched. But the specific need here, "Hopper's official MCP, plus a few higher-level tools", is narrow. Hopper's users are a minority of reverse engineers. Many power users will say an agent can already compose these calls itself. The need is strongest for Swift-heavy iOS/macOS work. That is where you should aim the pitch.
- **Already out there:**
  - *Hopper's official MCP server:* ahead of you on zero extra install, vendor support and no Python dependency. Behind you on composite tools such as Swift/ObjC structure, batch decompile and call graph.
  - *IDA Pro MCP servers:* ahead on decompiler quality, a large existing user base and a richer tool set. Behind on price (IDA is far more expensive) and they need a plugin installed.
  - *GhidraMCP-style bridges:* ahead on price (Ghidra is free), cross-platform support and community size. Behind on Hopper's native feel on macOS, and they need a plugin/extension.
  - *Manual CLI tools (`swift-demangle`, `class-dump`/`dsdump`, `otool`):* ahead on correct, complete Swift/ObjC metadata parsing. Behind on agent integration.
- **What gets products like this picked up:**
  - A concrete demo where the agent finds something real in a real binary: **missing**.
  - Simple install (one `uvx`/`pipx` line, no cloning): **partly** (clone plus `pip install` plus an absolute path in the config).
  - Clear value over the default tool: **partly** (the tools are listed, but the value is never shown).
  - Trust: local-only, open source, MIT: **have**.
  - Targeting a pain the bigger tools skip (Swift-heavy Apple binaries): **partly**. The pitch says so, but the method (parsing `_TtC` names) is shallow.
- **What would stop a willing user:** a Hopper 6 licence (a commercial app; the doc doesn't say what it costs); macOS only; Python 3.10+, which macOS's stock `python3` from the Xcode Command Line Tools is older than; MCP clients launching a `python3` that can't see where `fastmcp` was pip-installed; worry about sending decompiled proprietary code to a cloud LLM.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No proof the 8 tools beat the official server alone | Launch material has no demo, transcript or comparison; "No performance benchmarks are claimed" | Blocks adoption | Record one before/after session on a public Swift app: tool calls, tokens, findings, with and without DisasmDeck (2–3 h) (Obj. 1) |
| ★ Swift support rests on parsing `_TtC` names only | "rebuilds the Swift class hierarchy from mangled `_TtC` names"; "parsing the mangled names" | Hurts | Also handle `$s`/`_$s` symbols, or shell out to `swift demangle` when available; state plainly what is and isn't covered (2 h to document, longer to fix) (Obj. 3) |
| ★ Install is fragile on a stock Mac | Requires Python 3.10+; `pip install fastmcp` plus `"command": "python3"` with an absolute path | Blocks adoption | Ship a `pyproject.toml` with an entry point and pinned `fastmcp`, so it runs via `uvx`/`pipx`; config uses the full interpreter path; say that stock macOS Python is too old (1–2 h) (Obj. 5) |
| Large outputs can blow the context window | `batch_decompile` up to 20 procedures; `get_call_graph` up to depth 5 | Hurts | Add size caps/truncation, return a summary first, document token cost (1–2 h) (Obj. 4) |
| Data flow and write tools not addressed | Doc: "says nothing more about data handling"; pass-through includes `set_address_name`, `set_comment` etc. | Hurts | One README paragraph on what leaves the machine (it depends on the client); an optional read-only mode (1 h) (Obj. 6) |
| Platform and dependency facts implied, not stated | "README's requirements imply this but do not state it as a platform list"; Hopper cost not mentioned | Cosmetic | State "macOS only, Hopper 6+ (commercial, paid licence)" at the top (10 min) (Obj. 7) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "Isn't this just a thin wrapper? The agent can already call `list_procedures` and parse the names itself."
- **How likely:** Very likely. The doc says outright that the added tools "combine several official calls in Python", and HN always asks what a wrapper adds.
- **Why I expect it:** A Show HN for a proxy around a vendor's server is first judged on whether it is a product or a script. The thin-wrapper complaint is one of the most common pushbacks on MCP launches. The words "enhanced" and "beefed-up" invite it.
- **Does it apply to you?** Partly. The composites may save many round trips and tokens, especially `batch_decompile`, `get_call_graph` and `analyze_swift_types`. But you never show this.
- **Do before launch:** Put a short comparison in the README and the first comment. Pick one task, e.g. "map the class structure and find the networking code in app X". Run it with the official server alone, then with DisasmDeck. Report tool calls, wall time, rough tokens and whether the agent got there. If you can't do it tonight, use this **prepared answer:** "Yes, every added tool is built from official calls. It's a wrapper on purpose. The point is that the agent makes one call instead of dozens, and gets structured Swift/ObjC output instead of having to parse thousands of mangled names in its context window. If the official server ships these, I'll happily retire them."

### 2. "Why not just use Ghidra / IDA with their MCP bridges? Hopper is paid and Mac-only."
- **How likely:** Very likely. Ghidra-vs-IDA-vs-Hopper comes up in nearly every RE thread on HN, and Ghidra MCP bridges are well known.
- **Why I expect it:** Readers who don't use Hopper will question the premise rather than the tool.
- **Does it apply to you?** Partly. The target user has already chosen Hopper. But the doc never says why someone would pick Hopper + DisasmDeck for Apple binaries.
- **Prepared answer:** "This is for people who already use Hopper. It's popular on macOS for being fast and native, and it's reasonably priced next to IDA. If you're on Ghidra or IDA, there are good MCP bridges for those, and you should use them. What I focused on is Swift/ObjC-heavy Apple binaries, where a one-call class overview saves the most agent time."

### 3. "Parsing `_TtC` names isn't Swift support. Modern Swift symbols use `$s` mangling, and what about structs, enums, protocols, generics?"
- **How likely:** Likely. Swift RE people know the mangling schemes well, and "rebuilds the Swift class hierarchy" is a strong claim.
- **Why I expect it:** `_TtC`-style names mostly cover classes visible to the Objective-C runtime and older mangling. Current Swift symbol names use the `$s` prefix, and much type information lives in Swift metadata sections rather than labels. Also, a "hierarchy" (superclass links) can't be fully rebuilt from names alone.
- **Does it apply to you?** Yes, as far as the doc shows. `swift_classes` parses `_TtC` names from `list_procedures`. It doesn't say whether `analyze_swift_types` handles `$s` symbols.
- **Do before launch:** Test on a recent Swift-only binary (built with a current Xcode) and see what comes back. Either add `$s` handling or call `swift demangle` if it's installed. In the README, say "class names grouped by module (not full inheritance)" if that's what it really returns. Don't overclaim "hierarchy".

### 4. "Decompiling 20 functions in one call will blow up the context window. Depth-5 call graphs explode."
- **How likely:** Likely. People who have used IDA/Ghidra MCPs have run into context-window limits.
- **Why I expect it:** A call graph at depth 5 grows exponentially with fan-out, and 20 pseudo-code bodies can be tens of thousands of tokens.
- **Does it apply to you?** Yes. The caps are on count and depth, not on output size.
- **Do before launch:** Add an output size limit or truncation flag, deduplicate nodes in the call graph, and return names/addresses before bodies. Document the typical token size. If there's no time, **prepared answer:** "Fair. The caps are on count and depth for now. Ask for depth 2 and fewer functions in practice. Output-size limits are the next thing I'm adding."

### 5. "Install didn't work: `python3` on my Mac is 3.9 / Claude Desktop can't find `fastmcp`. Why isn't this on PyPI / `uvx`?"
- **How likely:** Likely. This is the most common practical issue with Python MCP servers launched from desktop clients, and the first people to try it will post it.
- **Why I expect it:** The config uses a bare `python3` and an absolute path. Desktop clients start with a minimal PATH, so they often pick the system interpreter, not the one where the user ran `pip install fastmcp`. The Command Line Tools Python is older than 3.10.
- **Does it apply to you?** Yes. Setup is a clone, an unpinned `pip install fastmcp` and a hand-edited path.
- **Do before launch:** Add `pyproject.toml` with a console script and a pinned `fastmcp` version. Give a `uvx --from git+https://… disasmdeck` (or `pipx`) config snippet. Tell users to put the full interpreter path in `command`. Say plainly that the stock macOS Python is too old. Test on a clean Mac user account. Also say how DisasmDeck finds `HopperMCPServer` and what happens if it's not at the expected path (error message, override env var).

### 6. "So my decompiled code goes to Anthropic/OpenAI? And the agent can rename things in my database. What about prompt injection from strings in a malware sample?"
- **How likely:** Likely. Security researchers will raise data handling and agent safety, especially for NDA'd or client binaries and malware.
- **Why I expect it:** RE clients often forbid sending code to third parties. Strings inside a hostile binary are attacker-controlled text that gets into the model's context. The pass-through includes write tools (`set_address_name`, `set_addresses_names`, `set_comment`).
- **Does it apply to you?** Partly. DisasmDeck itself is local. But the doc says nothing about data handling and has no read-only option.
- **Do before launch:** Add a short README section: "DisasmDeck sends nothing anywhere. Your MCP client sends tool output to whatever model it uses. For sensitive binaries, use a local model." Add an env var or flag that hides write tools. Mention that `list_strings` output is untrusted input.

### 7. "Mac only and needs a paid Hopper licence, so say so up front."
- **How likely:** Possible. It's mostly an irritation rather than a deep objection, but people dislike finding out late.
- **Why I expect it:** The doc says the platform limit is only "implied", and Hopper's cost isn't mentioned.
- **Does it apply to you?** Yes.
- **Do before launch:** First line of the README and the post: "macOS only. Needs Hopper Disassembler 6+ (commercial)."

### 8. "Who wrote this, and does it break when Hopper updates its MCP server?"
- **How likely:** Possible. The author is anonymous, and the tool depends entirely on a vendor binary and its tool schemas.
- **Why I expect it:** People ask about maintenance and pinning whenever a tool depends on another vendor's interface. Anonymity makes it harder to trust a tool that reads sensitive binaries.
- **Does it apply to you?** Partly. It's MIT and the source is open, which helps. The doc doesn't say whether pass-through tools are discovered at runtime or hardcoded, or which Hopper versions were tested.
- **Do before launch:** State the tested Hopper version(s). Say whether pass-through tools are discovered dynamically, which is better because new official tools appear automatically. Make sure the pytest suite runs without Hopper (mocked), so contributors can check changes.

## Also likely to come up
- "Will you add Binary Ninja / IDA / Ghidra backends?" (feature request; say no, or "maybe", plainly).
- "Does it work with Claude Code, Zed, VS Code or other MCP clients?" List the ones you've actually tested.
- "Can it handle several open documents?" (`set_current_document` exists; say how the composites behave across documents).
- "How does `get_objc_classes` compare with `class-dump`? Does it list methods and ivars, or only names?"
- "Why does `find_xrefs_to_name` need to exist? What if the name is ambiguous or there are multiple matches?"
- "Can I use it with a local model (Ollama, LM Studio)?" Yes, if the client supports MCP. Say so.
- "Did an LLM write this?" Expect this for any 2025–26 MCP launch; answer plainly.
- "Any real-world finding?" Requests for a war story: a bug, a hidden endpoint, a license check located.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| No plugin, no injection, no Hopper modification | RE users dislike tooling that changes the analysis environment | Yes, though the official server has this too, so don't make it the headline |
| Fully local, no account or API key for the server | Trust and privacy matter in RE work | Yes. Say it more clearly |
| Small and readable, MIT | Easy to audit a tool that touches sensitive binaries | Yes |
| Swift/ObjC focus for Apple binaries | Apple-platform RE is underserved by generic MCP bridges | Partly. Depends on how deep the Swift parsing really goes (Obj. 3) |
| Clear architecture diagram, full tool tables | HN likes documentation that explains the plumbing | Yes, in the README |
| A compelling demo | Turns curiosity into installs | No |

## Launch route
- **How products like this usually spread:** RE MCP bridges spread mostly through GitHub (stars, "awesome-mcp" lists), X/Mastodon posts from RE practitioners, and r/ReverseEngineering. A strong demo GIF or a short "the agent found X" write-up tends to be what travels. HN is a good fit if the post shows a concrete result. A bare tool list usually sinks there.
- **Recommended order:**
  1. Tonight: fix install (see checklist), add a demo transcript/GIF, and write the data-handling and platform lines.
  2. Show HN tomorrow, with a working link and a substantial first comment.
  3. Same day or the day after: r/ReverseEngineering and an MCP server list or directory PR, linking the demo.
  4. Consider telling Hopper's developer. A mention from the vendor would reach exactly the right users, and it heads off any confusion about it being official.
- **First post title options:**
  - "Show HN: DisasmDeck – Swift/ObjC reverse-engineering tools for Hopper's MCP server"
  - "Show HN: An MCP server that gives AI agents higher-level tools for Hopper Disassembler"
  - "Show HN: DisasmDeck – one-call class maps and call graphs for LLM-driven Hopper"
  - Avoid "beefed-up" and "enhanced". They invite objection 1.
- **What the first comment should say:** Why you built it: what was slow or token-hungry with the official server alone. One concrete before/after example. That it wraps Hopper 6's official `HopperMCPServer` and is not affiliated with Hopper's developer. Requirements up front: macOS, Hopper 6+ (commercial), Python 3.10+. That it's all local, and that your MCP client decides where tool output goes. Known limits: Swift parsing scope, batch/depth caps, no output-size cap yet. What feedback you want.

## Pre-launch checklist
- [ ] Demo: one recorded session or transcript on a public binary, before/after vs. the official server alone (Obj. 1).
- [ ] Test `swift_classes` / `analyze_swift_types` on a current-Xcode Swift binary; handle or document `$s` symbols; drop "hierarchy" if inheritance isn't reconstructed (Obj. 3).
- [ ] Packaging: `pyproject.toml`, pinned `fastmcp`, `uvx`/`pipx` config snippet, full-interpreter-path note, "stock macOS Python is too old" note (Obj. 5).
- [ ] Clear error when `HopperMCPServer` isn't found, when Hopper isn't running, or when no document is open. Document the path override.
- [ ] Output-size cap or truncation for `batch_decompile` and `get_call_graph` (Obj. 4).
- [ ] README paragraph: what leaves the machine (nothing from DisasmDeck; depends on the client). Note that binary strings are untrusted input. Optional read-only mode (Obj. 6).
- [ ] Top of README: "macOS only, Hopper Disassembler 6+ (commercial, paid licence)" (Obj. 7).
- [ ] Tested Hopper versions and MCP clients listed. Say whether pass-through tools are discovered dynamically or hardcoded (Obj. 8).
- [ ] Credit and disclaimer: built on Hopper's official `HopperMCPServer` and `fastmcp`. Not affiliated with or endorsed by Hopper's developer.
- [ ] Tests run without a live Hopper (mocked), so `pytest` passes for anyone cloning.
- [ ] Demo, links and quickstart tested end to end on a clean macOS user account: clone, install, config, first tool call.
