# Launch review: Spillway

## In one paragraph
Spillway is a single Swift/MLX binary that runs one model, Qwen3.8-Flash-Next 4-bit (125B MoE, 104 GB), on Apple Silicon Macs that cannot hold it in memory. It keeps a 3.8 GB trunk resident and streams experts from SSD. It speaks the Ollama and OpenAI APIs on localhost:11434. It is free, MIT-licensed and made by one developer. You plan a Show HN, and Reddit is likely next. Expect a technical, sceptical HN thread: in the platform benchmarks, HN comments are about 21% positive and 15% negative, with little polite filler. Your two closest comparables, turbo-fieldfare (Swift/Metal SSD expert streaming on Macs, Show HN with 919 points) and colibri (C SSD expert streaming, Show HN with 937 points plus 807 on r/LocalLLaMA), show what lands. People like a checkable "impossible" number, readers posting their own tok/s, and makers who are open about limits. They also show what gets attacked first: **"llama.cpp with mmap already does this / how is this different from turbo-fieldfare, Mference, ds4, colibri?"**, **"your numbers are estimates"**, **"will it kill my SSD?"**, **"the README reads AI-written"** and **"what can I actually use it for at this prefill speed?"**. Your weakest exposures are the "from 16GB" launch line, which rests on simulated tiers measured on one 48 GB machine, and the claim of Ollama compatibility while `ollama run` cannot connect. Your strongest assets are the measured mmap-vs-pread explanation, the memory knobs comparables' users asked for, and the `doctor` command.

## What I read
- **Your project:** `PRODUCT.md` (the only file; no code, README or repo was available, so every product fact below comes from that doc).
- **Comparable breakouts:**
  - **turbo-fieldfare**: the closest match. A solo developer, Swift/Metal on M-series Macs, streams MoE experts from SSD with `pread`, launched as a Show HN, ignited on HN the same day. 492 comments.
  - **colibri**: same technique (resident trunk plus experts streamed from NVMe) on a much bigger model, also a solo developer. Started on GitHub, ignited on Reddit after 4 days, then a Show HN. 685 comments.
  - **ds4** (antirez's DeepSeek V4 Flash engine for Metal): a single-model engine with an option to run models larger than RAM. Its maker is famous, so I gave it less weight.
  - **freetoken**: an expert-cache paper and product. It drew the "nothing new, baseline undocumented" attack.
  - **oMLX**: an MLX server for Apple Silicon that commenters already use for Qwen3.8-Flash-Next with MTP.
  - **Ollama v0.19**: MLX on Apple Silicon. It drew the API-compatibility and "credit llama.cpp" discussion.
  - **Coverage:** `checklist` scanned 2,482 HN and Reddit replies. I read about 250 in full, including targeted searches for mmap, SSD wear, Windows/Linux, other models, AI-written text, prefill/agents/tool calls, subscriptions, MTP and the Qwen3.8-Flash-Next threads across the whole corpus.
- **Data limits that matter here:**
  - Every comparable succeeded; the data shows what they were attacked for, not what sank others.
  - There is little discussion of Qwen3.8-Flash-Next itself, because it came out in late August.
  - There are no closed-source or paid comparables, but none are needed: Spillway is free.
  - Mference and Slipstream, two rival Mac SSD-streaming engines, appear only as Reddit posts, not as products in the index.

## Likely objections, most likely first

### 1. "llama.cpp with mmap already does this. And how is this different from turbo-fieldfare / Mference / ds4 / colibri / oMLX?"
- **Seen on comparables:** It led on both close comparables and was the critique quoted in turbo-fieldfare's case file. The "why not X" bucket appeared on 6 of 7 comparables. llama.cpp was the most-named alternative, on 5 products.
  - turbo-fieldfare: "Because llama.cpp will already run 26B in 2GB of RAM if you really want to (mmap enabled, repacking disabled)." ([HN](https://news.ycombinator.com/item?id=49099165))
  - colibri: "the burden is on the author to prove it's more valuable than llama.cpp + mmap." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owp3iz9/))
  - Also on turbo-fieldfare: "How does this compare to DwarfStar4?" ([HN](https://news.ycombinator.com/item?id=49099030)) and "There are a lot of SSD streaming engines these days." ([HN](https://news.ycombinator.com/item?id=49100546))
- **Does it apply to you?** Yes, and more than for the comparables, because you arrive after them.
  - A turbo-fieldfare port called Mference already ran "DeepSeek-V4-Flash 284B on 5.3GB of memory" on Macs (Reddit, 295 points).
  - A llama.cpp fork ("Slipstream") streams 35B–480B models on a 36 GB MacBook.
  - oMLX users already run Qwen3.8-Flash-Next on 128 GB Macs.
  - Your doc has a good answer for MLX's mmap. Stock `mlx_lm.load()` hit 48 GB of swap without producing a token, and MLX evaluates all 512 experts on a gather. But that answer does not cover **llama.cpp's** mmap or its `--cpu-moe` style offload, and the doc does not mention the other streaming engines.
- **Do before launch:**
  - Add a short "Compared with" section to the README, with measured numbers on the 48 GB machine: llama.cpp with mmap (and with expert offload, if it can run this model), stock MLX, and if possible Mference or Slipstream. Use the same prompt and the same lengths.
  - If llama.cpp cannot load this model's architecture yet, say so with the version you tried. A Reddit benchmark post on Flash-Next (oMLX and llama.cpp on an M4 Max) noted the `qwen4_exp` architecture was "not yet supported" in its tooling, so check the current state.
  - Credit turbo-fieldfare and colibri as prior art for the technique.
- **Prepared answer:** "MLX can't materialise part of a memory-mapped tensor: a top-10 expert gather evaluates all 512 experts, so plain mmap pulls ~100 GB, and stock `mlx_lm.load()` went 48 GB into swap without a token on my 48 GB machine. Spillway reads experts with `pread` into a fixed pool shared across layers. Against llama.cpp on the same Mac: [fill in: measured tok/s and peak memory, or 'llama.cpp does not support this architecture as of <version>']. turbo-fieldfare and colibri proved the idea; Spillway's focus is one big model with automatic memory sizing and a drop-in Ollama/OpenAI endpoint."

### 2. "Only measured on one 48 GB M5 Pro; the 8/16/24/32 GB numbers are made up"
- **Seen on comparables:** colibri's HN thread had a hands-on report calling the README's estimates slop. turbo-fieldfare's speed spread drew one of the most-replied questions. "claim_doubt" appeared on 6 of 7 comparables.
  - colibri: "That's way below the estimates in the README, which I assume are pure AI slop" ([HN](https://news.ycombinator.com/item?id=48858401))
  - turbo-fieldfare: "Where does this big a performance spread come from?" ([HN](https://news.ycombinator.com/item?id=49098799))
- **Does it apply to you?** Yes, clearly.
  - Your launch post says "starting from 16GB", but the 16 GB figure (~4 tok/s) comes from `doctor --sim-ram`. Only 48 GB was measured (PRODUCT.md, "Known limitations").
  - Your own doc says smaller Macs have slower SSDs, so the simulation probably flatters them.
  - turbo-fieldfare measured on an 8 GB M2 *and* an M5, and commenters still argued about it.
- **Do before launch:**
  - Get real runs on at least a 16 GB and a 24 GB Mac (friends or early testers).
  - Until then, make the headline the measured 48 GB result and label the tier table "simulated, not measured" in the post itself.
  - Add a one-command benchmark (e.g. `doctor` plus a fixed `run`) and invite readers to post results, as colibri did.
- **Prepared answer:** "Fair: only the 48 GB M5 Pro is measured. The other rows come from `doctor --sim-ram`, which applies the measured curve to smaller memory targets but can't model slower SSDs on base chips. Measured so far: [fill in: machines and tok/s]. If you have a 16 or 24 GB Mac, please post `doctor` output and a `run` timing."

### 3. "Does streaming 68 GB of experts from SSD kill my soldered Mac SSD?"
- **Seen on comparables:** It came up on colibri (HN and Reddit), turbo-fieldfare (HN and Reddit) and ds4 (Reddit). On colibri it was one of the most-replied top-level HN comments.
  - colibri: "what do users with soldered SSD do?" ([HN](https://news.ycombinator.com/item?id=48853358))
  - ds4: "Cool stuff! Does it kill SSD?" ([Reddit](https://www.reddit.com/comments/1u5mfaq/_/orlzdf6/))
  - Defenders answered it in the same threads, e.g. "repeated *reads* don't wear out flash memory. It's only writes that do." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owle5il/))
- **Does it apply to you?** Partly.
  - Decode streams experts with `pread`, which is reads only.
  - However, your own tier table says 8 GB machines "will page" (swap is writes).
  - The prefix cache (~1.2 GB) is not described as on disk or in memory.
  - Every Mac SSD is soldered.
- **Do before launch:**
  - Add a short "SSD wear" paragraph to the README: what is read per token, and whether Spillway writes anything during inference.
  - State that the 8 GB tier causes swap writes, and recommend 16 GB+.
- **Prepared answer:** "Inference only reads the weights; reads don't wear flash. Spillway writes [fill in: nothing / what, and how much] during a session. The exception is the 8 GB tier: `doctor` warns it will page, which means swap writes, so I don't recommend it for regular use."

### 4. "The README / post reads AI-written"
- **Seen on comparables:** Both closest comparables drew it in the head of the HN thread. turbo-fieldfare's "Claude was here." got 7 replies, and colibri's "honest" critique got 6. On Reddit it split the colibri thread.
  - turbo-fieldfare: "Claude was here." ([HN](https://news.ycombinator.com/item?id=49100542))
  - colibri: "a new hallmark of AI generated text is using the word "honest" everywhere" ([HN](https://news.ycombinator.com/item?id=48857790))
- **Does it apply to you?** Possibly; I could not read the README.
  - The doc describes an unusually large documentation set: an `llms.txt`/`llms-full.txt` map for AI agents, a design plan with a milestone tracker, and measurements including failed experiments.
  - HN readers take that volume and polish as a signal.
  - [check: does the README or the maker's first comment use stock LLM phrasing such as "honest numbers" or "not a ceiling"?]
- **Do before launch:**
  - Write the Show HN text and the first comment yourself, in your own voice. Keep them short, with numbers first.
  - If AI helped write the code or docs, say so in one plain line before someone asks.
- **Prepared answer:** "I used [fill in: which tools, for what]; the measurements, the design choices and this comment are mine. The failed experiments are in `<measurements doc>` if you want to check the work."

### 5. "~1 minute to first token on an 8k prompt and no tool calling: what can I actually use this for?"
- **Seen on comparables:** It was raised on the streaming engines' Reddit threads. Mference users found prefill unusable for agent harnesses, and turbo-fieldfare's HN thread complained about tool calling with the model it ran. The colibri thread was split on the use of slow local inference.
  - colibri thread (about Mference): "a call from pi agent with my agent.md and “hi” took apx 25 minutes to the first token." ([Reddit](https://www.reddit.com/comments/1voy8x5/_/p3tcb20/))
  - turbo-fieldfare thread: "the prompt processing currently restricts it very small prompts (<1024 tokens) (otherwise it's unusable)." ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p29ok3z/))
- **Does it apply to you?** Yes.
  - Your prefill is much better than Mference's (~125 tok/s, so 8k tokens take about 1 min on 48 GB and over 3 min on 16 GB).
  - But function calling returns HTTP 400 and context is capped at 32,768 tokens.
  - In this corpus, Qwen 3.8 users run it mostly in agent harnesses (OpenCode, pi, Hermes; the most-upvoted Qwen 3.8 threads are about agentic coding). Those harnesses need tool calls, and their system prompts alone are several thousand tokens.
- **Do before launch:**
  - Say plainly in the post what it is good for today: chat, one-shot questions, scripts through the OpenAI SDK, overnight batch jobs. Say that agents/tool calls are not supported yet.
  - If tool calling is close, it is the most valuable feature to land before launch.
- **Prepared answer:** "Today it's for chat and API calls without tools: Open WebUI, curl, OpenAI SDK scripts. Tool calling returns a clear 400 instead of silently failing; it's [fill in: planned / in progress / not planned]. The prefix cache keeps follow-up turns cheap (6.0 s vs 25.8 s on turn eight at a 16 GB target), but a big first prompt is still slow: ~1 minute for 8k tokens on 48 GB."

### 6. "Mac-only and one model only. Windows/Linux via GGUF? Qwen 3.6 35B / DeepSeek V4 Flash / GLM?"
- **Seen on comparables:** "platform_support" was the second-largest bucket (14.5% of comments on average, 6 of 7 comparables). On turbo-fieldfare it was the top Reddit reply, and support for other models was the most common wish. Someone ported it to another model within two days because it "only supported that one model".
  - turbo-fieldfare: "Can you add support for Windows and Linux by using GGUFs instead of MLX?" (59 points, plus a 52-point "+1") ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p17qn39/))
  - turbo-fieldfare: "Is there a pipeline or approach to do this to any model?" ([HN](https://news.ycombinator.com/item?id=49099958))
- **Does it apply to you?** Yes. The doc says "Apple Silicon Mac, macOS 14+", one model only ("engine built around its geometry"), and one model process at a time.
- **Do before launch:** Put scope and roadmap in the README's first screen: Mac-only because of MLX/Metal, one model, and what would need to change to add another [fill in: is a second model planned?].
- **Prepared answer:** "Mac-only by design: it's built on MLX and Apple's unified memory. It targets one model because the cache is sized to its geometry (48 layers × 512 experts, 10 active). Adding a model means [fill in: what it takes]. For Windows/Linux, colibri and llama.cpp are the projects to look at."

### 7. "I have a 128 GB Mac. Why cap at 33 GB instead of loading it all?"
- **Seen on comparables:** It came up on both close comparables as "what if I have enough RAM?", and oMLX users already run this exact model fully loaded on 128 GB M4 Max machines.
  - turbo-fieldfare: "What if there is enough RAM to fully load the model?" ([HN](https://news.ycombinator.com/item?id=49098788))
  - colibri: "have you tested this on a machine where the entire model and context fit in RAM ?" ([HN](https://news.ycombinator.com/item?id=48852402))
- **Does it apply to you?** Yes.
  - Your doc says "a 128 GB Mac gets the same plan as a 48 GB one", because the 34–84 GB sweep showed no gain.
  - That sweep ran on a 48 GB machine (above ~33 GB it must be relying on swap or page cache), so it does not show what a 128 GB Mac would get from 100 GB resident. [check: how a 34–84 GB sweep was run on a 48 GB machine]
- **Do before launch:** Either measure on a 96/128 GB Mac against oMLX or llama.cpp with the model fully loaded, or say plainly: "if your Mac can hold the whole model, use a full-load engine".
- **Prepared answer:** "If your Mac holds all 104 GB plus context, a full-load engine like oMLX will likely be faster; Spillway is for Macs that can't. The 33 GB cap is where my measured curve flattened on the 48 GB machine: [fill in: how the 34–84 GB points were measured]. `--memory-gb` lets you go above 33 if you want to test."

### 8. "`ollama run` doesn't even connect, so it isn't Ollama-compatible"
- **Seen on comparables:** Day-one breakage ("doesnt_work") appeared on 6 of 7 comparables. On turbo-fieldfare the first hands-on HN replies were about compile and OS problems.
  - turbo-fieldfare: "With my M1 MBA, I am still on macOS 15. To compile it, just remove the two lines" ([HN](https://news.ycombinator.com/item?id=49099858))
  - turbo-fieldfare: "Do I understand correctly that Ollama doesnt do that, and that’s why responses hang forever on a M3 running the same model through Ollama?" ([HN](https://news.ycombinator.com/item?id=49099894)). This shows readers will try it straight from Ollama habits.
- **Does it apply to you?** Yes, and on several points.
  - Your doc lists "The Ollama CLI cannot connect yet (`ollama run` 0.32 sends an `/api/show` request the strict validator rejects)". Yet the pitch says Ollama-compatible.
  - The runtime is untested on macOS 14 and 15.
- **Do before launch:**
  - Fix `/api/show` before posting; it is a known, single-endpoint gap.
  - Test the runtime on macOS 14 or 15, or change the stated requirement to the version you actually ran.
  - Run the full install → `doctor` → `pull` → `run` → `serve` path on a clean Mac.
- **Prepared answer (if not fixed):** "Right, `ollama run` 0.32 calls `/api/show`, which Spillway rejects; fix is [fill in: status]. Open WebUI, curl and the OpenAI SDKs work today against localhost:11434 with model `qwen3.8-flash-next:4bit`."

## Also likely to come up
1. "Just use an API / run Qwen 3.8 27B that fits in RAM." This premise was drawn on colibri: "its cheaper to buy 3 years of claude max 20x than a pc that can run inference at 4 tokens per second." ([Reddit](https://www.reddit.com/comments/1voy8x5/_/p3terhp/)) and "Seriously, just use an API if you’re at this stage of desperation." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owlc8c3/)). You have no answer yet on why the 125B MoE beats the dense 27B for a 24–48 GB Mac owner. [fill in: quality comparison]
2. "How does the cache decide which experts to keep, and what happens when two busy layers compete for slots?" Your doc says busy layers "borrow slots", but gives no eviction rule.
3. "Where does the 32 GB n-gram table live: streamed, resident or dropped?" The doc lists it as one of the two big pieces but never says how it is handled.
4. "Why MLX and not llama.cpp/GGUF or plain Metal like turbo-fieldfare?" This is the "why this component" question. The mmap answer covers part of it.
5. "MTP is 'new in 0.2.0' in the README but 'what comes next' in your comment; which is it?" Commenters also argue MTP verification "is just fancy prefill" ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p18nci2/)). And the ×1.5–1.9 is arithmetic, not an A/B.
6. "'No Python at runtime', but MTP needs a Python script, a repo clone and a 4.9 GB download?"
7. Wish: "Add tool/function calling so it works with OpenCode / pi / Claude Code-style harnesses."
8. Wish: "Use the MTP head to prefetch experts from SSD." This was proposed on turbo-fieldfare: "The same MTP head could also be used to speculative prefetch the expert weight" ([HN](https://news.ycombinator.com/item?id=49100546)).
9. Wish: "Raise the 32k context cap", or "a knob to trade cache for longer context".
10. "Will a fanless MacBook Air throttle on a long run?" This was asked on turbo-fieldfare ([HN](https://news.ycombinator.com/item?id=49099145)). You have no thermal data.
11. "A 104 GB download at ~40 MB/s, plus 110 GB free disk, on a 256 GB base Mac? Not for people like me." This was drawn on colibri: "can "ordinary people" afford 24GB of ram and half a TB of NVME ssd?" ([HN](https://news.ycombinator.com/item?id=48853795)).
12. "Is the 4-bit community conversion any good, and who made it?" The weights are a third-party MLX quant; quant quality fights led the ds4 Reddit threads.
13. "I pasted the repo into an LLM for a security review; here's what it says about the `curl | sh` installer." This exact move appeared on turbo-fieldfare ([HN](https://news.ycombinator.com/item?id=49101119)). Have the attestation instructions ready.
14. On Reddit: "What's your relationship to this project?" freetoken's top reply was exactly that ([Reddit](https://www.reddit.com/comments/1vv6v00/_/p58s1m4/)). Post from your own account and say you are the author.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The idea: big model, small memory | turbo-fieldfare: "I always wondered why we need to shove the entire model into memory" ([HN](https://news.ycombinator.com/item?id=49100736), the most-replied comment) | Yes |
| Plain goodwill for a hacker running things where they don't fit | colibri: "I love seeing people run things where they weren't meant to be run." ([HN](https://news.ycombinator.com/item?id=48852912)); turbo-fieldfare: "You’re a mad man - thank you!" ([HN](https://news.ycombinator.com/item?id=49099894)) | Yes |
| Works when tried: readers post their own numbers | turbo-fieldfare: "Got 48 tok/s decode at 1.9 GB RSS (2.4 GB peak)" ([HN](https://news.ycombinator.com/item?id=49105161)) | Partly: only if the download, install and `doctor` path work first time for people on smaller Macs |
| The approach and its explanation (pread vs mmap) | turbo-fieldfare's maker explaining mmap vs `pread` drew engaged follow-ups; a commenter added "Biggest problem here is throughput-vs-latency." ([HN](https://news.ycombinator.com/item?id=49101455)) | Yes: your MLX mmap failure and pool design are exactly this kind of material |
| A personal use: keep a big model running without giving up the Mac | turbo-fieldfare: "No more unloading models when I need more RAM for work? Hell yea." ([HN](https://news.ycombinator.com/item?id=49105161)) | Yes: auto mode never takes the whole machine, and live resizing yields memory every 15 s |
| The defenders' answer to "too slow / just use an API" | colibri: "The quoted figure of 0.1 tps equates to over 8000 tokens per day." ([Reddit](https://www.reddit.com/comments/1us5m0g/_/owmw71z/), 218 points) | Yes: at ~12 tok/s the argument is far stronger than for colibri |
| The direction for local AI: big MoE plus streaming | turbo-fieldfare: "I think big MoE + weight streaming is what will make local AI thrive!" ([Reddit](https://www.reddit.com/comments/1vdbix4/_/p17r7uj/)) | Yes |
| Free, open, local | colibri and turbo-fieldfare were both tagged "Local and private" and "Free and open source" in their case files | Yes (MIT, localhost only) |
| The memory knob comparables' users asked for | Asked of a turbo-fieldfare port: "Could you make the amout of RAM configurable" ([Reddit](https://www.reddit.com/comments/1vbp8te/_/p0wt4fb/)); inferred from your product: `--memory-gb`, auto mode and the printed plan | Yes |
| `doctor`: know before a 104 GB download whether it will work | Inferred from your product (no comparable shipped this) | Yes |

## Launch route
- **How the closest comparables spread:**
  - **turbo-fieldfare** started on HN and ignited there the same day, launched by the maker. The post was "Show HN: Open-source engine running Gemma 4 26B in 2 GB RAM on any M-series Mac", with 919 points and 342 comments ([HN](https://news.ycombinator.com/item?id=49098510)). r/LocalLLaMA then picked it up through a third-party post (104 points) and the follow-up ports.
  - **colibri** started on GitHub, then the maker posted on r/LocalLLM ("I managed to run GLM-5.2 (744B MoE) on a humble 25 GB RAM laptop — pure C, experts streamed from disk", 369 points). It ignited 4 days later through a third-party r/LocalLLaMA cross-post (807 points), then got a Show HN ("Getting GLM 5.2 running on my slow computer", 937 points). X accounts and YouTube amplified it afterwards.
  - **ds4** spread from a famous maker's X account. That route does not transfer to you.
- **Recommended order:**
  - Show HN first, which matches your plan and the closest comparable.
  - If you have no audience on X, skip it as a starting point.
  - Post to r/LocalLLaMA yourself 1–2 days later, as the author. Use measured numbers from more than one Mac, and include the "compared with llama.cpp" table. That subreddit will lead with "will it run on my Mac", Windows/GGUF and SSD wear.
  - Post once per community.
  - If you already post on r/LocalLLaMA with some reputation, colibri's order (Reddit first, then HN) is equally proven.
- **Title options (checkable numbers, like the winners):**
  - "Show HN: Spillway – run the 104 GB Qwen3.8-Flash-Next on a 48 GB Mac at 12 tok/s"
  - "Show HN: Running a 125B MoE on a 48 GB Mac by streaming experts from SSD (Swift, MLX)"
  - Leave "from 16 GB" out of the title until it is measured.
- **First comment should say:**
  - Who you are (solo, personal project).
  - Measured machine and numbers versus simulated tiers.
  - Why not mmap, in three lines.
  - What it is not for yet: tool calls, prompts over 32k, non-Mac.
  - Credit to turbo-fieldfare/colibri and to mlx-swift-lm for the ported file.
  - An invitation to post `doctor` output and tok/s from other Macs.
- I can draft the Show HN post and first comment, or go deeper on any objection.

## Pre-launch checklist
- [ ] Measured runs on at least one 16 GB and one 24 GB Mac; until then, drop "from 16GB" from the post and mark the tier table as simulated.
- [ ] A "Compared with" table on the 48 GB machine: llama.cpp mmap/expert offload (or "unsupported as of <version>"), stock MLX, and if possible Mference or Slipstream.
- [ ] Credit prior art prominently in the README (turbo-fieldfare, colibri), alongside the existing credit for the mlx-swift-lm file and the vendored Python reference.
- [ ] Fix `/api/show` so `ollama run` connects, or stop saying "Ollama-compatible" without the caveat.
- [ ] Test the runtime on macOS 14/15, or raise the stated minimum.
- [ ] Run the full clean-machine path: `curl | sh` install → `doctor` → `pull` (interrupt and resume once) → `run` → `serve` with Open WebUI. Check every README link.
- [ ] An SSD-wear paragraph: reads only during inference; [fill in: any writes]; 8 GB tier swaps.
- [ ] Settle the MTP story: one consistent line across the README and the launch comment, with "calculated, not A/B-tested" next to ×1.5–1.9.
- [ ] Say in the README how the 32 GB n-gram table is handled, and how cache slots are evicted and borrowed.
- [ ] A one-line "what it's for / not for yet" (no tool calls, 32k cap, slow first prompt).
- [ ] Write the post and replies yourself; disclose AI help in one line if any; post from your own account and say you are the author on Reddit.
- [ ] [check: whether the name "Spillway" is already used by a known product or package. I could not verify this offline.]
- [ ] Optional, but the most-requested feature on comparables: a reproducible benchmark command readers can run and paste.
