# Launch review: Plateworks

## In one paragraph
Plateworks is an open-source, local-first take on Claude Design. A web app and a local daemon drive whichever coding-agent CLI you already have, using file-based skills and Markdown design systems, to produce finished decks, landing pages, prototypes and documents. It is for developers and designer-developers who already pay for an agent CLI and don't want another subscription. The design machinery will land: the turn-1 question form, deterministic visual directions, the anti-slop rules and design systems as plain files all show real taste, and the screenshots will earn stars. **The weakest part, for a first-time user, is the trip from "this looks great" to "I have my own artifact on screen".** There is no hosted demo and no video. Setup has hidden prerequisites: Node 18+, pnpm, git, and an agent CLI that is installed *and* authenticated. That gets you a two-process dev server. Only one of the six CLIs gets the full-fidelity experience, nobody says how long or how much a first artifact costs, and the website's "download" link plus a "desktop app / paid cloud quota" pricing line describe a product the README doesn't ship. At launch this shows up in three ways. Many stars will turn into few working installs. The first wave of comments and GitHub issues will be about setup ("no CLI detected", "Codex output never renders", "is there a demo?") rather than design quality. And people who hit the pricing mismatch will ask whether this is really open-core.

## What I read
- Your project: `PRODUCT.md`, the only file in the project folder. It covers the makers, features, architecture, getting-started steps, pricing/licence, launch claims, known limitations and launch assets. I did not see the repo, README, QUICKSTART, website or screenshots themselves, so anything I say about them comes from how PRODUCT.md describes them.
- Comparable products I know of: Claude Design (as PRODUCT.md describes it; I know little about it first-hand), v0, Lovable, Bolt.new and its open-source fork bolt.diy, Gamma and similar AI deck tools, Figma's and Google's AI design/prototype tools, and the many open-source "local alternative to X" launches on GitHub and Hacker News. I did not look at the earlier open-source Electron Claude Design alternative you credit. I had no web access and no comment dataset, so everything below about reactions is reasoned expectation, not observed data.

## The product itself
- **Who it is for, and what they do today:** A developer or technical designer who needs a deck, landing page or prototype quickly. Today they use Claude Design / v0 / Lovable / Gamma (paid, hosted), prompt their coding agent directly for an HTML file, or build it by hand in Figma/Keynote.
- **Is the need real?** Mixed-to-strong. "Use the subscription I already pay for instead of a new one" and "no lock-in" are real, recurring motivations in the developer audience, and decks plus internal documents are a constant chore. It is mixed because the people who feel the need most (non-developers making decks) are exactly the ones the setup excludes. The developers who can get through setup could also just ask Claude Code for an HTML deck, so Plateworks has to show clearly that its skills and design systems beat the raw prompt.
- **Already out there:**
  - Claude Design: ahead on zero setup, polish and a single best model path. Behind on openness, price, lock-in and editable prompts.
  - v0 / Lovable / Bolt: ahead on instant hosted trial and deploy. Behind on design-system discipline, non-web outputs (decks, PPTX, documents) and BYOK.
  - Gamma and similar deck tools: ahead on ease and sharing. Behind on code ownership and customisation.
  - Just prompting your agent CLI directly: ahead on zero install. Behind on the form, directions, critique loop, frames, preview and exports.
- **What gets products like this picked up:**
  - A zero-setup "see it in 10 seconds" path: **partly**. The showcase `example.html` files open with no setup, but they are static examples, not the product.
  - A short video of the loop: **missing**.
  - A credible "alternative to famous paid thing" angle: **have**.
  - Plain-file extensibility contributors can PR into: **have**.
  - Clear honest cost/time to first result: **missing**.
- **What would stop a willing user:**
  - **Install:** clone + pnpm + two ports + a native SQLite module.
  - **Dependency:** an authenticated agent CLI, or an Anthropic key.
  - **Hidden cost:** each artifact spends the user's subscription or tokens on a multi-turn, two-pass critique run, and the amount isn't stated.
  - **Trust:** an agent with `Bash` and `WebFetch` runs in a folder, there is no privacy statement, and the browser fallback asks you to paste an API key.
  - **Confusing pricing:** "desktop app" and "paid cloud quota" vs a BYOK web app.

### The first-run path, step by step (the part you asked about)
What a first-time visitor actually goes through, and where each step leaks people:

1. **Lands on the website or README.** The website's "download" link and the pricing line "desktop app free… cloud model quota by paid subscription" suggest an installable app with a hosted option. The README describes a repo you clone and run as a dev server. *Leak: people looking for a download or a hosted tier leave, or come back as "where's the app?" comments.*
2. **Looks for a demo.** There are 8 screenshots and no video, and nothing is hosted. The `example.html` files show outputs, not the loop (form → todo stream → render). *Leak: the most persuasive part of the product, the interactive loop, is invisible unless you install.*
3. **Checks prerequisites.** "Three commands to start" hides the real prerequisites: Node 18+, pnpm, git, and an agent CLI installed and authenticated on `PATH`. OS support isn't stated. *Leak: Windows users, and anyone without a CLI, stop here or hit errors later.*
4. **Runs `pnpm install` / `pnpm dev:all`.** `better-sqlite3` is a native module, and installs commonly fail on mismatched Node versions or Windows toolchains. Two ports (:7456, :5173) can collide with things already running. The runtime folder is hard-coded inside the repo. *Leak: install errors become your first GitHub issues.*
5. **First load.** Auto-detection picks a CLI from `PATH`. If the user's shell `PATH` (nvm, Homebrew, asdf) differs from the daemon's, or the CLI is installed but not logged in, the result is "no CLI found" or a silent auth failure. The welcome dialog's API-key prompt makes people think a key is mandatory. *Leak: confusion about whether you need a key at all.*
6. **First prompt.** The user expects output, but turn 1 is a question form by design, and if there is no brand, turn 2 is the direction picker. That is great for quality, but nobody has told them what to expect. Then the agent plans, writes, self-critiques (two passes is "normal") and lints. Time and token cost are unstated. *Leak: "it took minutes and burned a chunk of my quota for one landing page".*
7. **If the CLI isn't Claude Code.** Codex, Cursor, Gemini, OpenCode and Qwen send plain stdout. The live todo card and tool-call panel, which are a headline feature in the screenshots, are degraded or absent, and getting a clean `<artifact>` out of free text is less reliable. *Leak: "works with the agent you already have" turns into "works well with Claude Code", which is awkward for a product pitched against Anthropic lock-in.*
8. **Without any CLI.** The fallback calls the Anthropic API from the browser with a pasted key. It is Anthropic-only, so non-Anthropic users have no fallback, and pasting a key into a browser app makes careful users nervous.

Each of these is survivable on its own. Together they mean a large share of interested visitors never see the thing the screenshots promise. Because the UI "changes daily", the people who do get through may find screens that don't match the screenshots.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No way to see the real loop without installing (no hosted demo, no video) | "No demo video is mentioned"; only static `example.html` and screenshots | Blocks adoption | 60–90s screen recording of form → todo stream → render → export (1 day). A read-only hosted replay of a recorded session (a few days) (obj. 1) |
| ★ First run is harder than "three commands" and its failure modes aren't covered | Prereqs: Node 18+, pnpm, git, authenticated CLI. Native `better-sqlite3`. Two ports. OS unstated. Roadmap `npx … init` not built | Blocks adoption | Honest prerequisites box. A `doctor` check that reports Node version, ports, detected CLIs and auth status. Tested Windows/macOS/Linux notes. Troubleshooting section (2–4 days) (obj. 2) |
| ★ "The agent you already have" is really "Claude Code, best" | Only Claude Code gets typed stream-json. Others get plain stdout. Fallback is Anthropic-only | Hurts | Publish a fidelity matrix per CLI. Test each adapter end to end before launch. Consider a non-Anthropic API fallback (OpenAI-compatible) (1–2 weeks) (obj. 3) |
| Pricing/packaging mismatch: "desktop app", "download", "paid cloud quota" vs BYOK web app | Pricing summary vs README; website has "download" links | Hurts (trust) | Make all surfaces say the same thing. Either remove the cloud-quota line or state plainly what is paid, when, and that the OSS core stays complete (hours) (obj. 4) |
| Unknown time and token cost per artifact | Multi-turn form + critique passes; no numbers stated | Hurts | Measure and publish typical time/tokens per skill on Claude Code and one other CLI. Offer a "quick mode" that skips critique pass 2 (2–3 days) (obj. 6) |
| No trust/privacy statement for an agent with Bash + WebFetch in a local folder | "the material makes no privacy statement"; spawn flags unstated | Hurts | Short "what runs, what it can touch, what leaves the machine, what permission flags we pass" section (1 day) (obj. 5) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first
### 1. "Is there a demo I can try without cloning a repo and wiring up an agent CLI?"
- **How likely:** Very likely. This is the default first comment on any self-hosted AI tool launch, and it gets louder when the comparison product (Claude Design) is one click away.
- **Why I expect it:** Your pitch is visual and interactive, but the only no-setup assets are static screenshots and example outputs.
- **Does it apply to you?** Yes. No hosted instance, no video, and the roadmap's one-command scaffold isn't built.
- **Do before launch:** Ship a 60–90 second video of a real run (form, direction pick, todo stream, render, PPTX export) at the top of the README and website. If you can, host a read-only replay of a recorded session so people can click through the loop without a key.

### 2. "I tried it: `better-sqlite3` failed to build / it says no agent found / port in use. 'Three commands' my foot."
- **How likely:** Very likely. Native modules, `PATH` detection and multi-port dev servers are the classic first-week issue generators.
- **Why I expect it:** Detection relies on the daemon's `PATH` matching the user's shell. A CLI can be installed but not authenticated. OS support is unstated.
- **Does it apply to you?** Yes. Prerequisites are buried under "three commands", and there is no diagnostic step.
- **Do before launch:** Add a `pnpm doctor` (or a status panel in the welcome dialog) that shows Node version, ports, each detected CLI and whether it is logged in. Test a clean install on macOS, Linux and Windows/WSL and say which you support. Rename the claim to something like "three commands, once you have Node and an agent CLI".

### 3. "Why not just use Claude Design / v0, or just ask Claude Code for an HTML deck myself?"
- **How likely:** Very likely. Every "open-source alternative to X" launch gets "why not X", and with coding agents there is also the "why not just prompt it" version.
- **Why I expect it:** Developers already know their agent can write an HTML page, so the added value has to be visible.
- **Does it apply to you?** Partly. You have real answers (forms, directions, design systems, critique, frames, exports), but they don't show in a screenshot.
- **Prepared answer:** "You can, and Plateworks is that prompt done properly and saved as files: a question form so the first draft is aimed right, a design system bound into CSS tokens instead of freestyled colours, a two-pass critique and linter against common AI-slop patterns, device frames, and PPTX/PDF export. Every layer is an editable file in the repo, so if you'd rather keep the prompt and drop the app, take it." Back this up with a side-by-side: same brief, raw Claude Code vs Plateworks.

### 4. "So it's 'no Anthropic lock-in', but Claude Code is the only first-class adapter and the fallback is the Anthropic API?"
- **How likely:** Likely. Commenters reliably spot contradictions between the tagline and the architecture.
- **Why I expect it:** The headline pitch is independence from Anthropic.
- **Does it apply to you?** Yes. Typed streaming exists only for Claude Code, and the browser fallback is Anthropic-only.
- **Prepared answer:** "Fair. Claude Code currently gives the best experience because it emits typed events, so the live todo card is richest there. Codex, Cursor, Gemini, OpenCode and Qwen all run the same skills and produce artifacts, with plain-text progress. Here's the per-CLI matrix, and an OpenAI-compatible fallback is next." Only post this once the matrix is true, and test every adapter before launch.

### 5. "Website says 'download' and 'paid cloud quota'. README says clone a repo. Which is it, and is this open-core bait?"
- **How likely:** Likely. Mixed messaging plus a venture-backed company behind an OSS launch tends to draw rug-pull and open-core suspicion.
- **Why I expect it:** The pricing summary mentions a desktop app and a paid cloud quota that the README doesn't describe.
- **Does it apply to you?** Yes.
- **Do before launch:** Align the website, README and pricing. **Prepared answer:** "Today Plateworks is an Apache-2.0 web app plus local daemon, BYOK, with nothing paid. If we offer hosted model quota later, it's optional, and the local version stays complete under the same licence."

### 6. "What exactly can this agent do on my machine, and what gets sent where?"
- **How likely:** Likely. Any tool that spawns an agent with shell access gets this, and a China-based team will get it more pointedly, fairly or not.
- **Why I expect it:** The agent has `Bash` and `WebFetch`, brand extraction downloads remote assets, and the browser fallback takes an API key.
- **Does it apply to you?** Yes. There is no privacy statement, and the permission flags passed to each CLI aren't documented.
- **Do before launch:** Publish a short trust section. Cover the exact spawn flags per CLI, the fact that the agent's cwd is the project folder (and whether that is enforced), that there is no telemetry (if true), that model calls go only to your CLI's or key's provider, and where the pasted key is stored.

### 7. "How long and how many tokens does one deck take? The form plus two critique passes sounds slow and expensive."
- **How likely:** Likely, from anyone who gets it running.
- **Why I expect it:** The quality machinery is multi-turn by design, users pay with their own quota, and no numbers are given.
- **Does it apply to you?** Yes.
- **Do before launch:** Measure typical wall-clock time and tokens for 3–4 skills and publish them. Offer a way to skip the form or the second critique pass for people who want speed.

### 8. "Shipping 'Stripe', 'Apple', 'Nike', 'Ferrari' design systems is asking for trademark trouble / brand cloning."
- **How likely:** Possible. It comes up regularly with brand-inspired template libraries.
- **Why I expect it:** 69 of the 71 systems are named after real companies.
- **Does it apply to you?** Partly. They are "inspired" and imported from a community collection, but the names are front and centre.
- **Prepared answer:** "These are community-authored descriptions of public visual styles, used as references for tokens. They're not official assets and contain no logos. We credit the upstream collection, and we'll remove any system on request."

## Also likely to come up
- "Turn-1 form is a 'hard rule'? Let me skip it." Power users will want an opt-out.
- "Where's the 80% redirect number from?" Either show how you measured it or soften the wording.
- "Does it run on Windows?"
- "Can I click an element and edit just that?" (comment-mode edits are on the roadmap)
- "Can I point it at a local model (Ollama/LM Studio)?"
- "How does the Vercel deploy work if the daemon can't run there?"
- "Can I install skills from a GitHub repo?" (marketplace is on the roadmap)
- "Credit check": people will look at how the four upstream projects, especially the earlier Claude Design alternative, are credited.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Using the subscription/agent I already have | Avoids another paid seat | Have (best on Claude Code; say so) |
| Everything is plain files: skills, design systems, prompt stack | Easy to read, fork, PR | Have |
| Anti-slop rules and honest placeholders | Shared frustration with generic AI design output | Have |
| Question form and deterministic directions | Fewer wasted generations | Have, but invisible without a video |
| Decks/PPTX and business documents, not just web pages | Most AI builders stop at web UI | Have |
| Easy to try | Low-friction trial drives sharing | **Missing**, which is the gap this review centres on |

## Launch route
- **How products like this usually spread:** A GitHub repo with strong visuals gets picked up on Hacker News / X / Reddit developer communities through the "open-source alternative to [famous product]" angle. Stars come from screenshots. Retention and word of mouth come from the people who actually got it running. In Chinese-language channels, the "alternative to Claude Design without a subscription" angle travels well too.
- **Recommended order:**
  1. Fix the first run first: video, doctor check, honest prerequisites, aligned pricing, adapter tests.
  2. Soft-launch to your existing open-source project's community and the upstream projects' communities, and collect install failures for a few days.
  3. Then launch on Show HN and English X together with Chinese channels (you have both READMEs).
  4. Product Hunt last, once a no-install demo exists, because that audience mostly won't clone a repo.

  Why this order: your biggest risk is a first wave of comments about install errors. The soft launch is cheap insurance against that.
- **First post:**
  - Title options:
    - "Show HN: Plateworks – open-source Claude Design alternative that runs on your own coding agent"
    - "Plateworks: turn Claude Code / Codex / Gemini CLI into a design tool (decks, landing pages, prototypes)"
    - "Open-source, local-first AI design artifacts with 71 design systems and an anti-slop critique loop"
  - **First comment should say:** what it is in two lines. Link to the video. The real prerequisites (Node 18+, pnpm, an authenticated agent CLI or an Anthropic key). Supported OSes. That Claude Code gives the richest experience today and how the other CLIs differ. Typical time and token cost per artifact. That it's free, Apache-2.0, BYOK, with nothing paid today. What runs locally and what leaves the machine. Credit to the four upstream projects by name.

## Pre-launch checklist
- [ ] 60–90s video of the full loop at the top of the README and website (and a hosted replay if feasible)
- [ ] Honest prerequisites box replacing the bare "three commands to start"; supported OSes stated
- [ ] `doctor`/status check: Node version, ports, detected CLIs, auth status; clear message when nothing is found
- [ ] Clean-machine install tested end to end on macOS, Linux and Windows/WSL, including the `better-sqlite3` build
- [ ] Every one of the six CLI adapters tested end to end; per-CLI fidelity matrix published
- [ ] Welcome dialog says plainly that an API key is only needed if no CLI is found
- [ ] Measured time and token cost per artifact for a few skills; a quick mode or way to skip the form
- [ ] Website, README and pricing summary say the same thing about desktop app, download and paid quota
- [ ] Trust section: spawn/permission flags, what the agent can touch, what leaves the machine, where the key is stored, telemetry
- [ ] Source or soften the "80% of redirects" claim
- [ ] Credits to all four upstream projects (and the DESIGN.md collection) visible in the README and website; MIT notice on the deck skill intact
- [ ] Screenshots match the current UI (it "changes daily")
- [ ] Demo, links, `example.html` files and quickstart tested end to end on a clean machine
