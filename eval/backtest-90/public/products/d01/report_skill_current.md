# Launch review: Hearthline

## In one paragraph
Hearthline is a free, MIT-licensed Swift binary that exposes Apple's built-in on-device model (FoundationModels) as a shell command, a multi-turn chat and an OpenAI-compatible server on `localhost:11434`. It is for Mac developers on Apple Silicon who want a free, key-less, offline LLM in pipes and scripts. **To answer your question directly: the weakest part for a first-time user is the very first answer they get.** Everything around the model is careful (exit codes, context strategies, token auth, docs), but the thing a newcomer actually judges is the output of a ~3B, 4,096-token model behind Apple's guardrails. The pitch ("the free LLM Apple already put on your Mac", "change one URL, keep your code") sets an expectation of a ChatGPT-like model in place, and the first real task a developer tries (pipe a real `git diff`, summarise a long file, swap the base URL in an existing OpenAI app) is the kind most likely to overflow the window, get refused by a guardrail, or come back weak. Before they even get that far, a slice of readers will fail the gate: no macOS 26, Apple Intelligence switched off, an Intel Mac. **On launch day this will show up as the head of a sceptical Show HN thread:** people pasting a bad or refused answer, "I tried Apple's model, it was a disappointment", "why not Ollama/llama.cpp with a Qwen 4B?", "doesn't run on my Mac", and "drop-in replacement is overselling it". What will land: zero install of a model, zero keys, zero cost, local-only, the shell ergonomics and the `cmd` demo. Expect a mixed-to-sceptical HN mood, with the defenders arguing that small local models are enough for summarise/rewrite/command jobs.

## What I read
- Your project: `PRODUCT.md` (the only file in the project folder; there is no code, README, site or `demo/` folder to inspect, so every statement below about the product comes from that document).
- Comparable breakouts: **Ollama v0.19** (local LLM runner on Apple Silicon; its 2026-03-31 HN thread is the one place in the data where Apple's Foundation model is discussed), **oMLX** (solo-built OpenAI-compatible inference server for Apple Silicon), **text-generation-webui / TextGen** (local LLM front end, solo maker), **Bonsai (PrismML)** (tiny LLM, Show HN; quality-of-small-model debate), **Sweep next-edit 1.5B** (small local model, Show HN; "is 1.5B good enough" debate), **Kitten TTS** (tiny on-device model, Show HN; "tiny" claim against first-run reality). The checklist scanned 902 HN/Reddit replies across these six; I read roughly 200 more directly through targeted searches (Apple model, guardrails, small-model quality, port 11434, wrappers).
- Data limits that matter here: no product in the data wraps a vendor's built-in OS model, so the direct evidence about Apple's model is a handful of comments in one Ollama HN thread. Several comparables (Ollama, oMLX, Bonsai, TextGen) have no "why it took off" teardown. Ollama and Bonsai are funded startups; you are a solo maker, so I weight oMLX, TextGen and the Show HN threads more for launch behaviour.

## The product itself
- **Who it is for, and what they do today:** Mac terminal users and developers who want a free local LLM in scripts, or a local endpoint for code already written against the OpenAI API. Today they use Ollama, LM Studio or llama.cpp with a downloaded model, or simply pay for an API key; for one-off shell help many just paste into ChatGPT.
- **Is the need real? Mixed.** In the threads I read, roughly five comments argue that small local models cover everyday jobs or that a model you don't have to download is a real win, e.g. "The biggest upside as you alluded to is that you don't need to download it, which is huge for user onboarding." ([HN](https://news.ycombinator.com/item?id=47593375)) and "Most users are fixing grammar/spelling, summarising/converting/rewriting text ... this is all far from frontier model performance." ([HN](https://news.ycombinator.com/item?id=47584011)). About as many push the other way: "Is there even enough market for this? These models are dumber and slower than API SoTA models and will always be." ([HN](https://news.ycombinator.com/item?id=47585011)), and on Apple's model specifically, "when I tried it, it was such a disappointment." ([HN](https://news.ycombinator.com/item?id=47584603)). (Counts are my own reading of the passages pulled, not a full tally.)
- **Already out there:**
  - *Ollama / LM Studio / llama.cpp with a small open model (Qwen 3.5 2B–9B)* — named repeatedly in the comparables' threads. You are ahead on: nothing to download, no model to choose, no RAM juggling, $0 and already installed. You are behind on: model choice, model quality at larger sizes, context length, embeddings, vision, `stop` and penalties, Linux/Windows/older macOS.
  - *A near-identical earlier tool* — in the same Ollama HN thread (2026-03-31) a commenter posted a `cmd()` shell function that calls an unnamed CLI with `-q -s 'Output only a shell command.'`, with `-x` to run after confirmation and `-c` to copy, captioned "yeah, it is super limited but also you can now do" ([HN](https://news.ycombinator.com/item?id=47584896)). That is the same shape as your `demo/cmd` (`-x` executes after confirmation, `-c` copies). The data hides the tool's name; [check: which project that is, and whether Hearthline is a fork, a port or independent work]. Other FoundationModels CLI/server wrappers likely exist on GitHub (from general knowledge, not in the data) [check before launch].
  - *Apple's own surfaces* — Writing Tools, Shortcuts, Siri (from general knowledge): the do-nothing alternative for "fix grammar / summarise this".
  - *A paid API key* — the plain way for anyone who wants quality over cost.
- **What got comparables picked up:**
  - A concrete, surprising number in the title (Kitten "smallest less than 25MB", Sweep "1.5B", Bonsai "1-bit") — you: **partly** ("~3B", "$0", "zero network" are there, but none is surprising in itself; "already on your Mac" is the surprise).
  - The maker answering nearly every comment with timelines (Kitten, Sweep, per case files) — you: [fill in: will you be in the thread all day?].
  - Something people could try within minutes and post results from (Sweep: a Neovim plugin appeared the same day; Kitten: someone had an agent using it within minutes) — you: **partly**; true only for readers who pass the macOS 26 + Apple Intelligence gate.
  - A real job replaced (Sweep: "Cursor making me pay $20/month when all I use from it is autocomplete") — you: **partly**; the `cmd`/`explain`/`gitsum` demos are jobs, but you have no measured comparison with a paid model.
- **What would stop a willing user:** macOS 26+ on Apple Silicon only, with Apple Intelligence enabled (`PRODUCT.md`, Requirements); a 4,096-token window shared by input and output, with 512 reserved for output by default in chat (`--context-output-reserve`); Apple's guardrails blocking benign prompts (listed in Known limitations); unsupported OpenAI features (embeddings, `stop`, penalties, `n>1`, images) that make "keep your code" false for many existing apps; and the default port 11434, which is the port Ollama uses ("-p 11434:11434", [HN](https://news.ycombinator.com/item?id=46832410)), so many of your target users already have something listening there.

### Your question: the weakest part for a first-time user, and how it shows up
The weakest part is not install or docs; it is the **gap between the promise and the first real output**, made worse by a **hard gate before the first output**:
1. **The gate.** Requirement: macOS 26 Tahoe, Apple Silicon, Apple Intelligence enabled. Anyone short of this gets exit code 5 ("model unavailable"). Your site says "Two commands. Ten seconds.", but the Homebrew block in `PRODUCT.md` is three commands (`brew tap`, `brew install`, `hearthline "Hello, Mac!"`), and turning on Apple Intelligence may add a model download first [check: whether a fresh opt-in has to download the model, and how long]. Readers will post the time it actually took them.
2. **The first real task.** The examples you lead with (review a `git diff` against `CONVENTIONS.md`, explain a source file, compare two files) are input-heavy. With roughly 3,000 English words for input *and* output, a moderately sized diff plus a conventions file is a likely exit code 4. A user who hits that on try one concludes "useless", not "use a smaller diff".
3. **The answer itself.** A ~3B model at ~3.5 bpw will produce some wrong shell commands, shallow reviews and odd summaries; comparables' threads were full of people posting exactly that for small models ("It has that original GPT3 feel to it. Hallucinates like crazy when it doesn't know something.", [HN](https://news.ycombinator.com/item?id=47597143)). Add guardrail refusals of harmless prompts (exit 3).
4. **The server path.** Someone points an existing OpenAI app at it: embeddings return 501, `stop` returns 400, long prompts overflow. "Change one URL, keep your code" turns into a public correction in the thread.

At launch this produces: objections 1, 3, 4 and 6 below in the first hour, screenshots of bad output in replies, and a thread that partly becomes an argument about Apple's model rather than about Hearthline. The fix is not to hide the model's limits but to **lead with them and with the jobs that fit inside them**, and to make the first-run experience fail helpfully (see gaps ★).

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ First-run expectations: pitch implies a general LLM; first real tasks overflow or disappoint | `PRODUCT.md` pitch and "drop-in OpenAI replacement" claim; 4,096-token window; Ollama thread on Apple's model ("such a disappointment"), Bonsai hallucination reports (objections 1, 4) | Blocks adoption | Rewrite README/site top to state model size, window and the five jobs it is good at; make the first-run example a short one; publish where it fails in the 50-examples doc (1 day) |
| ★ Context overflow on the flagship examples gives a bare error | Exit code 4; `git diff | hearthline -f CONVENTIONS.md` example in Features; window ~3,000 words | Hurts | On overflow, print tokens used vs limit and suggest `--context-*`/truncation; consider an opt-in `--truncate` or chunked summarise for single-shot mode (1–3 days) |
| ★ Server default port collides with Ollama | Default `--port` 11434 (Features §7); Ollama uses 11434 ([HN](https://news.ycombinator.com/item?id=46832410)) | Hurts (day-one breakage for the core audience) | Pick another default port, or detect the port in use and print a clear message with `--port` (hours) (objection 7) |
| Gate failures are opaque | Exit code 5; requirements: macOS 26, Apple Intelligence enabled | Blocks adoption for those affected | On exit 5, say exactly which condition failed (OS version, chip, Apple Intelligence off, model not yet downloaded) and how to fix it (1 day) (objection 3) |
| OpenAI compatibility gaps break "keep your code" | Not supported: embeddings, `stop`, penalties, `n>1`, images, legacy completions | Hurts | Accept `stop` by trimming output client-side if feasible [check]; reword claim to "for chat completions and tools"; compatibility table at top of README (hours–days) (objection 4) |
| Resemblance to an earlier wrapper and its `cmd` function | Same `cmd -x/-c` design posted on HN 2026-03-31 ([HN](https://news.ycombinator.com/item?id=47584896)); `demo/cmd` | Hurts trust | Credit prior work prominently in README and first comment, or state plainly how Hearthline differs (hours) (objection 5) |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches about two in three of the first five appeared in the real thread, and about one in three of the rest.

### 1. "I tried Apple's on-device model and it's bad. What can a 3B model with a 4K window actually do?"
- **How likely:** Very likely — small-model quality was argued on 5 of 6 comparables (performance 14.7% and doesnt_work 13.4% of comments on average), and Apple's model specifically was called a disappointment in the Ollama thread; your product is entirely that model.
- **Seen on comparables:** Ollama — "Honestly I can't believe Apple put that foundation model product out the door. I was so excited about it, but when I tried it, it was such a disappointment." ([HN](https://news.ycombinator.com/item?id=47584603)); Bonsai — "It has that original GPT3 feel to it. Hallucinates like crazy when it doesn't know something." ([HN](https://news.ycombinator.com/item?id=47597143)); Ollama — "These local models are far behind the capabilities of latest Gemini Pro, Claude Opus or GPT. Why waste time with subpar AI?" ([HN](https://news.ycombinator.com/item?id=47590554))
- **Does it apply to you?** Yes — "One fixed model, not configurable", ~3B, ~3.5 bpw, 4,096 tokens (`PRODUCT.md`, How it works / Known limitations).
- **Do before launch:** Put the model facts and a "good at / bad at" list at the top of the README and site, not under limitations. Make the 50 unedited examples easy to find from the first screen and include a few failures. Lead the post with small, fitting jobs (`cmd`, `explain`, `naming`, `gitsum`), not diff review.
- **Prepared answer:** "Fair: it's a ~3B model with a 4K window, and it won't replace a frontier model. Hearthline is for the jobs where that's enough and free/offline matters: turning a sentence into a shell command, explaining an error, naming things, short summaries. The 50 examples in [link] are unedited, including the ones it gets wrong. [fill in: one task where you find it reliably good]."

### 2. "Why not just use Ollama / LM Studio / llama.cpp with Qwen 3.5 4B?"
- **How likely:** Very likely — why_not_x drew comments on 6 of 6 comparables (10.7% average); Ollama and llama.cpp were the alternatives named most.
- **Seen on comparables:** Ollama — "Why are people still using Ollama? Serious. Lemonade or even llama.cpp are much better optimised and arguably just as easy to use." ([HN](https://news.ycombinator.com/item?id=47584020)); Ollama — "I stopped Ollama 7-8 months ago and switched to LM Studio, I love it" ([Reddit](https://www.reddit.com/comments/1pvjpmb/_/nvwm72v/)); Ollama — "AFAIK it's on par with Qwen-3-4B" ([HN](https://news.ycombinator.com/item?id=47593375)).
- **Does it apply to you?** Yes — readers on HN already run these; your model is not configurable.
- **Do before launch:** Add a short "Hearthline vs Ollama/LM Studio" section: no download, no model choice, nothing resident in RAM between calls [check: is that true of the system model?], $0, versus their larger models and longer windows. If you can, publish a small side-by-side on 10 of your own examples against a same-size Qwen in Ollama.
- **Prepared answer:** "If you already run Ollama with a good model, keep it; it'll beat Apple's ~3B on most tasks. Hearthline is for when you don't want to download, choose or manage a model at all: it uses the one macOS already ships, so it works the same on every Tahoe Mac with Apple Intelligence on. [fill in: your side-by-side result, or drop this sentence]."

### 3. "Doesn't work on my Mac" (macOS 15, Intel, Apple Intelligence off, unsupported language or region)
- **How likely:** Likely — platform_support was the top bucket (20.1% average, 5 of 6 comparables) and requirements drew comments on 6 of 6; you support one OS version line on one chip family with one setting switched on.
- **Seen on comparables:** Ollama — "What would be the non Mac computer to run these models locally at the same performance profile? Any similar linux ARM based computers that can reach the same level?" ([HN](https://news.ycombinator.com/item?id=47584188)); Ollama — "The backporting issue is painful though. I've been shipping features wrapped in #available(iOS 26, *) and the fallback UX is basically a different product." ([HN](https://news.ycombinator.com/item?id=47589820))
- **Does it apply to you?** Yes — "macOS 26+ on Apple Silicon only; requires Apple Intelligence enabled" (Known limitations); exit code 5.
- **Do before launch:** Make exit 5 name the exact failing condition and the fix. Put the requirements on the first line of the README and the Homebrew caveats. Test on a Mac where Apple Intelligence has never been turned on.
- **Prepared answer:** "It needs macOS 26 on Apple Silicon with Apple Intelligence turned on, because it uses the model Apple ships with that. If any of those is missing, `hearthline --model-info` tells you which. [fill in: anything about languages/regions where Apple Intelligence isn't available]. There's no Linux/Windows version and there can't be: the model only exists on macOS."

### 4. "'Drop-in OpenAI replacement' is overselling it: no embeddings, no `stop`, 4K context"
- **How likely:** Likely — claim_doubt drew comments on 5 of 6 comparables (9.5% average), and Kitten's top critique was its own headline claim turned against it; your headline makes a compatibility claim with a published list of exceptions.
- **Seen on comparables:** Kitten TTS — "I ran install instructions and it took 7.1GB of deps, tf you mean \"tiny\" ?" ([HN](https://news.ycombinator.com/item?id=47447368)); Sweep — "Is this something I am currently supposed to be able to run via something like Ollama (which it lists as a possibility on HF)? Because currently that gives me a 400 error when I try :(" ([Reddit](https://www.reddit.com/comments/1qkxuv1/_/o1blvdz/))
- **Does it apply to you?** Partly — chat completions, streaming, tools and `json_object` are supported; embeddings and legacy completions return 501, `stop`/penalties/`n>1`/images return 400 (Features §6). "Change one URL, keep your code" is true only for apps that stay inside that set and inside 4K tokens.
- **Do before launch:** Reword the claim to "OpenAI-compatible chat completions and tool calling", and put the supported/unsupported table directly under it.
- **Prepared answer:** "Chat completions (streaming and not), tool calling, `json_object`, temperature/max_tokens/seed work. Embeddings and images don't exist on-device, so those return 501/400 with a clear error, and `stop`/penalties aren't supported. And everything has to fit in 4,096 tokens. So: drop-in for small chat and tool-calling workloads, not for RAG."

### 5. "Didn't someone already post this exact thing?" / "credit the original"
- **How likely:** Likely — one close thread (the Ollama HN thread showed a near-identical CLI and the same `cmd` function) plus clear exposure (`demo/cmd`); attribution was the single most-upvoted complaint on Ollama.
- **Seen on comparables:** Ollama — "I soured on Ollama when (in the past) they phrased things that made it seem like the developments in llama.cpp were \"their\" improvements." ([Reddit](https://www.reddit.com/comments/1pvjpmb/_/nvwnwpq/), 308 pts); Ollama — "yeah, it is super limited but also you can now do cmd(){ ..." ([HN](https://news.ycombinator.com/item?id=47584896))
- **Does it apply to you?** [check] — `PRODUCT.md` does not say whether Hearthline builds on, forks or was inspired by an earlier FoundationModels wrapper. The tagline "Apple locked it behind Siri, Hearthline sets it free" also overstates: Apple ships the public FoundationModels API, and your own doc says so.
- **Do before launch:** If Hearthline derives from or was inspired by earlier work, credit it in the README's first screen and in your first comment. Either way, add a line "Other wrappers exist: X, Y; Hearthline differs by …". Drop "Apple locked it", say "Apple only exposes it to Swift apps".
- **Prepared answer:** "Yes, Apple's FoundationModels API is public and there are other wrappers [fill in: names]. Hearthline [fill in: fork of / inspired by / independent from] them; what it adds is [fill in: e.g. the OpenAI server with tool calling, context strategies, exit codes]."

### 6. "It refused my perfectly harmless prompt"
- **How likely:** Possible — only one comparable comment mentions guardrails ("strict moral guardrails" on Bonsai), but you list false positives as a known limitation and have a dedicated exit code for it.
- **Seen on comparables:** Bonsai — "Despite the model's strict moral guardrails, the speed at which it analyzes logs is seriously impressive." ([Reddit](https://www.reddit.com/comments/1s9zumi/_/odtm6z7/)); Ollama — "though it did trip all over itself to avoid telling me what happened on Tiananmen Square in 1989." ([HN](https://news.ycombinator.com/item?id=47583593))
- **Does it apply to you?** Yes — "Apple's guardrails may block benign prompts (false positives exist); `--permissive` relaxes them somewhat" (Known limitations); exit 3.
- **Do before launch:** On exit 3, print a one-line hint to retry with `--permissive`. Mention `--permissive` in the quick start.
- **Prepared answer:** "That's Apple's guardrail in front of the model, not Hearthline. Try `--permissive`; it relaxes them somewhat but not fully. Exit code 3 lets scripts detect it."

### 7. "`--serve` failed: port 11434 is already in use" (or "my Ollama clients now hit the wrong server")
- **How likely:** Possible — no comparable thread drew this, but your core audience runs Ollama and Ollama's default port is 11434 ([HN](https://news.ycombinator.com/item?id=46832410)); it is a clear, product-specific day-one breakage.
- **Seen on comparables:** not raised as such; Ollama's port appears in "-p 11434:11434" ([HN](https://news.ycombinator.com/item?id=46832410)).
- **Does it apply to you?** Yes — default `--port` 11434 (Features §7).
- **Do before launch:** Change the default port, or detect the conflict and print "port 11434 in use (Ollama?), try `--port`".
- **Prepared answer:** "11434 is also Ollama's port; use `hearthline --serve --port <n>` or `HEARTHLINE_PORT`. [fill in: if you change the default, say so]."

### 8. "Your `cmd -x` runs model-generated shell commands, and `--footgun` exposes a server to the network"
- **How likely:** Possible — privacy_security drew comments on 4 of 6 comparables (3.1% average); Ollama had a whole thread on publicly exposed instances.
- **Seen on comparables:** Ollama — "IMO the default should be 127.0.0.1 and the user should have to explicitly bind to all via -p 0.0.0.0:11434:11434." ([HN](https://news.ycombinator.com/item?id=46832550))
- **Does it apply to you?** Partly — you already bind to 127.0.0.1 by default with origin checks and optional token auth; `cmd -x` executes after confirmation; `--footgun` disables all protections (Features §7, §10).
- **Do before launch:** Keep the confirmation in `cmd -x` mandatory; print a loud warning when `--footgun` or a non-loopback `--host` is used without a token.
- **Prepared answer:** "Server binds to 127.0.0.1 by default with origin checks; exposing it needs `--host` and is meant to go with `--token`/`--token-auto`. `cmd -x` always shows the command and asks before running it."

## Also likely to come up
1. "What do you actually use this for day to day? Show me a workflow, not a feature list." (use_case on Ollama: "What do you do with it? Why? I honestly don't understand the point or use case.", [HN](https://news.ycombinator.com/item?id=47588093))
2. "Running AI in my shell to find what's on port 3000? `lsof -i :3000` is shorter." (the premise / do-nothing alternative; your `port` demo invites it)
3. "Is it faster than Ollama with a Qwen 3B on the same Mac? Tokens per second?" (performance on 6 of 6 comparables; you give only "a few seconds per response")
4. "How does tool calling work on a 3B model — how reliable is it, and how do you map OpenAI schemas to `Transcript.ToolDefinition`?" (how it works under the hood)
5. "Why Hummingbird and not Vapor / SwiftNIO directly?" (why this component; minor)
6. "Why exit code 6 'rate limited' for a local model? Does Apple throttle it?" (a number in your doc with no explanation)
7. Wishes: "Let me plug in a bigger model via MLX/Ollama when Apple's isn't enough", "embeddings", "an iOS/Shortcuts version". (feature_request; local-plus-bigger-model is the typical HN ask)
8. "The nature-documentary narrator is a gimmick; that's burning Neural Engine every 60 s for nothing." (`--watch` narrator; waste)
9. Someone posts a wrong command from `cmd` or a garbled summary from `gitsum` (day-one wrong result; Bonsai's thread had a shared wrong-answer post, [HN](https://news.ycombinator.com/item?id=47598712))
10. "'Two commands. Ten seconds.' — it's three commands, and Apple Intelligence had to download first." (the site, demo scrutiny)
11. "Screenshots show a GUI that's 'coming soon'?" (the site/README; companion GUI is marked coming soon)
12. "This will be obsolete when Apple ships its Gemini-based Siri / its own CLI." (nothing new / platform risk; Ollama commenter: "Looks like they have pivoted completely over to Gemini", [HN](https://news.ycombinator.com/item?id=47584603))

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill: "nice project, thanks for sharing" | Ollama — "nice project, thanks for sharing." ([HN](https://news.ycombinator.com/item?id=47584359)) | Yes |
| Nothing to download, instant onboarding | Ollama — "you don't need to download it, which is huge for user onboarding." ([HN](https://news.ycombinator.com/item?id=47593375)) | Yes |
| Free, local, private | TextGen — "Short Answer: Privacy" ([Reddit](https://www.reddit.com/comments/1peqbu0/_/nsegp1f/)); Sweep — "I've been waiting for something like this for ages." ([HN](https://news.ycombinator.com/item?id=46717686)) | Yes |
| Small models are enough for everyday jobs (defenders' answer to objection 1) | Ollama — "A lot of stuff that we ask of these models isn't all that hard. Summarize this, parse that, call this tool..." ([HN](https://news.ycombinator.com/item?id=47585181)) | Yes |
| The `cmd` natural-language-to-shell trick | Ollama thread — a near-identical `cmd()` function was posted approvingly ([HN](https://news.ycombinator.com/item?id=47584896)) | Yes |
| Homebrew install | Ollama — "any plans for providing it through brew for easy installation?" ([HN](https://news.ycombinator.com/item?id=47584359)) | Yes |
| Safe defaults for a local server | Ollama — "IMO the default should be 127.0.0.1" ([HN](https://news.ycombinator.com/item?id=46832550)) | Yes |
| "Impressive for the size" when it works | Kitten — "I'm impressed with the quality given the size." ([HN](https://news.ycombinator.com/item?id=47442196)) | Partly (depends on first outputs) |
| Proper UNIX citizen: pipes, JSON output, exit codes | inferred from your product | Yes |
| A solo maker building a front door Apple didn't | inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:** the model-type Show HNs started and ignited on HN, carried by the maker: Sweep "Show HN: Sweep, Open-weights 1.5B model for next-edit autocomplete" (534 points, 153 comments, ignited day 0, [HN](https://news.ycombinator.com/item?id=46713106)); Kitten "Show HN: Three new Kitten TTS models – smallest less than 25MB" (561 points, 181 comments, [HN](https://news.ycombinator.com/item?id=47441546)); Bonsai "Show HN: 1-Bit Bonsai, the First Commercially Viable 1-Bit LLMs" (430 points, 153 comments, [HN](https://news.ycombinator.com/item?id=47593422)). The solo-built Apple Silicon server oMLX started on r/LocalLLaMA and was amplified on X (the top X post about it: 417 likes, 31k views). TextGen spread from GitHub.
- **Recommended order:** Show HN first, as planned: the closest comparables ignited there and your audience (terminal-using Mac devs) is there. Be in the thread all day; Kitten and Sweep makers answered nearly every comment. If you already have an X audience among Mac developers, post a 20-second terminal clip the same day; otherwise rely on HN. Hold r/LocalLLaMA until after HN; that community runs bigger models and will lead with objections 1–2 (the oMLX thread there was mostly about hardware and benchmarks). A Mac-focused subreddit is a better second stop (general knowledge, not in the data).
- **First post — title options** (modelled on number-led Show HN titles that carried comparables):
  - "Show HN: Hearthline – Use the ~3B LLM already on your Mac from the shell and OpenAI SDKs"
  - "Show HN: Hearthline – Apple's on-device model as a CLI and a local OpenAI endpoint, no download"
  - Avoid "sets it free" / "Apple locked it" (objection 5).
- **First comment should say:** who you are (solo, Austria); what it is in one line; the model facts plainly (~3B, 4,096 tokens shared, Apple guardrails, macOS 26 + Apple Intelligence required); three jobs it does well with one-line examples; what it is not (not a frontier model, not full OpenAI coverage, no embeddings); prior work you build on or differ from; link to the 50 unedited examples.

## Pre-launch checklist
- ★ Rewrite the README/site top: model size, 4K shared window, requirements, "good at / bad at"; make the first example short.
- ★ Make context overflow (exit 4) print tokens used vs limit and what to do; reconsider leading with the `git diff` + conventions example.
- ★ Change the default server port from 11434 or detect the conflict with Ollama and say so.
- Make exit 5 name the failing requirement; test on a Mac with Apple Intelligence never enabled.
- On exit 3, suggest `--permissive`.
- Reword "drop-in OpenAI replacement / change one URL, keep your code" and put the compatibility table right under it.
- Credit any project Hearthline builds on or resembles (the earlier `cmd()`/CLI posted on HN 2026-03-31) [check]; drop "Apple locked it behind Siri".
- Fix "Two commands. Ten seconds." (the Homebrew block is three commands) or measure it on a clean Mac.
- Replace the `<our-tap>` / `<our repo>` placeholders; test the tap, `make install` and every README/site link end to end on a clean macOS 26 machine.
- Remove GUI screenshots or label them clearly as a separate, coming-soon project.
- Include a few failures in the 50-examples doc and link it from the first screen.
- [fill in: tokens/sec on one or two Macs] so you can answer the speed question with a number.

Follow-ups I can do: draft the Show HN post and first comment, or go deeper on any objection (for example, a side-by-side test plan against Ollama + Qwen).
