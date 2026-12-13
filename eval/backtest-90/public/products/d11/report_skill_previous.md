# Launch review: Vespera 2 (open-weights 12B image model, Base + 8-step Quick)

## In one paragraph
Vespera 2 is a 12B text-to-image model released as open weights in two checkpoints: an undistilled Base for LoRA training and research, and an 8-step, CFG-free Quick checkpoint for fast output up to 2K. It is aimed at creators, fine-tuners and companies, and it comes from a venture-backed company that also sells a hosted creative platform and an API. The closest launch in the data is Ideogram 4.0, another startup open-weights image model with a commercial-licence split, day-one ComfyUI support and a Qwen3-VL text encoder. Its thread is a clear warning. The six most-upvoted replies under its main r/StableDiffusion launch post were all about safety filtering ("safetymaxxed"), and the next wave was about the licence. People did come round, but only after a week of hands-on posts showed off the model's character knowledge and how well it trains LoRAs. Expect the same split for Vespera 2. **Reddit (r/StableDiffusion, r/LocalLLaMA) will be hostile at first and very practical.** People will ask whether it is censored, what the licence allows, how much VRAM it needs and whether it beats Z-Image or Flux 2. **Hacker News will be cooler and more sceptical.** Expect "SOTA by what measure?", "open weights is not open source", "is this an ad for your API?" and a side argument about AI images flooding the internet. Two things will land: the Base + Quick "train on Base, run on Quick" pairing, and real day-one ComfyUI/fal/trainer support. Your exposure is mostly in what the launch material leaves out: no VRAM figures, no licence threshold, no benchmark behind "most aesthetic", and nothing on what the safety guide actually filters.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, README or repo to inspect, so every statement about the product below comes from that document. Anything it does not state is marked `[fill in: …]` or `[check: …]`.
- **Comparable breakouts:**
  - **Ideogram 4.0** (`ideogram-4-0`): the closest. Startup open-weights text-to-image model, Qwen3-VL text encoder, ComfyUI on day one, non-commercial weights with a paid commercial licence, an API on the side. 415 comments, mostly r/StableDiffusion, plus one Show HN.
  - **Bonsai / Bonsai Image 4B** (`bonsai-prismml`): a startup releasing open image weights built on another model. Has an HN thread on the image model and r/LocalLLaMA and r/StableDiffusion threads.
  - **Mercury 2** (`mercury-2`): a funded startup model launch that took off on HN, with the co-founder answering in the thread. It also shows the r/LocalLLaMA backlash against "available via API".
  - **Moonshine** (`moonshine-open-weights-stt`): a startup open-weights model on Show HN. The top of its thread was "a rival beats you on the leaderboard".
  - **Kitten TTS** (`kitten-tts`): an open model on HN and Reddit with lots of "show samples on the HF page" and install-failure replies.
  - Also scanned: Sweep Next-Edit, and HN threads on Z-Image and Qwen-Image-2.0 (found as mentions).
  - Comments read: the checklist scanned 1,122 HN/Reddit replies across five comparables. I read about 400 closely (the full top 70 of Ideogram, about 80 HN image-model thread comments, plus targeted greps for censorship, licence, VRAM, speed, alternatives, training data and shilling).
- **Data limits that matter here:**
  - The dataset snapshot runs to June 2026 and today is December 2026. Which open model counts as the bar (Z-Image, Flux 2, Qwen-Image, Ideogram 4) will have moved, so re-check the rivals named below before launch.
  - There are very few big image-model launches in the set, because big labs (Black Forest Labs-scale, Alibaba, Tencent) are excluded. The HN evidence for image models specifically is thin: one Show HN mention for Ideogram, plus the Bonsai Image thread.
  - Every comparable succeeded, so this data shows what they were criticised for, not what sank other launches.

## Likely objections, most likely first

### 1. "Is it censored? Did you safetymax a local model?"
- **Seen on comparables:** 2 of 5. It was the entire head of Ideogram's launch thread: the six highest-scored replies (318, 220, 195, 112, 101 pts…) are about baked-in filtering.
  - Ideogram: "If you get this, it's not ComfyUI's fault, it's because they safetymaxxed the model." ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjj5e4/))
  - Bonsai Image, on HN: "I thought a big part of local/offline AI was sovereignty, unfiltered, and censorship/bias resistance." ([HN](https://news.ycombinator.com/item?id=48355760))
  - It also spilled into the premise: "What is the point of local releases if it's going to be just as censored as GPT/Nano Banana, if not more?" ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprl8gc/))
- **Does it apply to you?** Unknown, and that gap is itself the exposure. `PRODUCT.md` says the repo ships "a safety guide" but nothing about what the model refuses or filters, whether any filtering is trained into the weights, or whether it emits a placeholder image the way Ideogram did. A safety guide with no detail will be read as "they filtered it".
- **Do before launch:**
  - Say plainly in the README and the launch post what the open weights do and do not do: `[fill in: is any content filtering trained into Base/Quick, or is safety only a usage policy plus the hosted API's filter?]`.
  - If filtering is trained in, show what triggers it, and test that ordinary prompts (food, fashion, people in swimwear, cars) do not trip it. Ideogram users reported filtering on harmless prompts ("I can't even prompt a hamburger").
  - Check that the recommended ComfyUI workflow does not trigger false refusals. Ideogram's false refusals came partly from the wrong prompt format.
- **Prepared answer:** "The open weights `[fill in: are / are not]` filtered in the model itself. The safety guide in the repo covers `[fill in: what it covers]`. The hosted API and playground apply `[fill in: their filters]`, which do not ship with the weights. Base is not post-trained, so `[fill in: what that means for content behaviour]`."

### 2. "Open weights is not open source, so what does the licence actually let me do? Is this just a funnel to your API?"
- **Seen on comparables:** 3 of 5 drew a large licence/price share (Moonshine 13%, Ideogram 11%, Sweep 10% of comments).
  - Ideogram: "Watermarket, censored, no commercial license.. How about we skip this one" (77 pts, [Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjuy1u/))
  - Ideogram: "\"Non-Commercial\" basically means \"try it, waste your resources, give us hype publicity and get nothing but joy, FOR FREE!\"" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opkptyt/))
  - Ideogram: "Ideogram 4 is not open-source!" ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqpxjfm/))
- **Does it apply to you?** Yes.
  - `PRODUCT.md` calls the release "Vespera 2 open-source" and says "the most aesthetic open-source image model". Yet the weights ship under the "Vespera community licence", with a revenue threshold above which an enterprise licence is needed.
  - The threshold and prices are "Not stated in launch material", and so is the licence of the inference code.
  - You also run a paid platform and API serving the same model. That is exactly the setup commenters called an API funnel ("What could the endgame be for shilling an open-weights model?", [Reddit](https://www.reddit.com/comments/1twv7ec/_/oprfggr/)).
- **Do before launch:**
  - Say "open weights" everywhere, not "open source", unless the training code and data are released.
  - Put the revenue threshold as a number on the model card and the landing page: `[fill in: threshold]`.
  - State the inference-code licence in the repo: `[fill in]`.
  - Add a three-line "can I use this?" table: hobbyist, freelancer selling images, company under the threshold, company over it, and whether outputs are restricted.
  - Your licence is likely more permissive than Ideogram's non-commercial one. That is your best counter, so lead with it.
- **Prepared answer:** "Fair point: it's open weights, not open source. We're not releasing training data or training code. Under the community licence you can `[fill in: commercial use allowed below $X revenue; outputs are yours]`. Above `[fill in: $X]` you need the enterprise licence. The inference code is `[fill in: licence]`."

### 3. "How much VRAM does a 12B model need? Will it run on my 3090 / 16 GB card / Mac / AMD?"
- **Seen on comparables:** 5 of 5 drew platform and requirements questions (performance plus platform buckets average 22% of comments).
  - Bonsai Image, HN: "Anyone could pickup the minimal hardware requirements for this? Like both RAM and Storage?" ([HN](https://news.ycombinator.com/item?id=48347161))
  - Ideogram, for training: "I cannot get it running on less than 48gb GPU." ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqoqrgb/))
  - Off-Nvidia users on HN: "users that are off the blessed path in terms of not having Nvidia hardware like everyone assumes" ([HN](https://news.ycombinator.com/item?id=46969650))
- **Does it apply to you?** Yes. `PRODUCT.md` says "Specific GPU/VRAM requirements: Not stated in launch material" and "Time to first result: Not stated". At 12B you are larger than Ideogram's 9.3B, which already needed quantised builds (FP8, NF4, INT8) for 24 GB cards. You also use a Qwen3-VL text encoder, which adds its own memory.
- **Do before launch:**
  - Publish a table: VRAM for Base and Quick at 1024² and 2048², at BF16 and any quantised variant you ship (`[fill in]`), plus seconds per image on two or three named GPUs (`[fill in]`).
  - State Mac (MPS) and AMD (ROCm) status plainly: `[check: supported / untested]`.
  - Give minimum VRAM for LoRA training on Base with each listed trainer: `[fill in]`.
  - If you do not ship FP8/GGUF builds, say whether you will, or whether the community is welcome to.
- **Prepared answer:** "Quick at 1024² needs about `[fill in]` GB, and Base about `[fill in]` GB. On a `[fill in: GPU]` a Quick image takes `[fill in]` s. Quantised builds: `[fill in]`. Mac/AMD: `[fill in]`. For LoRA training on Base, `[fill in]` GB minimum with `[trainer]`."

### 4. "Why not Z-Image / Flux 2 / Qwen-Image / Ideogram 4? 'Most aesthetic' and 'SOTA' according to what?"
- **Seen on comparables:** 5 of 5 drew "why not X" or claim-doubt (together about 10% of comments). On Moonshine's Show HN the single most-replied comment was a rival beating it on a public leaderboard.
  - Moonshine: "According to the OpenASR Leaderboard [1], looks like Parakeet V2/V3 and Canary-Qwen (a Qwen finetune) handily beat Moonshine." ([HN](https://news.ycombinator.com/item?id=47145321))
  - Ideogram: "I predict ZIT and Anima are still on top for `woman` and `1girl` respectively." ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjhsl5/))
  - Bonsai Image HN: "Is there a benchmark of local image generation models?" ([HN](https://news.ycombinator.com/item?id=48347177))
  - Named in the comparables' threads: **Z-Image / Z-Image-Turbo ("ZIT"), Flux 2 / Flux 2 Klein, Qwen-Image (Qwen2512), Anima, Chroma, SDXL, Ideogram 4.0** itself, and on the closed side **Nano Banana, GPT image, Midjourney**.
  - From general knowledge, not in the data: Midjourney is the benchmark people use for "aesthetic". Expect the exact question "is it Midjourney-level?".
- **Does it apply to you?** Yes. `PRODUCT.md` makes three headline claims: "the most aesthetic open-source image model available", "state-of-the-art open-weights 12B", and "LoRAs trained on Base transfer well to Quick". It names no benchmark, arena score, human-preference study or side-by-side. Ideogram had a third-party arena result circulating on day one; you have nothing equivalent listed. Z-Image-Turbo also generates at 8–9 steps and was praised on HN for speed, so Quick's 8 steps is not unique.
- **Do before launch:**
  - Back "most aesthetic" with something checkable: a preference study with method and sample size, an arena score if you have one, or at least same-prompt, same-seed grids against Z-Image-Turbo, Flux 2 and Qwen-Image `[fill in: what exists in the technical report]`.
  - If you cannot back it, soften the HN title (see the launch route).
  - Show the LoRA-transfer claim with a before/after: the same LoRA on Base, then on Quick.
- **Prepared answer:** "The aesthetic claim rests on `[fill in: study/arena/method]`. Side-by-sides against Z-Image-Turbo, Flux 2 and Qwen-Image with identical prompts are in `[link]`. Where we're weaker: `[fill in: e.g. anime, text rendering]`. Where we think we're ahead: material, lighting and composition for design work."

### 5. "Is this an ad? A VC-funded company doing an AMA to sell its platform"
- **Seen on comparables:** 2 of 5, and both are the closest commercial ones.
  - Mercury 2 on r/LocalLLaMA (53 pts, the top reply): "\"Mercury 2 available via API\" F**K IT OFF!" ([Reddit](https://www.reddit.com/comments/1rep5bg/_/o7f6tir/))
  - Also Mercury 2: "There are plenty of other subs where companies can advertise their for-profit services." ([Reddit](https://www.reddit.com/comments/1rep5bg/_/o7fufyl/))
  - Ideogram: "All these posts raving about it are ideogram themselves or bots trying to get hype for a dead model." ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprq982/))
- **Does it apply to you?** Yes.
  - You are venture-backed (tens of millions raised) and run a paid platform.
  - The launch-day plan includes a company Reddit AMA, a ComfyUI livestream and ten "open source partner" logos.
  - The HN title as planned is "Vespera 2: SOTA open-weights 12B image model".
  - The platform also hosts third-party closed models (Nano Banana 2, Veo 3.1, Kling, GPT-IMG-2), so it is easy to read the release as marketing.
- **Do before launch:**
  - Lead every post with the weights and a working local command, not the platform, API or playground. Mention hosted options once, at the end.
  - Post the AMA from a clearly labelled staff account, check the subreddit's self-promotion rules, and post once per community.
  - Do not have staff, partners or new accounts upvote or post "this is amazing". Ideogram's thread spent days on "are these bots?".
  - Have the researchers who trained it answer on HN. Mercury 2's chief scientist answering technical questions was one of its most-replied comments ("Co-founder / Chief Scientist at Inception here. If helpful, I'm happy to answer technical questions", [HN](https://news.ycombinator.com/item?id=47146336)).
- **Prepared answer:** "Yes, we're a company, and the same model is on our API. The weights here are the full model, not a cut-down version: `[check: confirm the open weights equal the hosted Vespera 2]`. You can run it entirely locally with the command in the README; no account needed."

### 6. "'Trained from scratch'? It's a Qwen VAE and a Qwen3-VL text encoder. Credit them."
- **Seen on comparables:** 2 of 5.
  - Bonsai Image drew a credit fight: "They strategically omit any mention of the FLUX team or the original model." ([Reddit](https://www.reddit.com/comments/1togflk/_/oo1hj9k/))
  - On Ideogram, commenters went straight to the borrowed text encoder: "Its likely just the llm (Qwen3-VL-8B-Instruct)" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjno2c/))
- **Does it apply to you?** Partly. `PRODUCT.md` does name "Qwen Image VAE" and "Qwen3-VL as the text encoder", so the facts are disclosed. But "trained from scratch" sits right next to them, and readers will ask which parts were trained from scratch.
- **Do before launch:**
  - Phrase it precisely: "the 12B DiT was trained from scratch; it uses the Qwen Image VAE and Qwen3-VL text encoder, frozen/`[fill in]`".
  - Credit Qwen by name and link it on the model card and in the README.
  - Say which Qwen3-VL size is used: `[fill in]`.
- **Prepared answer:** "The DiT backbone is ours, trained from scratch, not a fine-tune of Flux or anything else. The VAE and text encoder are Qwen's, credited in the README; `[fill in: frozen or tuned]`."

### 7. "52 steps is slow, and the CLI defaults don't match your own recommendations"
- **Seen on comparables:** 2 of 5 on generation time.
  - Ideogram: "Wish it had faster generation times thought" ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprhc01/)), with a 3090 user reporting "1 minute 30 seconds to generate each image" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhizpq/))
  - Bonsai Image, HN: "the bottleneck when using diffusion models isn't storage space or memory, it's generation time" ([HN](https://news.ycombinator.com/item?id=48347808), 13 replies)
- **Does it apply to you?** Partly. Quick (8 steps) is your answer. But a real bug-in-waiting sits in the CLI options listed in `PRODUCT.md`:
  - The defaults are `--steps 28`, `--cfg 4.5`, `--checkpoint base`. That matches neither recommended recipe (Base: 52 steps, CFG 3.5; Quick: 8 steps, CFG 0.0, `--mu 1.15`).
  - Someone who runs `--checkpoint quick` and keeps the defaults gets 28 steps with CFG 4.5 on a CFG-distilled checkpoint.
  - `--width`/`--height` accept 1024–2048 for both checkpoints, but Base is trained only up to about 1K.
  - Those are the bad first images people will post.
- **Do before launch:**
  - Make the step, CFG and mu defaults depend on `--checkpoint` (Quick: 8 / 0.0 / 1.15; Base: 52 / 3.5).
  - Warn or clamp when Base is asked for more than about 1K.
  - Make sure the official ComfyUI templates and the fal endpoints use the same recipes.
- **Prepared answer:** "Use Quick for speed: 8 steps, no CFG, `[fill in]` s per image on a `[GPU]`. Base is for training and research, not final images. The CLI now picks the right settings for whichever checkpoint you choose."

### 8. "It's broken on day one: wrong workflow, missing files, washed-out results"
- **Seen on comparables:** 5 of 5 had "tried it and it failed" replies (8% of comments on average).
  - Ideogram: "I hated on Ideogram 4.0 when it first came out because of the initial workflow issues and the safety filter" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhfmfj/))
  - Bonsai Image, HN: "Does anyone ever get their stuff to actually work. Like actually load?" ([HN](https://news.ycombinator.com/item?id=48347622))
- **Does it apply to you?** Partly. The local quickstart needs `uv sync`, two separate safetensors downloads, and two environment variables set by hand before the first run. Any mismatch between the ComfyUI template, the fal endpoint and the CLI recipe (see #7) will produce bad first images that get blamed on the model.
- **Do before launch:**
  - Run the README quickstart on a clean Linux box and on Windows, with no cached models.
  - Have the script fail with a clear message when an env var is unset.
  - Load the official ComfyUI workflow from a fresh ComfyUI install on launch morning.
  - Keep someone on Discord/Reddit to post the corrected workflow within hours if anything breaks.
- **Prepared answer:** "If you're getting `[symptom]`, check that you're on Quick with CFG 0 and mu 1.15. The ComfyUI template is at `[link]`."

## Also likely to come up
1. "Ten open image models this month; why another one?" Ideogram drew "just a new hyped up model once again like ZIT" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhgtan/)).
2. "This just floods the internet with fake images." The HN Bonsai Image thread drifted there: "permanently polluting our information environment" ([HN](https://news.ycombinator.com/item?id=48352864)). Prepare one calm line and don't get drawn in.
3. "What was it trained on? Copyrighted work, artists?" Ideogram drew this on Reddit ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhnk69/)). `PRODUCT.md` says nothing about training data: `[fill in]`.
4. "Your samples show watermarks from other sites." Ideogram users found "visible watermarks that absolutely aren't their own" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjp1jq/)). Check your gallery and run 200 random prompts for stray stock-photo or Gemini watermarks.
5. "Do outputs carry a hidden watermark?" "I think they have hidden watermarks" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjkx7x/)). `[fill in: yes/no]`
6. "How does 'multi-layer feature aggregation' work, and what is mu / the timestep shift actually doing?" Every mechanism your doc names without explaining will get asked about on HN.
7. "Why Qwen3-VL as the text encoder? Can I swap in an abliterated one?" Ideogram's thread spent many comments on exactly this.
8. "Is it good at anime / `1girl` / photoreal people, or only design and architecture?" Ideogram was judged weaker for anime ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjhsl5/)). Your stated use cases (architecture, ads, automotive) will invite "so it's a stock-photo model".
9. "Is it Midjourney-level aesthetics?" (from general knowledge, not in the data). It's the obvious bar for an "aesthetic" claim.
10. Wish: "Release an edit / image-to-image model." Ideogram drew "I wish they release their edit model also soon." ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqijtoy/)). `PRODUCT.md` lists text-to-image only.
11. Wish: "Give us FP8 / INT8 / GGUF builds, and keep the BF16 weights up." Commenters made their own: "If I had access to the BF16 weights, I could make an INT8 quant" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqirpt9/)).
12. Wish: "Let Base generate at 2K too / a ControlNet or pose control." Base stops at about 1K; Quick has no stated control inputs.
13. "LoRA training on 12B needs how much VRAM? AI-toolkit OOMs." On Ideogram: "AI-toolkit is missing a lot of huge, low-hanging fruit in terms of VRAM optimization." ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqqd0cq/)). Publish tested trainer configs.
14. "'SOTA' in the title. Says who?" On HN this lands on the post itself, not the model. Fix the title (see below).

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain thanks for releasing weights | Ideogram: "Anyhow thanks to the people involved who decided to share this model out open weights!" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjno2c/)) | Yes |
| Being local / self-hostable at that quality | Ideogram on HN: "even more so by virtue that it is locally hostable" ([HN](https://news.ycombinator.com/item?id=48415541)) | Yes |
| A great base for LoRA training | Ideogram: "I can confirm that it's a great model for training loras." ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqqd0cq/)) | Yes. This is your headline workflow, and an undistilled Base is exactly what trainers want. |
| Works when tried: strong results with no LoRAs | Ideogram: "Wait all of that was without any loras? my god this model is something else." ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhgimq/)) | Partly. Earned only if Quick's out-of-the-box output is as good as the gallery. |
| Beats the model they use now | Ideogram: "TODAY IS THE DAY my zit lora folder gets put on the backup drive" ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqpt3sy/)) | Partly. Depends on the side-by-sides in #4. |
| A clear professional use | Ideogram: "This is model made for professional graphic design." ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprl3cz/)) | Yes. Architecture, advertising and automotive are concrete. |
| Speed against heavier models | Ideogram: "to me it's pretty fast compared to Qwen" ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprl3cz/)) | Yes, for Quick at 8 steps without CFG. |
| Makers answering technical questions in the thread | Mercury 2's chief scientist offering to answer drew one of its most-replied HN comments ([HN](https://news.ycombinator.com/item?id=47146336)) | Yes, if your researchers show up |
| Train on Base, run on Quick as one pairing | Inferred from your product: almost no open release ships a matched undistilled base plus a distilled checkpoint designed for LoRA transfer | Yes |
| Day-one ecosystem (ComfyUI, fal trainer, musubi-tuner, AI Toolkit, SGLang) | Inferred from your product. Ideogram's day-one ComfyUI support was its biggest X post after Hugging Face's ([X](https://x.com/ComfyUI/status/2062203744931168436)) | Yes |
| Defenders on the "fake images" argument | Bonsai Image HN: "I LOVE being able to create images of things I could previously only imagine." ([HN](https://news.ycombinator.com/item?id=48355064)) | Yes |

## Launch route
- **How the closest comparables spread:**
  - **Ideogram 4.0:** company blog and Hugging Face release first, then Hugging Face's own X post (104k views) and ComfyUI's X post (60k) on the same day. The real conversation was on r/StableDiffusion: "Ideogram 4.0 Just Open Sourced!" (513 pts), then hands-on posts days later ("Ideogram 4.0's Understanding of Characters and IP is Crazy for an Open Model", 923 pts). YouTube tutorials (10–18k views each) carried it beyond. It also had a Show HN: "Show HN: Ideogram 4.0 – open-weight 9.3B text-to-image model".
  - **Mercury 2:** blog and press release, plus the founder on X, then the community submitted it to HN (351 points, 128 comments) with the chief scientist answering. The r/LocalLLaMA thread turned on it for being API-first.
  - **Bonsai:** Show HN for the LLM (430 points). The image model spread on r/LocalLLaMA through a community developer's post (633 pts), not the company's.
  - Pattern: in all three, the reception was made by people other than the makers (partners on X, Reddit posters, HN submitters). The makers' own job was the release, the docs and answering questions.
- **Recommended order:**
  1. Weights, model cards, README and technical report go live together. The model card must carry the VRAM table, licence threshold and sample grid; Kitten TTS's top Reddit reply was "You need to include at least a single sample in the HF pages" ([Reddit](https://www.reddit.com/comments/1r8pztp/_/o676oj5/)).
  2. Partners post the same hour (Hugging Face, ComfyUI, fal). That is where Ideogram's day-one reach came from.
  3. r/StableDiffusion is the decisive room. Post one clear, non-salesy post with sample grids, the VRAM table, the licence in one line and the safety answer up front. Run the AMA there only if the sub's rules allow it. Answer the censorship and licence questions in the first hour; Ideogram's launch-day thread was dominated by them.
  4. Hacker News: same day or the next, after Reddit has surfaced any broken workflow. Have the researchers in the thread, with technical answers on architecture, training and the Base/Quick distillation.
  5. If an influencer or community developer posts a strong hands-on result, amplify that rather than your own announcement.
- **First post title options:**
  - HN, modelled on Ideogram's Show HN: "Show HN: Vespera 2 – open-weights 12B text-to-image model, base plus 8-step distilled". Or, if no Show HN: "Vespera 2: an open-weights 12B image model with an undistilled base for LoRA training". Drop "SOTA" unless the first comment links the evidence.
  - Reddit, plain and specific like the posts that carried Ideogram: "Vespera 2 open weights: 12B base for LoRA training + 8-step Quick checkpoint, ComfyUI support today".
- **What the first comment should say:**
  - Who you are, plainly ("we're the team at Vespera Labs; we also run a hosted platform").
  - Exactly what the licence allows, with the threshold number.
  - What, if anything, is filtered in the weights.
  - VRAM and seconds per image.
  - "The DiT is trained from scratch; the VAE and text encoder are Qwen's."
  - One honest weakness.
- **Possible follow-ups:** draft the HN and r/StableDiffusion posts and first comments, or go deeper on any objection above.

## Pre-launch checklist
- [ ] Say in README and model card what the open weights filter, if anything. Test that ordinary prompts don't trip it. (#1)
- [ ] Write "open weights" instead of "open source" in the post, landing page and model card. (#2)
- [ ] Publish the revenue threshold as a number, a "can I use this?" table, and the inference-code licence. (#2)
- [ ] Publish a VRAM and seconds-per-image table for Base and Quick at 1K and 2K on named GPUs; state Mac/AMD status; give LoRA-training VRAM per trainer. (#3, also #13)
- [ ] Back "most aesthetic" with a stated method, or soften it. Publish same-seed grids against Z-Image-Turbo, Flux 2 and Qwen-Image. (#4)
- [ ] Show LoRA transfer with the same LoRA on Base and on Quick. (#4)
- [ ] Credit the Qwen VAE and Qwen3-VL text encoder (with size) in README and model card. Phrase "trained from scratch" as "the DiT was trained from scratch". (#6)
- [ ] Make the CLI's steps, CFG and mu defaults follow `--checkpoint`; warn when Base is run above about 1K; clear error if a weight-path env var is missing. (#7, #8)
- [ ] Test the quickstart, ComfyUI template, fal endpoints and the links on the landing page end to end on a clean machine on launch morning. (#8)
- [ ] Put sample images on the Hugging Face pages themselves. Scan the gallery and a batch of random outputs for stray third-party watermarks. (also #4)
- [ ] State whether outputs carry an invisible watermark. (also #5)
- [ ] One clearly labelled company account per community; no staff or partner upvote brigades; researchers answering on HN. (#5)
- [ ] Check the name: `[check: is "Vespera" already used by a well-known AI product, package or trademark? Not verifiable from the project files]`.
