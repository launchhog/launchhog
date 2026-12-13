# Launch review: Plateworks

## In one paragraph
Plateworks is an open-source (Apache-2.0), local-first web app plus local daemon that drives the coding-agent CLI you already have (Claude Code, Codex CLI, Cursor Agent, Gemini CLI, OpenCode, Qwen Code), or the Anthropic API with your own key, to produce finished design artifacts: decks, landing pages, dashboards, mobile prototypes and documents. It is pitched as "the open-source alternative to Claude Design". **Your question was: what is the weakest part for a first-time user, and how will it show up at launch?** My answer: **the path to the first good artifact.** Claude Design is a page you open in a browser. With Plateworks, a newcomer first has to clone a repo, run `pnpm install` and `pnpm dev:all` (two servers), and then bring an engine. The doc names one engine as "first-class, best fidelity": Claude Code, which runs on the same Anthropic subscription your pitch says people can avoid. The other five CLIs get plain-text streaming. The fallback is pay-per-token Anthropic API use through a prompt stack with a two-pass self-critique, and the doc states no cost per artifact. There is no hosted demo and no demo video. So the first thread replies will not be about your design ideas. They will be "so I still need Claude, and will this get my Max account flagged?", "I tried it with Codex and it looks generic", "what does one deck cost?" and "it's a wrapper / a pile of prompts". Expect the mood on Hacker News and Reddit to be sceptical-to-mixed. Expect X to be warm, and driven by the screenshots and the 71 brand design systems. What will land: free, open, no lock-in, the brand design-system library, the anti-slop stance and the showcase `example.html` files.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. It is a product doc, not code. Every claim below about Plateworks comes from that doc, and anything it does not settle is marked `[check: …]` or `[fill in: …]`.
- **Comparable breakouts:**
  - **T3 Code**: an open-source web/desktop GUI that drives Claude Code and Codex CLIs. It is the closest match on architecture: a web UI over the CLI you already have.
  - **OpenCode**: an open-source, multi-provider alternative to a closed Anthropic tool. Large HN and Reddit threads, including the Anthropic subscription and ToS fights.
  - **awesome-design-md**: the community DESIGN.md collection of brand-inspired design systems. Your 69 imported systems appear to be this kind of file and possibly this very collection `[check: which upstream collection the sync script pulls from]`.
  - **gstack** and **Get Shit Done**: skill/prompt packs for Claude Code. They show how HN and Reddit treat "a stack of SKILL.md files with a methodology".
  - Also used: **OpenWork** ("open-source alternative to Claude Cowork", built on another OSS project, startup-run), **Impeccable** (anti-slop design skill), and the OpenClaw threads about Anthropic's rules for `claude -p`-style use.
- **Volume:** `checklist` scanned 1,126 HN and Reddit replies across five comparables. I read about 300 comments in full through targeted passes: "Claude Design", ToS/subscription, Codex for UI, Windows, token burn, wrapper, demo.
- **Data limits that matter here:**
  - The dataset's comments stop at **2026-04-28**, eleven days after Claude Design shipped. No "open-source Claude Design" launch thread exists in the data, so the closest analogues are the CLI-wrapper, design-system and skill-pack threads.
  - Anthropic's rules on third-party use of the Claude CLI changed at least twice in April 2026 (quotes below). Whatever holds in December 2026 must be checked by you, not by me.
  - Every comparable succeeded. The data shows what breakouts were criticised for, not what sank others.

## Likely objections, most likely first

### 1. "So the 'best fidelity' path is Claude Code, which means a Claude subscription anyway — and is driving it from a third-party app even allowed?"
- **Seen on comparables:**
  - The data shows this concern on the T3 Code, OpenCode and OpenClaw threads, and on HN threads about other CLI-driving GUIs.
  - OpenClaw: "they’ve made it clear that building products around claude -p is disallowed" ([HN](https://news.ycombinator.com/item?id=47633867)).
  - OpenClaw, after the rule was reversed: "Somewhat suspicious that if I do this without an official Anthropic notice I'll lose my precious Max $200/mo account" ([HN](https://news.ycombinator.com/item?id=47845023)).
  - On a T3 Code mention: "Interested to know if it uses the same trick for accessing Claude without violating their TOS." ([HN](https://news.ycombinator.com/item?id=47602122)).
- **Does it apply to you?** Yes. It is your clearest exposure.
  - `PRODUCT.md` "Who it is for" promises Claude Design-style output "without a Claude Pro/Max/Team subscription or Anthropic lock-in".
  - "How it works" names Claude Code with `--output-format stream-json` as the "first-class, best fidelity" adapter.
  - The no-CLI fallback is the Anthropic API, so the default and best paths both lead back to Anthropic.
  - The daemon spawns the user's `claude` binary non-interactively from your app. That is exactly the pattern argued over in April.
- **Do before launch:**
  - (a) Add a short "Which engine should I use?" section to the README and site: what each CLI costs, what it gets (typed events or plain text), and which you have tested for quality.
  - (b) State in one sentence how Plateworks uses Claude Code: the user's own login, their own machine, the official CLI, no token extraction. Link the Anthropic policy text current at launch: `[fill in: exact flags passed to claude; current Anthropic policy link]`.
  - (c) Reword the "without a Claude subscription" line so it does not contradict your recommended adapter.
- **Prepared answer:** "Plateworks never touches your credentials. It launches the official `claude` CLI you installed and logged into, on your own machine, the same as running it in your terminal. Claude Code is the best-tested adapter today because it emits typed events. Codex, Gemini, Cursor Agent, OpenCode and Qwen work too, and the BYOK API path needs no subscription. On ToS: `[fill in: what Anthropic's policy says at launch and how you read it]`."

### 2. "Where's the demo? I'm not cloning a repo and running two dev servers to find out if it's better than Claude Design."
- **Seen on comparables:**
  - The awesome-design-md threads asked for output, not files: "Got any example of output websites?" ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odvkf5f/)).
  - The data also shows a setup-weight complaint on T3 Code: "now they all expect you to install Node and Python and 5GB of dependencies for any CLI tool" ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9quk02/)).
  - "site_signup" ran 7.9% of awesome-design-md replies and 5.1% of OpenCode replies.
- **Does it apply to you?** Yes.
  - "What we have ready" lists screenshots, a banner and a marketing site, but "No demo video is mentioned".
  - There is no hosted instance, although the web layer is "deployable on Vercel".
  - Getting started needs Node 18+, pnpm, git, a clone, `pnpm install`, `pnpm dev:all` (daemon on :7456 and Vite on :5173) and an authenticated CLI or API key.
  - OS support is "not stated".
  - "Three commands to start" counts only the commands after you already have Node, pnpm and an authenticated agent.
  - Your strongest zero-setup asset is the 8 showcase `example.html` files that "open straight from the repo". As far as the doc says, none of them are on the website.
- **Do before launch:**
  - (a) Record one unedited 60–90 second screen capture: brief → question form → direction picker → todo card → finished deck → PPTX export. Put it at the top of the README and the site.
  - (b) Host the 8 `example.html` outputs and one full deck on the marketing site, each with the brief and the CLI that produced it.
  - (c) Run the quickstart on a clean macOS, Linux and Windows machine, then write the supported OS list.
  - (d) Reword "three commands" to "three commands, once you have Node 18+, pnpm and one agent CLI logged in".
- **Prepared answer:** "No hosted version yet, because the engine is your own agent on your own machine and we do not want to hold your keys. Here is an unedited run `[link]` and the outputs it made `[link]`. Tested on `[fill in: OS list]`."

### 3. "Tried it with Codex/Gemini — output is generic. Claude Design is better."
- **Seen on comparables:**
  - From a thread asking for Claude Design alternatives: "Codex is abysmal for UI design imo." ([HN](https://news.ycombinator.com/item?id=47845013)).
  - On awesome-design-md: "Model issue, gpt 5 family sucks, for frontend stuff, including UI design and debugging." ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odv19ar/)).
  - "I tried this some days ago with only moderate success." ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odqrcdd/)), the most-upvoted reply on that thread.
  - "doesnt_work" averaged 8.4% of replies across the five comparables.
- **Does it apply to you?** Yes.
  - Quality depends on whichever CLI the daemon "picks automatically" on first load.
  - Five of six adapters use "line-buffered plain stdout". Only Claude Code gets typed streaming, so the live todo card and tool-call panel may degrade on the others `[check: what the todo card shows on non-Claude CLIs]`.
  - Your headline claim is output "like a senior designer with a working filesystem", meeting "the bar Claude Design set". The first users on Codex will test that claim and post screenshots.
- **Do before launch:**
  - (a) Let the user see and change which CLI was picked, rather than silently auto-selecting one.
  - (b) Publish a same-brief comparison: one brief rendered through each adapter, unedited, next to Claude Design's output for the same brief.
  - (c) Mark adapters "tested" or "experimental" in the UI.
- **Prepared answer:** "Output quality is mostly the model's, and we say which adapters we have tested: `[fill in]`. The design systems, direction specs and critique pass narrow the gap but do not erase it. Here are the same brief's results across CLIs `[link]`."

### 4. "What does one deck cost me? A two-pass self-critique plus a 71-system prompt stack sounds like it burns tokens."
- **Seen on comparables:**
  - Get Shit Done: "These frameworks are great for fire-and-forget tasks, especially when there is some research involved but they burn 10x more tokens" ([HN](https://news.ycombinator.com/item?id=47418626)).
  - Also Get Shit Done: "I have a hard time believing they accomplish anything other than burn tokens and poison the context window with too much information." ([HN](https://news.ycombinator.com/item?id=47423339)).
  - On awesome-design-md: "a massive design spec eats into your context budget fast" ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odo6702/)).
  - The subscription limits are a live sore point: "Of course, the rug pull begins lmao" (551 pts, on Claude Code leaving the Pro plan) ([Reddit](https://www.reddit.com/comments/1ss23b8/_/ohj0ras/)).
- **Does it apply to you?** Yes.
  - The prompt stack layers discovery directives, an identity charter, the active DESIGN.md, the active SKILL.md, auto-injected side files and metadata.
  - The critique scores five dimensions, and "two passes is normal".
  - "Time to first artifact: not stated precisely." No tokens-per-artifact figure is given.
  - On a subscription, this eats the 5-hour window. On the API fallback, it is billed per token.
- **Do before launch:** Measure and publish tokens and wall-clock time for three standard briefs (a landing page, a 10-slide deck, a mobile prototype) on Claude Code and on the API path: `[fill in: numbers]`. If the critique pass is costly, add a "fast draft" switch that skips it.
- **Prepared answer:** "A `[fill in]`-slide deck took about `[fill in]` tokens and `[fill in]` minutes on `[CLI/model]`. The critique pass accounts for `[fill in]`% of that, and you can turn it off with `[fill in]`."

### 5. "It's a wrapper — a web UI around Claude Code plus a folder of prompts."
- **Seen on comparables:**
  - T3 Code's top reply (1,095 pts): "The guy is flexing on a Codex wrapper lol." ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9pb3ln/)).
  - gstack: "It's a documentation repo of well organized job descriptions." ([Reddit](https://www.reddit.com/comments/1s7jdof/_/od9smr9/)).
  - Also gstack: "\"Gary, this is a text file\"" ([Reddit](https://www.reddit.com/comments/1s7jdof/_/oda498o/)).
  - The data shows this framing on 3 of 5 comparables (T3 Code, gstack, Get Shit Done).
- **Does it apply to you?** Partly. "We do not ship our own agent." Skills are SKILL.md folders, and design systems are Markdown. Unlike a plain prompt pack, though, you ship real product surface: question forms, a direction picker with deterministic OKLch specs bound into `:root`, an iframe preview, five exports, device frames, a daemon-side P0/P1 linter and SQLite persistence.
- **Do before launch:** Lead the README with what the app adds that a bare CLI cannot do (preview, forms, frames, exports, persistence), not with the counts of skills and systems.
- **Prepared answer:** "Yes, the agent is yours and that is deliberate. What we add is the loop around it: structured briefs, locked palettes, a sandboxed preview, frames, PPTX/PDF export and a linter on the output. Every layer is an editable file, so if you only want the prompts, take them."

### 6. "Free now — but the pricing says 'cloud model quota by paid subscription'. When does the rug pull come?"
- **Seen on comparables:**
  - OpenWork, the closest "open-source alternative to a Claude product" from a startup, drew a Reddit post titled "OpenWork, an opensource Claude Cowork alternative, is silently relicensing under a commercial license" ([Reddit](https://www.reddit.com/comments/1sgnppg/), 89 pts, 53 replies).
  - "The awesome-design-md repo went paid." ([Reddit](https://www.reddit.com/comments/1shdk7q/)).
  - price_license was the largest bucket: 11.1% average, 31.2% on OpenCode.
- **Does it apply to you?** Yes.
  - Your own pricing summary says "Desktop app free and open source (Apache 2.0); cloud model quota by paid subscription". The README describes no desktop app and no cloud quota.
  - You are VC-backed with an undisclosed round.
  - Your 69 imported design systems come from a community collection `[check: is it awesome-design-md, which went partly paid in April, and is its licence compatible with redistribution?]`.
- **Do before launch:** Make the pricing line match what ships. Either remove "desktop app / cloud quota" or describe it with a price. Add one sentence on what stays Apache-2.0.
- **Prepared answer:** "Everything in this repo is Apache-2.0 and stays that way: `[fill in: commitment]`. We plan `[fill in: hosted quota product, price]` as a separate option. The local BYOK path will not be gated."

### 7. "What leaves my machine? The agent gets Bash and WebFetch, and you say nothing about telemetry."
- **Seen on comparables:**
  - OpenCode: "Just remember, OpenCode is sending telemetry to their own servers, even when you're using your own locally hosted models." ([HN](https://news.ycombinator.com/item?id=47461554)).
  - Also OpenCode: "By default OpenCode sends all of your prompts to Grok's free tier to come up with chat summaries for the UI." ([HN](https://news.ycombinator.com/item?id=47463880)).
  - privacy_security averaged 4.6% of replies, with 3+ comments on 4 of 5 comparables.
- **Does it apply to you?** Yes.
  - "Beyond that, the material makes no privacy statement."
  - The agent gets real `Read`, `Write`, `Bash` and `WebFetch` tools. Brand extraction "downloads" assets from URLs.
  - The welcome dialog asks for an Anthropic key in the browser.
  - The makers are China-based and VC-backed, which some HN readers will raise alongside this.
- **Do before launch:** Add a "Data and permissions" section covering: telemetry (none or what) `[fill in]`; where the BYOK key is stored `[fill in]`; that the agent's cwd is the project folder; and whether Bash is sandboxed `[fill in]`.
- **Prepared answer:** "Plateworks sends `[fill in: nothing / exactly what]` to us. Model calls go only to the provider your CLI or key uses. Your API key is stored `[fill in]`. The agent runs with cwd set to `.<dir>/projects/<id>/`."

## Also likely to come up
1. "Why not just use Claude Design, or v0/Lovable/Stitch, if I'm paying for a model anyway?" (named alternatives; v0, Lovable and Stitch are from general knowledge, not the data; Stitch is cited as the origin of DESIGN.md on awesome-design-md).
2. "Why not just drop a DESIGN.md and Impeccable into my repo and ask Claude Code?" The data shows the reply "Simply: [https://github.com/pbakaus/impeccable]" ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odt08cb/)). This is the do-nothing alternative, and your pitch to CLI users invites it.
3. "Does the 'prevents 80% of redirects' number come from anywhere?" (claim doubt; gstack's numbers drew "So 5M+ lines of code per year! As we all know, more code is always better" ([Reddit](https://www.reddit.com/comments/1s7jdof/_/od9w88i/))). `[fill in: method]` or drop the number.
4. "Won't everything look the same if everyone uses the Stripe/Linear DESIGN.md?" ("But won’t it become generic if you keep using the same design.md" ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odrmshm/))).
5. "Windows? WSL?" OS support is unstated in `PRODUCT.md`, and a Node daemon that scans `PATH` for six CLIs is the part most likely to break there.
6. "How does it pick the CLI when I have three installed, and can I switch per project?" (how does it decide; the doc says only "picks one automatically").
7. "Can I skip the question form? I just want a quick one-pager." The turn-1 form is a "hard rule" and will annoy some first-timers.
8. "How does brand extraction actually work on a JS-heavy site or behind Cloudflare?" (mechanism question about the five-step protocol and "greps hex values").
9. Wish: "comment mode — click an element and tell it what to change." It is already on your roadmap. Say so up front.
10. Wish: "Figma export / import" (the next step in a designer's job; not supported by anything in the doc).
11. Wish: "local models via Ollama/llama.cpp." The data shows this argued hard on T3 Code ("let's compare the API costs vs the cost of buying 4x used 3090s" ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9p9mfu/))). Say whether OpenCode/Qwen Code with a local model is tested `[fill in]`.
12. "Is it legal to ship 'Apple', 'Ferrari', 'Anthropic' design systems?" (trust/legal; brand-named systems invite trademark questions).
13. "Another one? So many of these are cropping up." (crowded shelf: "with so many open source agent managers cropping up" ([HN](https://news.ycombinator.com/item?id=47602407))). Expect a wave of "open Claude Design" repos.
14. "The README / launch post reads AI-written." This hit gstack: "It’s not exactly reassuring when the sales pitch is AI-generated as well." ([Reddit](https://www.reddit.com/comments/1s7jdof/_/od9vajc/)). Your doc's dense counts-and-claims style is at risk. Write the post yourself.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Free and open source | Impeccable: "Can't believe it's free" ([X](https://x.com/ivanleomk/status/2041371674248147047)); T3 Code: "God I love Open Source." ([X](https://x.com/LLMJunky/status/2035856842224497049)) | Yes: Apache-2.0, BYOK |
| The idea: agents are bad at UI, and this fixes it | "Claude Code is terrible at UI design and everyone knows it." (2,034 pts) ([X](https://x.com/ihteshamali/status/2040710213100322828)). This is also the defenders' answer to objection 5. | Yes |
| Brand design systems you can point an agent at | "Clearly something devs have been wanting for a long time." ([X](https://x.com/GithubProjects/status/2042151537695453256)) | Yes: 71 systems with live showcases |
| Plain goodwill / "will try it" | "Oh, this is nice! Will try it, I guess this is what I needed for UI. Thank you!" ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odoes18/)) | Yes |
| The approach: concrete tokens over vibes | "This is the right approach." ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odo6702/)) | Yes: deterministic OKLch direction specs |
| No lock-in, uses the agent I already pay for | The data shows T3 Code's pitch "uses your own subscriptions" carried it (case file pricing) | Yes |
| Anti-slop stance (no purple gradients, no Inter) | Impeccable's spreading post centred on "no more Inter font + purple gradient defaults" ([X](https://x.com/abduzeedo/status/2034263212036898832)) | Yes: slop blacklist |
| Export to PPTX/PDF, real deliverables | Inferred from your product | Yes |
| Device frames and the magazine deck look | Inferred from your product (screenshots will carry X) | Yes |
| Honest placeholders instead of fake stats | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - awesome-design-md, Impeccable and OpenCode started on GitHub. They were carried on X by third-party accounts: "Claude Code is terrible at UI design…" (264K views), Impeccable (240K views).
  - T3 Code and gstack started on X with makers who already had big audiences (gstack ignited the same day, "maker_famous").
  - OpenWork's Show HN, "Show HN: OpenWork – An open-source alternative to Claude Cowork", reached 231 points ([HN](https://news.ycombinator.com/item?id=46612494)). Its later Reddit threads were about relicensing.
  - Reddit design threads were small (28–111 pts) but practical.
- **Recommended order:**
  - (1) Fix objections 1, 2 and 6 first.
  - (2) GitHub plus the hosted examples and video.
  - (3) X with the screenshot gallery and the 71-system library. If you or a backer have an X audience, start there, since the comparables in this niche caught fire on X.
  - (4) A Show HN only once the quickstart is tested on clean machines and the cost/ToS answers are written, because HN will lead with objections 1–5.
  - (5) r/ClaudeCode and r/vibecoding, framed around a concrete result, once per community.
- **First post title options:**
  - "Show HN: Plateworks – open-source Claude Design alternative that runs on the coding agent you already have"
  - "Claude Design, but open source and BYOK — decks, landing pages and prototypes from your own Claude Code/Codex"
- **First comment** should say, in your own words:
  - who you are (Kestrel Foundry, your earlier project, based in China, funded);
  - the four projects you build on, with credit;
  - which adapter you tested and what a deck costs;
  - the video link.

## Pre-launch checklist
- Write a "Which engine?" table: cost, typed or plain streaming, tested yes/no, for each of the 6 CLIs and the API path.
- Add one sentence on how Claude Code is invoked, with the current Anthropic policy `[fill in]`. Reword "without a Claude subscription".
- Publish an unedited 60–90 s demo video at the top of the README and site.
- Host the 8 `example.html` outputs plus one full deck on the site, each with its brief and CLI.
- Test the quickstart end to end on clean macOS, Linux and Windows. State the supported OS.
- Reword "three commands" to include the prerequisites.
- Measure and publish tokens and time per artifact. Consider a "skip critique" fast mode.
- Make the CLI choice visible and switchable on first load.
- Align the pricing line ("desktop app", "cloud quota") with what actually ships.
- Add a data and permissions section (telemetry, key storage, Bash/WebFetch scope).
- Confirm the licence of the imported DESIGN.md collection, and that the 69 brand-named systems can be redistributed `[check]`.
- Give the four foundation projects prominent credit, by name and link, in the README. Keep the bundled deck skill's MIT notice.
- Back up or drop the "80% of redirects" claim.
- Check that "Plateworks" is not taken by a known product or package `[check]`.
- Write the launch post and thread replies yourself.

Happy to draft the Show HN post and first comment, or to go deeper on any objection.
