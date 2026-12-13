# Launch review

**Product:** Spillway, which runs the 104 GB Qwen3.8-Flash-Next (4-bit) on Macs with less memory by streaming experts from the SSD.

## In one paragraph
Spillway is a single Swift/MLX binary that runs one 125B mixture-of-experts model on Apple Silicon Macs that cannot hold it in RAM. It keeps a 3.8 GB trunk resident and streams routed experts from the SSD into a fixed cache. It serves the model on localhost through Ollama- and OpenAI-compatible APIs. The audience is local-inference enthusiasts on Macs, the r/LocalLLaMA and HN crowd. The engineering will land well. The "why not mmap" explanation, the GB-by-GB sweep showing a knee at 33 GB, byte-identical output across cache sizes, sha256-pinned downloads, signed provenance, explicit HTTP 400s and a measurements doc that includes failed experiments are exactly what technical readers reward. Expect the first attacks on the headline, not the engineering. "From 16 GB" is a projection from one 48 GB machine, and at ~4 tok/s (with minutes of prefill on long prompts) many readers will call it unusable. The next attacks will be "why not llama.cpp / Ollama / LM Studio with offloading?", the one-model-only scope, `curl | sh`, and an MTP feature the post calls shipped while the maker's comment calls it future work. Fix the claims before posting. Most of the rest can be answered.

## What I read
- **Your project:** `PRODUCT.md` only. It is the product doc for an unreleased tool. There is no code, README, post draft or measurements doc in the folder, so I relied on the doc's description of them.
- **Comparable products I know of, and the limits of that knowledge:** llama.cpp (mmap-backed loading, partial GPU offload, per-tensor overrides used to keep MoE experts off the GPU), Ollama and LM Studio (both wrap llama.cpp and/or MLX), mlx-lm, Apple's "LLM in a flash" paper on flash-streamed weights, and MoE-offloading projects such as KTransformers and PowerInfer. My knowledge has a cutoff and I had no web access. I cannot confirm how these tools handle this specific model today, or whether Qwen3.8-Flash-Next already has llama.cpp/GGUF support. I also have no comment dataset, so the reactions below are reasoned predictions, not quotes.

## The product itself
- **Who it is for, and what they do today:** Mac owners who want a frontier-scale open MoE model running locally. Today they either buy a 128 GB+ Mac, run a much smaller model or lower quant, use llama.cpp/LM Studio and accept heavy swapping or mmap thrash, or use a hosted API.
- **Is the need real?** Strong, but for a narrow group. "Run a model bigger than my RAM" is a recurring wish in local-LLM communities, and Mac users are a large share of them. The catch is that the payoff depends on speed. At 12 tok/s on 48 GB it is a genuine capability. At 3–4 tok/s on 8–16 GB it reads as a demo.
- **Already out there:**
  - **llama.cpp / LM Studio / Ollama:** ahead on model breadth, GGUF quant choice, community and familiarity. Behind (per your doc) on MoE-aware expert caching for this model on Macs, since a naive mmap/full-load path swaps heavily. Whether they are behind on this exact model is the open question readers will test.
  - **mlx-lm:** ahead on Python ecosystem and model breadth. Behind on this case: your doc reports `mlx_lm.load()` hit 48 GB of swap without producing a token.
  - **Hosted APIs serving Qwen:** ahead on speed, context and features (tools, JSON mode). Behind on privacy, offline use and cost at volume.
  - **Buying more RAM:** the honest substitute for anyone who can afford it.
- **What gets products like this picked up:**
  - A big number on ordinary hardware: **have** (104 GB on 48 GB at 12 tok/s).
  - Drop-in API compatibility: **partly**. OpenAI SDK and Open WebUI work, but the Ollama CLI does not yet.
  - Reproducible benchmarks across many machines: **partly**. The method is excellent, but there is one machine.
  - A one-command install: **have**, though it is `curl | sh`.
  - Short time to first result: **missing**. A 35-minute to 9-hour download comes first.
  - A demo video or GIF: **missing**.
  - Support for more than one model: **missing**.
- **What would stop a willing user:** about 110 GB of free disk (most base Macs have 256 GB), the download time, trust in `curl | sh` plus third-party mirrored weights, speed on small Macs, and the missing tool calling for agent and coding use.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Headline claims run ahead of measurements | "From 16GB" in the post vs README floor of 8 GB; every tier except 48 GB is simulated; smaller Macs have slower SSDs (obj. 1) | Hurts (credibility) | Lead with the measured 48 GB number; label other tiers as estimates; get 1–3 community runs on 16/24/32 GB before or during launch (small) |
| ★ MTP status contradicts itself | README says new in 0.2.0; maker comment says it is next; speedup is arithmetic, not A/B; needs Python, contradicting "no Python" (obj. 5) | Hurts (credibility) | Call it "experimental, off by default" everywhere and drop ×1.5–1.9 from claims until A/B'd (small) |
| ★ Ollama CLI cannot connect | `ollama run` 0.32 fails on `/api/show` (obj. 6) | Hurts (it's the "drop-in" claim) | Ship the `/api/show` fix before launch, or stop saying "Ollama compatible" without qualification (small) |
| No comparison against llama.cpp / LM Studio on the same machine | None in the doc (obj. 2) | Hurts | One table: same Mac, same model if available in GGUF, tok/s and peak RAM (medium) |
| Disk and download are the real gate | ~110 GB free, 35 min–9 h (obj. 4) | Blocks adoption for 256 GB Macs | Say it in the first lines; support weights on an external SSD if not already, and state the speed cost (small–medium) |
| No demo | "No demo video or separate website" | Cosmetic–hurts | 30–60 s unedited terminal recording on the 48 GB Mac, with `doctor` output and real tok/s (small) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "It says 16 GB but you only tested on a 48 GB M5 Pro. 4 tok/s with a 3-minute wait is not 'running' it."
- **How likely:** Very likely. Headline-vs-fine-print gaps are the first thing HN and r/LocalLLaMA go after. Someone with a 16 GB Air will try it within hours.
- **Why I expect it:** The post says "starting from 16GB", but only 48 GB was measured. The 8/16/24/32 GB rows come from `doctor --sim-ram`, and smaller Macs have slower SSDs, so the estimates may be optimistic. Your own doc says an 8k-token prompt takes 3+ minutes before the first token on 16 GB.
- **Does it apply to you?** Yes.
- **Do before launch:** Make the headline the measured fact ("104 GB model on a 48 GB Mac, 12 tok/s measured"). Present the tier table as "estimates from one machine; please post your numbers". If you can borrow a 16 GB or 24 GB Mac for one real run, do it. Add a pinned "report your machine" issue. Also settle the 8 GB vs 16 GB floor so the post and README agree.

### 2. "Why not just use llama.cpp / LM Studio / Ollama? llama.cpp already mmaps, and you can keep MoE experts on CPU."
- **How likely:** Very likely. This is the default question for any new local-inference engine.
- **Why I expect it:** These tools have had MoE expert offload and mmap-based loading for some time, and readers will assume they cover this.
- **Does it apply to you?** Partly. You have a strong technical answer about MLX (why mmap fails, the `mlx_lm.load()` swap result) but no head-to-head with llama.cpp on the same machine.
- **Do before launch:** Add a short "Why not X" section with measured numbers against llama.cpp (or LM Studio) on the 48 GB Mac. If no GGUF of this model exists, say so; that is itself the answer.
- **Prepared answer:** "On Apple Silicon with MLX, a top-10 expert gather evaluates all 512 experts in the layer, so an mmap approach pulls ~100 GB and fails. Stock `mlx_lm.load()` hit 48 GB of swap without a token. Spillway reads only the routed experts with `pread` into a shared cache sized to the measured speed knee. [Head-to-head numbers vs llama.cpp here.]"

### 3. "Won't this wear out my SSD?"
- **How likely:** Very likely. It comes up on every SSD-streaming or offloading post, and Mac SSDs are soldered.
- **Why I expect it:** "Streamed from SSD" triggers it automatically.
- **Does it apply to you?** Mostly no. Expert streaming is reads (`pread`), and flash endurance is consumed by writes. The doc doesn't state the write side, though: is there any swap, prefix-cache spill or temporary file?
- **Prepared answer:** "Streaming is read-only. Experts are `pread` into a RAM cache, and SSD wear comes from writes, not reads. Spillway writes the weights once at download, and the auto plan stays below the Metal limit specifically to avoid swapping. On 8 GB Macs `doctor` warns that the system will page, and paging does write, so we don't recommend that tier." Check that this is literally true before posting it.

### 4. "110 GB free disk and a multi-hour download for one model? My Mac has 256 GB."
- **How likely:** Likely.
- **Why I expect it:** The disk cost is bigger than the RAM cost for most of the "from 16 GB" audience. Base MacBook Airs ship with 256 GB.
- **Does it apply to you?** Yes. Your doc already says disk is the first constraint and 512 GB is the realistic minimum.
- **Do before launch:** Put disk and download time in the first lines of the README and post. State whether weights can live on an external Thunderbolt/USB SSD and what that does to tok/s. That is the obvious follow-up question, and if it works it widens the audience a lot.

### 5. "The post says MTP speculative decoding is in 0.2.0, the comment says it's coming next, and the 1.5–1.9× is just math. Also, 'no Python'?"
- **How likely:** Likely. Careful readers on HN check claims against the README.
- **Why I expect it:** The README at the launch commit and the maker comment disagree. The speedup is calculated, not measured. Enabling MTP needs a Python script from a repo clone plus a 4.9 GB extra download, which cuts against "one Swift binary, no Python".
- **Does it apply to you?** Yes.
- **Do before launch:** Pick one story. The simplest is "experimental, off by default, requires a one-time Python conversion, speedup not yet measured". Remove ×1.5–1.9 from launch claims. Quote the 86% acceptance and the ×0.96 small-cache result only as measurements. Reword "no Python" to "no Python at runtime".

### 6. "Says Ollama compatible, but `ollama run` doesn't work."
- **How likely:** Likely. Ollama users will try it first.
- **Why I expect it:** It is in your known limitations: Ollama 0.32's `/api/show` request is rejected by your strict validator.
- **Does it apply to you?** Yes.
- **Do before launch:** Ship the fix. Otherwise, say "Ollama API compatible (Open WebUI, curl, OpenAI SDKs); `ollama run` CLI fix pending" everywhere the claim appears.

### 7. "`curl | sh` from a solo dev's GitHub, plus 104 GB of weights from a mirror I've never heard of? No thanks."
- **How likely:** Likely on HN, possible on Reddit.
- **Why I expect it:** `curl | sh` reliably draws a sub-thread. Weights come from "a mirror of a pinned revision" plus a community 4-bit conversion, not the official release.
- **Does it apply to you?** Partly. You have better answers than most: signed CI provenance, `gh attestation verify`, a build-from-source path that needs only Command Line Tools, and sha256 hashes compiled into the binary.
- **Prepared answer:** "Fair. You can build from source with `make build` (Command Line Tools only), or verify the release with `gh attestation verify`. The 24 weight files are checked against sha256 hashes compiled into the binary, so a tampered mirror fails the check. The mirror is [who runs it], pinned to revision [X] of [HF repo], and falls back to Hugging Face." Name the mirror operator in the README. "A mirror" with no owner invites suspicion.

### 8. "One model only? This will be obsolete when the next Qwen drops."
- **How likely:** Possible to likely.
- **Why I expect it:** Local-LLM users switch models often, and a single-model engine looks like a demo rather than a tool.
- **Does it apply to you?** Yes. The engine is built around this model's geometry.
- **Prepared answer:** "Deliberately, for now. The cache layout, the 33 GB knee and the goldens are all tuned to this model, and that's how it got from 'swaps without a token' to 12 tok/s. The approach (pread experts into a shared slot pool across layers) generalizes to other MoE models; [next candidates] are on the milestone tracker." Only promise what the design plan supports.

## Also likely to come up
- What is the 32 GB "n-gram table", is it ever loaded, and why is it part of the 104 GB? (The doc lists it but doesn't say how it is handled.)
- What is the quality loss of this community 4-bit conversion versus the official weights? Any eval numbers?
- Why does a 48 GB Mac show as 52 GB? (Decimal GB. Say so up front to avoid "your math is wrong".)
- No tool/function calling, so it can't drive coding agents. When is that coming?
- Is a 32k context cap and whole-prompt prefill too limiting for RAG or long documents?
- Has anyone run it on M1/M2/M3 or macOS 14/15? (Only the installer has been tested there.)
- Prefix cache not being bit-identical seems to undercut the "byte-identical" claim. (Answer: the claim is about cache *size*; say both plainly.)
- Will it run alongside other apps, and what happens under memory pressure? (Live resizing every 15 s is a good answer. Show it.)

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Honest, detailed engineering write-up | HN rewards "here's why the obvious approach failed" | Have: the mmap explanation, the swap result, the measurements doc with failed experiments |
| The 33 GB knee from a GB-by-GB sweep | Concrete, counterintuitive, measured | Have |
| Byte-identical output across cache sizes and resizes, enforced by a test | Signals correctness discipline, rare in hobby engines | Have |
| `doctor` showing the plan before a 104 GB download | Respects the user's time and disk | Have |
| Careful download: confirm, resumable, sha256-pinned, refuses if the disk is too small | People have been burned by half-finished 100 GB downloads | Have |
| Explicit 400 for unsupported features instead of silent ignore | Developers hate silent failure | Have |
| Single binary, no Python runtime, Swift/MLX native | Python env pain is a common complaint | Have (with the MTP caveat) |
| Signed provenance and a build-from-source path | Defuses `curl \| sh` | Have |
| Docs depth, including llms.txt | Appreciated by developers and agent users | Have |
| Numbers from many machines | Builds trust | Missing: one machine only |
| Demo video | Lets people judge speed without downloading 104 GB | Missing |

## Launch route
- **How products like this usually spread:** Local-inference engines typically start on r/LocalLLaMA (most qualified audience, people post their own benchmarks) and on Show HN (engineering story, broader reach). Then they spread through X/Bluesky reposts by local-LLM people and through users posting their tok/s on different Macs.
- **Recommended order for this product, and why:** Post on r/LocalLLaMA first, framed as "results + ask for numbers". That audience owns 16–32 GB Macs and will fill in your estimated tiers within a day. Post Show HN 1–3 days later with real multi-machine numbers in the README. That turns objection 1 from a weakness into a strength. If you only do one, do Show HN with the measured-only headline. Both posts need the maker online for the first several hours.
- **First post, title options:**
  - Show HN: Spillway – Run the 104 GB Qwen3.8-Flash-Next on a 48 GB Mac by streaming experts from SSD
  - Show HN: Spillway – a Swift/MLX engine that streams MoE experts from SSD (125B model, 12 tok/s on 48 GB)
  - r/LocalLLaMA: Running Qwen3.8-Flash-Next 4-bit (104 GB) on a 48 GB M5 Pro at ~12 tok/s – estimates for smaller Macs inside, please post yours
- **What the first comment should say:** Why mmap and `mlx_lm.load()` failed, in three sentences. What was measured (48 GB only) and what is estimated. The disk and download cost. SSD reads vs writes. The `curl | sh` alternatives (source build, attestation). What isn't supported (tools, images, `ollama run` for now). MTP's real status. Finish with a request for numbers from other Macs and a link to the measurements doc.

## Pre-launch checklist
- [ ] Headline uses only measured numbers; tier table labelled "estimates from one 48 GB machine"; 8 GB vs 16 GB floor consistent between post and README
- [ ] At least one real run on a 16/24/32 GB Mac (borrowed or community) if at all possible
- [ ] MTP described identically in README and maker comment; ×1.5–1.9 removed or marked "calculated"; "no Python at runtime" wording
- [ ] `ollama run` `/api/show` fix shipped, or "Ollama compatible" qualified everywhere
- [ ] Head-to-head numbers vs llama.cpp/LM Studio on the same Mac, or a clear statement of why none is possible
- [ ] Disk (~110 GB) and download time in the first lines; external-SSD support and its speed stated
- [ ] SSD-wear answer checked against the actual write behaviour (swap, temp files)
- [ ] Named owner of the weights mirror and the pinned HF revision in the README
- [ ] One-sentence explanation of the 32 GB n-gram table and of decimal GB
- [ ] Short unedited demo recording (doctor → run → tok/s)
- [ ] Credit visible in README: MLX, Apple's mlx-swift-lm (MIT, gated-delta port), the vendored community Python reference, the community 4-bit conversion, Qwen and its licence
- [ ] Install script, `pull`, `doctor`, `run` and `serve` with Open WebUI tested end to end on a clean Mac (ideally one on macOS 14/15 too)
