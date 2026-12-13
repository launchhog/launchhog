# Vespera 2 — a 12B open-weights image model built from scratch for aesthetics, shipped as a trainable base plus a fast 8-step checkpoint

## Makers
Vespera Labs, a venture-backed startup (tens of millions of dollars raised over several rounds) based in the United States. We already run a commercial creative product with an existing user base: a hosted creative platform (web plus an iOS app) offering image generation, video generation, an enhancer/upscaler, real-time generation, editing, lip sync, motion transfer and 3D tools. The platform hosts our own earlier model (Vespera 1) alongside third-party models such as Nano Banana 2, Seedance 2, Veo 3.1, Kling and GPT-IMG-2, and we offer an API and enterprise sales.

Vespera 2 is our own image model family. This launch is the open-weights release of it. The model is also available inside our commercial product and through our API.

## What it is
Vespera 2 open-source is an image generation model, trained from scratch, focused on creative and stylistic exploration. We position it as the most aesthetic open-source image model available.

It ships as two checkpoints:
- **Vespera 2 Base**: the pretrained base model. No distillation (no step or CFG-guidance distillation) and no post-training. It is diverse and highly malleable, meant for fine-tuning, post-training research and LoRA training.
- **Vespera 2 Quick**: an 8-step distilled checkpoint for fast, high-quality text-to-image.

The two are designed to work together: train LoRAs on Base, run them on Quick. LoRAs trained on Base are designed to express strongly on Quick. Our one-line advice: train on Base, run on Quick.

The release includes open weights (safetensors on Hugging Face), an official GitHub repo with inference code and instructions, a prompting guide and a safety guide.

## Who it is for
- Creators, researchers and teams building with open models.
- People who fine-tune image models (LoRA training, post-training research), who get an undistilled base to train on.
- Professional creative use cases we highlight:
  - **Architecture**: exploring materials, lighting, interiors, facades and early design directions.
  - **Advertising**: campaign directions, editorial frames, product concepts and visual territories before a shoot or production pass.
  - **Design**: going from rough concepts to polished visual systems for brand, posters, packaging, interfaces and moodboards.
  - **Automotive**: editorial car imagery, configurator concepts, trim variations, environments and launch visuals without location work.
- Companies that want the model in their own product or research workflow (via API, open weights, or an enterprise licence).

## Features
1. **Text-to-image generation.** Input: a text prompt. Output: one or more images saved under a filename prefix (default `sample`).
2. **Two checkpoints with different jobs.**
   - Base (`base`): full sampler with classifier-free guidance. Recommended: 52 steps, CFG 3.5. Trained to generate up to about 1K resolution.
   - Quick (`quick`): 8 steps with CFG disabled (CFG 0.0), recommended constant timestep shift mu 1.15. Generates from about 1K up to 2K resolution (e.g. 2048×2048).
3. **Train-on-Base, run-on-Quick LoRA workflow.** LoRAs are trained on the undistilled Base and applied on the distilled Quick for fast inference. This is the headline recommended workflow.
4. **Command-line inference script** with these options:
   - `prompt` (positional): text prompt.
   - `--steps` (default 28): denoising steps.
   - `--cfg` (default 4.5): classifier-free guidance scale; 0 disables CFG.
   - `--y1` (default 0.5) / `--y2` (default 1.15): timestep-shift mu at minimum / maximum resolution.
   - `--mu` (default none): pin a constant timestep-shift mu, overriding the resolution-derived value; 1.15 recommended for Quick.
   - `--width` / `--height` (1024 to 2048): output resolution, padded up to a multiple of 16 if needed.
   - `--num-images` (default 1): images per prompt.
   - `--seed` (default 0): base seed; image *i* uses seed + i.
   - `--checkpoint` (default `base`): `base` or `quick`; can also be set by an environment variable.
   - `--output` (default `sample`): output filename prefix.
5. **Runs on existing inference platforms at launch:** ComfyUI, fal (Quick text-to-image and Quick-with-LoRA endpoints), and SGLang (with a cookbook entry).
6. **Fine-tuning support through common tools and providers:** Hugging Face Diffusers, Ostris AI Toolkit, Kohya musubi-tuner, and fal (a hosted Vespera 2 trainer plus LoRA inference).
7. **Hosted options from Vespera Labs:** the Vespera API (generate from your own product, workflow or backend), a playground, and the model inside our commercial creative platform.
8. **Website gallery** of images created with Vespera 2, searchable by text or by dropping in an image.
9. **Docs:** a prompting guide and a safety guide in the repo.

## How it works
- **Architecture:** 12B-parameter dense DiT (diffusion transformer) backbone; Qwen Image VAE; Qwen3-VL as the text encoder, with multi-layer feature aggregation.
- **Training:** trained from scratch (not a fine-tune of another image model). Base is the pretrained checkpoint without distillation or post-training; Quick is distilled for 8-step sampling without CFG.
- **Sampling:** flow-style timestep shifting with a mu value interpolated by resolution (`--y1` at min resolution, `--y2` at max), or pinned with `--mu`.
- **Dependencies:** Python project managed with `uv`; weights distributed as safetensors on Hugging Face.
- **Where data goes:** with the open weights run locally, generation happens on the user's own machine. With the API, fal or other hosted partners, prompts go to that provider. No further data-handling detail is given in the launch material.
- **Partners listed at launch ("open source partners"):** Hugging Face, SGLang, fal, Comfy, Nous Research, Replicate, Cloudflare, Together AI, Google Cloud (GCP), Amazon AWS.

## Getting started
Requirements: Python environment with `uv`; enough disk space and GPU for a 12B model. Specific GPU/VRAM requirements: Not stated in launch material. No account or API key is needed for local use beyond downloading from Hugging Face; the hosted API needs a Vespera account (details: Not stated in launch material).

Steps:
1. Clone the official repo and run `uv sync`.
2. Download the Base and Quick safetensors files from Hugging Face.
3. Set two environment variables to the paths of the downloaded files (one for Base, one for Quick).
4. Run Base:
   `uv run inference.py "a fox walking in the snow" --checkpoint base --steps 52 --cfg 3.5`
5. Or run Quick:
   `uv run inference.py "a fox walking in the snow" --checkpoint quick --steps 8 --cfg 0.0 --mu 1.15 --width 2048 --height 2048`
6. To fine-tune: train a LoRA on Base with Diffusers, Ostris AI Toolkit, musubi-tuner or fal's trainer; apply it on Quick for inference.

Alternatives with no local setup: ComfyUI, fal, SGLang, the Vespera API or our playground.

Time to first result: Not stated in launch material (beyond downloading the weights and installing dependencies; Quick needs 8 steps per image).

## Pricing and licence
- Open weights, free to download.
- Both checkpoints are released under the Vespera community licence, described as permissive use.
- A commercial/enterprise licence is available for purchase by contacting us by email; companies above a revenue threshold need the enterprise licence. Exact threshold and prices: Not stated in launch material.
- A licensing page holds the current agreement, commercial-use details and guidance for teams needing custom terms.
- Hosted API and platform pricing: follows our existing commercial pricing; specific Vespera 2 prices Not stated in launch material.
- Inference code licence in the repo: Not stated in launch material.

## Claims and numbers we will make at launch
- "The most aesthetic open-source image model available."
- State-of-the-art open-weights 12B image model.
- Trained from scratch.
- 12B dense DiT backbone, Qwen Image VAE, Qwen3-VL text encoder.
- Quick: 8-step distilled, CFG-free, up to 2K resolution.
- Base: undistilled, diverse and highly malleable; recommended 52 steps at CFG 3.5; up to 1K resolution.
- LoRAs trained on Base transfer well to Quick.
- Broad ecosystem support on day one (ComfyUI, fal, SGLang, Replicate, Together AI, Cloudflare, GCP, AWS and others).

## Known limitations
- Base is trained to generate up to about 1K resolution; Quick covers about 1K to 2K.
- Base is not post-trained and is not recommended for polished final images; use Quick for that.
- Commercial use beyond the community licence requires a purchased licence.
Nothing else stated.

## What we have ready for launch
- GitHub repo with inference code, setup and usage instructions, options table, FAQ, prompting guide and safety guide.
- Hugging Face model pages for Base and Quick.
- Technical report blog post on the model.
- Launch landing page with use cases, an example prompt, a searchable image gallery, partner logos, FAQ and licensing links.
- Vespera API docs and a playground; enterprise "contact sales" path.
- Day-one integrations: ComfyUI, fal (inference, LoRA inference, trainer), SGLang cookbook.
- Launch-day events: a Reddit AMA (10am PST) and a ComfyUI livestream (3pm PST).
- Hacker News post: "Vespera 2: SOTA open-weights 12B image model".
