# Hearthline — Use the free LLM Apple already put on your Mac, from the terminal or any OpenAI client

## Makers
- One solo developer based in Austria (fictional name: Lukas Brenner, publishing under the handle "lbrenner-tools"). It is a personal open-source project. No company, team or funding stated.
- The same developer has two companion projects built on Hearthline (see "What we have ready for launch").

## What it is
Every Apple Silicon Mac running macOS 26 (Tahoe) or newer with Apple Intelligence enabled ships with a built-in language model: Apple's on-device foundation model. Apple exposes it to developers through the FoundationModels framework (a Swift API giving access to `SystemLanguageModel`), but out of the box it only powers Siri, Writing Tools and other system features. There is no terminal command, no HTTP endpoint and no way to pipe text through it unless you write a Swift app.

Hearthline is that Swift app: a single Swift 6.3 binary that wraps Apple's `LanguageModelSession` and exposes the on-device model three ways:
1. As a UNIX command-line tool (stdin/stdout, file attachments, JSON output, exit codes).
2. As an OpenAI-compatible HTTP server on `localhost:11434`, usable as a drop-in replacement with any OpenAI SDK.
3. As an interactive multi-turn chat with automatic context management.

Pitch line: the AI is already installed on your Mac; Hearthline gives it a front door. No API keys, no cloud, no subscriptions, no per-token billing. All inference runs on-device with no network calls.

## Who it is for
- Mac users and developers on Apple Silicon who work in the terminal and want a free, local LLM for shell scripts and pipes (summarising, translating, reviewing diffs, generating shell commands).
- Developers who already write code against the OpenAI API and want to point it at a local, zero-cost model by changing only the base URL.
- People who want to experiment with Apple's on-device model without writing a Swift app or installing Xcode.

## Features
1. **Single-prompt CLI.** `hearthline "What is the capital of Austria?"` prints the answer. Options: `--stream` for token streaming; `-s/--system <text>` or `--system-file <path>` for a system prompt; `-o/--output plain|json` (JSON output can be piped to `jq`, e.g. `.content`); `-q/--quiet` to suppress non-essential output for use inside `$(...)`; `--no-color`; `--temperature`, `--seed` (reproducibility), `--max-tokens`; `--permissive` to use Apple's more permissive content guardrails.
2. **Pipe-friendly input.** stdin, prompt arguments and files compose: `echo "text" | hearthline "Summarize this"`; `git diff HEAD~1 | hearthline -f CONVENTIONS.md "Review this diff against our conventions"`.
3. **File attachments (`-f/--file`).** Repeatable flag; file contents are prepended to the prompt text. A file alone can be the whole prompt. Examples: explain a source file, compare two files, review a diff against a style guide, extract rows from a CSV with JSON output, generate test cases from a spec.
4. **Exit codes for scripting.** 0 success, 1 runtime error, 2 usage error, 3 guardrail blocked, 4 context overflow, 5 model unavailable, 6 rate limited.
5. **Interactive chat (`--chat`).** Multi-turn conversation with optional system prompt; type `/quit` to exit. Five context-trimming strategies for the small window: `newest-first` (default, keep recent turns), `oldest-first`, `sliding-window` (with `--context-max-turns`), `summarize` (compresses old turns using the on-device model itself), `strict` (error on overflow, no trimming). `--context-output-reserve` sets tokens reserved for output (default 512).
6. **OpenAI-compatible server (`--serve`).** Base URL `http://localhost:11434/v1`. Model name `apple-foundationmodel`. Works with the official OpenAI Python client (`api_key` can be any string).
   - Supported: `POST /v1/chat/completions` (streaming via SSE with usage stats in the final chunk, and non-streaming); `GET /v1/models`; `GET /health` (model availability, context window, languages); tool/function calling (OpenAI tool schemas converted to Apple's native `Transcript.ToolDefinition`, plus JSON detection, full round-trip); `response_format: json_object` (implemented via system-prompt injection); `temperature`, `max_tokens`, `seed` (mapped to Apple's `GenerationOptions`); `finish_reason` values `stop`, `tool_calls`, `length`; context strategies via extension fields `x_context_strategy`, `x_context_max_turns`, `x_context_output_reserve`; CORS (with `--cors`).
   - Debug only (server started with `--debug`): `GET /v1/logs`, `GET /v1/logs/stats` request inspector endpoints.
   - Not supported: `POST /v1/completions` (legacy, returns 501); `POST /v1/embeddings` (501, embeddings not available on-device); `logprobs=true`, `n>1`, `stop`, `presence_penalty`, `frequency_penalty` are rejected with 400 (`n=1` and `logprobs=false` accepted as no-ops); image/multi-modal input rejected with 400 and a clear error. An `Authorization` header is accepted and ignored by default.
7. **Server security options.** `--port` (default 11434), `--host` (default 127.0.0.1), `--allowed-origins` (adds to localhost defaults), `--no-origin-check`, `--token <secret>` / `--token-auto` (Bearer token auth, auto-generated and printed), `--public-health` (keep `/health` unauthenticated on non-loopback token-protected binds), `--footgun` (disables all protections: no origin check + CORS), `--max-concurrent` (default 5). A separate server-security doc explains these.
8. **Introspection.** `--model-info` prints model capabilities; `--release` shows detailed version, build metadata (commit, date, Swift version) and capabilities; `-v/--version`.
9. **Environment variables** for defaults: system prompt, host, port, token, temperature, max tokens, context strategy, max turns, output reserve (all prefixed `HEARTHLINE_`), plus `NO_COLOR`.
10. **Demo scripts (`demo/` folder).** Shell scripts powered by Hearthline:
    - `cmd` — natural language to a shell command; `-x` executes after confirmation, `-c` copies to clipboard. Also offered as a one-line shell function to paste into `.zshrc`.
    - `oneliner` — builds pipe chains (awk, sed, sort, uniq) from plain English.
    - A "system narrator" script that describes what your Mac is doing right now in the style of a nature documentary; `--watch` narrates continuously every 60 s.
    - `wtd` ("what's this directory?") — instant project orientation.
    - `explain` — explains a command, error message or code snippet.
    - `naming` — naming suggestions for functions, variables, files.
    - `port` — what's using this port.
    - `gitsum` — summarises recent git activity in a few sentences.

## How it works
```
CLI (single/stream/chat) ──┐
                           ├─→ FoundationModels.SystemLanguageModel
HTTP server (/v1/*) ───────┘   (100% on-device, zero network)
                                ContextManager → Transcript API
                                SchemaConverter → native ToolDefinitions
                                TokenCounter → real token counts (SDK 26.4)
```
- Stack: hardware (Apple Silicon Neural Engine + GPU) → Apple's on-device LLM shipped with macOS → FoundationModels.framework → Hearthline (CLI + HTTP server + context management) → user's terminal, shell scripts, OpenAI SDKs, curl.
- The model (as described on our site, citing Apple ML Research): ~3B parameters, 4,096-token context window, ~3.5 bits per weight quantization, mixed 2/4-bit precision, runs on the Neural Engine. Languages: English, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Chinese. One model only, not configurable.
- Written in Swift 6.3 with strict concurrency. HTTP server built on Hummingbird. Single `Package.swift` with three targets: a pure-logic core library (no FoundationModels dependency, unit-testable), the executable (CLI + server), and a test target.
- Real token counting via the SDK; OpenAI tool schemas converted to Apple's native tool definitions.
- Data handling: every token is generated locally; nothing leaves the machine. Server binds to 127.0.0.1 by default with origin checks; can be exposed on other interfaces with token auth. Apple's safety guardrails sit in front of the model.

## Getting started
Requirements: Apple Silicon Mac, macOS 26 Tahoe or newer, Apple Intelligence enabled in system settings. No API keys or accounts. Building from source needs Command Line Tools with the macOS 26.4 SDK (ships Swift 6.3); no Xcode required.

Homebrew (recommended):
```
brew tap <our-tap>
brew install <our-tap>/hearthline
hearthline "Hello, Mac!"
```
Build from source:
```
git clone <our repo>
cd hearthline
make install    # builds release and installs to /usr/local/bin
```
Site copy: "Two commands. Ten seconds." to first result. Server mode: `hearthline --serve`, then point any OpenAI client at `http://localhost:11434/v1` with model `apple-foundationmodel`. A troubleshooting install doc is included.

Developer workflow: `make install` / `make build` auto-bump the patch version, update the README version badge and generate build metadata; `make release-minor` / `make release-major`; `swift build` for debug builds.

## Pricing and licence
Free. Open source under the MIT licence. The model itself costs nothing: $0 token cost, no subscriptions, no per-token billing — it runs on hardware you own.

## Claims and numbers we will make at launch
- The no-cost model that already ships on your Mac (paraphrased tagline); Apple locked it behind Siri, Hearthline sets it free.
- 100% on-device inference, zero network calls; "nothing leaves your machine. Ever."
- $0 token cost; no API keys, no cloud, no subscriptions.
- 4,096-token context window (input + output), roughly 3,000 English words; "enough for most single-turn tasks and short chats."
- Underlying model: ~3B parameters, ~3.5 bpw, mixed 2/4-bit, Neural Engine, 9 languages.
- Drop-in OpenAI replacement: "change one URL, keep your code."
- 48 unit tests (pure Swift, no XCTest needed) and 51 integration tests (Python/pytest against the running server).
- 50 real prompts with unedited model outputs published as an examples doc.
- No Xcode required to build or test.

## Known limitations
- Context window is 4,096 tokens, input and output combined (~3,000 English words).
- macOS 26+ on Apple Silicon only; requires Apple Intelligence enabled.
- One fixed model (`apple-foundationmodel`), not configurable.
- Apple's guardrails may block benign prompts (false positives exist); `--permissive` relaxes them somewhat.
- Speed: on-device, not cloud-scale — expect a few seconds per response.
- No embeddings; no vision / image input.
- Legacy completions endpoint and several sampling parameters (`stop`, penalties, `logprobs`, `n>1`) not supported.

## What we have ready for launch
- Public GitHub repo with detailed README (install, quick start, OpenAI compatibility table, CLI reference, exit codes, env vars, architecture, build & test), screenshots of the CLI and GUI.
- Homebrew tap for one-line install.
- Project website with an animated terminal demo ("Watch it work"), model facts, three usage modes, how-it-works diagram, demo-script gallery, OpenAI compatibility section and install instructions.
- Docs: install troubleshooting, tool-calling guide, server security guide, 50 examples with unedited outputs.
- `demo/` folder of eight shell scripts.
- Companion projects by the same developer: a native macOS SwiftUI debug GUI (chat, request/response inspector, request logs, context settings, on-device speech-to-text and text-to-speech; marked "coming soon" on the site, repo linked from README) and a menu-bar clipboard-actions app (fix grammar, translate, explain code, summarise selected text; "under heavy development").
- Launch post: a Show HN post.
