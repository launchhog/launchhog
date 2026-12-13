# Launch review: Understudy (background macOS Driver launch)

## In one paragraph
Understudy is an MIT-licensed monorepo for building, testing and running computer-use agents. It includes cross-OS sandboxes, an agent runtime, a benchmark/RL harness, Paddock (local Apple Silicon VMs) and Co-op. This launch is for one piece: **the Driver**, which lets agents such as Claude Code or Cursor work native macOS apps in the background without taking your cursor, focus or Space. The launch post is a technical deep-dive on SkyLight, Apple's private window-server framework. **Short answer to your question: post the SkyLight write-up as a Show HN first, framed narrowly around the Driver.** Then do X and r/ClaudeAI / r/LocalLLaMA the same day or the next. Leave Product Hunt for later, if you use it at all. Expect a strong reception for the write-up and for the "agent uses my Mac while I keep working" demo. The first attacks will be on four things: the private-API dependency (it breaks on macOS updates and looks like malware-grade access), the `curl | bash` installer with no stated permissions or macOS version, missing cloud prices, and a scope that looks too big for three people. The Driver story is good. What will hurt the reception is everything around it that isn't stated.

## What I read
- **Your project:** PRODUCT.md only (there is no code in the folder). I had no website, repo, README, write-up draft or demo video, and no web access.
- **Comparable products I know of** (from general knowledge up to mid-2026; I did not check current state or prices):
  - Agent sandboxes: E2B (incl. its desktop sandbox), Scrapybara, Daytona, Modal sandboxes, Browserbase/Steel/Hyperbrowser for browser-only agents.
  - The vendors' own computer-use products: Anthropic's computer-use reference container, OpenAI's Operator/CUA agent.
  - macOS VMs on Apple Silicon: Tart (Cirrus Labs), UTM, VirtualBuddy, OrbStack (Linux).
  - Native macOS automation for agents: AppleScript/Shortcuts, Accessibility-based MCP servers such as Peekaboo-style screenshot/click tools, Hammerspoon.
  - Benchmarks: OSWorld, ScreenSpot, Windows Agent Arena.
  - I have no comment dataset. Anything below about how commenters will react is my reasoning from the pattern of reactions these kinds of launches usually get, not quotes.

## The product itself
- **Who it is for, and what they do today:** developers who already run Claude Code / Cursor / Codex and want the agent to use GUI-only Mac apps (Xcode, Figma, Blender, a DAW, a simulator) without taking over the machine. Today they either let the agent take the foreground with Accessibility/screenshot MCP tools and stop working themselves, set up a separate macOS VM (Tart/UTM) or second Mac, or avoid GUI tasks altogether.
- **Is the need real?** **Strong** for the Driver. "The agent grabbed my mouse" is the obvious pain with every computer-use demo on a personal machine, and background, multi-cursor control is a clear, demoable fix. **Mixed** for the rest of the platform at this launch. Sandboxes, Bench and the data offerings are real needs, but they are crowded markets and none of them is what this post is about.
- **Already out there:**
  - **Accessibility/screenshot MCP tools on macOS:** ahead on simplicity, public APIs and well-known permissions. Behind on background operation, on canvas/Chromium surfaces, and on multiple agents at once.
  - **Running the agent inside a macOS VM (Tart, UTM, or your own Paddock):** ahead on isolation and safety. Behind because the apps, files and logins aren't the user's own, and because of setup cost and Apple's two-VM-per-host limit.
  - **E2B / Scrapybara / Daytona desktop sandboxes:** ahead on maturity, published pricing and mindshare. Behind on macOS (mostly Linux) and on local/hybrid runs.
  - **Anthropic/OpenAI first-party computer use:** ahead on trust and integration. Behind on running native Mac apps in the background on your own machine.
- **What gets products like this picked up:**
  - A 30–60 s video of an agent working in a background app while the human keeps typing: **partly**. A website demo exists but is a simulated Xcode desktop, and a real Driver video isn't mentioned.
  - A genuinely new technical insight: **have** (the SkyLight write-up).
  - Works with tools people already use (Claude Code skill, MCP): **have**.
  - One-command install that you can trust: **partly**. There's a one-liner, but it's `curl | bash` with permissions unstated.
  - Open source with a clear licence: **have** (MIT, with third-party licences disclosed).
  - Clear price for the paid part: **missing**.
- **What would stop a willing user:** granting an unknown binary broad macOS permissions (likely Accessibility + Screen Recording, and you don't say which); piping a remote script into bash; not knowing which macOS versions work or whether the next update breaks it; for cloud sandboxes, a sign-up and API key plus unknown pricing and unknown data retention.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Permissions, minimum macOS version and what the Driver can see/do are unstated (obj. 2, 3) | "Not stated in launch material" for permissions and macOS version | Blocks adoption | Small: one "Requirements & permissions" section in the Driver README and post |
| ★ Private SkyLight API: there's no stated plan for when macOS updates break it, and no list of tested versions (obj. 1) | Driver relies on the private SkyLight framework | Blocks adoption for cautious users | Small–medium: a tested-versions matrix, a fallback-behaviour note, a "how we track betas" paragraph |
| ★ No real-world Driver video, only a simulated demo (obj. 7) | Website demo is "a simulated Xcode desktop" | Hurts | Small: record one unedited screen capture of an agent in a background app while you type |
| Cloud pricing and data retention not stated (obj. 5) | "Specific prices or tiers: Not stated"; retention "Not stated" | Hurts (cloud only) | Small: publish per-minute/hour prices and retention in the docs |
| Scope sprawl: six packages plus data offerings, launched by ~3 people (obj. 4) | Package list; team size | Hurts (credibility) | Small: in the post, scope to the Driver; link the rest once |
| `curl \| bash` as the only install path (obj. 3) | Getting started | Hurts | Small–medium: Homebrew tap, signed/notarised binary, checksum |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "This uses private SkyLight APIs. It'll break on the next macOS point release, and Apple could kill it at any time."
- **How likely:** Very likely. It's the first thing any Mac developer will notice, and your own post title puts it front and centre.
- **Why I expect it:** tools built on private macOS frameworks (window managers, screen tools) reliably draw this comment, usually from people who have been burned before.
- **Does it apply to you?** Yes. The Driver depends on SkyLight, and PRODUCT.md has no tested-versions list or breakage policy.
- **Do before launch:** publish the macOS versions you have tested and what happens when a call fails (falls back to visual/foreground?). **Prepared answer:** "Yes, it's private API, and we're upfront about that in the post. We test against every macOS beta and pin known-good versions in the README; if a SkyLight call stops working, the Driver [falls back to X] instead of failing silently. There's no public API that allows background input to arbitrary apps, which is the whole reason this exists."

### 2. "So I'm giving an AI agent invisible control of my Mac, in apps I'm not even looking at? That's a security nightmare."
- **How likely:** Very likely. "Background" and "multiple cursors you can't see" sounds like a remote-access tool.
- **Why I expect it:** every computer-use launch gets the prompt-injection and "it'll rm -rf / email my boss" thread. Invisible operation makes it worse.
- **Does it apply to you?** Partly. Sessions are recorded as replayable trajectories (a good answer), but nothing in the doc covers scoping (which apps it may touch), confirmation for risky actions, or a kill switch.
- **Do before launch:** if they exist, document per-app allowlists, a visible indicator (menu-bar icon / overlay) and a one-key stop. If they don't, say so and point to the trajectory recording. **Prepared answer:** "The agent only acts through tools you expose via MCP, and every session is recorded so you can replay exactly what it did. You can restrict it to [specific apps] and stop it from [menu bar / hotkey]. For untrusted tasks, run the same agent in a Paddock VM instead of on your own desktop."

### 3. "`curl … | bash` to install something that needs Accessibility and Screen Recording? No thanks. What permissions does it actually take?"
- **How likely:** Very likely on HN.
- **Why I expect it:** pipe-to-shell installers are criticised on almost every developer launch, and here the payload gets deep system access.
- **Does it apply to you?** Yes. The installer is the only path, and permissions and minimum macOS version are "Not stated in launch material".
- **Do before launch:** list the exact TCC permissions and why each is needed; ship a notarised binary or Homebrew tap; show the install script's contents and checksum. **Prepared answer:** "Fair. The script is [N] lines and just downloads a notarised binary; you can read it [link] or `brew install` instead. It needs Accessibility and Screen Recording, for [reasons], and nothing leaves your machine except what your model provider receives."

### 4. "Is this a driver, a sandbox cloud, a VM manager, a benchmark, an RL data company or a dataset vendor? Pick one."
- **How likely:** Likely. Anyone who clicks from the post to the website sees six packages plus annotated-data and app-replica offerings.
- **Why I expect it:** small teams with broad platforms often get "too much surface area, which of these is maintained?" comments, and it lowers trust in each piece.
- **Does it apply to you?** Yes. ~3 people; six packages; data offerings; cloud service.
- **Do before launch:** title and first paragraph about the Driver only; one line in the first comment says "it's part of a larger open-source toolkit". **Prepared answer:** "Everything shares one core (the computer server / SDK), which is why a small team can keep it in one repo. Today's launch is just the Driver; the rest is optional and usable on its own."

### 5. "Why not just use E2B / Scrapybara / a Tart VM? And what does the cloud cost?"
- **How likely:** Likely. It comes up as soon as people see the sandbox side and "book a call".
- **Why I expect it:** sandbox launches are almost always compared against E2B and similar tools, and "Pricing page, but no prices, plus book a call" draws comments.
- **Does it apply to you?** Partly. Your real differentiation (macOS + Windows + Android + local QEMU/Paddock under one API, snapshot/fork) is strong, but pricing is not stated.
- **Do before launch:** publish cloud prices (especially macOS, which is costly and constrained by Apple's licensing). Add one comparison table in the docs. **Prepared answer:** "If you only need Linux in the cloud, E2B is great. We focus on macOS and Windows desktops, local and cloud under the same API, with snapshot/fork. Cloud macOS costs [price]; everything local is free and MIT."

### 6. "Apple's licence only allows two macOS VMs per host. How are you forking macOS into 7 parallel clones in the cloud?"
- **How likely:** Possible to likely. Mac infrastructure people know this rule well.
- **Why I expect it:** any macOS-in-the-cloud offering gets questioned on the EULA and minimum lease terms.
- **Does it apply to you?** Partly. The fork-into-N example and "M1/M2/M4" cloud are shown without saying how licensing is handled.
- **Prepared answer:** "macOS sandboxes run on Apple hardware within Apple's virtualisation terms (max two macOS guests per physical Mac); fork-to-N for macOS means N slots across machines, so [say how it's billed/limited]. Linux and Windows forks don't have that constraint."

### 7. "The demo is simulated. Show it working on a real app with me typing at the same time."
- **How likely:** Possible. It depends on whether the post leads with a real recording.
- **Why I expect it:** "simulated" or polished demos invite "does this actually work?" doubt, and background operation is exactly the claim people will want to see.
- **Does it apply to you?** Yes. The interactive demo is a simulation; no real Driver capture is listed.
- **Do before launch:** an unedited 45-second capture, with the agent in Blender/Figma in the background and you editing a doc in the foreground. Put it at the top of the post and README.

### 8. "The optional extra pulls in AGPL ultralytics, so is this really MIT?"
- **How likely:** Possible. Licence-aware readers notice it.
- **Does it apply to you?** Partly. You already disclose it, which is the right move.
- **Prepared answer:** "Core is MIT. Only the optional `omni` extra pulls ultralytics (AGPL-3.0) and OmniParser weights (CC-BY-4.0); don't install it if that matters to you, and nothing else depends on it."

## Also likely to come up
- Which models actually work well with the Driver, and how often grounding misclicks on canvas apps (please give numbers on Understudy-Bench).
- Does it work with multiple displays, full-screen apps, Stage Manager, and apps on other Spaces?
- Can I run it on Intel Macs? (Paddock no; the Driver isn't stated.)
- Latency per action versus foreground Accessibility tools.
- Linux/Windows equivalent of the background driver: when?
- What does the VLM Router log or retain, and why would I route keys through you?
- Comparison to OpenAI/Anthropic native computer-use features and whether they'll make this redundant.
- How the business makes money long-term (cloud, data, partners) and whether the OSS stays MIT.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| The SkyLight deep-dive itself | Real, rare macOS internals knowledge; HN rewards this | Have |
| "My agent works while I keep my mouse" | Solves the most visible pain of computer use | Have (needs a real video) |
| Works with Claude Code / Cursor via MCP + skill | No new agent to adopt | Have |
| MIT, local-first options | Trust, no lock-in | Have |
| Canvas/Chromium support without an AX tree | Where most Mac automation fails | Have, but give evidence |
| Snapshot/fork for agents | Clear developer ergonomics | Have (secondary for this launch) |
| Honest limitations and licence notes | Lowers hostility | Partly, needs permissions + private-API section |

## Launch route
- **How products like this usually spread:** developer infrastructure for agents usually takes off from a technical post on Hacker News or a short demo video on X in the AI-engineering crowd. It then gets passed around in Claude Code / Cursor communities and Discords. Product Hunt does little for open-source dev infrastructure; it's mostly a badge and a backlink.
- **Recommended order for this product, and why:**
  1. **Hacker News, Show HN, weekday morning US Pacific.** Your launch asset is a deep technical write-up on private macOS internals, which is the strongest kind of HN post. You've done two smaller developer-forum launches already, so this one should be clearly new (the Driver), not a repost of the platform. Be in the thread for the first 3–4 hours with the prepared answers above. **Reception to expect:** strong interest in the write-up, plus a front-loaded critical thread on private APIs, security and `curl | bash`. If those three are answered in the post, the thread tilts positive. If not, they will dominate the top comments.
  2. **X, same day.** A 30–60 s real capture video (agent in background app, you typing in the foreground) with a link to the write-up. Tag nothing you're not affiliated with. Agent-engineering and Claude Code users are your fastest spreaders; this channel likely brings the most actual installs.
  3. **Reddit, day 1–3,** one sub at a time, rewritten for each, not cross-posted: r/ClaudeAI (the "Claude Code can now use Mac apps in the background" angle, with the skill), r/LocalLLaMA (local grounding model + local Paddock/QEMU, no cloud needed), r/MacOS or r/macapps only with a careful, non-promotional framing; expect a more consumer, more security-wary reaction there. Expect a smaller but practical reception: "does it work with X model?" questions and some "Reddit hates self-promo" friction if the post reads like an ad.
  4. **Your community chat, OpenClaw community, Claude Code/Cursor Discords:** post the skill and MCP config as a copy-paste snippet.
  5. **Product Hunt: optional, later.** Only if you want a broader "agents" audience for Co-op or the cloud, once pricing is public. Expect modest results for a CLI/infra launch.
- **First post: title options** (HN titles should be plain, without hype words):
  - `Show HN: Understudy Driver – let AI agents use macOS apps in the background` (recommended)
  - `Show HN: Background computer use on macOS via SkyLight, with multiple agent cursors`
  - `How we let agents click in background macOS windows without stealing the cursor` (if posted as the write-up rather than Show HN)
  - For X: "Your coding agent can now use Xcode/Figma/Blender while you keep working. Open source, MIT." + video.
  - Avoid in titles: "first multi-player computer-use", "infrastructure for every agent", the full platform list.
- **What the first comment should say:** who you are (small team, links to the two earlier launches); the one problem (agents taking over your Mac); how it works in two sentences (SkyLight, falling back to visual where there's no AX tree); **exact permissions, tested macOS versions and what happens on breakage**; what leaves the machine (only model calls to your chosen provider; nothing to your servers for local use); install options other than `curl | bash`; that it's MIT and part of a larger toolkit you don't need; known limits (macOS-only, private API); and a specific ask ("tell us which apps break").

## Pre-launch checklist
- [ ] "Requirements & permissions" section: exact macOS permissions with reasons, minimum and tested macOS versions, Intel vs Apple Silicon.
- [ ] Private-API note: tested versions matrix, fallback behaviour, how you track betas.
- [ ] Safety controls documented (app scoping, visible indicator, stop hotkey) or plainly stated as absent; link trajectory replay.
- [ ] One unedited real-world Driver video (background app + human in the foreground), at the top of the post and README.
- [ ] Install alternative to `curl | bash` (Homebrew or notarised download + checksum), and the script linked for reading.
- [ ] Say plainly what data leaves the machine for local Driver use, VLM Router and cloud sandboxes; state retention.
- [ ] Cloud pricing on the page, especially macOS, and how Apple's licensing limits fork-to-N for macOS.
- [ ] Post and title scoped to the Driver; the rest of the platform linked once.
- [ ] Credit to projects this builds on: Kasm, OmniParser, ultralytics (AGPL, optional), QEMU, Apple Virtualization.framework, and any prior SkyLight reverse-engineering work you drew on.
- [ ] Demo, links, Claude Code skill, MCP config and quickstart tested end to end on a clean Mac (fresh user account, latest public macOS and one version back).
