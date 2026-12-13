# Understudy — open-source infrastructure to build, test and run agents that operate computers, now with a background driver for native macOS apps

## Makers
Understudy is built by Halyard Systems, Inc., a San Francisco startup of about three people founded in 2025 and backed by a startup accelerator. One co-founder previously worked at a large technology company. Seed funding is not confirmed. The project lives in one public monorepo under an MIT licence, with a community chat server, a blog and docs site. This is our main launch of the background macOS driver. It follows two smaller developer-forum launches earlier in the year: version 0.2 of our macOS VM tool, Paddock, in January, and our benchmark, Understudy-Bench, a week later. The launch post is a technical write-up on macOS window internals. It explains how Apple's private SkyLight window-server framework lets several agent cursors work in background apps.

## What it is
Understudy is a platform for "computer-use" agents: AI agents that see a screen, move a mouse, type and run shell commands to finish tasks in real desktop apps. Our website pitch, roughly: give every agent its own cloud desktop, built for Claude Code, Codex, OpenClaw and other computer-use agents. The website's comparison: general cloud VMs (e.g. EC2) were not designed for agents.

The repo is a set of packages. Each one can be used on its own:
- **Understudy Driver** (the launch focus): drives any native macOS app in the background. The user keeps their own cursor, focus and Space.
- **Understudy Sandboxes**: one Python API and CLI for ephemeral VMs or containers running Linux, macOS, Windows or Android, in our cloud or locally.
- **Understudy Agent**: an agent framework and runtime for observe-reason-act loops on those sandboxes.
- **Understudy Co-op (CLI `understudy-coop`)**: gives any coding agent a sandboxed desktop whose windows show up natively on the user's own desktop.
- **Understudy-Bench**: benchmarks and reinforcement-learning environments for computer-use agents.
- **Paddock** (with **Paddock-Dock**): macOS/Linux VM management on Apple Silicon, plus a Docker-compatible interface.

## Who it is for
- Developers who use coding agents (Claude Code, Cursor, Codex, OpenClaw) and want those agents to operate GUI apps on a Mac without taking over the machine.
- Teams building computer-use agents who need disposable, snapshot-able desktops on any OS at scale.
- Researchers and model trainers who evaluate agents on desktop tasks and collect trajectories or training data for RL.
- Mac developers who want local macOS/Linux VMs on Apple Silicon.

## Features
1. **Background computer use on macOS (Understudy Driver).** Agents click, type and check results in any native macOS app while it stays in the background. They do not steal the user's cursor, keyboard focus or active Space. It also works on surfaces with no Accessibility tree, such as Chromium web content and canvas-based tools (examples: Blender, Figma, DAWs, game engines). The launch post describes multiple cursors, so more than one agent can work in background windows at once, using macOS's SkyLight window-server internals. It can be used from a CLI or as an MCP server for Claude Code, Cursor and custom MCP clients. Every session is recorded as a trajectory that can be replayed. A Claude Code skill, a full tool reference and architecture notes come with the package.
2. **Same sandbox API on any OS.** A single Python API (`Sandbox`, `Image`) creates ephemeral sandboxes from images: `linux()`, `macos()`, `windows()`, `android()`. Calls cover shell commands, screenshots, mouse clicks at coordinates, keyboard typing and multi-touch gestures on mobile. Support matrix: Linux container, Linux VM, macOS, Windows and Android run in both our cloud and locally (QEMU). Bring-your-own-image (.qcow2, .iso) works locally now and is "coming soon" in the cloud.
3. **Sandbox CLI.** Commands launch a desktop (`launch ubuntu` / `launch macos`), open a live GUI session over VNC, open an interactive shell, `exec` a command, take a `snapshot` and `fork` a snapshot into N parallel clones (the website example uses 7). Sandboxes get auto-generated adjective-animal names.
4. **Configure, snapshot, fork.** Install dependencies once (e.g. `brew install node` on macOS), save the full sandbox state, restore it, or fork it into parallel runs. A Snapshot API saves and restores full state. We claim hot-start in under 1 second.
5. **Cloud desktops.** Linux, Windows, macOS and Android sandboxes come with a display, a browser and root access. They come from prebuilt images designed for computer-use agents and can run in our cloud or self-hosted. Cloud macOS hardware is shown as M1/M2/M4 compute, 8–32 GB memory and any disk size.
6. **Built into every sandbox:** a display server, an MCP endpoint, a REST API and the agent runtime.
7. **Computer SDK:** screenshots, clicks, typing, shell commands, file I/O and Playwright.
8. **Agent SDK / runtime:** observe-reason-act loops, budget limits, trajectories and custom tools. It supports Claude, Gemini, Qwen, UI-TARS and other models. A local grounding model can be combined with a cloud planner model. An optional "omni" extra uses Microsoft's OmniParser for screen parsing.
9. **MCP server:** lets Claude Desktop, Cursor or any MCP client use Understudy agents as tools.
10. **VLM Router:** one API key gives access to models from Anthropic, OpenAI, Google, Microsoft and Alibaba.
11. **Understudy Co-op (co-op computer use for any agent).** `npx understudy-coop` runs an onboarding flow. After that, `understudy-coop claude` runs Claude Code inside a sandbox, `understudy-coop openclaw` does the same for OpenClaw, and `understudy-coop chromium` runs any GUI workflow. There are also direct `--screenshot`, `--type "<text>"` and `--click <x> <y> [button]` commands. Individual sandbox windows appear natively on the user's desktop, streamed with H.265, with a shared clipboard and audio. Built-in support covers browser agents and device agents (iOS, Android). The website's top news item announces the first "multi-player computer-use", demoed live at an OpenClaw community conference, where Co-op was first shown.
12. **Understudy-Bench (evals and RL).** Agents can be evaluated on OSWorld, ScreenSpot, Windows Arena and custom tasks. Tasks are verifiable and run on real desktop sandboxes, with programmatic rewards, oracle solutions and an RL dataloader. Users can bring their own agent, compare models side by side and export trajectories for training. Parallel runs are supported (e.g. `--max-parallel 4`). There is a public task registry and a "partner with us" program. Example tasks on the website: build an Xcode project, create a Unity scene, install and configure nginx, remove an image background, book a flight in Chrome, merge PDFs.
13. **Recordings to training data.** A trace recorder captures agent sessions. Users can score and filter runs (e.g. score ≥ 0.5) and feed them into training pipelines; the website shows a GRPO training view as an example.
14. **Data offerings shown on the website:** human-annotated screenshots with bounding boxes, dense captions, element metadata and OCR. Also task environments: full replicas of web apps (Slack-, Spotify-, WhatsApp- and banking-style apps, desktop and mobile) with verifiable tasks, reward signals and multi-step compositions.
15. **Paddock (local macOS VMs).** Creates and manages macOS and Linux VMs on Apple Silicon with near-native performance, using Apple's Virtualization.framework. It has a headless mode, uses the same Computer SDK and is MIT licensed. One command pulls and runs a vanilla macOS Sequoia image. The January 0.2 release added unattended macOS setup. Paddock-Dock gives Paddock VMs a Docker-compatible interface.

## How it works
- **Driver:** a native macOS component, installed with a shell script. It sends input and reads app state in background windows through macOS window-server internals (the private SkyLight framework), so it does not move the user's visible cursor or focus. It falls back to visual interaction where there is no Accessibility tree. It is exposed through a CLI and an MCP server. Sessions are stored as replayable trajectories.
- **Sandboxes:** each VM or container runs a computer server (our driver for UI actions and code execution inside the sandbox), a display server, an MCP endpoint and a REST API. Cloud sandboxes run on our infrastructure. Local sandboxes use QEMU, or Paddock on Apple Silicon (Apple Virtualization.framework). Some VNC/streaming parts build on Kasm (MIT).
- **Agents:** model calls go to the user's chosen provider (Anthropic, OpenAI, Google, Microsoft, Alibaba models, or open models such as Qwen and UI-TARS), either directly or through our VLM Router with one key. Grounding can run locally while planning runs on a cloud model.
- **Requirements:** the Python SDK needs Python 3.11 or later. Paddock needs Apple Silicon. Understudy-Bench uses `uv` and Docker-based base images for Linux.
- **Where data goes:** with local runs (Driver, QEMU, Paddock), screens stay on the user's machine, apart from what is sent to whichever model provider they use. Cloud sandboxes and the VLM Router run on our servers. Retention and data-handling details: Not stated in launch material. The website links a privacy policy, cookie policy and terms of service.

## Getting started
- **Driver (macOS):** run the one-line `curl … install.sh | bash` installer from the repo. Then use the CLI, or add the MCP server to Claude Code, Cursor or another client; a Claude Code skill is included. Which macOS permissions are needed (e.g. Accessibility or Screen Recording) and the minimum macOS version: Not stated in launch material.
- **Sandboxes (Python):** `pip install` the SDK (Python 3.11+). Open an ephemeral sandbox with `Image.linux()` (or macOS/Windows/Android) and call shell, screenshot, click and type. Cloud sandboxes need a free sign-up on our website and an API key. Local sandboxes need QEMU.
- **CLI:** launch a sandbox, open VNC, open a shell. Three commands get you to a live cloud desktop.
- **Co-op:** `npx understudy-coop` for onboarding, then `understudy-coop claude`.
- **Bench:** clone, then `uv tool install -e .`, build a base image (`linux-docker`), and run a dataset with an agent.
- **Paddock:** one-line install script, then `paddock run macos-sequoia-vanilla:latest`.
- Time to first result: hot-start for cloud sandboxes is claimed to be under 1 s. Other times: Not stated in launch material.

## Pricing and licence
- All code is MIT licensed and free. Third-party parts keep their own licences: Kasm (MIT), OmniParser (CC-BY-4.0), and the optional `omni` extra pulls in ultralytics (AGPL-3.0).
- Cloud sandboxes are a paid service. New users get their first sandbox runs free after signing up. Specific prices or tiers: Not stated in launch material (the website has a Pricing page and a "book a call" option for sales).
- We accept GitHub Sponsors.

## Claims and numbers we will make at launch
- Background control of any native macOS app without taking the cursor, focus or Space, including in Chromium and canvas apps; multiple agent cursors at once.
- One API across Linux, macOS, Windows and Android, both cloud and local.
- Sandbox hot-start in under 1 second via snapshots.
- Near-native VM performance on Apple Silicon.
- Fork a configured sandbox into many parallel clones instantly.
- Cloud macOS on M1/M2/M4, 8–32 GB RAM.
- Built for Claude Code, Codex, OpenClaw and computer-use agents; MCP support for Claude Desktop, Cursor and any MCP client.
- First "multi-player computer-use", shown live at an OpenClaw community event.

## Known limitations
- Bring-your-own-image in the cloud is "coming soon"; it works only locally at launch.
- Paddock needs Apple Silicon. The Python SDK needs Python 3.11+.
- The optional `omni` extra brings in an AGPL-3.0 dependency, and OmniParser is CC-BY-4.0.
- The Driver is macOS-only.
- We note that Apple, Microsoft, Canonical and the others named are not affiliated with or endorsing the project.

## What we have ready for launch
- A public MIT monorepo with a README for each component and install scripts.
- A website with an interactive product demo: a simulated Xcode desktop that runs through snapshot and fork, a benchmark run, a trajectory viewer and a training view.
- Full docs: get-started guides, examples, API reference for the Agent SDK and Sandbox SDK, CLI references for Bench and Paddock, and a Paddock FAQ.
- A Bench partner site with a task registry.
- The launch post: a technical deep-dive on macOS window internals and SkyLight for multi-cursor background agents.
- Blog, changelog, community chat server, office hours and a careers page.
- Free sign-up with free first sandbox runs, plus a "book a call" option.
