# Launch review: Plateworks

## In one paragraph
Plateworks is an open-source (Apache-2.0) web app plus local daemon that turns the coding-agent CLI you already have (Claude Code, Codex, Cursor Agent, Gemini, OpenCode, Qwen) into a Claude Design-style generator for decks, landing pages, dashboards, mobile prototypes and business documents. It is for developers and design-minded builders who want Claude Design output without a Claude subscription or lock-in. **Your question first: the weakest part, seen by a first-time user, is the road from "I saw the post" to "I have one artifact I like."** Nothing can be tried without cloning the repo. You need Node 18+, pnpm and git, plus either an installed *and signed-in* agent CLI or an Anthropic key. There is no hosted demo and no demo video. Time to first artifact and the token cost of one deck are not stated. The app auto-picks whichever CLI it finds, and only Claude Code gets the "first-class, best fidelity" adapter, so a Codex or Gemini user's first result can be the weakest version of the product. **How this will show up at launch:** on X and GitHub (where your closest comparables caught fire) the mood will be warm: reposts saying "open-source Claude Design clone" and a fast star count. On Reddit and HN it shows up as the questions and reports that follow: "is there a video?", "how many tokens does one deck burn on my plan?", "will Anthropic ban me for driving Claude Code from this?", "tried it with Codex and got generic slop", "so it's Claude Code plus a prompt". Stars will run well ahead of people who actually finished a first render. What will land: free, open, no lock-in, and a ready-made design-system library at a time when DESIGN.md is hot. What gets attacked first: wrapper/"another one" fatigue, cost and ToS worries, and first-run quality that depends on a CLI you do not control.

## What I read
- **Your project:** `PRODUCT.md` (the only file; no code). Every claim about the product below comes from that doc. Where the doc is silent I say so or leave a `[fill in: …]`.
- **Comparable breakouts:**
  - **Multica**: closest launch twin. A small China-based team; a web board that dispatches work to installed coding-agent CLIs; spread as an "open-source clone" of a just-announced Anthropic product.
  - **T3 Code**: a web UI over Claude Code and Codex CLIs, with 205 comments.
  - **Awesome DESIGN.md**: the brand DESIGN.md collection that matches your 69 imported systems. Its threads are where people discuss AI design output, including Claude Design.
  - **gstack** and **ECC (Everything Claude Code)**: skill bundles for coding agents across CLIs. They show how Reddit treats "a pile of markdown skills".
  - **Paperclip**: an open-source app around existing agents, launched from GitHub with one-command onboarding.
  - Plus ComfyUI and Rork Max in the checklist run, and the OpenClaw/OpenCode threads for the Anthropic ToS and setup-barrier discussion.
- **Volume:** about 750 comments read: the 559-reply checklist scan, the full T3 Code, Awesome DESIGN.md and Multica threads, and targeted greps across all 20,822 loaded comments.
- **Data limits that matter here:**
  - The loaded data runs to 2026-04-28, eleven days after Claude Design launched. Only a handful of comments mention Claude Design at all, so expectations of what a "good" AI design result is will have moved by your launch.
  - No direct closed-or-open "Claude Design alternative" is in the data.
  - Multica's own thread is thin: it spread on X and YouTube, not in comment sections.
  - "Plateworks" does not appear anywhere in the corpus.

## The product itself
- **Who it is for, and what they do today:** developers and design-minded builders who want polished decks, landing pages and prototypes from a prompt. Today they use Claude Design (paid, cloud) or Google Stitch. Or they do it by hand: drop a DESIGN.md or a design skill (Impeccable, Awesome DESIGN.md) into a repo and prompt Claude Code directly. That last path is free and already popular, and it is your real competitor.
- **Is the need real? Mixed, leaning Strong for the need, Mixed for this vehicle.**
  - About a dozen comments in the DESIGN.md and Claude Design threads say AI design output is a real pain and want a fix. Examples: "Claude Code is terrible at UI design and everyone knows it." ([X](https://x.com/ihteshamali/status/2040710213100322828)), and "Any alternative to Claude Design ? Tried Figma with Opus 4.6 but it doesn't come close in my experience." ([HN](https://news.ycombinator.com/item?id=47845013)).
  - About half a dozen already do it with plain files: "We use something similar with a [CLAUDE.md](http://CLAUDE.md) that includes design tokens and component conventions." ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odo6702/)). One person simply named another tool: "Simply: [https://github.com/pbakaus/impeccable]" ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odt08cb/)).
  - The pain is real. Whether people need a whole app on top of their CLI, rather than a markdown file, is the open question.
- **Already out there:**
  - **Claude Design** (from the comments, plus general knowledge for features): ahead of you on zero setup and a hosted, polished first run. Behind you on price, lock-in and openness.
  - **DESIGN.md + Claude Code by hand** (from the comments): ahead on simplicity, with nothing to install. Behind on the guided loop: no form, direction picker, preview, exports or device frames.
  - **Impeccable** (named in the comments): ahead as a light skill inside your existing editor. Behind on artifact preview and export.
  - **Google Stitch** (named in the comments as the origin of DESIGN.md): ahead on hosted, free-to-try. Behind on BYO agent and local files.
  - **Figma's AI features** (named once in the comments).
  - **v0, Lovable, Gamma for decks** (from general knowledge, not in the data): ahead on instant hosted try. Behind on openness and BYOK.
- **What got comparables picked up:**
  - Multica: timing against an Anthropic launch plus KOL reposts calling it a "fully open-source version" (case file). You have this: the whole positioning is "open-source Claude Design".
  - Awesome DESIGN.md: a free, visual, drop-in fix for "AI UI looks generic", spread by X KOLs. You partly have this: you ship 71 systems, but the drop-in simplicity is lost behind an install.
  - Paperclip: a demo video at the top of the README and "Just run `npx paperclipai onboard`" ([X](https://x.com/dotta/status/2029239759428780116)). You are missing both: no video is mentioned, and `npx … init` is on your roadmap, not shipped.
- **What would stop a willing user** (all from `PRODUCT.md`):
  - Install: clone, `pnpm install`, `pnpm dev:all`, two ports.
  - Dependency: an agent CLI installed and authenticated, or an Anthropic key.
  - Cost: unknown tokens per artifact, billed to the user's own plan.
  - Trust: the agent gets real `Bash` and `WebFetch`; third-party skills are auto-loaded; "the material makes no privacy statement".
  - OS support: not stated.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No way to see or try it before installing: no hosted demo, no video | `PRODUCT.md` "What we have ready": screenshots only, "No demo video". Paperclip led with a README video. An OpenClaw user reports a PM "gave up after 20 minutes" of setup | Blocks adoption | A 60–90 s unedited screen recording, brief to exported deck, at the top of the README; a static gallery of real `example.html` outputs labelled with which CLI and model made them (1–2 days). See #1 |
| ★ First-run quality depends on which CLI gets auto-picked; only Claude Code is first-class | "Only Claude Code gets typed streaming events"; the daemon "picks one automatically". HN: "Codex is abysmal for UI design imo." | Hurts (a bad first artifact is what gets posted) | Show the chosen CLI on first load, recommend Claude Code for best results, publish the same brief rendered by each CLI (2–3 days). See #3 |
| ★ Unknown cost per artifact, on the user's own subscription | "Time to first artifact: not stated"; two critique passes "is normal"; the prompt stack injects DESIGN.md + SKILL.md + side files every send | Hurts | Measure and publish tokens and minutes for one deck and one landing page per CLI `[fill in: numbers]` (1 day). See #2 |
| "Three commands to start" is not three commands for a newcomer | Clone + `pnpm install` + `pnpm dev:all` is three only if a CLI is already installed and logged in; `npx … init` is roadmap | Hurts | Ship the `npx` scaffold before launch, or reword to "three commands once your agent CLI is logged in" (days) |
| Mixed message on what it is and what it costs | Pricing line says "Desktop app free… cloud model quota by paid subscription"; README describes a web app + daemon with BYOK and no cloud prices | Hurts trust | Pick one story before launch; remove or explain the cloud quota line. See #6 |
| No privacy or permissions statement for an agent with `Bash` + `WebFetch` and auto-loaded skills | "Beyond that, the material makes no privacy statement"; "Any Claude Code skill is picked up" | Hurts | A short "What leaves your machine / what the agent can do" section (hours). See #5 |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five appeared in the real thread, and about one in three of the rest.

### 1. "Is there a video, or a demo I can click? I'm not cloning a repo and wiring up a CLI to find out."
- **How likely:** Very likely. Setup friction was hit on OpenClaw and T3 Code; Paperclip pre-empted it with a video and one command; you have neither.
- **Seen on comparables:**
  - OpenClaw: "my partner wanted to try it (she's a product manager) and gave up after 20 minutes." ([Reddit](https://www.reddit.com/comments/1qvynpz/))
  - T3 Code: "now they all expect you to install Node and Python and 5GB of dependencies for any CLI tool." ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9quk02/))
- **Does it apply to you?** Yes.
  - `PRODUCT.md` lists 8 screenshots and "No demo video is mentioned".
  - Getting started needs Node 18+, pnpm, git, and a signed-in CLI or an Anthropic key.
  - The OS is "not stated".
  - Your audience explicitly includes people making "PM specs, weekly updates, OKRs, runbooks, invoices". That is the PM the OpenClaw post describes.
- **Do before launch:**
  - Record one unedited run from brief to question form to todo card to exported PPTX/PDF, and put it at the top of the README and the site.
  - Link the 8 showcase `example.html` files as live pages so people can see real output with zero install.
  - State the supported OSes.
- **Prepared answer:** "Fair, here's an unedited 90-second run: [link]. You can also open any of the showcase `example.html` files straight from the repo with no setup. To run it yourself you need Node 18+, pnpm and either a logged-in agent CLI or an Anthropic key; tested on [fill in: OS list]."

### 2. "How many tokens does one deck burn? This will eat my Pro/Max limit in two prompts."
- **How likely:** Very likely. Price/cost was the top pushback bucket (14% of comments, 5 of 6 comparables). Your design runs two self-critique passes and a large prompt stack per send.
- **Seen on comparables:**
  - Paperclip: "I don't even want to imagine the API costs..." ([Reddit](https://www.reddit.com/comments/1rrqpl8/_/oa1zqpe/))
  - ECC: "That's going to cost substantially more than $100/month" ([Reddit](https://www.reddit.com/comments/1sullfu/_/oi2cmt4/))
  - Awesome DESIGN.md, on design specs specifically: "a massive design spec eats into your context budget fast." ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odo6702/))
- **Does it apply to you?** Yes.
  - The prompt stack composes discovery directives, an identity charter, the active DESIGN.md, the active SKILL.md and auto-injected side files on every send.
  - The five-dimension critique runs "two passes is normal".
  - No cost or time figure is given anywhere.
- **Do before launch:** measure one deck and one landing page on Claude Code and one other CLI; publish tokens, minutes and rough cost in the README.
- **Prepared answer:** "Measured on [fill in: CLI/model]: a 10-slide deck took [fill in: tokens / minutes], a landing page [fill in]. The turn-1 form is there partly to avoid paying for a wrong first draft. Every layer of the prompt stack is an editable file if you want to trim it."

### 3. "Tried it with Codex/Gemini and it looked like generic AI slop. Is it the tool or the model?"
- **How likely:** Likely. Seen in the DESIGN.md threads and on HN about Codex for UI. Your auto-pick plus single first-class adapter makes a weak first run plausible.
- **Seen on comparables:**
  - Claude Design discussion (OpenClaw HN thread): "Codex is abysmal for UI design imo." ([HN](https://news.ycombinator.com/item?id=47845013))
  - Awesome DESIGN.md: "I tried this some days ago with only moderate success." ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odqrcdd/))
  - Awesome DESIGN.md: "Is this front end problem a codex issue or the model issue?" ([Reddit](https://www.reddit.com/comments/1s9hv5o/_/odquc2y/))
- **Does it apply to you?** Yes.
  - "On first load, the app detects the CLIs on PATH and picks one automatically."
  - "Only Claude Code gets typed streaming events. The other CLIs stream plain text."
  - Claude Code is described as the "first-class, best fidelity" adapter.
  - Your headline "like a senior designer… meeting the bar Claude Design set" invites a side-by-side.
- **Do before launch:**
  - On first load, show which CLI was chosen and let the user switch before the first brief.
  - Put one brief rendered by each supported CLI side by side in the README, unedited.
  - Soften "meeting the bar Claude Design set" unless you show that comparison.
- **Prepared answer:** "Output quality follows the model behind your CLI. In our tests Claude Code gives the best result and is the only adapter with typed streaming. Here's the same brief through each CLI: [link]. If you got a bad render, post the brief and the CLI. The skill and DESIGN.md files are plain text you can tune."

### 4. "Why not just drop a DESIGN.md into Claude Code, or use Claude Design / Stitch / Impeccable?"
- **How likely:** Likely. "Why not X" was 7.5% of comments across comparables and 41.7% of Awesome DESIGN.md's X replies. The do-nothing path is free and popular.
- **Seen on comparables:**
  - Awesome DESIGN.md: "Simply: [https://github.com/pbakaus/impeccable]" ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odt08cb/))
  - Rork Max: "Yeah. It’s just a wrapper. And their pricing is just not good. You get more from Claude Code" ([Reddit](https://www.reddit.com/comments/1rc5vmq/_/o6wapxv/))
- **Does it apply to you?** Partly. 69 of your 71 design systems are imported from a community DESIGN.md collection, and your skills follow Claude Code's `SKILL.md` convention. Both are usable without Plateworks. What only you add: the turn-1 form, the direction picker, the live preview, device frames, five export formats and persistence.
- **Do before launch:** add a short "What you get over DESIGN.md + your CLI" section that lists the loop pieces, not the files.
- **Prepared answer:** "If a DESIGN.md in your repo works for you, keep doing that; the 69 imported systems are credited to [fill in: upstream collection] and work there too. Plateworks adds the loop around it: the question form before any code, the direction picker that pins a palette, live preview with device frames, and HTML/PDF/PPTX/ZIP export. Versus Claude Design: no subscription, your own model, files on your disk."

### 5. "So it runs my CLI with Bash and WebFetch and auto-loads any skill in a folder. How do I know a skill isn't a prompt injection? And will Anthropic ban my account for this?"
- **How likely:** Likely. Privacy/security was 10% of comments on 5 of 6 comparables. ECC's top two Reddit replies were on this. The Claude ToS wave was a major thread topic in January.
- **Seen on comparables:**
  - ECC: "Make sure to read the skills and agents (in plain text) before you use them. You never know what prompt injection could be lurking" ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obbtjpz/), 101 pts)
  - ECC: "How do you verify that these repos are safe from prompt injections, supply side attacks, etc?" ([Reddit](https://www.reddit.com/comments/1sapnyb/_/oe01ggw/))
  - OpenCode/OpenClaw: "You might be breaking Claude’s ToS without knowing it" ([Reddit](https://www.reddit.com/comments/1qrghxk/))
- **Does it apply to you?** Yes.
  - The agent gets "real `Read`, `Write`, `Bash` and `WebFetch` tools".
  - "Any Claude Code skill is picked up."
  - The deck skill is bundled verbatim from a third party.
  - "The material makes no privacy statement."
  - On ToS: you spawn the official CLI binaries rather than spoof them. A later HN thread title in the data reads "Anthropic says OpenClaw-style Claude CLI usage is allowed again". `[check: current Anthropic and OpenAI terms for driving their CLIs from another app before you answer this]`.
- **Do before launch:** add a "Security and data" section covering:
  - what leaves the machine (only the model calls your CLI or key makes);
  - that skills are plain files to read before you add them;
  - which folder the agent's cwd is confined to;
  - whether Bash is restricted `[fill in]`;
  - how the bundled third-party skill was reviewed `[fill in]`.
- **Prepared answer:** "Plateworks spawns your own installed CLI with its cwd set to the project folder; model calls go only to the provider your CLI or key already uses. Skills and design systems are plain Markdown you can read. Bash access is [fill in: restricted how / not restricted]. On ToS: we call the official CLI as you would from a terminal; [fill in: what you have confirmed about current terms]."

### 6. "'Local-first' but every render goes to Anthropic/OpenAI? And the pricing line says a cloud quota subscription. Which is it?"
- **How likely:** Possible. T3 Code drew a large local-vs-cloud fight on r/LocalLLaMA. Your own material contradicts itself.
- **Seen on comparables:**
  - T3 Code: "local and self hosted are used interchangeably, goober." ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9p9wxe/))
  - Paperclip: "Where's the governance, vendor independence? Air gap possibility?" ([Reddit](https://www.reddit.com/comments/1rrqpl8/_/oa4n636/))
- **Does it apply to you?** Yes.
  - Storage is local, but "Model calls go to whichever provider your CLI or your API key uses".
  - The pricing summary mentions a "Desktop app" and "cloud model quota by paid subscription", while the README describes a web app with BYOK and no cloud prices.
- **Do before launch:** say "local files, your model" instead of an unqualified "local-first". Either remove the cloud quota line or state it plainly `[fill in: is there a paid cloud tier, and when]`. Say whether OpenCode or Qwen with a local model works end to end `[fill in: tested?]`.
- **Prepared answer:** "Your files, sessions and SQLite DB stay on your machine; model calls go wherever your CLI points, which can be a local model through [fill in: tested CLI/model]. The software is Apache-2.0 and free. [fill in: the truth about any cloud quota plan]."

### 7. "Omg, *another* open-source clone of an Anthropic launch. Are they gaining traction or just good at marketing?"
- **How likely:** Possible. Seen on Multica and Paperclip. Your positioning is literally a clone, and you launch weeks after Claude Design while other alternatives exist, including one you credit.
- **Seen on comparables:**
  - Multica: "On the one hand - this looks nicely done  On the other hand - omg *another* one?" ([Reddit](https://www.reddit.com/r/ClaudeAI/comments/1sg4ugr/comment/of3erdp/))
  - Paperclip: "Are they gaining traction, or are they just good at marketing." ([Reddit](https://www.reddit.com/comments/1rrqpl8/_/oa5qvdf/))
- **Does it apply to you?** Yes. The title is "an open-source… alternative to Claude Design". The fourth credited foundation is "an earlier open-source Claude Design alternative", and your comparison table names an "earlier open-source Electron alternative".
- **Do before launch:** credit the earlier alternative by name in the README's first screen, and say in one line what you do differently: the turn-1 form, any CLI, Vercel deploy.
- **Prepared answer:** "Yes, there's more than one; we build on [fill in: earlier alternative] and credit it. Our difference: we don't ship an agent, we drive the CLI you already pay for, and every layer (skills, design systems, prompt stack) is a plain file."

### 8. "The 5-dimension self-critique where the LLM scores itself 1–5: that's an LLM grading its own homework. And where does '80% fewer redirects' come from?"
- **How likely:** Possible. ECC drew it on a screenshot. Your doc names both mechanisms without a method.
- **Seen on comparables:**
  - ECC: "I see “confidence scoring” in the screenshot which makes me trust it less. Asking an LLM how confident it is in something is a nearly guaranteed recipe for it to make shit up" ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obdfci1/))
  - gstack: "So 5M+ lines of code per year! As we all know, more code is always better so it must be really good." ([Reddit](https://www.reddit.com/comments/1s7jdof/_/od9w88i/), 155 pts)
- **Does it apply to you?** Yes. "Five-dimensional self-critique… each scored 1–5"; "prevents roughly 80% of redirects" is called "our claim", with no method given.
- **Do before launch:** drop "80%" or say how it was measured `[fill in]`. Lead with the deterministic parts: the daemon-side P0/P1 linter, the slop blacklist and the OKLch direction specs.
- **Prepared answer:** "The self-critique is a prompt step, not a guarantee. The hard checks are deterministic: a daemon-side linter on P0/P1 items, a blacklist, and direction specs bound into `:root`. The 80% figure is [fill in: how measured, or 'an estimate from our own use']."

## Also likely to come up
1. "Who is behind this? Kestrel Foundry, China-based, VC-backed but the round is undisclosed. What's the business model?" (who-is-behind and price/licence buckets; Multica's thread drew "What do you think of deepseeks privacy concerns?" [Reddit](https://www.reddit.com/comments/1svvgvu/_/oid3rxj/))
2. "Windows? Linux? Does the daemon work in WSL?" (OS "not stated" in `PRODUCT.md`; platform support was 5.6% of comments)
3. "Is the README / launch post AI-written?" (gstack: "It’s not exactly reassuring when the sales pitch is AI-generated as well." [Reddit](https://www.reddit.com/comments/1s7jdof/_/od9vajc/); write the post and replies yourselves)
4. "The 19 skills are just markdown files." (gstack: "\"Gary, this is a text file\"" [Reddit](https://www.reddit.com/comments/1s7jdof/_/oda498o/))
5. "Is the design-system collection you imported the one that went paid? What licence are the 69 systems under?" (Reddit post title "The awesome-design-md repo went paid. Here's a snapshot from before." [Reddit](https://www.reddit.com/comments/1shdk7q/); `[check: which upstream collection you sync from, and its licence]`)
6. "Shipping 'Apple', 'Nike', 'Ferrari' design systems: can I legally use those on a client site?" (69 brand-named systems in `PRODUCT.md`; possible, not drawn on comparables)
7. "How does the artifact parsing work with non-Claude CLIs that only emit plain stdout? What if the agent never emits a clean `<artifact>`?"
8. "Why build on Vite + Express + better-sqlite3 instead of shipping a single binary or Electron app?" (T3 Code drew "it's worse it's written in typescript" [Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9pj44y/))
9. Wishes: "Figma export, click-to-edit comment mode, and a hosted version I can try." (comment mode is on your roadmap; Figma came up in the Claude Design thread)
10. "Can I just use the turn-1 question form and direction picker as a skill inside my own Claude Code, without the web app?"
11. "Why would I want this? Just learn design or build your own skill." (ECC: "Just don’t use it. Learning how to create shit like this is going to be a peak hiring skill in a year or two. So learn and build your own." [Reddit](https://www.reddit.com/comments/1ry4fss/_/obbwso4/), 79 pts)
12. "Tried it: `pnpm dev:all` failed / port 5173 or 7456 already in use / the daemon didn't find my CLI because of a nvm PATH." (first-run breakage; detection is by scanning `PATH`)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| No lock-in: an open version of a closed Anthropic product | Multica: "Claude's offering is tied strictly to their cloud and pricing." ([X](https://x.com/DataChaz/status/2042505721292726393)) | Yes |
| Plain goodwill and star-count hype on X | Multica Autopilot: "The open-source community is INSANE 🤯" ([X](https://x.com/DataChaz/status/2044166157905912171)) | Yes |
| Free and open source | T3 Code: "At least T3 Code is open-source/MIT licensed." ([Reddit](https://www.reddit.com/comments/1rq2ukc/)) | Yes (Apache-2.0) |
| The idea itself: AI design that doesn't look generic | Awesome DESIGN.md: "Clearly something devs have been wanting for a long time." ([X](https://x.com/GithubProjects/status/2042151537695453256)) | Yes |
| The design-system library as a ready asset | "We finally have a ‘Figma for AI agents’." ([X](https://x.com/DataChaz/status/2039637735523409977)) | Yes (71 systems, swatches, live showcase) |
| A personal use: solo builders shipping better-looking products | "solo builders and small teams can level up their product design and UX by a lot with this." ([X](https://x.com/Voxyz_ai/status/2045245343789691197)) | Yes |
| The approach: explicit constraints beat vibes (the defenders' answer to #4) | "Claude follows explicit constraints way better than aesthetic descriptions." ([Reddit](https://www.reddit.com/comments/1s9h0ry/_/odo6702/)) | Yes (OKLch direction specs, DESIGN.md tokens) |
| Use the subscription you already pay for (the defenders' answer to #2) | T3 Code: "Api costs do add up fast, but subscriptions are dirt cheap right now." ([Reddit](https://www.reddit.com/comments/1rq2ukc/_/o9pg5ul/)) | Partly (depends on your ToS answer) |
| Turn-1 question form before any code | Inferred from your product | Yes |
| Real exports (PPTX/PDF/ZIP) and device frames | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - **Multica:** GitHub first; it ignited on X 78 days later through KOL reposts timed to Anthropic launches. Examples: "Anthropic just dropped Claude Managed Agents today... Meet Multica the fully open version" ([X](https://x.com/outsource_/status/2042017808922398983)), and DataChaz's "open-source clone" posts (606 pts, 137K views, [X](https://x.com/DataChaz/status/2044166157905912171)).
  - **Paperclip:** GitHub first and ignited the same day by the maker. The launch tweet carried a one-command install and 8,333 likes ([X](https://x.com/dotta/status/2029239759428780116)).
  - **Awesome DESIGN.md:** GitHub, then X KOL posts with 60K–264K views each.
  - **gstack and ECC:** ignited on X the same day; Reddit then supplied the scepticism.
  - **T3 Code:** X first; Reddit turned it into a fight about the maker.
- **Recommended order** (inference, conditional):
  - Launch on GitHub and X together, with the video in the tweet. "Open-source Claude Design" is a KOL-ready line, as Multica showed.
  - If you already have an audience from your other open-source project, post from that account first. Otherwise, seed the repo and video to design and agent-tooling accounts that already covered DESIGN.md.
  - Go to Reddit (r/ClaudeCode, r/vibecoding) and HN only after the cost numbers, the security section and the OS list are in the README, because that is where #1–#5 will be asked.
  - Post once per community.
- **First post: title options**
  - "Plateworks: open-source Claude Design that runs on the coding agent you already have (Claude Code, Codex, Gemini…)"
  - "We open-sourced a Claude Design alternative: 71 DESIGN.md systems, any CLI, your own key"
  - Show HN: "Plateworks – design artifacts from your own coding-agent CLI (Apache-2.0)"
- **First comment** should state:
  - who you are and where you are based;
  - what you build on, naming all four foundations;
  - which CLI gives the best results;
  - measured tokens and time per deck;
  - what leaves the machine.

Possible follow-ups: I can draft the X thread and the Show HN post, or go deeper on any objection.

## Pre-launch checklist
1. ★ Record an unedited 60–90 s run from brief to exported deck; put it at the top of the README and the site. Make the 8 showcase `example.html` files viewable online.
2. ★ Show which CLI was auto-picked on first load, let the user switch, and recommend Claude Code. Publish one brief rendered by each CLI.
3. ★ Measure and publish tokens, minutes and rough cost for one deck and one landing page `[fill in]`.
4. Fix "three commands": ship the `npx … init` scaffold, or reword the line to include "once your agent CLI is logged in".
5. State the supported OSes `[fill in]`. Test the quickstart end to end on a clean machine for each, including nvm-managed Node and the CLI-on-PATH detection.
6. Add a "Security and data" section covering: what leaves the machine, the agent's cwd and Bash scope, skills as plain files, review of the bundled third-party deck skill, and your ToS position for driving each CLI `[check: current terms]`.
7. Resolve the "Desktop app / cloud quota subscription" line against the README's web app + BYOK story.
8. Credit all four foundations by name on the README's first screen, including the earlier open-source Claude Design alternative. Name the upstream DESIGN.md collection and its licence `[check]`.
9. Replace or qualify "prevents 80% of redirects" and "meeting the bar Claude Design set" unless you can show the method and the comparison.
10. Write the launch post and thread replies yourselves, and disclose the company, its location and the VC backing up front.
11. Check that "Plateworks" is not taken by a known product, package or trademark `[check: not found in the launch data; verify on npm, GitHub and trademark search]`.
12. Test that the demo, links and the multilingual site all work under launch traffic.
