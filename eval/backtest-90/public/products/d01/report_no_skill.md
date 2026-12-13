# Launch review

Product: **Hearthline**, a CLI and OpenAI-compatible local server for Apple's on-device foundation model (macOS 26+).

## In one paragraph
Hearthline is a single Swift binary that turns the language model Apple already ships with macOS 26 into a terminal command, an interactive chat and an OpenAI-style HTTP server on localhost. It is for Mac developers who live in the shell and want a free, private model for small scripted jobs without installing Ollama-sized weights or paying for an API. The pitch will land: "the AI is already on your Mac, here is a front door" is a clean one-sentence idea, the install is genuinely light, and the engineering (exit codes, JSON output, context strategies, tool-call conversion, security flags) is careful. **The weakest part, from a first-time user's point of view, is the gap between what the launch copy promises and what the first real task delivers.** The headline examples ("review this diff against our conventions", "explain a source file", "change one URL, keep your code") are exactly the jobs most likely to overflow a 4,096-token window, hit a guardrail false positive, or produce a mediocre ~3B-model answer. On launch day that will show up as a cluster of "I tried X and got exit code 4 / a refusal / a wrong answer" comments, followed by "so why not just run Ollama with a real model?" That will be the first thing attacked, and it is mostly fixable in the copy and the defaults rather than the code.

## What I read
- Your project: `PRODUCT.md` only (product description, features, architecture, getting started, claims, known limitations, launch assets). No code, README, site, examples doc or test output was available, so where I talk about first-run behaviour I am reasoning from the doc, not from running it.
- Comparable products I know of, and the limits of that knowledge: Ollama, LM Studio, llama.cpp / llamafile and MLX-based servers (the established local-LLM stack on Macs); Simon Willison's `llm` CLI (the reference point for "LLM in a shell pipe"); Apple's own Shortcuts "Use Model" action, callable from the terminal via `shortcuts run`; and at least one or two other open-source wrappers around Apple's FoundationModels framework that exposed a CLI and/or OpenAI-compatible endpoint after macOS 26 shipped. I can't confirm how those wrappers did on launch, how many there are now, or whether Apple changed the on-device model or its limits in later macOS releases. No web access was used. Treat the competitive picture as "this niche is not empty," not as a complete map.

## The product itself
- **Who it is for, and what they do today:** terminal-centric Mac developers who want a quick, free, private model for one-shot text jobs (summarise, rename, explain an error, write a one-liner). Today they use a cloud API through `llm`/curl/aider-style tools, run Ollama or LM Studio with a 3–8B open model, or just paste into ChatGPT.
- **Is the need real?** Mixed, leaning strong for a narrow slice. "No download, no key, no cost, nothing leaves the machine" is a real draw, and the model already being on disk removes the biggest friction of local LLMs (multi-GB downloads, choosing quantisations). But the people most likely to try it on launch day (HN developers) already have Ollama or an API key and will judge it on output quality against those. The need is real for tiny, frequent, privacy-sensitive shell jobs. It is weak for anything that needs a long context or strong reasoning, and those are the tasks the launch examples lean on.
- **Already out there:**
  - **Ollama / LM Studio** — ahead on model choice, quality (you can run 8B–70B+ models), context length, embeddings, vision and ecosystem support. Behind on install weight (multi-GB model downloads), memory use while running, and "zero setup."
  - **`llm` CLI (with plugins)** — ahead on maturity, plugin ecosystem, logging and model choice. Behind on being free and fully local out of the box.
  - **Shortcuts "Use Model" + `shortcuts run`** — the same model with no third-party install. Behind on scripting ergonomics, streaming, JSON, exit codes and any HTTP/OpenAI interface. Expect someone to mention it.
  - **Other FoundationModels wrappers** — likely similar feature sets. You are probably ahead on polish (exit codes, context strategies, tool-calling conversion, security options, tests). Being early matters less than being clearly the most polished, so say what you do that they don't.
- **What gets products like this picked up:**
  - A one-sentence "oh, that's clever" idea — **have.**
  - Zero-friction first run that produces something impressive in under a minute — **partly** (the install is light, but the first impressive result depends on picking a task that fits 4k tokens and a 3B model).
  - Honest limits up front — **partly** (the limitations section is good, but the claims section and taglines contradict it in tone).
  - Works with existing tools (OpenAI SDKs, editors, agents) — **partly** (chat completions and tools work; the 4k window and missing `stop`/embeddings mean many real clients will break).
  - Fun, shareable demos — **have** (the system narrator and `cmd` are good HN bait).
- **What would stop a willing user:**
  - **Eligibility:** macOS 26+, Apple Silicon, *and* Apple Intelligence enabled. Many work Macs have Apple Intelligence disabled by MDM, and some users have it off by choice or haven't finished the model download. Each of these hits the "Two commands. Ten seconds." promise with exit code 5.
  - **Port 11434:** that is Ollama's default port. Anyone running Ollama (a large share of your audience) gets a bind failure on `--serve`. Worse, if Hearthline starts first, an Ollama-configured client can silently talk to the wrong server.
  - **Trust:** a third-party Homebrew tap from a solo developer, plus a demo script (`cmd -x`) that executes model-generated shell commands.
  - **Fit:** the 4k window rules out most "point my existing app at it" use.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ First-run tasks that the launch copy promotes overflow or underwhelm (diff review, file explain, "change one URL, keep your code") | Features 2–3 and the claims section lead with `git diff \| hearthline -f CONVENTIONS.md`; the window is 4,096 tokens in+out, ~3,000 words; files are prepended whole; exit 4 = context overflow (objections 1, 2, 4) | Blocks adoption | Small: lead the README/site with tasks that fit (commit message from a short diff, explain an error, `cmd`, `naming`); show a size check or auto-truncate with a clear warning on `-f`; say "best for short inputs" in the hero (S) |
| ★ "Drop-in OpenAI replacement" overclaim | 4k window; `stop`, penalties, `n>1`, embeddings, vision rejected; most real OpenAI apps send long system prompts plus history (objection 4) | Hurts | Small: rename to "OpenAI-compatible chat endpoint," publish a tested "works with / doesn't work with" list of named clients (S–M) |
| ★ Default port 11434 collides with Ollama | Feature 7, default `--port` 11434 (objection 5) | Hurts (blocks server mode for Ollama users) | Trivial: pick a different default port, detect a busy port and print a specific message (S) |
| Eligibility failures look like breakage | Requires Apple Intelligence enabled; exit 5 = model unavailable; MDM-managed Macs, incomplete model download (objection 3) | Blocks adoption for a slice | Small: `hearthline doctor` (or richer exit-5 text) naming the exact reason and the System Settings path; a "Will this work on my Mac?" line at the top of the README (S) |
| Model-quality expectations are not set | ~3B, 2/4-bit model; "Apple locked it behind Siri, Hearthline sets it free" framing implies more capability than users will see (objections 2, 6) | Hurts | Small: link the 50 unedited examples from the hero, including some bad ones; tone down the "sets it free" line (S) |
| Executing model-written shell commands | `cmd -x` executes after confirmation; 3B model (objection 7) | Hurts (trust) | Small: always show the full command, default to no-exec, warn on destructive patterns (`rm`, `sudo`, `>` redirects) (S) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "I piped my diff in like the README says and got 'context overflow' / exit 4. 4k tokens is useless for code."
- **How likely:** Very likely. The diff-review example is the most relatable one in the doc, so it is what people will copy first. Real diffs and source files routinely exceed ~3,000 words.
- **Why I expect it:** For first-time users this is the weakest part. The flagship pipe-and-file examples work only on small inputs, and the failure looks like the tool breaking rather than the model having a limit. Local-LLM launches routinely get hit on context length, and 4k is small by 2026 standards.
- **Does it apply to you?** Yes. Features 2–3 and the claims section lead with diff and file review. `-f` prepends whole files. The window is 4,096 tokens combined, with 512 reserved for output by default.
- **Do before launch:** Swap the hero examples for tasks that reliably fit (short error, `cmd`, `naming`, commit message from `git diff --stat` or a small diff). On overflow, print how many tokens the input was, what the limit is, and a suggestion (`head`, `--stat`, split the file). Consider an opt-in `--truncate` flag. Put "best for short inputs, about 3,000 words max" next to the install command, not only in the limitations section.

### 2. "Why not just use Ollama / LM Studio with a real model? A 3B quantised model is a toy."
- **How likely:** Very likely. This is the default HN response to any local-LLM tool, and Ollama users are your core audience.
- **Why I expect it:** On quality, context and ecosystem, Ollama wins. Your advantages (no download, no extra RAM resident, OS-maintained, Neural Engine efficiency) are real but have to be stated, or people won't see them.
- **Does it apply to you?** Partly. The model is weaker, but "already installed, zero download, no extra memory, nothing to manage" is a genuine difference for small shell jobs.
- **Prepared answer:** "If you already run Ollama with a good model, keep using it for anything heavy. Hearthline is for the small stuff you'd never bother loading a 5 GB model for: a commit message, a shell one-liner, explaining an error. The model is already on your Mac, uses the Neural Engine, and there's nothing to download or keep running. It's a different tool for smaller jobs, not a replacement."

### 3. "Doesn't work on my Mac: 'model unavailable' (exit 5)." / "My work laptop has Apple Intelligence disabled."
- **How likely:** Likely. Requiring Apple Intelligence to be enabled is a silent gate, and many developer Macs are MDM-managed.
- **Why I expect it:** "Two commands. Ten seconds." sets an expectation that any eligibility hiccup turns into a public failure report. Users in particular regions or language settings, those still on macOS 15, and those whose on-device model hasn't finished downloading will all hit this.
- **Does it apply to you?** Yes. The requirements are stated but sit below the pitch, and the doc doesn't describe a diagnostic beyond exit code 5 and `/health`.
- **Do before launch:** Make the exit-5 message say *which* condition failed (OS version, Apple Intelligence off, managed by organisation, model still downloading, unsupported language) and where to fix it. Put a one-line "Requires: Apple Silicon, macOS 26+, Apple Intelligence on" above the install command on both the site and the README.

### 4. "'Drop-in OpenAI replacement' — I pointed [my agent/editor/app] at it and it broke."
- **How likely:** Likely. "Change one URL, keep your code" invites people to try it with their real tools that same day.
- **Why I expect it:** Real clients send long system prompts, tool lists and history that blow through 4k tokens. Many send `stop` or penalties (which you reject with 400) or call embeddings (501). Each of these turns into a "doesn't work with X" reply.
- **Does it apply to you?** Yes. Your compatibility list is honest in detail, but the tagline overclaims.
- **Do before launch:** Change the claim to "OpenAI-compatible chat completions endpoint." Publish a tested matrix of named clients (OpenAI Python SDK, curl, one or two popular editors/agents) marked works / works with caveats / doesn't work. Consider silently ignoring rather than 400-ing harmless params like `stop` (or document why you reject them), since strict rejection breaks many clients outright.

### 5. "You're squatting on Ollama's port 11434."
- **How likely:** Likely. Any Ollama user who runs `--serve` will see a bind error or a confusing clash, and someone will spot the number in the README.
- **Why I expect it:** It reads as either an oversight or an attempt to pass as Ollama. Either way it invites a pile-on.
- **Does it apply to you?** Yes. Default `--port` is 11434.
- **Do before launch:** Change the default port and update every example. If keeping 11434 was deliberate (for Ollama-configured clients), say so explicitly and detect a busy port with a clear message.

### 6. "Apple didn't 'lock it behind Siri' — FoundationModels is a public API. Also, 'nothing leaves your machine. Ever.' is a big claim."
- **How likely:** Possible to likely. HN readers correct framing like this quickly, and Apple developers will know the framework is public.
- **Why I expect it:** The doc itself says Apple exposes the model through a public Swift framework, so "sets it free" overstates things. "Ever" invites someone to bring up `--host 0.0.0.0`, `--footgun`, and OS-level telemetry you don't control.
- **Does it apply to you?** Partly. The engineering claim (inference runs locally, Hearthline makes no network calls) is fine, but the framing is louder than it needs to be.
- **Do before launch:** Reword to "Apple ships the model with a Swift-only API; Hearthline gives it a CLI and an HTTP endpoint." Change the privacy line to "Hearthline makes no network calls; inference runs on-device." It's still a strong claim, and it's one you can defend.

### 7. "`cmd -x` runs shell commands written by a 3B model? No thanks."
- **How likely:** Possible. The demo scripts will get attention, and execute-after-confirm is the obvious one to criticise.
- **Why I expect it:** Small models produce plausible-but-wrong commands, and a single screenshot of a bad `rm` suggestion can define the thread.
- **Does it apply to you?** Partly. There is a confirmation step, which helps.
- **Do before launch:** Highlight destructive commands in the confirmation, refuse or double-confirm on `rm -rf`, `sudo`, and overwriting redirects. Keep `-x` off in the advertised `.zshrc` snippet.

### 8. "It refused a completely normal prompt."
- **How likely:** Possible. Your doc already admits guardrail false positives, and refusal screenshots spread well.
- **Why I expect it:** Guardrails on small on-device models are known to trip on benign text (security topics, medical terms, some code). Exit 3 looks like breakage to a new user.
- **Does it apply to you?** Yes, though it's Apple's behaviour, not yours.
- **Prepared answer:** "That's Apple's on-device safety layer, which Hearthline can't remove. `--permissive` uses Apple's looser guardrail mode and fixes many false positives. Exit code 3 tells scripts specifically that a guardrail blocked the request, so they can fall back to another model."

## Also likely to come up
- "How fast is it really? Tokens/sec on M1 vs M4?" Publish a small benchmark table.
- "How does this compare to [other FoundationModels wrapper]?" Have one honest sentence ready.
- "Does it work with `llm` / aider / Continue / Raycast?" Name what you tested.
- "Is the model the same across macOS updates? Is `--seed` reproducible after an OS update?" Probably not. Say so.
- "Does calling it from scripts or a background server hit Apple's rate limits?" Exit 6 exists, so explain when it happens.
- "Is the Homebrew formula a bottle or a source build? Is the binary signed/notarised?" This affects both "ten seconds" and trust.
- "The README shows a GUI that's 'coming soon'?" Either label the screenshots clearly or remove them for launch.
- Feature requests: embeddings, longer-context chunking/map-reduce for big files, an Ollama-API-compatible mode, image input once Apple supports it.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| "It's already on my Mac" idea | Clever, obvious in hindsight, zero-download local AI | Have |
| Proper UNIX citizenship | Exit codes, JSON output, `-q`, stdin composition are what shell users want and rarely get | Have |
| Honest limitations section | HN rewards candour about context and quality | Have (make it more visible) |
| Security defaults on the server | Loopback bind, origin checks, token auth; `--footgun` name is memorable | Have |
| Fun demos | System narrator, `cmd`, `wtd` are shareable | Have |
| Tests and clean architecture | 48 unit + 51 integration tests, pure-logic core | Have |
| Unedited example outputs | Lets people judge quality before installing | Have (link it from the top) |
| Just works with my existing OpenAI tooling | The big draw if it holds | Partly (4k window and rejected params) |

## Launch route
- **How products like this usually spread:** a Show HN or a post from a well-known Mac/AI developer gets it going, then it spreads through Mastodon/Bluesky/X screenshots of a fun demo, then into "awesome local LLM" lists and Homebrew discovery. The first two hours of comments set the tone, and with local-LLM tools those comments usually test the first example from the README.
- **Recommended order for this product, and why:**
  1. Fix the hero examples, the port, the exit-5 message and the taglines first, so early testers succeed.
  2. Do a quiet soft launch to a few Mac developers to check the install on clean macOS 26 machines, including one MDM-managed Mac.
  3. Then post the Show HN on a weekday morning US time, staying in the thread for the first few hours.
  4. Follow up with a short post or video of the system narrator or `cmd` for social. Demos travel better than feature lists.
  5. Hold the GUI and menu-bar companions for separate later launches rather than diluting this one.
- **First post: title options:**
  - "Show HN: Hearthline – use the LLM already on your Mac from the terminal"
  - "Show HN: Hearthline – a CLI and local OpenAI-style server for Apple's on-device model"
  - "Show HN: Pipe text through Apple's built-in Mac LLM (no keys, no download)"
- **What the first comment should say:** who you are and why you built it (one or two lines); what it's good at, with two concrete small examples; the limits stated plainly up front (4k tokens, ~3B model, Apple guardrails, macOS 26 + Apple Intelligence required); how it differs from Ollama (no download, nothing resident, for small jobs) and from other FoundationModels wrappers; credit to Hummingbird and Apple's framework; and what kind of feedback you want (which clients break, speed on different chips).

## Pre-launch checklist
- [ ] Replace hero/README lead examples with tasks that reliably fit in 4k tokens. Move diff/file review lower, with a size note.
- [ ] On context overflow, print input token count, the limit and a concrete suggestion. Consider an opt-in `--truncate`.
- [ ] Put "best for short inputs, about 3,000 words max" and the requirements line directly beside the install command on the site and README.
- [ ] Change the default server port away from Ollama's 11434 (or justify it and detect conflicts).
- [ ] Make exit-5 output name the exact failing condition and the System Settings fix (including "managed by your organisation").
- [ ] Reword "drop-in OpenAI replacement" and publish a tested works/doesn't-work list of named clients.
- [ ] Reword "Apple locked it behind Siri" and "nothing leaves your machine. Ever." to claims you can defend.
- [ ] Harden `cmd -x`: flag destructive commands and keep execution opt-in in the `.zshrc` snippet.
- [ ] Link the 50 unedited examples from the top of the README and site, including weak outputs.
- [ ] Label or remove GUI screenshots for the "coming soon" companion.
- [ ] State whether the Homebrew install is a prebuilt bottle (signed/notarised?) or a source build, and check that "ten seconds" is true for it.
- [ ] Credit Hummingbird and Apple's FoundationModels framework in the README and first comment.
- [ ] Test the demo, links, Homebrew install, `make install` and quickstart end to end on a clean macOS 26 Mac (and on one with Apple Intelligence off) before posting.
