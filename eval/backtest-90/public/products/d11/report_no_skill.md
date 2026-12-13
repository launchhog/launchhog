# Launch review: Vespera 2

## In one paragraph
Vespera 2 is a 12B open-weights text-to-image model trained from scratch. It ships as two checkpoints: an undistilled Base for fine-tuning and an 8-step distilled Quick for fast output at up to 2K. It is aimed at people who fine-tune and run open image models, and at creative teams who want a model with a strong look. On r/StableDiffusion, r/comfyui and r/LocalLLaMA, the undistilled Base, the train-on-Base/run-on-Quick LoRA workflow and day-one ComfyUI and trainer support will be well received. These are things that crowd has asked for since FLUX.1 shipped only distilled weights. Three things will get attacked first, all in the same thread:
- **Licence.** A "community licence" with an undisclosed revenue threshold, while you call it "open-source".
- **No evidence for the claims.** "Most aesthetic" and "SOTA" come with no comparisons.
- **No hardware numbers.** You don't say how much VRAM a 12B DiT plus a Qwen3-VL encoder needs.

On Hacker News, add training-data provenance and the "open-washing as marketing for a paid platform" angle. All three of the first problems can be fixed before launch. The training-data question needs a prepared, honest answer.

## What I read
- **Your project:** PRODUCT.md only (makers, features, CLI options, architecture, getting started, licence, claims, limitations, launch assets). I saw no code, model card, tech report, gallery or licence text. Where I say something is missing, I mean it is missing from PRODUCT.md. It may exist in the repo or the report.
- **Comparable products I know of (as of my mid-2026 knowledge, without web access to check current details):**
  - FLUX.1 [dev]/[schnell] and FLUX.2 (Black Forest Labs): non-commercial dev licence, Apache schnell.
  - Stable Diffusion 3 / 3.5 (Stability AI): community licence with a revenue threshold, and a heavily criticised launch in 2024.
  - HiDream-I1 (MIT), Qwen-Image (Apache 2.0), Z-Image Turbo (small, few-step, Apache 2.0), HunyuanImage.
  - Chroma (community de-distilled model built on schnell).
  - Earlier "aesthetic" fine-tunes such as FLUX.1 Krea [dev].
  - Closed rivals: Midjourney, Nano Banana, GPT image models.

  I do not have comment data. The reactions below are reasoned from how those launches were received in general, not from quotes. Licence terms and benchmark positions of rivals may have changed since my knowledge cutoff.

## The product itself
- **Who it is for, and what they do today:** People who run and fine-tune open image models locally or on rented GPUs, and creative studios exploring visual directions. Today they use FLUX.1/FLUX.2 dev, Qwen-Image, HiDream, SDXL fine-tunes or Z-Image Turbo locally, and Midjourney or Nano Banana when they want looks over control.
- **Is the need real?** Strong. An undistilled, permissively licensed, high-aesthetic base model that LoRAs train well on is a long-standing request in the open image community. Distilled-only releases, and the effort spent de-distilling them, show this. The need is weaker for "yet another aesthetic text-to-image model" if Vespera 2 does not clearly beat Qwen-Image or FLUX.2 on looks, or if the licence is more restrictive than theirs.
- **Already out there:**
  - **FLUX.1/FLUX.2 dev:** ahead on ecosystem (thousands of LoRAs, ControlNets, editing variants) and familiarity. Behind on licence (non-commercial) and on having no undistilled base.
  - **Qwen-Image:** ahead on licence (Apache 2.0), text rendering and an editing model. Possibly behind on aesthetics, which is your stated edge.
  - **HiDream-I1:** ahead on licence (MIT). Behind on speed and footprint.
  - **Z-Image Turbo:** ahead on size, speed and licence, and it runs on consumer GPUs. Likely behind on top-end aesthetics and 2K output.
  - **Midjourney:** ahead on looks reputation and zero setup. Behind on local use, weights and fine-tuning.
- **What gets products like this picked up:**
  - Striking sample images: partly. You have a gallery, but it isn't curated for the post yet.
  - Runs on a 24GB or smaller consumer GPU, with fp8/GGUF quantisations on day one: missing (not stated).
  - A ComfyUI workflow on day one: have.
  - A clear permissive licence: partly (the threshold isn't stated).
  - LoRA trainers on day one: have.
  - A tech report with comparisons: partly (a report exists, but no numbers are cited).
  - Community fine-tunes in the first week: depends on the licence and VRAM.
- **What would stop a willing user:**
  - VRAM and disk for a 12B model plus a VL text encoder, with no stated requirement.
  - Licence uncertainty for anyone earning money, since the revenue threshold is unknown.
  - Commercial-trust questions about a company that sells a hosted platform.
  - Some users needing a Hugging Face login or licence acceptance before they can download (unclear).

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Licence terms not public: revenue threshold, price and inference-code licence unstated, yet you say "open-source" (obj. 1) | "Exact threshold and prices: Not stated"; "Inference code licence in the repo: Not stated" | Blocks adoption | Publish the threshold, what counts as revenue, what happens to outputs and fine-tunes, and the code licence. Stop using "open-source" for the weights (small, needs a legal decision) |
| ★ No hardware requirements and no quantised weights (obj. 3) | "Specific GPU/VRAM requirements: Not stated"; 12B DiT + Qwen3-VL encoder | Blocks adoption | Publish measured VRAM and seconds per image for Base and Quick at 1K/2K on 4090/3090/A100/Mac. Ship fp8 (and ideally GGUF/NF4) plus encoder offload (medium) |
| ★ "Most aesthetic" / "SOTA" with no comparisons (obj. 2) | Claims list has no benchmark, arena or side-by-side | Hurts | Put same-prompt, same-seed grids vs FLUX.2 dev, Qwen-Image, HiDream and Z-Image in the report and post, plus any human-preference eval with method. Or soften the wording (small–medium) |
| Training data not described (obj. 4) | No data section in PRODUCT.md; "trained from scratch" invites the question | Hurts | A paragraph on sources, licensing, filtering and opt-out policy, even if limited (small) |
| Text-to-image only: no img2img, editing or control models | Features list is text-to-image only | Hurts | Say what is planned. Confirm whether img2img/inpainting works through ComfyUI (small to say, large to build) |
| Quick's 8-step/CFG-0 output and LoRA transfer shown only as a claim | "LoRAs trained on Base transfer well to Quick", no example | Cosmetic | Publish one or two example LoRAs (style plus subject) with Base vs Quick outputs (small) |

This is a read of how people are likely to see the need and the product. It is not a forecast of success.

## Likely objections, most likely first

### 1. "This isn't open source, it's a community licence with a revenue cap you won't even disclose."
- **How likely:** Very likely. This is the first thing that happens on both sites when weights ship under a custom licence.
- **Why I expect it:** SD3's licence caused a revolt on r/StableDiffusion that delayed adoption until it was revised. FLUX dev's non-commercial terms come up in nearly every thread about it. HN regularly objects to "open source" being used for open-weights models with use restrictions. You use "open-source" in your main claim, while the licence has a commercial threshold and the number isn't public.
- **Does it apply to you?** Yes. "Companies above a revenue threshold need the enterprise licence. Exact threshold and prices: Not stated." The inference-code licence is also unstated.
- **Do before launch:** Publish the threshold and plain-English terms on the licence page and the HF model card. Answer specifically:
  - Can I sell images I make?
  - Can I release and sell LoRAs/fine-tunes?
  - Can I host it as a service?
  - Does the licence change retroactively?

  Give the repo code a standard licence (Apache/MIT). Say "open-weights" instead of "open-source" in the HN title and the claims. If the terms really are permissive below a reasonable threshold, saying so plainly turns this objection into praise.

### 2. "Why would I use this over Qwen-Image / FLUX.2 / HiDream / Z-Image, which are Apache/MIT and already in my workflow?"
- **How likely:** Very likely. Every new open image model gets this on its first day. Your "most aesthetic" and "SOTA" claims invite it directly.
- **Why I expect it:** These communities test new models with side-by-side prompt grids within hours. Unsupported superlatives draw "show me" replies, and on HN the word "SOTA" in a title draws skepticism.
- **Does it apply to you?** Yes. No comparison, benchmark or eval appears among the launch claims.
- **Do before launch:** Put a fixed-prompt, fixed-seed comparison grid in the tech report and the Reddit post. Use 10–20 prompts across portraits, architecture, product, typography and hands, against the named rivals. State the method of any preference eval. Be upfront about where you lose (for example text rendering, if that is true). Change the HN title so it leads with what is unusual (an undistilled from-scratch base plus a fast checkpoint) rather than "SOTA".

### 3. "12B plus a Qwen3-VL text encoder: how much VRAM? Will it run on my 3090/4090/12GB card? Where are the fp8/GGUF quants?"
- **How likely:** Very likely, especially on r/StableDiffusion and r/LocalLLaMA, where this is usually the top question.
- **Why I expect it:** Large recent models (HiDream, FLUX.2, Qwen-Image) all got this question. The community quickly made its own quantisations when official ones were missing. Small fast models like Z-Image Turbo were praised mostly for running on modest cards.
- **Does it apply to you?** Yes. "Specific GPU/VRAM requirements: Not stated." "Time to first result: Not stated." The text encoder is itself a sizeable VL model.
- **Do before launch:** Publish a table of peak VRAM and time per image for Base (52 steps, 1K) and Quick (8 steps, 1K and 2K) on common GPUs, with and without encoder offload. Ship an official fp8 checkpoint, and say whether Mac/MPS works. If it really needs 24GB or more, say so and point to the fal/playground route for everyone else.

### 4. "What was it trained on? Did you license the images? Can artists opt out?"
- **How likely:** Likely on HN, possible on Reddit (the r/StableDiffusion crowd rarely presses it, but some do).
- **Why I expect it:** "Trained from scratch" plus "most aesthetic" plus use cases aimed at advertising and design makes HN readers ask whose aesthetics they are. It also raises commercial-safety questions for the enterprise buyers you are targeting.
- **Does it apply to you?** Yes. PRODUCT.md says nothing about training data.
- **Prepared answer (fill with true facts):** "Vespera 2 was trained on [sources: licensed / public-domain / web-scraped with filtering], with [filtering: opt-out lists honoured, NSFW/CSAM filtering, deduplication]. We don't [train on user generations from our platform / or: we do, under these terms]. The tech report section X has details. We know this is a real concern, and here is what we can and can't disclose." Never answer this with silence. Also check before posting whether platform user data was used, because someone will ask.

### 5. "This is a funnel for your paid platform. You resell Veo and Nano Banana, so the open model is marketing. Will Vespera 3 be open?"
- **How likely:** Likely on HN, possible on Reddit.
- **Why I expect it:** HN is skeptical of VC-backed "open" releases, especially when the post is the company's own announcement and the licence has an enterprise upsell. Questions about whether future versions stay open followed Stability's and BFL's releases.
- **Does it apply to you?** Partly. You are venture-backed, you sell a hosted platform with third-party models, and the licence has a paid tier. But the weights, the undistilled base and the trainer support are real gifts to the community.
- **Prepared answer:** "Yes, we're a company and we sell a hosted product, and we won't pretend otherwise. We're releasing the undistilled base because we want people to build on it and fine-tune it, and that only works if the weights are actually usable: [state licence terms]. Local use needs no account, and nothing leaves your machine. We can't promise every future model, but our plan for open releases is [honest statement]."

### 6. "Is it censored? What does the 'safety guide' mean? Are anatomy and NSFW nerfed like SD3?"
- **How likely:** Likely on r/StableDiffusion, less so on HN.
- **Why I expect it:** SD3 Medium's broken anatomy, which people blamed on safety filtering, is a lasting memory in that community. Any mention of a "safety guide" prompts the question. Fine-tuners also want to know whether the base can be trained on any concept.
- **Does it apply to you?** Partly. A safety guide exists, but PRODUCT.md doesn't say what filtering was done in data or weights, or what the licence forbids.
- **Prepared answer:** Say plainly what was filtered from training data and why, whether there are restrictions in the weights or only in licence terms, and show good human anatomy in the launch images (full bodies, people lying down, hands). Point to the safety guide for acceptable-use rules.

### 7. "'Trained from scratch' but the VAE and text encoder are Qwen's?"
- **How likely:** Possible. It's a nitpick, but HN likes to make it.
- **Why I expect it:** "From scratch" is a strong claim, and your architecture lists third-party components.
- **Does it apply to you?** Partly. The diffusion backbone is from scratch, and the VAE and text encoder are borrowed (which is normal practice).
- **Prepared answer:** "The 12B DiT was trained from random initialisation. It isn't a fine-tune of FLUX, SD or any other image model. We use the Qwen Image VAE and Qwen3-VL as a frozen text encoder, which is standard, and we credit them [link]." Credit Qwen explicitly in the README and model card.

### 8. "Base caps at 1K, and the 8-step distilled one probably has the usual 'distilled look': plastic skin, low diversity, weak prompt adherence."
- **How likely:** Possible.
- **Why I expect it:** Few-step distilled models are often criticised for losing diversity and seed variation. "Aesthetic-first" models are often said to impose a house style and follow prompts less well. Fine-tuners will also ask whether LoRAs really transfer.
- **Does it apply to you?** Partly. Your own limitation notes say Base is not post-trained and isn't for polished finals, so users must use Quick for quality. LoRA transfer is claimed without examples.
- **Prepared answer:** Show seed-variation grids for Quick, Base vs Quick on the same prompt, and one published LoRA trained on Base and run on Quick. Explain the 1K/2K split honestly: Base is for training, Quick is for output.

## Also likely to come up
- Is there img2img, inpainting, editing, ControlNet or IP-Adapter support, and is a Vespera 2 edit model coming?
- How good is text rendering in images compared with Qwen-Image?
- Mac (MPS) and AMD/ROCm support?
- Recommended training settings and VRAM for LoRA training on Base, plus a sample config for AI Toolkit/musubi.
- Is Vespera 1 also being open-sourced, and how does 2 compare with 1?
- The CLI defaults (28 steps, CFG 4.5) don't match either recommended preset (52/3.5 for Base, 8/0.0 for Quick). Why?
- Does the HF download need a login or licence acceptance gate?
- fal/API price per image for Vespera 2.

## What people will likely praise, and whether you have it
| Praised for | Why | You |
|---|---|---|
| An undistilled base model | The community has wanted one since FLUX shipped only distilled weights. It makes real fine-tuning possible | Have |
| Train-on-Base, run-on-Quick LoRA workflow | Fast inference plus trainable weights is the best of both. New in how clearly it's packaged | Have (needs a worked example to prove it) |
| Day-one ComfyUI, trainers (AI Toolkit, musubi, Diffusers) and hosted endpoints | Launches where people can try and train on day one get far more goodwill | Have |
| A from-scratch model from a new lab, not another FLUX fine-tune | More model diversity in the open ecosystem | Have |
| Image quality and aesthetics | This decides everything else. Strong samples get forgiven a lot | Unknown until people try it. Put the best, uncherry-picked-looking samples in the post |
| 8 steps and native 2K output | Speed and resolution are frequent complaints with big models | Have |
| A real tech report | HN rewards technical detail over marketing | Partly (exists, but no numbers cited) |
| A clear, permissive licence | Removes the biggest worry about using it | Missing until the threshold and terms are public |
| Runs on consumer GPUs | Decides whether hobbyists adopt it | Missing (not stated, no quants) |

## Launch route
- **How products like this usually spread:** Open image models spread through r/StableDiffusion (the main audience), then r/comfyui and r/LocalLLaMA, then X/Discord. The first community workflows, quantisations and LoRAs, appearing within days, are what keep it going. HN gives a one-day spike of technical readers and tends to discuss licence, data and company motives more than images.
- **Recommended order for this product, and why:**
  1. Before posting, have HF pages, the repo, the ComfyUI workflow, the fp8 weights, the VRAM table and the licence page live and tested. Early commenters will check all of these within minutes.
  2. r/StableDiffusion launch post with images (gallery plus comparison grid), linked to the AMA at 10am PST. This is the audience that cares most about the undistilled base.
  3. Cross-post to r/comfyui (workflow-focused) and r/LocalLLaMA (open-weights angle) with tailored text, not identical copies.
  4. HN post linking the technical report, not the landing page, a few hours later once the first wave of practical questions has answers you can point to. Stay in the HN thread for several hours.
  5. Use the ComfyUI livestream (3pm PST) to show the LoRA workflow live.
- **First post:**
  - Title options:
    - HN: "Vespera 2: a 12B image model trained from scratch, with an undistilled base and an 8-step checkpoint" (replace "SOTA"; HN tends to edit or punish superlatives).
    - HN: "Vespera 2 – open-weights 12B image model, train LoRAs on the base, run them in 8 steps".
    - Reddit: "Vespera 2 is out: 12B from-scratch model, undistilled Base for training + 8-step Quick up to 2K, ComfyUI day one".
  - First comment should say, in this order:
    1. Who you are and that you also run a commercial platform (get this out first).
    2. What's released: two checkpoints and what each is for.
    3. Licence in plain terms, including the actual revenue threshold.
    4. Hardware: VRAM and speed, and the quantised weights.
    5. One paragraph on training data.
    6. Links to the comparison grid, the tech report and a sample LoRA.
    7. Known weaknesses.
    8. That the team is in the thread to answer questions.

## Pre-launch checklist
- [ ] Publish the revenue threshold and plain-English commercial terms (outputs, fine-tunes, hosting) on the licence page and model cards.
- [ ] Set a standard licence on the inference code in the repo.
- [ ] Replace "open-source" with "open-weights" in the claims and the HN title, and drop or justify "SOTA" / "most aesthetic".
- [ ] Measured VRAM and time-per-image table (Base/Quick, 1K/2K, common GPUs, with/without encoder offload).
- [ ] Ship official fp8 (and ideally GGUF) weights. Say whether Mac/MPS and AMD work.
- [ ] Same-prompt, same-seed comparison grid vs FLUX.2 dev, Qwen-Image, HiDream and Z-Image, including where you lose.
- [ ] Training-data paragraph in the tech report and model card, and an answer to whether platform user data was used.
- [ ] Say what the safety guide covers and what was filtered. Include full-body and hands samples.
- [ ] One example LoRA trained on Base and run on Quick, with its training config.
- [ ] Align the CLI defaults with the recommended presets, or explain them.
- [ ] Credit Qwen (VAE and Qwen3-VL encoder) and any other upstream work in the README and model cards.
- [ ] Test on a clean machine from start to finish: clone, `uv sync`, HF download (check for a login gate), env vars, both example commands, the ComfyUI workflow, the fal endpoints, and every link on the landing page and in the post.
- [ ] Team members in the Reddit and HN threads for the first several hours.
