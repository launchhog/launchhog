# Spillway — run the 104 GB Qwen3.8-Flash-Next on a Mac with far less memory, streamed from SSD

## Makers
A single independent developer, publishing from a personal GitHub account. No company, team or funding stated. Launching as a "Show HN" post plus a first comment from the maker.

## What it is
Spillway is a Mac-native inference engine that runs one specific large model, **Qwen3.8-Flash-Next at 4-bit** (a 125B-parameter mixture-of-experts model, 104 GB on disk), on Apple Silicon Macs that do not have enough memory to hold it. Instead of loading the whole model, it keeps a small dense "trunk" resident and streams the mixture-of-experts weights from the SSD into a fixed-size memory cache (expert offloading / SSD streaming).

It is a single Swift binary built on MLX (Apple's ML framework), with no Python at runtime. It exposes a local server that speaks the Ollama and OpenAI chat APIs, so existing clients can point at it unchanged. It sizes its own memory use automatically ("auto mode"), trading memory for speed.

Launch headline: running the 104 GB model on a 48 GB Mac at about 12 tokens/second; the launch post says it works on Macs "starting from 16GB" (the README's table goes down to an 8 GB floor, with a paging warning).

## Who it is for
- Mac owners on Apple Silicon who want to run a very large open-weight model locally without a 100 GB+ RAM machine.
- People already using Ollama-compatible clients (e.g. Open WebUI) or OpenAI SDKs who want a drop-in local endpoint for this model.
- Local-inference enthusiasts comfortable with a command line, a ~104 GB download and a 512 GB-or-larger disk.

## Features
1. **Run a 125B MoE model in limited memory.** Only the 3.8 GB dense trunk stays resident; routed experts are streamed from SSD on demand. On the reference 48 GB M5 Pro: ~12 tok/s warm decode, ~2 s engine start, ~32 GB peak memory.
2. **Automatic memory sizing (auto mode).** With no flags, Spillway picks a memory target and prints a plan: device RAM and reclaimable memory, Metal working set, total target, experts cached per layer (e.g. ~152 of 512), cache pool size, expected peak and decode speed, prefill batch size and cost, and conversation-reuse budget. The target is the lowest of: 33 GB, 70% of RAM, and 2 GB under the Metal working-set limit, reduced further if other apps are holding memory. It never takes the whole machine. All figures are in decimal GB (a 48 GB Mac reads as 52).
3. **Live resizing.** While running, it re-checks memory every 15 s and grows or shrinks the cache between requests in response to memory pressure. Output is byte-identical across resizes.
4. **Manual memory controls.** `--memory-gb G` (total for the process; minimum 8.1, can exceed 33 for experimentation), `--max-ram-percent P` (moves the 70% share), `--experts-per-layer` and `--pool-gb` (size the cache directly).
5. **`doctor` command.** Prints the machine's plan and whether the disk can hold the weights, without loading anything. `doctor --sim-ram N` simulates other RAM sizes (this is how the tier table was produced). Warns when an 8 GB machine will page.
6. **Managed 104 GB download (`pull`).** 103.8 GB across 24 files, one time. `serve` and `run` offer the download on first use; `pull` does it directly. Before transferring, it shows size, destination and free disk, asks for confirmation, and refuses if the disk is too small. Resumable after interruption (redoes at most a few in-flight chunks). All 24 files are checked against sha256 hashes compiled into the binary. Weights come from a mirror of a pinned revision with the original Hugging Face repo as fallback. `pull --verify` re-hashes an existing copy (~8 s on the reference machine).
7. **One-shot CLI.** `run --prompt "..."` generates an answer with no server.
8. **Local API server.** `serve` listens on port 11434 and implements the chat/generate subset used by Ollama clients and OpenAI SDKs. Streaming, CORS and the usual sampling options work. Unsupported features (tools/function calling, images, JSON-schema output, logprobs) return a clear HTTP 400 rather than being silently ignored. Model name: `qwen3.8-flash-next:4bit`.
9. **Conversation prefix cache.** Follow-up turns only prefill the new tokens, so time-to-first-token stays flat as a chat grows (example: over eight turns at a 16 GB target, 6.0 s on the last turn instead of 25.8 s). Reuse covers up to 32,768 tokens across 4 conversations (~1.2 GB). Reused state is not bit-identical to recomputation, so replies can occasionally differ where two tokens were nearly tied; `--no-prefix-cache` disables it for exact reproducibility.
10. **Context limit.** Prompt plus completion capped at 32,768 tokens (`--max-context`).
11. **Speculative decoding via the model's MTP draft head (`--mtp auto|on|off`).** Described in the README at the launch commit as new in 0.2.0. Drafts a few tokens ahead and verifies them in one batched pass; first draft accepted 86% of the time (measured). At small caches the A/B shows ×0.96 (a slight slowdown), so auto keeps it off below ~26 GB target; the expected ×1.5–1.9 speedup above that is arithmetic from the accept rate, not yet an A/B. Costs 1.6 GB on top of the cache (auto ceiling becomes 34.6 GB). Requires a one-time conversion that downloads 4.9 GB from the official model release and writes a 1.5 GB `mtp.safetensors` file, via a Python script run from a repo clone with the repo's Python environment. Without that file, MTP stays off. (The maker's launch comment separately says implementing and porting the MTP module for speculative decoding is what comes next.)

Expected tiers by machine (from `doctor --sim-ram`; only 48 GB measured):

| Mac RAM | Spillway takes | warm decode |
|---|---|---|
| 8 GB | 8.1 GB (floor) | ~3 tok/s, doctor warns about paging |
| 16 GB | 10 GB | ~4 tok/s |
| 24 GB | 16 GB | ~8 tok/s |
| 32 GB | 22 GB | ~9 tok/s |
| 48 GB+ | 33 GB | ~12 tok/s |

## How it works
- The model's bytes are mostly in two places: 68 GB of routed experts (512 per layer, 10 active per token, 48 layers) and a 32 GB n-gram table. The dense trunk is 3.8 GB and stays resident.
- Experts are read with `pread` into a fixed pool of cache slots shared across all 48 layers, so busy layers borrow slots from quiet ones.
- Cache size affects speed only, never output: greedy decoding is byte-identical between a 4 GB and a 24 GB cache, enforced by a standing test.
- Why not mmap: MLX cannot materialise part of a memory-mapped tensor; a top-10 expert gather evaluates all 512 experts of the layer, so an mmap approach loads ~100 GB and fails. The stock `mlx_lm.load()` path pushed the 48 GB reference machine into 48 GB of swap without producing a token.
- The 33 GB auto cap is the knee of the measured curve: in a GB-by-GB sweep, nothing from 34 to 84 GB decoded or prefilled faster, so a 128 GB Mac gets the same plan as a 48 GB one.
- Prefill runs in passes of 4,096 tokens (~125 tok/s on the reference machine, costing ~5.3 GB of the target).
- Dependencies: MLX via Swift; one file (a gated-delta component) ported from Apple's mlx-swift-lm (MIT). A community Python reference implementation is vendored as the test oracle. Weights: a community MLX 4-bit conversion of Qwen3.8-Flash-Next hosted on Hugging Face.
- Data: everything runs locally; the server is on localhost:11434. Network access is for downloading the weights (and the optional MTP conversion). No telemetry or data-handling statement in the launch material — Not stated in launch material.
- One model process per user at a time (per-user lock).

## Getting started
Requirements: Apple Silicon Mac, macOS 14+, ~110 GB free disk (a 512 GB-disk Mac is the realistic minimum). Any RAM from 8 GB up, with speed scaling per the table. No accounts or API keys required (Not stated otherwise in launch material). Ollama itself is not required.

1. Install with a one-line `curl … | sh` script from the GitHub repo. It installs the latest release to a hidden folder in the home directory and adds it to PATH (or a `/usr/local/bin` wrapper). Re-run to upgrade; uninstall by deleting the folder and the wrapper/PATH line.
   - Optional: verify the release asset's signed CI build provenance with `gh attestation verify`.
   - Or build from source: `git clone` then `make build`; Command Line Tools suffice, no Xcode needed.
2. Run `doctor` to see the memory plan and confirm disk space before downloading.
3. Download weights: `pull` (or accept the prompt from `run`/`serve`). A real install took 35 minutes; Hugging Face caps transfer at about 36–57 MB/s, so above ~400 Mbps the link is not the bottleneck. ~2 h 20 at 100 Mbps; ~9 h at 25 Mbps.
4. First result: `run --prompt "why is the sky blue?"`.
5. For clients: `serve`, then point Ollama-style or OpenAI SDK clients at localhost:11434 with model `qwen3.8-flash-next:4bit`.

Time to first result: dominated by the weight download (35 minutes to many hours); engine start ~2 s after that. Long prompts are slow: 8,000 tokens take about a minute before the first token on a 48 GB Mac and over three minutes on a 16 GB one.

## Pricing and licence
Free and open source. Code under the MIT licence. Model weights remain under the Qwen community licence.

## Claims and numbers we will make at launch
- Runs the 104 GB, 125B-parameter Qwen3.8-Flash-Next (4-bit) on a 48 GB Mac at ~12 tok/s warm decode; launch post says from 16 GB Macs upward.
- ~2 s engine start; ~32 GB peak on 48 GB; 33 GB auto cap is where speed stops improving (no gain from 34 to 84 GB).
- Tier estimates: ~3 / 4 / 8 / 9 / 12 tok/s for 8 / 16 / 24 / 32 / 48+ GB.
- Byte-identical output regardless of cache size and across live resizes.
- Prefix cache: 6.0 s vs 25.8 s time-to-first-token on turn eight (16 GB target).
- One Swift binary, no Python; Ollama and OpenAI API compatible.
- MTP: 86% first-draft acceptance (measured); ×1.5–1.9 expected speedup above ~26 GB (calculated, not A/B-tested); ×0.96 at small caches.
- 35-minute real install; resumable, sha256-verified download.

## Known limitations
- Measured on one machine only (M5 Pro, 48 GB). All smaller tiers are estimates from that curve; smaller Macs also have slower SSDs.
- One model only (`qwen3.8-flash-next:4bit`); engine built around its geometry. One model process at a time.
- macOS 14 and 15: only the installer has been exercised, not the runtime.
- The Ollama CLI cannot connect yet (`ollama run` 0.32 sends an `/api/show` request the strict validator rejects); curl, Open WebUI and OpenAI SDKs work; fix pending.
- No tools/function calling, images, JSON-schema output or logprobs (explicit 400).
- 32,768-token context cap; whole prompt is processed before the first token, so long prompts are slow, especially on small Macs.
- Prefix-cache reuse is not bit-identical to recomputation.
- Disk is the first constraint: ~110 GB free needed; 8 GB Macs will page.
- MTP gives no gain at small caches and needs a separate Python-based conversion step and a 4.9 GB download.

## What we have ready for launch
- Public GitHub repo with README, CI-built tagged releases with signed provenance, install script and release/e2e install tests.
- Docs: API reference (every endpoint, field, default, deliberate 400), troubleshooting (port clashes, paging, moving/verifying weights), CLI reference (all commands, flags, memory-knob precedence, env vars, file locations), changelog, design plan with milestone tracker, a measurements document with methods including failed experiments, and an llms.txt / llms-full.txt map for AI agents.
- Acceptance test battery: weight provenance, goldens against a version-matched Python reference, byte-equality across cache sizes and live resizes, serving-robustness suite; weight-free parts run in CI on every release.
- Show HN post and maker comment. No demo video or separate website mentioned.
