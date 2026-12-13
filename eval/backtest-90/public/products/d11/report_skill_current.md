# Launch review: Vespera 2 (open-weights 12B image model, Base + Quick)

## In one paragraph
Vespera 2 is an open-weights 12B text-to-image model. It ships as an undistilled Base for LoRA training and post-training research, plus Quick, an 8-step distilled checkpoint that goes up to 2K. It is for people who run and fine-tune open image models (the ComfyUI and r/StableDiffusion crowd) and for studios that may later buy the enterprise licence. Your launch has two audiences, and they will argue about different things. On Reddit (r/StableDiffusion) the thread will be practical and blunt: is it censored, what does the licence really allow, will it fit on my card, and is it better than Z-Image or FLUX.2 Klein. The closest comparable, Ideogram 4.0 (a VC-backed startup that open-sourced its image model in June 2026), had the whole top of its thread taken over by its built-in safety filter and its licence. On Hacker News the thread will be more sceptical. Expect "SOTA by what measure?", "community licence is not open source", "how much VRAM?" and a side argument about whether image generators are good for the world. What will land: free weights from a company that trained its own model, an undistilled base for fine-tuning (rare and wanted), 8-step 2K output, and ComfyUI/fal support on day one. What gets attacked first: the licence wording and the "most aesthetic / SOTA" claim with no published numbers behind it. On Reddit, expect censorship to be attacked just as early, if the model has any built-in filtering.

## What I read
- **Your project:** `PRODUCT.md` (the only file; no code, README, model card or landing page to check).
- **Comparable breakouts:**
  - **Ideogram 4.0** (`ideogram-4-0`): closest match. A VC-backed startup ($96.5M) with a hosted product open-sourced a ~9.3B text-to-image model with day-one ComfyUI support and a paid commercial licence. 415 comments, almost all r/StableDiffusion, plus X.
  - **Bonsai (PrismML)** (`bonsai-prismml`): a funded startup ($22.25M) releasing open-weights models. It includes the Bonsai Image 4B HN and r/LocalLLaMA threads, the only HN thread in the data about an open image model.
  - **Moonshine** (`moonshine-open-weights-stt`): a startup Show HN of open weights with a "community licence" and a headline claim against an incumbent.
  - **Sweep Next-Edit** (`sweep-next-edit-1-5b`): a startup using open weights to drive its paid product. Show HN, 534 points.
  - **Mercury 2** (`mercury-2`): a funded model company launching on HN. The founder answered in the thread, and r/LocalLLaMA pushed back at it as an ad.
  - **Kitten TTS** (`kitten-tts`): an open-weights model launch on HN and Reddit, used for "will it run / samples" patterns.
  - Across these I scanned about 1,500 replies with `checklist`, read all ~400 Ideogram Reddit comments, and ran cross-dataset greps on image models (Z-Image, FLUX, Qwen-Image), licence, censorship, VRAM and "trained from scratch".
- **Data limits that matter here:**
  - The dataset snapshot ends June 2026. Today is December 2026, so the rival list (Z-Image Turbo, FLUX.2 Klein/dev, Qwen-Image 2512, Ernie Image, Ideogram 4) and what counts as "fits on my card" may already be out of date.
  - No comparable is a from-scratch 12B image model launched on HN. The Ideogram evidence is Reddit-only, and the HN image evidence comes from one thread (Bonsai Image).
  - Every product here succeeded, so this shows what breakouts were criticised for, not what sank others.
  - Vespera Labs is a well-funded company, not an indie maker. Comparables were chosen for that reason (Ideogram, PrismML, Inception/Mercury).

## The product itself
- **Who it is for, and what they do today:** People who generate and fine-tune images locally or on rented GPUs. Today they run Z-Image Turbo, FLUX.2 Klein/dev, Qwen-Image 2512 or Ideogram 4 in ComfyUI and train LoRAs with AI Toolkit or musubi-tuner. Pros (architecture, advertising, design, automotive) mostly use hosted tools, including the Nano Banana 2 / GPT-IMG-2 models your own platform resells (`PRODUCT.md`, Makers).
- **Is the need real?** **Strong** for the open-model community, **Mixed** on HN.
  - In Ideogram's Reddit threads, about a dozen comments describe hands-on use (training LoRAs, swapping out their old model, making wallpapers), and Ideogram-specific posts drew 177–923 points each.
  - The roughly dozen "skip it" comments rejected the licence and the censorship, not the need.
  - Need side: "TODAY IS THE DAY my zit lora folder gets put on the backup drive" ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqpt3sy/)).
  - Doubt side, on HN: "Genuine question: is this solving a real problem?" ([HN](https://news.ycombinator.com/item?id=48347808), 13 replies, the most-replied comment in the Bonsai Image thread).
- **Already out there:**
  - Z-Image Turbo, FLUX.2 Klein / FLUX.2 [dev], Qwen-Image 2512, Ideogram 4 (all named by commenters in the data). These are ahead on proven community adoption, existing LoRA libraries and, for Z-Image and Klein, much smaller size on consumer GPUs. Ideogram is ahead on text rendering and layout control.
  - You are ahead on an undistilled base for training (none of the comparables offered one), native 2K in 8 steps, and a licence that (if the threshold is generous) is looser than Ideogram's non-commercial one.
  - Midjourney and Nano Banana 2 (general knowledge, and the latter is on your own platform) are ahead on polish for the pro audiences you highlight.
- **What got comparables picked up:**
  - Day-one ComfyUI native support, announced by ComfyUI's own account (Ideogram, 347 likes, ~60K views on X). You have this.
  - Hugging Face's official account posting it (Ideogram, 779 likes, 104K views). You partly have this: HF is listed as a partner, but whether they will post is `[fill in]`.
  - A third-party leaderboard number ("#1 open-weight model on Image Arena", Ideogram). You do not have this; `PRODUCT.md` lists no benchmark.
  - A community-built fix or LoRA within days (Ideogram INT8 quants, a realism LoRA at 436 points). You partly have this: Base is designed for it, but no quantised weights are listed.
  - A founder answering technical questions in the HN thread (Mercury 2, Moonshine). This depends on you.
- **What would stop a willing user:**
  - Unknown VRAM for a 12B dense model plus a Qwen3-VL text encoder ("Specific GPU/VRAM requirements: Not stated").
  - Unknown licence threshold ("Exact threshold and prices: Not stated").
  - Unknown inference-code licence.
  - Unknown safety behaviour (a safety guide exists; what the model does is not described).
  - Setup that requires `uv`, two manual downloads and two environment variables.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Licence terms not stated: revenue threshold, code licence, and "open-source" used for an open-weights community licence (obj. 1) | `PRODUCT.md` Pricing and licence: threshold "Not stated", code licence "Not stated"; Ideogram (10.6% of comments on price/licence), Moonshine ("No LICENSE no go") | Blocks adoption for anyone commercial; hurts trust for everyone | Put the threshold, a plain-English summary and a LICENSE file in the repo, and say "open weights" not "open source" (1 day, plus legal sign-off) |
| ★ No hardware requirements, no low-VRAM/quantised weights (obj. 3) | "Specific GPU/VRAM requirements: Not stated"; Ideogram users needed 16 GB with offload to run and 24–86 GB to train | Blocks adoption on consumer GPUs | Publish measured VRAM and seconds per image for Base and Quick on 3–4 common cards; ship FP8 (and ideally a smaller quant) on day one (2–5 days) |
| ★ No numbers behind "most aesthetic" / "SOTA" (obj. 4) | Claims list in `PRODUCT.md` has no benchmark; Bonsai's "first in its class" claim was refuted in-thread; Moonshine's head of thread was a leaderboard | Hurts credibility of the whole launch | Publish a blind preference or arena result versus named open models, plus same-prompt, same-seed comparison grids (days to weeks; or drop the superlative) |
| Safety behaviour of the open weights undisclosed (obj. 2) | Only "a safety guide" is listed; most of Ideogram's six top-voted comments were about its in-model filter | Hurts badly on r/StableDiffusion if there is any in-model refusal | State plainly what filtering exists in the weights versus the hosted API (hours) |
| CLI defaults do not match your own recommended settings | `--steps` default 28 and `--cfg` default 4.5; Base is recommended at 52 / 3.5 and Quick at 8 / 0.0 / mu 1.15 | Bad first images get posted | Make defaults depend on `--checkpoint` (hours) |
| Text-to-image only: no edit, img2img, inpaint or control | Features list in `PRODUCT.md`; Ideogram users: "I wish they release their edit model also soon" | Hurts (limits pro use cases you advertise) | Roadmap line now; ComfyUI img2img/inpaint workflow if the model supports it `[check]` |

This is how people are likely to see the need and the product, judged from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five appeared in the real thread, against about one in three of the rest.

### 1. "Community licence with a revenue cap isn't open source. What's the threshold, and what licence is the code under?"
- **How likely:** Very likely. All 6 comparables drew price/licence comments (3+ each; 10.6% of Ideogram's, 13.3% of Moonshine's), and you call it "open-source" while the threshold and code licence are unstated.
- **Seen on comparables:** 6 of 6. Ideogram: "Watermarket, censored, no commercial license.. How about we skip this one" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjuy1u/), 77 pts). Moonshine: "No LICENSE no go" ([HN](https://news.ycombinator.com/item?id=47144246)), and on its community licence: "Weird to only release English as open weights." ([HN](https://news.ycombinator.com/item?id=47147794)).
- **Does it apply to you?** Yes. `PRODUCT.md`: "Vespera community licence, described as permissive use"; "companies above a revenue threshold need the enterprise licence. Exact threshold and prices: Not stated"; "Inference code licence in the repo: Not stated". The headline says "most aesthetic open-source image model".
- **Do before launch:**
  - Put the threshold number and a three-line summary (who can use outputs commercially, who needs to pay) on the HF model cards and in the README.
  - Add a LICENSE file for the code.
  - Replace "open-source" with "open-weights" in the HN title, the landing page and the post.
- **Prepared answer:** "Fair point: the weights are open, but the licence isn't OSI open source. The Vespera community licence lets you [fill in: what is allowed, including commercial use of outputs], free, for companies under [fill in: revenue threshold]. Above that there's an enterprise licence. The inference code is under [fill in: code licence]. Full text: [fill in: licensing page link]."

### 2. "Is it censored? Will the local model refuse or grey out images like Ideogram did? Any watermark?"
- **How likely:** Very likely on Reddit, Possible on HN. On the closest comparable (Ideogram) it filled the whole head of the thread. On HN, Bonsai Image drew it once, and you have a "safety guide".
- **Seen on comparables:** 2. Ideogram: "Like the look of it, but hard censored for NSFW. I'm sure someone will abliterate it, but not a fan of direct censorship to that degree." ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjhpz3/), 112 pts). Bonsai Image: "I thought a big part of local/offline AI was sovereignty, unfiltered, and censorship/bias resistance." ([HN](https://news.ycombinator.com/item?id=48355760)).
- **Does it apply to you?** Partly or unknown. `PRODUCT.md` lists "a safety guide" in the repo and says nothing about in-model filtering, refusal images or watermarking.
- **Do before launch:**
  - Say plainly, in the model card and in the first comment, what the weights do with unsafe prompts and whether outputs carry any watermark (visible or invisible).
  - If there is an in-model refusal image, test the common prompts that trigger false positives. Ideogram users got blocked on "a hamburger".
- **Prepared answer:** "Here's exactly what's in the weights: [fill in: in-model filtering, yes/no and what], [fill in: watermark, yes/no]. The hosted API and playground apply [fill in: extra moderation] on top. The safety guide in the repo covers [fill in: what it covers]."

### 3. "How much VRAM? Will a 12B dense model plus Qwen3-VL fit on my 12/16/24 GB card, or on a Mac?"
- **How likely:** Very likely. 6 of 6 comparables drew performance and platform comments (the two largest buckets, 12.5% and 10.9% on average), and your doc gives no numbers.
- **Seen on comparables:** 6. Ideogram: "The only issue is that is requires a ton of vram. I cannot get it running on less than 48gb GPU." (about LoRA training; [Reddit](https://www.reddit.com/comments/1u1cah3/_/oqoqrgb/), 38 pts). Bonsai Image: "Anyone could pickup the minimal hardware requirements for this? Like both RAM and Storage?" ([HN](https://news.ycombinator.com/item?id=48347161)).
- **Does it apply to you?** Yes. "Specific GPU/VRAM requirements: Not stated", "Time to first result: Not stated". The text encoder is Qwen3-VL (size not stated). There is no mention of Apple Silicon, AMD or quantised weights.
- **Do before launch:**
  - Add a table to the README: VRAM, download size and seconds per image for Base (1K, 52 steps) and Quick (1K and 2K, 8 steps) on common cards.
  - Give LoRA-training VRAM for Base.
  - Ship FP8 weights on day one, or name who will.
- **Prepared answer:** "Measured on our side: Quick at 2048×2048 takes [fill in: VRAM] and [fill in: seconds] on [fill in: GPU]. Base at 1K takes [fill in]. In ComfyUI with offloading, it runs on [fill in: smallest tested card]. Quantised weights: [fill in: what is available]. Mac/AMD: [fill in: tested or not]."

### 4. "'Most aesthetic' and 'SOTA' according to what? Show a benchmark or side-by-sides against Z-Image and FLUX.2."
- **How likely:** Very likely on HN, Likely on Reddit. 6 of 6 comparables drew claim doubt. Your HN title is "SOTA open-weights 12B image model", and the doc names no metric.
- **Seen on comparables:** 6. Bonsai Image: "To our knowledge, Bonsai Image 4B is the first image model in its parameter class to run directly on an iPhone. This is wrong." ([HN](https://news.ycombinator.com/item?id=48350290)). Moonshine's top reply: "According to the OpenASR Leaderboard [1], looks like Parakeet V2/V3 and Canary-Qwen (a Qwen finetune) handily beat Moonshine." ([HN](https://news.ycombinator.com/item?id=47145321), 9 replies).
- **Does it apply to you?** Yes. Your claims list is "The most aesthetic open-source image model available" and "State-of-the-art open-weights 12B image model" with no numbers. A technical-report blog post exists; whether it has evaluations is `[check]`.
- **Do before launch:**
  - Publish one external or blind result, such as an arena rank or a human preference study against named open models, plus same-prompt comparison grids.
  - If you can't, drop "SOTA" from the HN title.
- **Prepared answer:** "We measured it with [fill in: eval, judges, prompt set] against [fill in: models]. The results are in [fill in: link]. 'Aesthetic' is the axis we optimised for. On [fill in: where it loses, e.g. text rendering vs Ideogram 4], it's behind, and we say so in the report."

### 5. "Why would I switch from Z-Image Turbo / FLUX.2 Klein / Qwen-Image, which are smaller and already have LoRA ecosystems?"
- **How likely:** Likely. 6 of 6 comparables drew "why not X" (6.3% on average). In the image community, Ideogram was immediately measured against Z-Image and Anima.
- **Seen on comparables:** 6. Ideogram: "I predict ZIT and Anima are still on top for `woman` and `1girl` respectively. Ideogram looks fantastic for typography, though." ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjhsl5/)). Sweep: "Based on qwen2.5-coder? seems like a "why not/resume embellish/show VC" type release I guess" ([HN](https://news.ycombinator.com/item?id=46715461)).
- **Does it apply to you?** Yes. At 12B dense you are larger than Z-Image (6B) and FLUX.2 Klein (4B/9B), and `PRODUCT.md` has no comparison.
- **Do before launch:** Put a short "when to use Vespera 2 versus Z-Image / Klein / Qwen-Image" section in the README: undistilled Base for training, 2K in 8 steps, and the licence terms, each backed by grids.
- **Prepared answer:** "If Z-Image Turbo does what you need at 6B, keep using it. Vespera 2 is for two things: an undistilled Base you can actually train on, and Quick for 8-step output up to 2K. Here's a same-seed comparison: [fill in: link]."

### 6. "This is an ad for your paid platform. The 'open source partners' list is AWS and GCP."
- **How likely:** Likely. 2 of 6 comparables drew it (Mercury 2 on r/LocalLLaMA; Ideogram shill accusations), and you are clearly exposed: a commercial platform reselling other models, an API, enterprise sales, ten partner logos and an AMA.
- **Seen on comparables:** 2. Mercury 2: "Sure would be cool if LocalLLaMa stayed focused on LOCAL LLMs. There are plenty of other subs where companies can advertise their for-profit services." ([Reddit](https://www.reddit.com/comments/1rep5bg/_/o7fufyl/)). Ideogram: "All these posts raving about it are ideogram themselves or bots trying to get hype for a dead model." ([Reddit](https://www.reddit.com/comments/1twv7ec/_/oprq982/), 20 pts).
- **Does it apply to you?** Yes. `PRODUCT.md` Makers and "Partners listed at launch" (includes Google Cloud, Amazon AWS).
- **Do before launch:**
  - Lead every post with the weights link and the local quickstart, not the playground or API.
  - Disclose employees when they comment; post once per subreddit.
  - Don't seed praise threads. Ideogram's "critical posts were deleted" suspicion came from exactly that kind of pattern.
- **Prepared answer:** "Yes, we're a company with a paid platform and API, and the model is there too. These weights are the same model, free to run locally under [fill in: licence terms]. Everyone from our team posting here is tagged as such."

### 7. "'Trained from scratch'? It's Qwen's VAE and Qwen's text encoder."
- **How likely:** Possible. 2 comparables were hit on lineage (Bonsai Image as a FLUX.2 Klein derivative; Sweep as a Qwen2.5-Coder fine-tune). Your exposure is partial: the DiT is from scratch, and the VAE and text encoder are Qwen's.
- **Seen on comparables:** 2. Bonsai Image: "This team is really shady. What they're calling "Bonsai-Image" is just a quantization of **FLUX.2 Klein 4B** with some post-training" ([Reddit](https://www.reddit.com/comments/1togflk/_/oo1hj9k/), 64 pts). Sweep: "Presumably basing this of Qwen is the reason it can be done for so cheap?" ([HN](https://news.ycombinator.com/item?id=46715549)).
- **Does it apply to you?** Partly. `PRODUCT.md`: "trained from scratch (not a fine-tune of another image model)"; "Qwen Image VAE; Qwen3-VL as the text encoder".
- **Do before launch:** Credit Qwen Image VAE and Qwen3-VL by name in the model card's first paragraph, with their licences. Use the HF "base model"/model-tree fields correctly; Bonsai was criticised for not doing so.
- **Prepared answer:** "The 12B DiT was trained from scratch, not initialised from another image model. We use the Qwen Image VAE and Qwen3-VL as the text encoder, credited in the model card, under [fill in: their licences]."

### 8. "What was it trained on? Did artists consent?"
- **How likely:** Possible. In the data it showed up only as side comments (Ideogram on copyrighted IP). On HN, image launches tend to draw it, and your doc says nothing about data.
- **Seen on comparables:** 1. Ideogram: "I think if Ideogram REALLY cared, they wouldn't have trained the model on so much copyrighted media and material" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhnk69/)).
- **Does it apply to you?** Unknown. `PRODUCT.md` gives no training-data description.
- **Do before launch:** Decide what you can say about data sources and opt-outs, and put one sentence in the tech report.
- **Prepared answer:** "Training data: [fill in: sources, licensing, opt-out policy]. More detail in [fill in: tech report section]."

## Also likely to come up
- "Your default CLI settings are wrong for Quick. I got mush." If someone runs `inference.py` with Quick and the defaults (28 steps, CFG 4.5), they ignore your own 8 / 0.0 / mu 1.15 recipe (`PRODUCT.md` Features 4 versus Getting started 5).
- "Another machine for slop and deepfakes. Is this good for anyone?" This took over much of the Bonsai Image HN thread ([HN](https://news.ycombinator.com/item?id=48356571)). Prepare one neutral line and don't argue.
- "How does 'multi-layer feature aggregation' from Qwen3-VL work, and what is the mu timestep shift actually doing?" Both are named in the doc without explanation.
- "Why a Qwen3-VL text encoder? That's gigabytes before the DiT even loads." Bonsai: "if you front load a 1.8GB text encoder model, the savings aren't quite as useful" ([HN](https://news.ycombinator.com/item?id=48347640)).
- "Your own platform sells Nano Banana 2 and GPT-IMG-2. Why would a pro use this instead, and where's the comparison with Midjourney?" (Rivals from your doc and general knowledge.)
- "Wishes: FP8/GGUF/NF4 quants, an edit / img2img / inpaint model, ControlNet." On Ideogram: "I wish they release their edit model also soon" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqijtoy/)).
- "How much VRAM does LoRA training on Base take, and do LoRAs really transfer to Quick? Show before/after." This is your headline workflow, and Ideogram trainers argued about 24 GB versus 48 GB.
- "The gallery is cherry-picked; post seeds and prompts." Bonsai: "I like how their image didn't match their prompt in anyway whatsoever." ([Reddit](https://www.reddit.com/comments/1togflk/_/oo2okwf/)).
- "The ComfyUI workflow breaks / the playground is down / needs an account." Ideogram users reported "initial workflow issues" ([Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhfmfj/)); the hosted API's account terms are not stated.
- "'SOTA' in an HN title from a VC-backed company reads like a press release." Hype fatigue; see objection 4 for the fix.
- "Does it know anime / characters / styles, and how does it handle '1girl'?" "How's the 1girl benchmark though lol" ([Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjh89x/), 46 pts).
- "Will you keep releasing open weights, or is this a one-off before Vespera 3 goes API-only?"

## What people will praise: from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain thanks for releasing weights | "Anyhow thanks to the people involved who decided to share this model out open weights!" (Ideogram, [Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjno2c/)) | Yes |
| Output quality when people try it themselves | "Wait all of that was without any loras? my god this model is something else." (Ideogram, [Reddit](https://www.reddit.com/comments/1u0e1g0/_/oqhgimq/), 50 pts) | Partly: has to be earned in users' hands |
| Free, local, open | "I tried the model and I am super impressed by the performance/quality. Thanks for making this open source!" (Sweep, [HN](https://news.ycombinator.com/item?id=46717434)) | Yes (call it open weights) |
| Day-one ComfyUI support, runs on less than feared | "It works with less in ComfyUI thanks to the dynamic VRAM feature. I could run it on 16Gb VRAM / 32Gb RAM" (Ideogram, [Reddit](https://www.reddit.com/comments/1tvtu2u/_/opjq80d/)) | Yes (ComfyUI, fal, SGLang at launch) |
| Beats or replaces a named model | "TODAY IS THE DAY my zit lora folder gets put on the backup drive" (Ideogram, [Reddit](https://www.reddit.com/comments/1u1cah3/_/oqpt3sy/)) | Partly: only if it wins against Z-Image in users' tests |
| Trainable: community LoRAs within days | Ideogram's "Realism Engine Lora (Beta)" post reached 436 points within a week ([Reddit](https://www.reddit.com/comments/1u1cah3)); "Still testing but it as definitely a huge potential." ([Reddit](https://www.reddit.com/comments/1u1cah3/_/oqoqf0y/)) | Yes: Base is built for this |
| Maker answering in the thread | Mercury 2's chief scientist offering to answer technical questions became one of the most-replied comments ([HN](https://news.ycombinator.com/item?id=47146336), 11 replies) | Partly: depends on who from your team shows up |
| Defenders' answer to the premise | "I LOVE being able to create images of things I could previously only imagine." (Bonsai Image, [HN](https://news.ycombinator.com/item?id=48355064)) | Yes |
| An undistilled base, rare among recent open releases | Inferred from your product (`PRODUCT.md`: Base has "no step or CFG-guidance distillation") | Yes |
| 2K output in 8 steps without CFG | Inferred from your product (Quick: 8 steps, CFG 0.0, up to 2048×2048) | Yes |
| A licence looser than Ideogram's non-commercial one | Inferred from your product, and only if the threshold is generous | Partly |

## Launch route
- **How the closest comparables spread:**
  - Ideogram 4.0 went blog → Hugging Face's X post (779 likes, 104K views) and ComfyUI's X post (347 likes, 60K views) the same day → r/StableDiffusion: "Ideogram 4.0 Just Open Sourced!" ([513 pts, 288 replies](https://www.reddit.com/comments/1tvtu2u/), posted by a ComfyUI account), then user posts at 747 and 923 points → YouTube install guides (10–18K views each). There is no HN thread in the data.
  - The model startups that used HN all ignited there the same day: Sweep (Show HN, [534 pts](https://news.ycombinator.com/item?id=46713106)), Bonsai (Show HN, [430 pts](https://news.ycombinator.com/item?id=47593422)), Moonshine (Show HN, [316 pts](https://news.ycombinator.com/item?id=47143755)), Mercury 2 (community-submitted, [351 pts](https://news.ycombinator.com/item?id=47144464)).
- **Recommended order:**
  - Reddit is your main audience, and r/StableDiffusion is the room that decides an image model's reputation. Post there first with weights, a ComfyUI workflow, VRAM numbers and the licence summary in the post body.
  - If ComfyUI and Hugging Face will post on X at the same hour (both are listed partners), that is the pattern that carried Ideogram.
  - Keep the AMA in the same subreddit; avoid r/LocalLLaMA unless the post is about running it locally, given the Mercury 2 reaction.
  - HN works for model releases from companies, but only with a factual title and someone technical from the team answering in the first two hours.
- **First post titles:**
  - HN: "Vespera 2: a 12B open-weights image model trained from scratch, with an undistilled base for fine-tuning", or "Show HN: Vespera 2 – open-weights 12B text-to-image (undistilled Base + 8-step Quick)". Drop "SOTA" unless you link the number.
  - Reddit: "Vespera 2 open weights: undistilled 12B Base for LoRA training + 8-step Quick up to 2K, ComfyUI support today".
  - First comment: who you are, what's in the weights (and what isn't: filtering, watermark), the licence threshold, VRAM table, recommended settings for each checkpoint, and what's next.
- Happy to draft the HN and Reddit posts, or dig deeper into any objection.

## Pre-launch checklist
1. ★ Licence: publish the revenue threshold and a plain-English summary on the HF cards and in the README, add a LICENSE file for the inference code, and say "open weights" instead of "open source".
2. ★ Hardware: a measured VRAM / time / download-size table for Base and Quick, LoRA-training VRAM, and FP8 (or smaller) weights on day one.
3. ★ Proof: a named evaluation or arena result plus same-seed comparison grids against Z-Image Turbo, FLUX.2 Klein/dev, Qwen-Image 2512 and Ideogram 4, or remove "SOTA / most aesthetic" from titles.
4. State exactly what safety filtering and watermarking live in the open weights versus the hosted API.
5. Make CLI defaults follow `--checkpoint` (Base 52 / 3.5; Quick 8 / 0.0 / mu 1.15).
6. Credit the Qwen Image VAE and Qwen3-VL prominently, with their licences, and set the HF model-tree fields.
7. Test end to end on a clean machine on launch day: `uv sync`, both HF downloads, the env vars, both example commands, the ComfyUI workflow, the fal endpoints and the playground under load.
8. Publish seeds and prompts for every gallery image.
9. Disclose team members in threads, post once per community, and lead with weights rather than the API.
10. `[check]` whether "Vespera" collides with an existing product, package or trademark in the image or AI space. I could not check this offline.
