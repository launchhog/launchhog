# Launch review

**Product: Understudy (launch focus: Understudy Driver, background computer use for native macOS apps)**

## In one paragraph
Understudy is an MIT-licensed monorepo for computer-use agents. The launch is about the **Driver**, which lets Claude Code, Cursor or any MCP client click and type in native macOS apps while those apps stay in the background, so the agent never takes your cursor, focus or Space. Sandboxes, an agent SDK, Co-op, Bench, Paddock VMs, a VLM router and a paid cloud sit around it. **Short answer to your question:** launch first as a **Show HN** with a product title, not under the title of your SkyLight write-up. Then post to Reddit (r/ClaudeCode, then r/LocalLLaMA) within the week, and use X for the demo video once HN has given you a number to quote. Product Hunt is for a later launch of the cloud/Co-op product. Expect a **neutral-to-sceptical, technical HN thread**. On the comparables' HN threads only about 21% of comments were positive and about 15% negative (`yb.py platforms`). The thread will open with "SkyLight is a private framework, Apple will break this", then "why not just run macOS in a VM, or use Claude's own computer use?", then "what exactly can it see and touch on my real Mac?". What will land: the problem itself (agents that do not steal the machine), MIT licence, and a write-up that goes deep into macOS internals. What gets attacked first: the reliance on a private API, the sprawl of six products in one pitch, the "first multi-player computer-use" claim, and a `curl | bash` installer for something that controls your Mac.

## What I read
- **Your project:** `PRODUCT.md` (the only file; no code, so every statement about the product comes from that doc).
- **Comparable breakouts:**
  - **Agent Safehouse** (`agent-safehouse`): macOS-native infra for local coding agents that leans on an Apple-deprecated system facility. HN, 823 points, 178 comments. This is the closest HN analogue.
  - **Lightpanda** (`lightpanda`): a funded startup's open-source agent infra that launched through technical blog posts on HN, then a big Reddit post, then X influencers.
  - **Happycapy** (`happycapy`): an "agent-native computer", a cloud sandbox for agents. PH #1.
  - **KiloClaw** (`kiloclaw`): hosted agent sandbox, funded startup. PH #1.
  - **CLI-Anything** (`cli-anything`): "making all software agent-native", the opposite answer to GUI computer use. Launched on X.
  - Also read: an earlier **r/LocalLLaMA post (Feb 2026) for a co-op computer-use tool with multi-cursor and per-window streaming** (filed under openclaw), and the r/singularity post on Anthropic's own computer use (Mar 2026).
  - About 720 HN/Reddit replies were scanned by `checklist`, and about 250 were read through targeted `--grep` passes: private API/deprecation, VMs, `curl | bash`, permissions, pricing, computer-use cost.
- **Data limits that matter here:**
  - No comparable is a GUI computer-use driver with a big comment thread. The only direct predecessor in the data (the Feb co-op post) has no replies collected.
  - Happycapy and KiloClaw have big PH threads but thin HN/Reddit threads.
  - Every product in the data succeeded, so this shows what breakouts were criticised for, not why launches fail.
  - The data runs to Dec 2026. Anthropic shipped its own Mac computer use in March 2026, so readers will now compare you against a first-party feature.

## Likely objections, most likely first

### 1. "SkyLight is a private framework. This breaks on the next macOS update, and Apple can kill it whenever it likes."
- **Seen on comparables:** This was the most-replied technical worry on Agent Safehouse, which builds on a deprecated Apple tool:
  - "It's quite naive to assume that. There is a reason why it is deprecated by Apple." ([HN](https://news.ycombinator.com/item?id=47304713))
  - "What if Apple finally drops this after long deprecation?" ([HN](https://news.ycombinator.com/item?id=47303721))
  - A third commenter noted the facility has been deprecated "in macOS Sierra back in 2016!" ([HN](https://news.ycombinator.com/item?id=47303248)).
- **Does it apply to you?** Yes, and more than for Safehouse. Your launch post's headline mechanism is Apple's *private* SkyLight framework (PRODUCT.md, "Makers" and "How it works"). A deprecated public tool is one thing; an undocumented private framework is a bigger target.
- **Do before launch:**
  - Put a "what happens when Apple changes SkyLight" section in the Driver README: the macOS versions you have tested, and the fallback (the doc says it "falls back to visual interaction where there is no Accessibility tree"; say whether that fallback also covers a broken SkyLight path).
  - State the minimum macOS version, which PRODUCT.md says is "Not stated".
- **Prepared answer:** "Yes, SkyLight is private, and Apple can change it. We have tested on [fill in: macOS versions]. If a release breaks the background path, the Driver [fill in: what it does: falls back to foreground/visual control, or refuses]. We track macOS betas and [fill in: commitment, e.g. patch window]."

### 2. "Why not just run macOS in a VM, or use Claude's built-in computer use?"
- **Seen on comparables:** `why_not_x` was the biggest pushback bucket (13% of replies on average; 3+ comments on 4 of 7 comparables).
  - "But... why not just run macOS in a VM?" ([HN](https://news.ycombinator.com/item?id=47305005), Agent Safehouse)
  - "I regularly use a Lima VM as a VSCode remote workspace to run yolo agents in." ([HN](https://news.ycombinator.com/item?id=47301485))
  - The "the vendor already does this" version: "Agent CLIs already use sandbox-exec, and you can configure granular permissions." ([HN](https://news.ycombinator.com/item?id=47304797))
- **Does it apply to you?** Yes. You sell both halves: Paddock VMs *and* a Driver that works on the user's real Mac, so readers will ask which one they should use. Anthropic's own Mac computer use shipped in March 2026 ([Reddit](https://www.reddit.com/comments/1s62oms/)). Other names readers will cite: Lima, Apple `container` (both in the data); Tart, UTM, OrbStack (from general knowledge, not in the data). The do-nothing alternative: let the agent take over the screen while you get coffee.
- **Do before launch:** Add a three-row table to the README and the post. One row each for Driver on your Mac, Paddock VM and cloud sandbox, with columns for what each is for, what it isolates and what it costs. Add one sentence on how the Driver differs from Claude's built-in computer use: background, no cursor theft, any MCP client, multi-cursor.
- **Prepared answer:** "A VM is the right answer when you want isolation, and Paddock does that. The Driver is for when you want the agent in *your* apps with your state, without losing your cursor. Claude's computer use [fill in: what it does with focus/cursor today, as you have tested it]; ours runs in the background and works from any MCP client."

### 3. "So an agent can click around in my real apps, with my logins, while I'm not looking. What can it see, what permissions does it take, and where do the recordings go?"
- **Seen on comparables:** `privacy_security` came up on 3 of 7 comparables and made up 51% of Agent Safehouse's thread.
  - "the harder problem is credentials and network. An agent inside sandbox-exec still has your AWS keys, GitHub token" ([HN](https://news.ycombinator.com/item?id=47302760))
  - On the hosted side: "Once you move that into a hosted/cloud environment, you reintrodu…" ([PH](https://www.producthunt.com/products/kiloclaw/launches/kiloclaw), KiloClaw).
- **Does it apply to you?** Yes. The Driver acts in native apps on the user's own Mac, not in a sandbox. PRODUCT.md gives the required macOS permissions as "Not stated". Every session is recorded as a trajectory. Your website also offers training data and an RL pipeline, so readers will ask whether *their* trajectories feed it. Cloud retention is "Not stated in launch material".
- **Do before launch:**
  - List the exact macOS permissions the Driver asks for.
  - Say where trajectories are stored and that they never leave the machine in local mode (if true).
  - Say whether the Driver can be limited to named apps, and whether there is a confirm/undo step.
  - Put a retention statement next to the cloud sign-up.
- **Prepared answer:** "In local mode the Driver needs [fill in: permissions]. Screens go only to the model provider you configure, and trajectories are saved to [fill in: path], never uploaded. You can restrict it to [fill in: app allow-list, if it exists]. For cloud sandboxes, retention is [fill in]."

### 4. "I read the page twice and still can't tell what this is: a driver, a sandbox cloud, an agent framework, a benchmark, a VM manager, a model router and a data shop?"
- **Seen on comparables:** On Lightpanda (a startup with a site written for several audiences): "I read the website and a few pages of the docs and it's unclear to me for what I can use LightPanda safely." ([HN](https://news.ycombinator.com/item?id=46586819)). Simon Willison on Agent Safehouse: "The challenge I'm finding with sandboxes like this is evaluating them in comparison to each other." ([HN](https://news.ycombinator.com/item?id=47303325)). KiloClaw drew use-case questions in 19% of its replies.
- **Does it apply to you?** Yes. PRODUCT.md lists 15 features across six packages, plus annotated-screenshot data, web-app replicas and a "partner with us" programme. The launch focus (the Driver) is item 1 of 15.
- **Do before launch:** Make the launch link land on a Driver-only page or README: one sentence, one 30-second video of an agent working in a background app while the user keeps typing, install, MCP snippet. Move everything else to one line: "part of Understudy, which also does X, Y".
- **Prepared answer:** "Today's launch is just the Driver: agents in background macOS apps without stealing your cursor. The rest of the repo is the sandbox/bench stack we built it for; you don't need any of it to use the Driver."

### 5. "Tried it on <app>: clicks land in the wrong place / nothing happens in Chrome / it can't see the canvas."
- **Seen on comparables:** `doesnt_work` was the second-largest bucket (12.6% of replies; 3+ comments on 3 of 7 comparables).
  - Lightpanda's makers had to answer "Currently not compatible w/ selenium." ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalfj0g/)).
  - Agent Safehouse's own maker admitted "starting headless browsers from the agent is flakey" ([HN](https://news.ycombinator.com/item?id=47301872)).
- **Does it apply to you?** Likely. You claim "any native macOS app", including Chromium web content and canvas apps such as Blender, Figma and DAWs, and multiple cursors at once. Readers will test exactly those. Where there is no Accessibility tree you rely on visual grounding (a local grounding model or OmniParser), and those models misclick on dense UIs [check: which grounding model the Driver uses by default].
- **Do before launch:** Publish a compatibility list, tested and known-bad, for the apps named on the site. Ship a "report an app" issue template. Don't say "any" unless you have tested it.
- **Prepared answer:** "Accessibility-tree apps are the reliable path. Chromium and canvas apps go through visual grounding with [fill in: model], which is less precise; here's our tested list [link]. Please file the app and we'll look."

### 6. "You want me to `curl | bash` the thing that controls my Mac?"
- **Seen on comparables:** On Agent Safehouse: "the first thing I find in your README is that to install your tool I need to trust some random server serve me an .sh file" ([HN](https://news.ycombinator.com/item?id=47303837)).
- **Does it apply to you?** Yes. The Driver and Paddock both install with a one-line `curl … install.sh | bash` (PRODUCT.md, "Getting started"), and the Driver then gets input-control permissions.
- **Do before launch:** Offer a signed/notarised release download or Homebrew alongside the script. Say in one line what the script installs and where.

### 7. "'First multi-player computer-use'? Someone posted co-op computer use with multi-cursor on r/LocalLLaMA back in February."
- **Seen in the data:** A Feb 2026 r/LocalLLaMA post (33 points) describes an MIT tool that launches "any CLI agent (Claude Code, OpenClaw, Codex, etc.) or GUI app inside a sandbox with computer-use" with "co-op mode" and "multi-cursor support" ([Reddit](https://www.reddit.com/comments/1qvtfyk/)). It is close to Understudy Co-op as PRODUCT.md describes it: the `npx … claude` pattern, `--click`/`--type`, and windows that appear natively on the desktop.
- **Does it apply to you?** Yes for the claim: "first multi-player computer-use" is in your list of launch claims. [check: is that February post your own earlier release under another name? If yes, say so in the post, because a reader who finds it will otherwise call it a repost or a copy. If not, drop "first" and credit it.]
- **Do before launch:** Remove "first" unless you can date it, and link prior work.

### 8. "Free first runs, then what? What does a cloud macOS sandbox cost per hour?"
- **Seen on comparables:** "How does this math work? (i.e. 'Unlimited access to Claude Code')" ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy)); "are there also hosting costs? I could not find information about that on the site." ([PH](https://www.producthunt.com/products/kiloclaw/launches/kiloclaw)).
- **Does it apply to you?** Partly. The Driver and Paddock are free MIT software. Cloud prices are "Not stated in launch material" and sales goes through "book a call".
- **Do before launch:** Put at least one per-hour or per-minute number on the pricing page for cloud macOS/Linux, plus what "first sandbox runs free" covers. [fill in: prices]

## Also likely to come up
1. "Why make agents click pixels at all? Give the software a CLI or API." CLI-Anything pitched exactly that ("No APIs. No GUI automation.", [X](https://x.com/alifcoder/status/2030966845575135470)). Your answer: most Mac apps have no CLI.
2. "Screenshot → VLM → click per step is slow and burns tokens." In the data: "I've tried a few computer use and browser use tools and they feel relatively tok/s bottlenecked." ([HN](https://news.ycombinator.com/item?id=47145713)). [fill in: steps/sec or tokens per action]
3. "How do you inject input into a background window without making it frontmost? Do apps notice they're not focused?" This is the mechanism question; answer it in one paragraph in the first comment.
4. "With no Accessibility tree, how does it find the button? OmniParser? Which local grounding model, and why that one rather than UI-TARS or the provider's own computer-use model?"
5. "How is Paddock different from Tart or UTM? They also wrap Virtualization.framework." (Named alternatives from general knowledge, not in the data.)
6. "Windows/Linux version of the Driver?" Platform support made up 12% of comparables' replies; your Driver is macOS-only (PRODUCT.md, "Known limitations").
7. "Can I approve each action, or see what it's about to click before it does?" Agent Safehouse drew "What happens when the agent hits something it can't resolve autonomously?" ([HN](https://news.ycombinator.com/item?id=47301554)).
8. "Can I restrict the Driver to specific apps (never Mail, never 1Password)?" [check: whether an allow-list exists]
9. "Your demo is a simulated Xcode desktop. Show me a real screen recording of the background driver." Your site's interactive demo is described as simulated (PRODUCT.md, "What we have ready").
10. "Sign-up's down / sandbox won't start." KiloClaw drew "pretty flaky experience with frequent downtimes" ([PH](https://www.producthunt.com/products/kiloclaw/launches/kiloclaw)). Load-test cloud sign-up before posting.
11. "This link is a 404." Lightpanda drew "FYI, https://github.com/lightpanda-io/project/ does not exist lol" ([Reddit](https://www.reddit.com/comments/1rui22u/_/oanhi0o/)). Click every README and docs link.
12. "Great, more bots clicking around the internet." Lightpanda drew "Thank you for adding to the problem of bots on the internet." ([Reddit](https://www.reddit.com/comments/1rui22u/_/oand91j/)). Your Bench example "book a flight in Chrome" invites it.
13. "Is the open source just a funnel for the cloud? Who are you?" Say plainly who you are: three people, accelerator-backed, what is free forever.
14. "This post reads AI-written." Happycapy drew "this is 100% AI written with purposeful typos added" ([Reddit](https://www.reddit.com/comments/1r6bh4d/_/o5s2bj5/)). Write the post and your replies yourself.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The problem is real and central | "I honestly think that sandboxing is currently THE major challenge that needs to be solved for the tech to fully realise its potential." ([HN](https://news.ycombinator.com/item?id=47302296), Agent Safehouse) | Yes |
| Plain goodwill and "trying it tonight" | "Love the sandbox feature! Running agents safely in the browser without risking my local machine is exactly what I needed." ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy), Happycapy) | Yes |
| A safe place to experiment | "The sandbox environment is perfect for experimenting without breaking local setup." ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy)) | Yes (sandboxes, Paddock) |
| Saves setup time | "saved an hour of manual setup" ([PH](https://www.producthunt.com/products/kiloclaw/launches/kiloclaw), KiloClaw) | Partly (Co-op `npx` onboarding; cloud in three commands) |
| Running many agents in parallel on one host | "Memory ceiling is the real pain for browser-as-tool agent setups" ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalufsq/), Lightpanda) | Partly (snapshot/fork into parallel clones) |
| Works when tried | "It's solid. Definitely worth a check" ([HN](https://news.ycombinator.com/item?id=46587528), Lightpanda) | Partly (depends on objection 5) |
| Candid maker in the thread | Agent Safehouse's maker opened with "Yes, it's just a policy-generator for sandbox-exec" ([HN](https://news.ycombinator.com/item?id=47301472)), and the case file lists candour as a tactic | Yes, if you answer the SkyLight question straight |
| Agents that don't steal your cursor, focus or Space | Inferred from your product | Yes |
| The deep dive into macOS window-server internals | Inferred from your product (HN rewards internals; Lightpanda's technical posts drew 212 and 199 points) | Yes |
| MIT licence across the stack, local-first option | Inferred from your product (Agent Safehouse's case lists "Free and open source" among why it took off) | Yes |

## Launch route
**How the closest comparables spread:**
- **Agent Safehouse:** GitHub repo created 2026-02-09, mentioned by the author in HN comments. A reader submitted "Agent Safehouse – macOS-native sandboxing for local agents" on 2026-03-08: **823 points, 178 comments** ([HN](https://news.ycombinator.com/item?id=47301085)). Ignited by the community, 27 days after the repo went up.
- **Lightpanda** (funded startup): technical posts on HN first, "Why we built Lightpanda in Zig" (**212 points**) and "Lightpanda migrate DOM implementation to Zig" (**199**). Then a Reddit post, "We built an open-source headless browser that is 9x faster and uses 16x less memory than Chrome over the network" (**1,003 upvotes**, [Reddit](https://www.reddit.com/comments/1rui22u)). Then X influencer posts (top one **754k views, 7,969 likes**, [X](https://x.com/thisdudelikesAI/status/2032020679827341603)). **Warning from the same data:** the HN threads under the write-up titles were mostly a Zig-vs-Rust argument, not about the product. The top reply was "does it really matter to the end user what language it's in if it works well?" ([HN](https://news.ycombinator.com/item?id=46165691)).
- **CLI-Anything:** launched on X by the maker (**893 likes, 256k views**, [X](https://x.com/huang_chao4969/status/2030677277974167609)), then amplified by a "BREAKING: Someone just made it possible for AI agents to control any desktop software" repost.
- **Happycapy and KiloClaw:** both went to Product Hunt #1 on launch day. They had a well-known hunter, and KiloClaw had its parent's existing PH following. Both are hosted, consumer-facing "agent computers".
- **Infra category overall:** ignition is spread across platforms (Reddit 7, X 5, HN 4, PH 4), and 85% caught fire within 7 days.
- **The direct predecessor in the data:** the Feb co-op computer-use post on r/LocalLLaMA reached only 33 points.

**Recommended order:**
1. **Hacker News first, as a Show HN.** Your audience (developers running Claude Code/Cursor on Macs) and your best asset (a real macOS internals write-up) are an HN fit. The closest comparable, Agent Safehouse, caught fire there. **Use a product title and link the repo or a Driver page; put the SkyLight write-up in the first comment.** A write-up title invites the Lightpanda effect: a thread about private APIs, not your product. If you would rather submit the write-up as the link, make the title say what the product does.
2. **Reddit within 2–4 days:** r/ClaudeCode (MCP into Claude Code is the hook), then r/LocalLLaMA with the local-grounding-model angle. Post once per community, and expect "does it work with <my agent>" and "Windows?" questions. A video is required; the 33-point predecessor post was text and commands.
3. **X:** If your team already has an audience there, post the background-cursor video the same day as HN. A 20-second clip of an agent working in Blender while you type in another app is the kind of demo X reposts. Otherwise use X after HN to share the result.
4. **Product Hunt later,** for Co-op or the cloud sandboxes, with a known hunter. PH rewarded the hosted "agent computer" pitch (Happycapy, KiloClaw) but asks about price and security on day one. Have prices on the page first.

**First post, title options** (modelled on "Agent Safehouse – macOS-native sandboxing for local agents" and Lightpanda's numbers-in-title Reddit post):
- `Show HN: Understudy Driver – let agents use Mac apps in the background without taking your cursor`
- `Show HN: Understudy – background computer use for native macOS apps, multiple agent cursors (MIT)`
- Reddit: `We built an MIT driver that lets Claude Code click and type in Mac apps while you keep using your Mac`

**First comment should say:**
- Who you are (three people, accelerator-backed; the earlier Paddock and Bench posts).
- The mechanism in one paragraph: SkyLight, background input, the visual fallback.
- Your stance on the private-API risk, with the tested macOS versions.
- The exact permissions and where data goes.
- The Driver vs VM vs Claude's built-in computer use, in three lines.
- What is free vs paid.
- Credit to prior co-op/multi-cursor work.

Happy to draft the Show HN post and first comment, or go deeper on any objection.

## Pre-launch checklist
- [ ] Driver README section on SkyLight risk: tested macOS versions, minimum version, what happens when Apple changes it.
- [ ] Exact macOS permissions the Driver requests; where trajectories are stored; whether anything is uploaded in local mode.
- [ ] App allow-list or confirm-before-act, or say plainly that there is none. [check]
- [ ] One Driver-only landing page/README; the rest of the stack moved to one line.
- [ ] Driver vs Paddock VM vs cloud sandbox vs Claude's built-in computer use: a three-to-four-row table.
- [ ] Tested-apps compatibility list (incl. Chromium, Blender, Figma); "any app" softened if not all of them are verified.
- [ ] Non-`curl | bash` install path (signed download or Homebrew) and a one-line note on what the script does.
- [ ] Drop or justify "first multi-player computer-use"; credit prior work, including the Feb 2026 co-op post if it is not yours. [check]
- [ ] Real (unsimulated) screen recording of the background driver with two cursors.
- [ ] Cloud prices on the pricing page; what the free first runs include; retention statement.
- [ ] Credit OmniParser (CC-BY-4.0), Kasm (MIT) and the AGPL `omni` extra prominently.
- [ ] Demo, every README/docs link, quickstart and cloud sign-up tested end to end on a clean Mac, and the sign-up load-tested.
- [ ] Check the names: "Understudy" and "Paddock" are common words; search whether a known AI or dev product already uses either. [check]
- [ ] Write the post and your thread replies yourself.
