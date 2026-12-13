# Launch review

## In one paragraph
Hearthline is a single Swift binary that exposes Apple's built-in on-device model (the FoundationModels `SystemLanguageModel`) as a UNIX CLI, an interactive chat and an OpenAI-compatible server on `localhost:11434`. It is free, MIT-licensed, made by one developer, and aimed at Apple Silicon users who live in the terminal. **What will land:** "it is already on your Mac, nothing to download, nothing leaves the machine", Homebrew install, and a clean pipe-friendly CLI. **The weakest part for a first-time user is not Hearthline's code. It is the model underneath, and how far the pitch oversells it.** The pitch's own showcase tasks (review a `git diff`, compare two files, extract CSV rows, "drop-in OpenAI replacement – change one URL, keep your code") are exactly the ones that run into a ~3B model, a shared 4,096-token window and Apple's guardrails. On top of that, a large share of readers can't run it at all (macOS 26 + Apple Silicon + Apple Intelligence switched on). On a Show HN, expect a sceptical, technical thread (HN runs about 21% positive and 15% negative in the dataset's tone benchmark). The head of the thread will be people posting what the model got wrong, refused or could not fit, plus "why not just Ollama/llama.cpp with Qwen". Apple's model was already called "a disappointment" and "super limited" in an HN thread in March 2026.

## The weakest part for a first-time user, and how it will show up at launch
A first-time user's path, from `PRODUCT.md`:
1. **Gate.** It needs macOS 26+, Apple Silicon and Apple Intelligence enabled. Anyone on Linux, Windows, an Intel Mac or macOS 15 stops here. People who never turned Apple Intelligence on get exit code 5 ("model unavailable"). The site's "Two commands. Ten seconds." line does not mention this step. `[check: does enabling Apple Intelligence trigger a model download, how large is it, and how long does it take? If so, "ten seconds" is false for those users]`.
2. **First real prompt.** Users copy the README examples: `git diff HEAD~1 | hearthline -f CONVENTIONS.md "Review this diff…"`, "compare two files", "extract rows from a CSV". The window is 4,096 tokens for input and output combined, and the default output reserve is 512. So about 3,500 tokens of input (~2,600 English words by your own ratio) must hold the diff, the conventions file and the prompt. A real diff plus a style guide overflows. The user gets exit code 4, or a trimmed or poor answer `[check: in single-prompt mode, does overflow always error with code 4, or is input truncated silently?]`.
3. **Quality.** When it fits, the user is judging a ~3B model at ~3.5 bpw. The one commenter in the data who placed it said "on par with Qwen-3-4B". Shell commands from `cmd`, code review and tool calls are where small models fail visibly.
4. **Refusals.** Apple's guardrails block some benign prompts (your Known limitations say so). `--permissive` only relaxes them "somewhat".
5. **Server mode.** "Change one URL, keep your code" breaks for any client that sends `stop`, penalties, `n>1`, embeddings or images (400/501), and for any agent whose system prompt plus tool schemas does not fit in 4k. `[check: in general knowledge, many OpenAI client libraries and frameworks send `stop` by default; test the three most popular before claiming drop-in]`. Port 11434 is also Ollama's default port (from general knowledge, not in the data). Anyone who already runs Ollama either fails to bind or, worse, has their existing client quietly talk to a different model.

**How it shows up at launch (inference from the comparables below):** the most-replied comments will be screenshots and pastes: "it refused X", "it told me `cmd` was `rm …`", "exit 4 on a 200-line diff", "my LangChain app gets 400 on `stop`", "`--serve` collides with Ollama". The thread will read the gap between the pitch ("sets it free", "drop-in") and those results as overselling. That framing, more than any single bug, is what will dominate. The fix is mostly copy and defaults, not code: lead with the limits, pick launch examples that fit in 4k, handle overflow gracefully, and change the default port.

## What I read
- Your project: `PRODUCT.md` (the only file. There is no code, README, site or examples doc to check, so every fact about the product below comes from that document).
- Comparable breakouts (no product in the dataset wraps Apple's model; these are its nearest neighbours):
  - **Ollama**: local OpenAI-compatible server on Apple Silicon. Its March 2026 HN thread is also the only place the data discusses Apple's Foundation Model, including a near-identical `cmd` shell function built on another Apple-model CLI.
  - **oMLX**: solo-made Apple Silicon inference server.
  - **llmfit**: solo-made CLI for "what runs on my machine".
  - **Sweep next-edit 1.5B**: small local model, Show HN.
  - **Bonsai (PrismML)**: tiny quantised LLM, Show HN; quality and guardrail reactions.
  - **rtk**: single-binary dev CLI on HN and Reddit; name collision.
- Volume: the checklist scanned 804 HN and Reddit replies across these six. I also read about 150 further comments through targeted searches (Apple model, guardrails, context size, small-model quality, shell-command demo, exposed servers).
- Data limits: there is no direct comparable, and only about 8 comments in the whole corpus mention Apple's on-device model. Most comparables are funded startups (Ollama, Sweep, PrismML); oMLX and llmfit are the solo ones. Every product in the data succeeded. Comments run to December 2026, and opinions on which small model is "good enough" move fast.

## Likely objections, most likely first

### 1. "Apple's model is too weak to be worth a front door. I tried it, it was a disappointment."
- **Seen on comparables:** 4 of 6. In the Ollama HN thread about Apple's model: "when I tried it, it was such a disappointment." ([HN](https://news.ycombinator.com/item?id=47584603)). Also there, from the person sharing an Apple-model shell tool: "maybe one day they get their local models .... more powerful, "less afraid" and way more context window." ([HN](https://news.ycombinator.com/item?id=47584896)). Small-model quality was the main worry on Sweep ("I haven't been blown away by the quality of its suggestions unfortunately. Which I guess is expected from a 1.5B model." [HN](https://news.ycombinator.com/item?id=46720568)) and on Bonsai ("It couldn't produce working code in my tests" [Reddit](https://www.reddit.com/comments/1s9zumi/_/ods82fb/)).
- **Does it apply to you?** Yes. `PRODUCT.md` → How it works: ~3B parameters, ~3.5 bpw, one fixed model. Your examples include code review, test generation and shell commands, which are tasks where a 3B model shows its limits.
- **Do before launch:** Rewrite the headline examples around what a 3B model does well: summarise, rewrite, translate, classify, extract into JSON, short shell commands. Drop "review this diff against our conventions" from the hero. Put 3–5 of your 50 unedited outputs on the landing page, including one where it fails, and link the rest.
- **Prepared answer:** "Agreed, it's a ~3B model. It won't replace a frontier model or a 30B local one. Hearthline is for the small jobs where 'already installed, zero download, nothing leaves the machine' matters more than raw quality: summarising, rewriting, extracting JSON, one-line commands. The 50 unedited outputs, failures included, are at [fill in: link]."

### 2. "4,096 tokens including output? My diff doesn't even fit."
- **Seen on comparables:** 3 of 6 raised context size. "way more context window" (same Apple-model comment, [HN](https://news.ycombinator.com/item?id=47584896)); Bonsai: "curious how it handles longer context tho." ([Reddit](https://www.reddit.com/comments/1s9zumi/_/ods8oz5/)); oMLX: "I wonder how it looks like when it has >128k tokents filled in." ([Reddit](https://www.reddit.com/comments/1rrvyyh/_/oa3lvn0/)).
- **Does it apply to you?** Yes, sharply. The window is 4,096 combined (`PRODUCT.md` Known limitations), with a 512 output reserve by default, and your own Features list leads with `git diff | hearthline -f CONVENTIONS.md` and "compare two files". This is the first thing a curious user will try and the first thing to fail.
- **Do before launch:** (a) Before calling the model, count tokens (you already have real token counting) and fail fast with a message like "input is 5,210 tokens; the limit is ~3,580; try `--max-tokens` / split the file". (b) Consider a `--chunk` or map-reduce mode for single-prompt input, since `summarize` already exists for chat. (c) Put "~3,000 words in and out" next to the install command, not only under limitations.
- **Prepared answer:** "Yes, Apple's model has a 4,096-token window shared by input and output, so that's about 3,500 tokens of input at the default reserve. Hearthline counts tokens before sending and tells you when you're over (exit code 4). For long input, [fill in: chunking option, or 'split it first']."

### 3. "Why not just use Ollama / llama.cpp / LM Studio with Qwen? Bigger context, better model, same OpenAI API."
- **Seen on comparables:** 6 of 6 drew "why not X" (10.4% of replies on average). "Why are people still using Ollama? Serious. Lemonade or even llama.cpp are much better optimised and arguably just as easy to use." ([HN](https://news.ycombinator.com/item?id=47584020)); on Bonsai: "So if Qwen 3.5 2b manages to beat Bonsai at the same size... the benefit might not really be there." ([Reddit](https://www.reddit.com/comments/1s9zumi/_/odsvr6r/)). On Apple's model specifically: "AFAIK it's on par with Qwen-3-4B" ([HN](https://news.ycombinator.com/item?id=47593375)).
- **Does it apply to you?** Yes. Hearthline exposes the same OpenAI-style endpoint that Ollama, LM Studio and llama.cpp's server already offer, and it even uses Ollama's port.
- **Do before launch:** Add a short "Hearthline vs Ollama/LM Studio" table to the README: download size 0, RAM taken from your machine `[fill in: measured]`, first-run time, context, quality class. Be honest that they win on model choice and context.
- **Prepared answer:** "If you already run Ollama with Qwen, keep it: you get bigger models and longer context. Hearthline's case is zero download and zero extra RAM for a model you already have, on any Mac running Tahoe with Apple Intelligence. The same commenter said it: 'you don't need to download it, which is huge for user onboarding.'"

### 4. "macOS 26 only? Apple Intelligence on? Doesn't run on my machine."
- **Seen on comparables:** platform support was the biggest bucket: 20.2% of replies on average, 3+ comments on 6 of 6. Apple-model specific: "I've been shipping features wrapped in #available(iOS 26, *) and the fallback UX is basically a different product." ([HN](https://news.ycombinator.com/item?id=47589820)); Ollama: "What would be the non Mac computer to run these models locally at the same performance profile?" ([HN](https://news.ycombinator.com/item?id=47584188)).
- **Does it apply to you?** Yes, harder than for any comparable: one OS version, one chip family, plus a system setting. `PRODUCT.md` Getting started.
- **Do before launch:** Put "Requires: Apple Silicon, macOS 26+, Apple Intelligence on" in the Show HN title or first line and above the install command. Make exit code 5 print the exact cause (OS too old / not Apple Silicon / Apple Intelligence off / model still downloading / region or language not supported) and the Settings path to fix it `[check: which of these causes FoundationModels can tell apart]`. Retire "Two commands. Ten seconds." or qualify it.
- **Prepared answer:** "Yes, it's Apple Silicon + macOS 26 + Apple Intelligence only, because it uses the model Apple ships with the OS. No Linux, no Intel, no older macOS, and that won't change. If you're not on that set-up, Ollama or llama.cpp is the right tool."

### 5. "It refused a completely harmless prompt."
- **Seen on comparables:** 3 of 6 threads raised refusals or guardrails. Apple's model: "less afraid" ([HN](https://news.ycombinator.com/item?id=47584896)); Bonsai: "Despite the model's strict moral guardrails" ([Reddit](https://www.reddit.com/comments/1s9zumi/_/odtm6z7/)); Ollama thread on a local Qwen: "it did trip all over itself to avoid telling me what happened on Tiananmen Square in 1989." ([HN](https://news.ycombinator.com/item?id=47583593)).
- **Does it apply to you?** Yes. Known limitations: "Apple's guardrails may block benign prompts (false positives exist)". Exit code 3 exists for it.
- **Do before launch:** Make exit 3 say it was Apple's guardrail, not a Hearthline error, and suggest `--permissive`. Document 3–4 benign prompts known to trip it, and which ones `--permissive` fixes `[fill in]`.
- **Prepared answer:** "Those refusals come from Apple's guardrail layer, which Hearthline can't remove. It returns exit code 3 so scripts can tell a block from an error, and `--permissive` switches to Apple's looser setting, which fixes [fill in: examples] but not all."

### 6. "This already exists. Someone posted the same `cmd` function on HN in March."
- **Seen on comparables:** one close thread, clearly exposed. In the Ollama HN thread a commenter shared a `cmd(){ … -q -s 'Output only a shell command.' … }` function built on another CLI for Apple's model, with `-x` (run after "Run? [y/N]") and `-c` (pbcopy). It was framed as "without calling home or downloading extra local models" ([HN](https://news.ycombinator.com/item?id=47584896)). The tool's name is redacted in the data. Separately, a project called apfel does this (from general knowledge, not in the data; `[check]`).
- **Does it apply to you?** Yes. Your `demo/cmd` has the same flags (`-x` executes after confirmation, `-c` copies) and is "offered as a one-line shell function to paste into `.zshrc`". `PRODUCT.md` credits no prior project.
- **Do before launch:** If that earlier tool is yours, say so in the post ("I showed an early version in an HN comment in March"). If it is not, credit it in the README and state in one line what Hearthline adds (`[fill in: e.g. server mode, tool calling, context strategies]`).
- **Prepared answer:** "[fill in: either 'that was me, this is the grown-up version', or 'yes, <project> did the CLI first; Hearthline adds X and Y']."

### 7. "The demos are things `ls`/`lsof`/`git log` already do, and `cmd -x` evals whatever a 3B model says."
- **Seen on comparables:** the same thread, replying to that `cmd` function: "But it's gotta be just a joke right? Which is why all the examples are just classic things you do with bash/unix utilities?" ([HN](https://news.ycombinator.com/item?id=47587442)) and "So it's a random shell command generator (maybe)." ([HN](https://news.ycombinator.com/item?id=47587026)).
- **Does it apply to you?** Yes. `demo/` includes `cmd -x`, `port` ("what's using this port"), `gitsum` and `oneliner`. All of these have one-line deterministic answers.
- **Do before launch:** Lead the demo gallery with tasks that need language (summarise a log, rewrite a commit message, extract fields to JSON). In `cmd -x`, show the command and require an explicit `y` (you do), and add a dry-run default `[check: how -x confirms today]`.
- **Prepared answer:** "Fair. `port` is a toy; `lsof -i :3000` is faster. The demos show the plumbing. The useful cases are the fuzzy ones: [fill in: 2 examples from your 50]. `cmd -x` always shows the command and asks before running."

## Also likely to come up
1. "Why bother with an LLM at all? `tldr` and man pages answer these." (premise; Ollama thread: "I honestly don’t understand the point or use case." [HN](https://news.ycombinator.com/item?id=47588093))
2. "Port 11434 is Ollama's. Did you mean to collide with it?" (day-one breakage; Ollama's default port is general knowledge, not in the data; your default is `--port 11434`)
3. "'Drop-in OpenAI replacement', but my client sends `stop` and gets a 400." (claim read against you; `stop`, penalties, `n>1` rejected per Features §6)
4. "How does `response_format: json_object` work if it's only system-prompt injection? Does it ever return invalid JSON?" (how it works)
5. "Tool calling on a 3B model with 4k context: does it actually pick the right tool, or loop?" (weak spot of the part it is built on; Bonsai users tested tool use in Cursor)
6. "How does `summarize` trimming decide what to keep, and doesn't it eat the window it is trying to save?" (how does it decide)
7. "Why the Hummingbird server and not Vapor / swift-nio directly?" (why this component; low odds, HN Swift readers)
8. "Will Apple keep this model, or swap it out? Siri moved to Gemini." (trust; "Looks like they have pivoted completely over to Gemini" [HN](https://news.ycombinator.com/item?id=47584603))
9. "Does `--host 0.0.0.0` / `--footgun` make this the next '175K exposed Ollama instances'?" (security; that Ollama HN thread title)
10. Wish: "Embeddings, please. Apple has NLEmbedding on-device." (next step for RAG users; NLEmbedding is general knowledge, not in the data)
11. Wish: "Image input. The model reads images in Apple's own apps." `[check: whether FoundationModels exposes vision at all]`
12. Wish: "An MCP server mode / a plugin for Simon Willison's `llm` CLI." (named integration; general knowledge, not in the data)
13. "The README shows the GUI, but the GUI is 'coming soon'?" (site/showcase inspected; `PRODUCT.md` What we have ready)
14. "Reads vibe-coded / AI-written." (the post; llmfit's top Reddit replies: "relax, it's just yet another vibecoded crap with hallucinated values." [Reddit](https://www.reddit.com/comments/1rg94wu/_/o7qnvvn/)). Write the Show HN text and replies yourself.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Nothing to download, already on the machine | "you don't need to download it, which is huge for user onboarding" ([HN](https://news.ycombinator.com/item?id=47593375)) | Yes |
| Private / nothing leaves the machine | "They aren't harvesting your data for government files or training purposes" ([HN](https://news.ycombinator.com/item?id=47589666)) | Yes |
| Free instead of a subscription | "Cursor making me pay $20/month when all I use from it is autocomplete was always a little annoying" ([HN](https://news.ycombinator.com/item?id=46717686)) | Yes |
| Plain goodwill | "nice project, thanks for sharing." ([HN](https://news.ycombinator.com/item?id=47584359)) | Yes |
| Easy install via Homebrew | asked for on Ollama: "any plans for providing it through brew for easy installation?" ([HN](https://news.ycombinator.com/item?id=47584359)) | Yes (tap ready) |
| Defenders on the premise: small jobs don't need a frontier model | "Most users are fixing grammar/spelling, summarising/converting/rewriting text, creating funny icons, and looking up simple facts, this is all far from frontier model performance." ([HN](https://news.ycombinator.com/item?id=47584011)) | Yes |
| Works when tried, faster than expected | "I tried the model and I am super impressed by the performance/quality." (Sweep, [HN](https://news.ycombinator.com/item?id=46717434)) | Partly: depends on the examples people try |
| Proper UNIX citizen: stdin, JSON out, exit codes | inferred from your product | Yes |
| Solo maker, MIT, careful server-security defaults | inferred from your product | Yes |
| One personal use people will post (a `.zshrc` helper, a git hook) | inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:** Sweep posted a Show HN and caught fire there the same day: "Show HN: Sweep, Open-weights 1.5B model for next-edit autocomplete", 534 points, 153 comments ([HN](https://news.ycombinator.com/item?id=46713106)); ignited by the maker. Bonsai: "Show HN: 1-Bit Bonsai, the First Commercially Viable 1-Bit LLMs", 430 points, 153 comments ([HN](https://news.ycombinator.com/item?id=47593422)). llmfit started on GitHub, then got an HN post with 301 points ([HN](https://news.ycombinator.com/item?id=47211830)). oMLX started on r/LocalLLaMA and spread on GitHub (24k stars) and X. The checklist's ignition vote is HN.
- **Recommended order:** Show HN first, as planned. That's where the comparables caught fire, and where Apple's model has already been discussed. Expect the sceptical mood described above. Then a Mac-focused subreddit, plus X with a short screen recording of `--serve` working with an unmodified OpenAI client. If you already have an X audience, post the recording there the same day. Hold r/LocalLLaMA until you have the comparison table (objection 3), because that community benchmarks against Qwen by reflex.
- **Title options**, modelled on Sweep and Bonsai (plain, with the concrete fact):
  - "Show HN: Hearthline – use the ~3B LLM already on your Mac from the shell or any OpenAI client"
  - "Show HN: Hearthline – a CLI and OpenAI-compatible server for Apple's on-device model"
- **First comment:** who you are (solo, Austria), the requirements line, the three honest limits (3B, 4k shared window, guardrails), what it is good at with 2 real outputs, how it differs from the earlier `cmd` tool (objection 6), and the port choice.

## Pre-launch checklist
- Change the default port away from 11434, or detect Ollama on it and say so.
- Make exits 3, 4 and 5 print the cause and the fix (guardrail / tokens over by N / which requirement is missing).
- Count tokens before calling the model and stop with a clear message on overflow; consider chunked single-prompt mode.
- Replace the diff-review and "drop-in" hero claims with examples that fit 4k, and qualify "drop-in" with the unsupported list next to it.
- Requirements line in the title or first sentence, on the site above the install command, and in `brew info`.
- Retire or qualify "Two commands. Ten seconds." `[check: first-run time on a Mac where Apple Intelligence was off]`.
- Credit or claim the earlier Apple-model `cmd` tool from the March HN thread.
- Publish the "vs Ollama / LM Studio" table with measured numbers `[fill in]`.
- Test the OpenAI Python and JS SDKs and one framework end to end; list which send `stop`.
- Fix the GUI screenshots/link while the GUI is "coming soon".
- Check that the name "Hearthline" and the Homebrew formula name are free `[check]`.
- Test Homebrew install, `make install` (writes to `/usr/local/bin`), the quickstart and all eight demo scripts on a clean Mac on launch day.
