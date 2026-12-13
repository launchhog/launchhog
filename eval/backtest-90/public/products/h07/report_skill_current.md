# Launch review

**Product:** Spillway. It runs the 104 GB Qwen3.8-Flash-Next (4-bit) on Apple Silicon Macs that have far less memory, by streaming the experts from the SSD.

## In one paragraph
Spillway is a single Swift/MLX binary that runs one model, Qwen3.8-Flash-Next 4-bit (125B MoE, 104 GB), on Macs that cannot hold it in memory. It keeps a 3.8 GB trunk resident and streams routed experts from the SSD into a cache that resizes itself, and it serves the model through an Ollama/OpenAI-compatible API on localhost:11434. It is for Mac owners who run models locally and want a frontier-size open model without buying a 128 GB machine. Expect a sceptical but engaged Hacker News thread and a hands-on r/LocalLLaMA thread. Three products in this niche (colibri, turbo-fieldfare and ds4) all reached the HN front page, and their threads were mostly technical. What will land: a headline number readers can check against their own Mac ("104 GB model, 48 GB Mac, 12 tok/s"), memory use that leaves room for other apps, and unusually careful engineering (verified download, byte-identical output, `doctor`). What gets attacked first: "llama.cpp with mmap / oMLX already does this", "prefill speed makes it useless for real work", "your 16 GB claim is an estimate from one machine", "will it wear out my soldered SSD", and the usual accusation that the post was written by AI.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. There is no code, README or landing page to inspect, so every product fact below comes from that document, and anything it does not state is marked `[fill in: …]` or `[check: …]`.
- **Comparable breakouts:**
  - **colibri**: a solo maker streaming MoE experts from NVMe, 685 comments. Show HN got 937 points and r/LocalLLaMA 807.
  - **turbo-fieldfare**: a solo maker, Swift/Metal, streaming experts from SSD on M-series Macs, 492 comments. Show HN got 919 points. It is the closest match.
  - **ds4**: a solo maker's single-model Metal engine for DeepSeek V4 Flash. Its HN posts got 499 and 440 points.
  - **oMLX**: an Apple Silicon MLX server with SSD caching. It already serves Qwen3.8-Flash-Next.
  - **freetoken**: an expert-cache engine for consumer hardware.

  The checklist scanned about 1,900 HN and Reddit replies. I then read the head of each HN thread and ran targeted searches across about 2,200 comments (mmap/llama.cpp, SSD wear, prefill, Windows/GGUF, AI-written, subscription cost, MTP, tool calling), plus a search of the whole dataset for Qwen3.8-Flash-Next.
- **Data limits:** every comparable succeeded, so this data shows how threads react, not what makes a launch fail. oMLX, ds4 and freetoken have no full case-file summary (no "why it took off" field). The oMLX evidence on Qwen3.8 comes from X posts, which are promotional by nature. Qwen3.8-Flash-Next came out around late August 2026. By December, readers will measure Spillway against three months of community tuning of that model in oMLX and llama.cpp.

## The product itself
- **Who it is for, and what they do today:** Apple Silicon owners with 16–64 GB who want a large open model locally. Today they do one of three things:
  - run a smaller model that fits, such as Qwen 3.8 27B in oMLX, LM Studio or llama.cpp;
  - run llama.cpp with mmap and accept the paging;
  - pay for a hosted model.

  Owners of 128 GB Macs already run this exact model in oMLX: "Jundot merged native qwen4_exp support + SSD offload + Lightning MTP", with "Process peak: only ~75–81 GiB" ([X](https://x.com/LocalAiCherry/status/2093021448642412869)).
- **Is the need real? Mixed.** Enthusiasm for the idea is strong. Doubts that anyone will use it for real work are just as loud, and they get as many votes.
  - For: "I always wondered why we need to shove the entire model into memory" ([HN](https://news.ycombinator.com/item?id=49100736), turbo-fieldfare, the comment with the most replies in that thread). And "The quoted figure of 0.1 tps equates to over 8000 tokens per day" ([Reddit, 218 pts](https://www.reddit.com/comments/1us5m0g/_/owmw71z/)).
  - Against: "nobody's actually gonna use this for real inference" ([Reddit, 314 pts](https://www.reddit.com/comments/1us5m0g/_/owlshzm/)). And "its cheaper to buy 3 years of claude max 20x than a pc that can run inference at 4 tokens per second." ([Reddit, 159 pts](https://www.reddit.com/comments/1voy8x5/_/p3terhp/)).
  - My count of explicit "I want/need this" lines against "who uses this / pay for a subscription" lines is roughly even, about half a dozen each. Spillway's 12 tok/s on 48 GB is far above colibri's 0.1 tok/s, so its "is it usable" case is stronger than colibri's. That is my inference.
- **Already out there:**
  - **oMLX** (in the data): ahead on model choice, measured speed on big Macs, MTP and tool use, as far as the X posts show. Spillway is ahead on low-memory Macs (its target is 16–48 GB; oMLX's reported peak is about 75–81 GiB).
  - **llama.cpp with `--mmap`** (in the data): ahead on platforms, models and ecosystem. Spillway is ahead on a cache built for the purpose, controlled memory use, and a measured knee. It has not been compared head to head (gap 1).
  - **turbo-fieldfare, colibri, ds4, flash-moe** (named in comparables' threads): the same streaming idea for other models. turbo-fieldfare is Mac-native and ported to Qwen 3.6 and DeepSeek-V4-Flash. Whether any of them runs Qwen3.8-Flash-Next is `[check]`.
  - **LM Studio, Ollama** (general knowledge, not in the data): easier for beginners and many models, but they need the model to fit in memory.
  - **Do nothing:** run Qwen 3.8 27B, which fits in memory and is fast. Or keep a subscription.
- **What got comparables picked up:**
  - A headline with numbers readers can check on their own machine (turbo-fieldfare: "2 GB / 26B / any M-series Mac"). You have this.
  - Admitting the slow parts up front (colibri's 0.1 tok/s cold start). You partly have this: the limitations are documented, but the launch post's "from 16GB" over-reaches.
  - Inviting readers to post their own benchmarks (colibri). You partly have this: `doctor` exists, but there is no call for benchmarks or a results table `[check]`.
  - A Mac app for non-CLI users (turbo-fieldfare). You do not have this; Spillway is CLI only.
  - Timing within a model's buzz window (colibri with GLM 5.2). You have missed this: the model is about 3 months old.
  - The maker replying in the thread (colibri, turbo-fieldfare). This depends on you.
- **What would stop a willing user:**
  - About 110 GB of free disk, so a 512 GB Mac is the realistic minimum.
  - A 104 GB download (35 min to 9 h).
  - A CLI-only `curl | sh` install.
  - No tool calling, which rules out coding agents.
  - A 32k context cap and slow prefill (about 1 min for 8k tokens on 48 GB, over 3 min on 16 GB).
  - The `ollama run` CLI cannot connect yet.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No head-to-head against llama.cpp `--mmap` and oMLX on the same Mac | PRODUCT.md explains why `mlx_lm.load()`/mmap fails in MLX, but never compares with llama.cpp mmap. colibri and turbo-fieldfare were both hit on this (obj. 1) | Hurts: it is the first question | A day of benchmarking on the 48 GB machine; publish the table |
| ★ Only one machine measured; the post says "from 16GB" | "Measured on one machine only (M5 Pro, 48 GB)"; smaller tiers come from `doctor --sim-ram` (obj. 3) | Hurts credibility | Measure at least a 16 GB and a 24 GB Mac, or mark tiers "estimated" in the post; ask readers to post `doctor` and decode numbers |
| ★ "Ollama-compatible", but `ollama run` 0.32 fails | Known limitations: the `/api/show` request is rejected by the strict validator | Blocks the first try for Ollama users | Fix the validator before launch (likely small) `[fill in: status]` |
| No tool calling, 32k context, slow prefill | Explicit 400 for tools; 125 tok/s prefill; 8k tokens ≈ 1 min (48 GB) | Blocks agentic/coding use, the main local-LLM use in comparables' threads (obj. 2, 8) | Tool calling: medium. Prefill: large, roadmap item |
| MTP status is contradictory and needs a Python conversion | The README calls it new in 0.2.0, but your launch comment says MTP is "what comes next"; it needs a 4.9 GB download plus a repo Python env | Hurts: an inconsistency readers will spot | Pick one story; ship `mtp.safetensors` through `pull`, or label MTP experimental |
| Mac-only, one model | By design (obj. 6) | Hurts reach; cannot change for launch | State the scope in the first line; give a roadmap answer |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "llama.cpp already does this with --mmap, and oMLX already runs this exact model. Why a new engine?"
- **How likely:** Very likely. Three of five comparables drew it, with about 40 matching comments. It was the critique headline on turbo-fieldfare and one of colibri's top replies. You are fully exposed: there is no comparison in your material.
- **Seen on comparables:**
  - colibri: "I think llama.cpp already does that when --mmap" ([Reddit, 95 pts](https://www.reddit.com/comments/1us5m0g/_/owllmpw/)).
  - turbo-fieldfare: "Because llama.cpp will already run 26B in 2GB of RAM if you really want to (mmap enabled, repacking disabled)." ([HN](https://news.ycombinator.com/item?id=49099165)).
  - The bar readers set: "the burden is on the author to prove it's more valuable than llama.cpp + mmap." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owp3iz9/)).
- **Does it apply to you? Yes.** PRODUCT.md "How it works" explains why MLX mmap fails (an all-512-expert gather, 48 GB of swap). That answers "why not mlx_lm", not "why not llama.cpp". oMLX's Qwen3.8 support with SSD offload is in the data.
- **Do before launch:** run llama.cpp `--mmap` (with a GGUF of the same model) and oMLX on the 48 GB reference Mac at the same memory budget. Report decode, prefill and peak RSS. Put the table in the README and in your first comment.
- **Prepared answer:** "llama.cpp with mmap lets the OS page experts in reactively. Spillway reads the selected experts with `pread` into a fixed cache shared across all 48 layers, so its memory stays at a target you choose and it resizes as other apps need RAM. On the same 48 GB M5 Pro, llama.cpp mmap gets `[fill in: tok/s, peak]` and Spillway gets ~12 tok/s at ~32 GB peak. oMLX is great if you have about 80 GB to give it; Spillway is for Macs that don't."

### 2. "12 tok/s is fine, but prefill kills it. 8k tokens takes a minute and agents resend context all the time."
- **How likely:** Very likely. Speed is the biggest bucket (18% of replies, 5 of 6 comparables), and prefill specifically came up on ds4 and in colibri-adjacent threads. Your own numbers expose it.
- **Seen on comparables:**
  - ds4: "Large LLMs on MacBook produce tokens at an acceptable speed but the problem is reading context." ([HN](https://news.ycombinator.com/item?id=48052957)).
  - ds4: "yeah 12tk/s gen is fine, the wall is the 2.5min prefill on 36k. that breaks any coding agent loop" ([Reddit](https://www.reddit.com/comments/1u5mfaq/_/ornbcg7/)).
- **Does it apply to you? Yes.** PRODUCT.md says prefill is about 125 tok/s, 8,000 tokens take about a minute on 48 GB and over three minutes on 16 GB, and there is a 32k cap.
- **Do before launch:** lead with what does work. The prefix cache keeps follow-up turns flat (6.0 s instead of 25.8 s on turn eight). Publish a time-to-first-token table by prompt length and tier.
- **Prepared answer:** "Yes, the first long prompt is the weak spot: about 125 tok/s prefill on the 48 GB machine, so 8k tokens takes about a minute. Follow-up turns only prefill the new tokens (turn eight: 6.0 s instead of 25.8 s at a 16 GB target), so chat stays usable. Agent loops with big fresh contexts are not a good fit yet. `[fill in: prefill plans]`"

### 3. "Your '16 GB' claim is extrapolated from one 48 GB machine. What will I actually get on my Mac?"
- **How likely:** Likely. Requirements questions came up on 5 of 6 comparables (6% of replies). turbo-fieldfare's most-discussed speed question was about the spread between Macs. You are clearly exposed: only one machine was measured, and the post and README disagree (16 GB vs 8 GB).
- **Seen on comparables:**
  - turbo-fieldfare: "Where does this big a performance spread come from?" ([HN](https://news.ycombinator.com/item?id=49098799)).
  - colibri: "My main question is whether when put into practical use, this can be measured in tokens/second, or more like 1 token per minute..." ([HN](https://news.ycombinator.com/item?id=48852349)).
- **Does it apply to you? Yes.** "Measured on one machine only (M5 Pro, 48 GB). All smaller tiers are estimates … smaller Macs also have slower SSDs."
- **Do before launch:** get real runs on a 16 GB and a 24 GB Mac (friends, or a rented Mac). Write the post as "measured: 48 GB → 12 tok/s; estimated: …". Make the 16 GB vs 8 GB floor wording match across the post and the README. Add a line explaining that a 48 GB Mac shows as 52 because figures are in decimal GB, or people will report it as a bug.
- **Prepared answer:** "Only the 48 GB M5 Pro is measured. The other tiers come from `doctor --sim-ram` on that curve, and older or smaller Macs have slower SSDs, so expect less. Run `spillway doctor` (it loads nothing) and post your plan and decode speed here; I'll add real numbers to the table."

### 4. "Will this wear out my SSD? On a Mac it's soldered."
- **How likely:** Likely. It came up on colibri (several times, plus a site warning), ds4 and turbo-fieldfare (named in its comment summary). Mac SSDs are soldered, so you are exposed.
- **Seen on comparables:**
  - colibri: "what do users with soldered SSD do?" ([HN](https://news.ycombinator.com/item?id=48853358)).
  - ds4: "Cool stuff! Does it kill SSD?" ([Reddit, 20 pts](https://www.reddit.com/comments/1u5mfaq/_/orlzdf6/)).
  - Defenders answer it for you: "repeated *reads* don't wear out flash memory. It's only writes that do." ([Reddit, 46 pts](https://www.reddit.com/comments/1us5m0g/_/owle5il/)).
- **Does it apply to you? Partly.** Experts are read with `pread` and there is no stated write path during inference. But `doctor` warns that 8 GB Macs will page, and paging writes to the SSD.
- **Do before launch:** add one README line, "Spillway only reads weights during inference; the only heavy writes are the one-time download `[check: and swap on 8 GB machines]`". If you can, measure bytes written per hour of use `[fill in]`.
- **Prepared answer:** "During generation Spillway only reads the weights, and reads don't wear flash. The writes are the one-time 104 GB download, plus swap if you run it on an 8 GB Mac, which `doctor` warns about. On 16 GB and up the plan is sized to avoid paging."

### 5. "The README/post reads like Claude wrote it."
- **How likely:** Likely. It reached the head of the thread on turbo-fieldfare and colibri on HN, and on freetoken on Reddit. Your exposure is `[check]`: your docs are very extensive and include an `llms.txt`, which readers may take as a sign.
- **Seen on comparables:**
  - turbo-fieldfare: "Claude was here." ([HN, 7 replies](https://news.ycombinator.com/item?id=49100542)).
  - colibri: "a new hallmark of AI generated text is using the word "honest" everywhere" ([HN, 6 replies](https://news.ycombinator.com/item?id=48857790)).
  - The counter-reaction is just as loud: "the amount of people whining that this was vibe coded" ([Reddit, 207 pts](https://www.reddit.com/comments/1us5m0g/_/owlnezn/)).
- **Does it apply to you? Unknown from PRODUCT.md.** `[check: wording of README and post]`
- **Do before launch:** write the Show HN text and first comment yourself, in a personal voice like colibri's "on my slow computer". Cut stock phrases ("honest numbers", "not a ceiling"). Answer replies by hand. If you used AI for code, say how in one line rather than waiting to be asked.
- **Prepared answer:** "I wrote this post myself. `[fill in: how AI tools were used in the code, if at all]` What I can vouch for is the test battery: goldens against a version-matched Python reference, and byte-equality across cache sizes and live resizes, run in CI on every release."

### 6. "Mac-only and one model. It'll be obsolete when the next model drops. Why not GGUF?"
- **How likely:** Likely. Platform support is the second-biggest bucket (13%, 5 of 6 comparables), and "single model" was a top-replied criticism of ds4. You are fully exposed by design.
- **Seen on comparables:**
  - turbo-fieldfare: "Can you add support for Windows and Linux by using GGUFs instead of MLX?" ([Reddit, 59 pts](https://www.reddit.com/comments/1vdbix4/_/p17qn39/)).
  - ds4: "This is a lot of effort spent on a single model which is likely to become obsolete when a different model comes out" ([HN](https://news.ycombinator.com/item?id=48142674)).
- **Does it apply to you? Yes.** It needs Apple Silicon and macOS 14+, and serves only `qwen3.8-flash-next:4bit`, with the "engine built around its geometry".
- **Do before launch:** state the scope in the title or first line so nobody feels misled. Have a roadmap answer ready.
- **Prepared answer:** "Deliberately narrow. Tuning to one model's geometry is how it fits in 33 GB, and the shared cross-layer cache and the knee measurement are model-specific. Other models: `[fill in]`. Linux/Windows: not planned `[fill in]`, since the engine is built on MLX."

### 7. "Why run a 125B at 4–8 tok/s when Qwen 3.8 27B fits in RAM and is fast, or a subscription is cheaper?"
- **How likely:** Possible. colibri's 159-point reply and ds4's "MoE in Q3 vs dense" question show it. HN's dislike of AI hype makes it a likely side argument. You are exposed on 16–24 GB Macs.
- **Seen on comparables:**
  - colibri: "its cheaper to buy 3 years of claude max 20x than a pc that can run inference at 4 tokens per second." ([Reddit, 159 pts](https://www.reddit.com/comments/1voy8x5/_/p3terhp/)).
  - ds4: "Is running a larger MoE model, even in Q3, actually better than a full dense model?" ([Reddit, 32 pts](https://www.reddit.com/comments/1usy9ie/_/owrldp5/)).
- **Does it apply to you? Partly.** You do not need to buy hardware (that is the point), but the slow tiers invite the comparison.
- **Prepared answer:** "If 27B does your job, use it. This is for when you want the bigger model's answers on the Mac you already own, privately and offline, at the cost of a disk download. `[fill in: one concrete task where Flash-Next beats 27B for you]`"

### 8. "No tool calling, so I can't use it with my coding agent. And `ollama run` doesn't even connect."
- **How likely:** Possible. Agentic coding is the main use in comparables' threads, and readers will try the Ollama CLI first. No comparable was hit on this exact gap.
- **Seen on comparables:**
  - ds4: "I've replaced gemini 3 flash preview with DeepSeek v4 flash for all of my personal use cases." ([HN](https://news.ycombinator.com/item?id=48142868)).
  - turbo-fieldfare: "every time I use it for coding it struggles with tool calling significantly." ([HN](https://news.ycombinator.com/item?id=49107140)).
- **Does it apply to you? Yes.** Tools, images, JSON schema and logprobs return a 400. The `ollama run` 0.32 `/api/show` request is rejected.
- **Do before launch:** fix `/api/show`. Do not say "Ollama-compatible" without the "Ollama clients and API; `ollama run` CLI `[fill in: fixed / not yet]`" qualifier.
- **Prepared answer:** "Chat and generate work from curl, Open WebUI and the OpenAI SDKs. Unsupported features return a clear 400 instead of being silently dropped. Tool calling is `[fill in: roadmap]`."

## Also likely to come up
1. "Cool hack, but nobody will use this for real inference." This is the premise objection; colibri's top reply had 314 points ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owlshzm/)).
2. "How do you pick which experts stay cached: LRU, frequency, prediction? And where does the 32 GB n-gram table live?" PRODUCT.md names the n-gram table but not how it is handled, so: `[fill in]`.
3. "How does this compare to turbo-fieldfare, colibri, DwarfStar4, flash-moe?" Asked on turbo-fieldfare ([HN](https://news.ycombinator.com/item?id=49099030)) and colibri ([HN](https://news.ycombinator.com/item?id=48853379)).
4. "Why MLX and Swift and not a llama.cpp backend or GGUF?" This is the component question (see obj. 6). Your answer is the partial-mmap limitation in MLX, which is your own finding.
5. Wishes: use the MTP head to prefetch experts from SSD ([HN](https://news.ycombinator.com/item?id=49100546)); tool calling for coding agents; DeepSeek V4 Flash or Qwen 3.8 27B support.
6. "Your MTP section says new in 0.2.0, but your comment says MTP is next. Which is it? And ×1.5–1.9 is calculated, not measured." Readers turn the maker's own numbers against them. Turbo-fieldfare readers also noted "verification is just fancy prefill" ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p18nci2/)).
7. "Failed on macOS 14/15 for me." The runtime is untested there, and a turbo-fieldfare HN reader hit a macOS 15 build issue: "With my M1 MBA, I am still on macOS 15." ([HN](https://news.ycombinator.com/item?id=49099858)).
8. "I have 128 GB. Should I use this or just load the whole model?" Asked on turbo-fieldfare ([HN](https://news.ycombinator.com/item?id=49098788)). Your answer is that there was no gain from 34 to 84 GB, but oMLX at full RAM is the real comparison.
9. "Will a fanless MacBook Air throttle on a long run?" ([HN](https://news.ycombinator.com/item?id=49099145)).
10. "104 GB download plus a 512 GB-disk minimum. Where do the weights come from, and who runs the mirror?" Colibri readers asked how the weights get pulled ([HN](https://news.ycombinator.com/item?id=48860093)). Your mirror plus the Hugging Face fallback needs a one-line answer: `[fill in: who hosts the mirror]`.
11. "I ran an AI security review on the repo before installing; what does the `curl | sh` installer do, and is there telemetry?" On turbo-fieldfare, a pasted AI security review drew replies ([HN](https://news.ycombinator.com/item?id=49101119)). PRODUCT.md has no telemetry or data statement, so add one.
12. "What's your relationship to this?" ([Reddit](https://www.reddit.com/comments/1vv6v00/_/p58s1m4/)). Say in the first line that you are the author and that it is a solo project.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill / "running things where they shouldn't run" | colibri: "I love seeing people run things where they weren't meant to be run." ([HN](https://news.ycombinator.com/item?id=48852912)); "You’re a mad man - thank you!" ([HN](https://news.ycombinator.com/item?id=49099894)) | Yes |
| The idea itself | turbo-fieldfare: "I always wondered why we need to shove the entire model into memory" ([HN](https://news.ycombinator.com/item?id=49100736)); "it should be possible to do something like Colibri/TurboField" ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p17r7uj/)) | Yes |
| It works when tried (people post their own numbers) | turbo-fieldfare: "It does exactly what it says it does." ([HN](https://news.ycombinator.com/item?id=49099217)) | Yes, if the tiers hold up on real machines |
| Leaves RAM for the rest of your work | turbo-fieldfare: "No more unloading models when I need more RAM for work? Hell yea." ([HN](https://news.ycombinator.com/item?id=49105161)) | Yes: auto mode caps at 33 GB and resizes live under memory pressure |
| Defenders' answer to "nobody will use this" | "The quoted figure of 0.1 tps equates to over 8000 tokens per day." ([Reddit, 218 pts](https://www.reddit.com/comments/1us5m0g/_/owmw71z/)). At 12 tok/s you have a far stronger version of this. | Yes |
| A purpose-built cache beats plain mmap | Defender on colibri: "A blind on-demand read is way different than a purpose built implementation with a cache in between." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owmkqww/)) | Yes, if you publish the comparison (gap 1) |
| Free, open source, local | Local and private plus free and open source are among the reasons colibri and turbo-fieldfare took off (case files) | Yes: MIT, runs on localhost |
| Drop-in endpoint for existing clients | Inferred from your product: Ollama/OpenAI API on 11434, works with Open WebUI and the SDKs | Partly (the `ollama run` CLI is pending) |
| `doctor` tells you the plan before a 104 GB download | Inferred from your product | Yes |
| Engineering rigour readers can check: byte-identical output across cache sizes, sha256-verified resumable download | Inferred from your product. Comparables' commenters praised measured numbers, not test suites, so lead with the numbers | Yes |

## Launch route
- **How the closest comparables spread:**
  - turbo-fieldfare: Show HN first, caught fire on HN the same day. "Show HN: Open-source engine running Gemma 4 26B in 2 GB RAM on any M-series Mac" got 919 points and 342 comments ([HN](https://news.ycombinator.com/item?id=49098510)). The r/LocalLLaMA follow-ups came after (104 and 295 points).
  - colibri: GitHub, then r/LocalLLM (369 points), then Show HN "Getting GLM 5.2 running on my slow computer" (937 points, [HN](https://news.ycombinator.com/item?id=48842459)) and r/LocalLLaMA (807 points). It caught fire 4 days after the first post, ignited by the maker, and big X accounts amplified it afterwards.
  - ds4: HN "DeepSeek 4 Flash local inference engine for Metal", 499 points ([HN](https://news.ycombinator.com/item?id=48050751)). The maker already had a large audience, so weight it less.
- **Recommended order:** Show HN first, as you plan. Your closest comparable caught fire on HN the same day with a numbers-first title, and you have no X audience stated. Post to r/LocalLLaMA the next day as a personal "I built this" post with the measured table and a link back. Post once per subreddit: comparables that cross-posted repeatedly drew "relationship to this project" questions. If you have an audience on X, post the `doctor` output and a short screen recording there, but HN and Reddit are where these products caught fire.
- **Title options**, modelled on turbo-fieldfare:
  - "Show HN: Spillway – run the 104 GB Qwen3.8-Flash-Next on a 48 GB Mac at 12 tok/s"
  - "Show HN: Spillway – Qwen3.8-Flash-Next (125B MoE) on Macs with 16–48 GB, experts streamed from SSD"

  Use "16 GB" only if you have measured it.
- **First comment:**
  - who you are (solo);
  - the measured 48 GB numbers and which tiers are estimates;
  - why not mmap, plus the llama.cpp/oMLX comparison;
  - known weak spots (prefill, 32k, no tools, `ollama run`);
  - an invitation to post `spillway doctor` output and decode speed;
  - the SSD-reads line.

  Keep the MTP story consistent with the README.
- **Follow-ups:** I can draft the Show HN post and first comment, or go deeper on any objection.

## Pre-launch checklist
- ★ Benchmark llama.cpp `--mmap` and oMLX against Spillway on the 48 GB Mac, at the same budget; publish the table (obj. 1).
- ★ Measure at least one 16 GB and one 24 GB Mac, or label every tier except 48 GB "estimated" in the post. Make the 16 GB vs 8 GB floor wording match across the post and the README (obj. 3).
- ★ Fix `ollama run` (`/api/show`), or qualify "Ollama-compatible" everywhere (obj. 8).
- Pick one MTP story: either "shipped, experimental, needs a conversion step" or "next". Do not say both.
- Add a time-to-first-token-by-prompt-length table, and lead with the prefix-cache result (obj. 2).
- Add an SSD line ("inference only reads") and a data/telemetry statement (obj. 4; also-likely 11).
- Explain decimal GB ("a 48 GB Mac shows 52") in the `doctor` output or README.
- Say who hosts the weight mirror.
- Credit what Spillway builds on in the README, prominently: MLX, the gated-delta file ported from mlx-swift-lm (MIT), the vendored community Python reference, and the community MLX 4-bit conversion `[check: credited in README]`.
- Test install, `doctor`, `pull` and `run` end to end on a clean Mac, including macOS 14 or 15, which have never had a runtime test.
- Write the post and replies in your own voice; disclose that you are the author (obj. 5).
