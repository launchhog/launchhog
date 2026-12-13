# Launch review

# Launch review: Understudy (launch focus: Understudy Driver, background computer use for macOS)

## In one paragraph
Understudy is an MIT-licensed monorepo for computer-use agents. It has seven parts: Driver, Sandboxes, Agent, Co-op, Bench, Paddock and a paid cloud. This launch is about the Driver, which lets agents click and type in native macOS apps in the background without taking the user's cursor, focus or Space. **Short answer to your question:** launch on **Hacker News first** with a Show HN for the Driver, link the SkyLight write-up from the first comment, then post a demo on Reddit (r/ClaudeAI, then r/LocalLLaMA) within one to three days. Put a short video on X. Keep Product Hunt for a later launch of the cloud sandboxes or Co-op. Expect a **split, technical HN thread**, not a warm one. The background, multi-cursor demo and the free MIT code will land. The top of the thread will most likely be: "why not just use Claude's own computer use, Apple `container` or a macOS VM?", "you depend on a private Apple framework that the next macOS update can break", and "what permissions does this take on my real Mac, and you want me to `curl | bash` it?". Reddit will be similar but more hands-on. Product Hunt and X would be warm and mostly questions or praise, which tells you little.

## What I read
- **Your project:** `PRODUCT.md`, the only file. There is no code, so every fact about the product below comes from that doc. Where the doc says "Not stated in launch material", I leave a `[fill in: …]`.
- **Comparable breakouts:**
  - **Agent Safehouse:** macOS-native, open source, for people who run Claude Code or Codex locally. It is the closest match on audience and platform. It ignited on HN.
  - **Lightpanda:** open-source infrastructure for agents from a funded startup with a cloud upsell. It launched through technical write-ups on HN, then Reddit and X.
  - **Phantom:** "an AI co-worker with its own computer", launched on r/ClaudeAI.
  - **Happycapy:** "the agent-native computer", a cloud sandbox for agents, launched on Product Hunt.
  - **KiloClaw:** hosted agent instances, launched on Product Hunt, startup-backed.
  - **CLI-Anything:** "making all software agent-native", spread on GitHub and X.
  - **Volume read:** 723 HN and Reddit replies scanned by `checklist`. I read about 150 in full: all top-level Agent Safehouse HN comments, the Lightpanda HN and Reddit heads, and the Happycapy and KiloClaw Product Hunt threads. I also ran corpus-wide greps for "computer use", private APIs, VMs and `curl | bash`.
- **Data limits that matter here:**
  - No comparable is a computer-use driver as such. The nearest items are a February 2026 r/LocalLLaMA post for an MIT co-op computer-use tool (CuaBot, 33 points; its replies were not collected) and Reddit posts about Anthropic shipping Mac computer use for Claude (March 2026). Their replies are not in the data either.
  - Lightpanda and CLI-Anything have no case-file teardown or heat score.
  - Phantom has only two X comments.
  - Every product in the data succeeded, so this is how a breakout's thread looks, not the odds of breaking out.

## The product itself
- **Who it is for, and what they do today:**
  - Developers who run Claude Code, Codex, Cursor or OpenClaw and want the agent to use GUI apps on their Mac without being locked out of their own machine.
  - Teams that train or evaluate computer-use agents.
  - What they do today: let Claude or Cursor computer use take over the screen, buy a second Mac (a Mac mini, a recurring theme in the corpus), run a Linux VM or container (Lima, Apple `container`, Docker), rent a VPS, or skip GUI automation altogether.
- **Is the need real? Mixed, leaning Strong for sandboxed agents and unproven for background GUI control.**
  - A rough keyword pass over Agent Safehouse and Lightpanda finds about 16 "I need this / I use this" comments against about 13 "why not X / just a wrapper" comments.
  - Need: "Around last summer (July–August 2025), I desperately needed a sandbox like this." ([HN](https://news.ycombinator.com/item?id=47301969)). Also: "This would be huge @ my company because we have upwards of 60 instances of Chrome in one test" ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalhul0/)).
  - Doubt: "But... why not just run macOS in a VM?" ([HN](https://news.ycombinator.com/item?id=47305005)). The same Safehouse commenter quoted above adds: "But now, as of March 2026, at least in my experience, agents have become more reliable." ([HN](https://news.ycombinator.com/item?id=47301969)).
  - The specific pain of an agent "stealing my cursor" is not well represented in the collected comments. The one co-op computer-use post in the corpus drew a modest 33 points. Treat the Driver's premise as something the launch must prove with a demo, not something readers already feel.
- **Already out there:**
  - **Anthropic's computer use for Claude** (Mac, from March 2026 per [Reddit](https://www.reddit.com/comments/1s62oms/)) and **Cursor's computer use** (praised in [HN](https://news.ycombinator.com/item?id=47390466)). These are the do-nothing alternative because they are built in. You are ahead on not taking the screen, multiple cursors, any agent and any model, and recording. You are behind on zero install and first-party trust.
  - **Apple `container` / Lima / Docker / a VPS.** Commenters offer these as the safe way to run agents ([HN](https://news.ycombinator.com/item?id=47302154), [HN](https://news.ycombinator.com/item?id=47307914)). You are ahead because they give Linux only, and a commenter called that "completely pointless / useless for MacOS or iOS development" ([HN](https://news.ycombinator.com/item?id=47301496)). Paddock answers that. You are behind on familiarity and on "a lot less verification" (w10-1).
  - **Cloud agent desktops:** Happycapy, KiloClaw, Cyqle (pitched in the Safehouse thread), plus E2B, Daytona and Browserbase (from general knowledge, not in the data). You are ahead on macOS, Windows and Android in one API, a local option and MIT code. You are behind on not saying the price [fill in: pricing].
  - **Agent Safehouse / sandbox-exec wrappers / Claude Code `/sandbox`** for local safety. These are cheaper and need no VM, but they do not do GUI work.
- **What got the closest comparables picked up:**
  - A sharp, shared fear turned into one line (Safehouse: `rm -rf ~`, "You're absolutely right!"). **You: partly.** "Doesn't steal your cursor" is concrete, but the pain is less universal.
  - Free and open source. **You: have** (MIT).
  - A list of supported agents that pre-empts "will it work with mine?" (Safehouse case tactic). **You: have** (Claude Code, Cursor, Codex, OpenClaw, MCP).
  - Candour about what it really is ("Yes, it's just a policy-generator for sandbox-exec", [HN](https://news.ycombinator.com/item?id=47301472)). **You: missing until you say it.** Name SkyLight, the fallback and the limits up front.
  - A hard number in the title (Lightpanda: "9x faster and uses 16x less memory", 1,003 Reddit points). **You: missing.** There is no Driver success rate, even though you own a benchmark.
  - A story of what the agent did on its own (Phantom, 1,412 points). **You: partly.** The Co-op tic-tac-toe style demo exists in concept only.
- **What would stop a willing user:**
  - A `curl … install.sh | bash` installer for a component that controls every app on the Mac.
  - Unstated macOS permissions and minimum version (`PRODUCT.md`, Getting started: "Not stated").
  - Dependence on a private Apple framework.
  - Unstated cloud pricing and data retention.
  - An AGPL dependency in the optional `omni` extra.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No answer on the page to "why not Claude/Cursor computer use, or a macOS VM?" | `PRODUCT.md` compares only against EC2. Safehouse's top threads were exactly this (paxys, w10-1, gozucito). (Objection 1) | Blocks adoption | One comparison table and a 20-second side-by-side video (1–2 days) |
| ★ Permissions, minimum macOS and data handling not stated | `PRODUCT.md` Getting started and "Where data goes": "Not stated". Privacy was 51% of Safehouse's tagged pushback. (Objection 3) | Blocks adoption | One section: exact TCC permissions, what is recorded where, how to uninstall (half a day) |
| ★ Private-framework risk not addressed | The Driver uses private SkyLight. Safehouse drew several "deprecated since 2016 / what if Apple drops it" comments. (Objection 2) | Hurts | A tested-on list of macOS versions, a stated fallback, and a statement of what breaks if Apple changes it (1 day) |
| No proof for the Driver: success rate, latency, failure modes | You ship Understudy-Bench but `PRODUCT.md` lists no Driver numbers. Happycapy's thread: "works on step 7 or hallucinates" (Objection 5) | Hurts | Run Bench on Driver vs foreground computer use and publish the table (2–4 days) |
| Too many products in one pitch | Seven components plus data offerings. Comparables won with one-line products. (Objection 4) | Hurts | A Driver-only landing page and README top section (1 day) |
| Cloud pricing absent | `PRODUCT.md`: "Specific prices or tiers: Not stated". The price/licence bucket hit 3 of 6 comparables | Hurts (cloud only) | Put prices on the page before any Product Hunt launch (half a day) |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "Why not just use Claude's built-in computer use, or run a macOS VM / Apple `container`?"
- **How likely:** Very likely. why_not_x was the top bucket (15.4%, with 3+ comments on 4 of 6 comparables). Your page names no rival but EC2.
- **Seen on comparables:**
  - Agent Safehouse: "Not sure I understand this. Agent CLIs already use sandbox-exec, and you can configure granular permissions." ([HN](https://news.ycombinator.com/item?id=47304797))
  - Agent Safehouse: "But... why not just run macOS in a VM?" ([HN](https://news.ycombinator.com/item?id=47305005))
- **Does it apply to you?** Yes. Computer use from Claude and Cursor is built in, and Paddock itself is "a macOS VM", so readers will ask why the Driver touches the host at all.
- **Do before launch:** add a comparison table: Driver vs foreground computer use vs a VM (Paddock) vs a Linux container. Rows: takes your cursor?, works on canvas apps?, sees your real logged-in apps?, multiple agents?, setup time.
- **Prepared answer:** "Built-in computer use drives your foreground screen, so you stop working while it runs. The Driver works in background windows, so you keep your cursor. If you want full isolation, use Paddock or a cloud sandbox instead; the Driver is for when the agent needs your real apps. [fill in: measured setup time and one task both approaches ran]."

### 2. "You're built on a private Apple framework. The next macOS update breaks this."
- **How likely:** Likely. One close comparable drew it repeatedly (Safehouse on sandbox-exec deprecation: varenc, inoki, brutuscat), and your exposure is explicit: the launch post is about private SkyLight.
- **Seen on comparables:**
  - Agent Safehouse: "Apple officially deprecated it in macOS Sierra back in 2016!" ([HN](https://news.ycombinator.com/item?id=47303248))
  - Agent Safehouse: "What if Apple finally drops this after long deprecation?" ([HN](https://news.ycombinator.com/item?id=47303721))
- **Does it apply to you?** Yes. `PRODUCT.md`, "How it works": "the private SkyLight framework".
- **Do before launch:** publish the macOS versions you have tested [fill in], what the Driver falls back to if SkyLight calls fail [fill in], and whether it works on a stock system without disabling SIP [fill in].
- **Prepared answer:** "Yes, SkyLight is private. Here is what we use it for, which versions we test on in CI [fill in], and what happens if Apple changes it [fill in]. The rest of Understudy (Sandboxes, Paddock) uses public APIs (Virtualization.framework, QEMU)."

### 3. "What permissions does this take on my real Mac, and you want me to `curl | bash` it?"
- **How likely:** Very likely. privacy_security averaged 11% and hit 3 of 6 comparables (51% of Safehouse's comments). You install a component that can act in every app.
- **Seen on comparables:**
  - Agent Safehouse: "The real threat is the agents access to your accounts and services." ([HN](https://news.ycombinator.com/item?id=47309767))
  - Agent Safehouse: "cool project but prompt injection doesn't care about your filesystem permissions." ([HN](https://news.ycombinator.com/item?id=47318542))
- **Does it apply to you?** Yes. The installer is `curl … install.sh | bash`. Permissions needed are "Not stated", and the Driver acts in the user's real, logged-in apps.
- **Do before launch:**
  - List the exact macOS permissions [fill in: Accessibility? Screen Recording?].
  - Offer a reviewable install path (a signed package or Homebrew [check: whether either exists]).
  - Document how to limit the Driver to named apps [fill in: does this exist?] and how to uninstall it.
- **Prepared answer:** "The Driver needs [fill in] permissions. Screens stay on your machine except what goes to the model provider you pick. Sessions are recorded locally as trajectories [check: stored where]. If you want the agent nowhere near your real apps, run it in Paddock or a sandbox instead."

### 4. "I can't tell what this is. Driver, Sandboxes, Agent, Co-op, Bench, Paddock, data, RL… which one am I supposed to try?"
- **How likely:** Likely. Use-case questions hit 3 of 6 comparables, and the cloud-desktop comparables drew "how is this different" on Product Hunt. Your exposure is high: seven components plus data offerings.
- **Seen on comparables:**
  - Happycapy: "How does happycapy differ from other solutions out there?" ([Product Hunt](https://www.producthunt.com/products/happycapy/launches/happycapy))
  - KiloClaw: "What is the use case for using texting / WhatsApp vs the remote control mode in the Claude app?" ([Reddit](https://www.reddit.com/comments/1ryrfo9/_/obgl1su/))
- **Does it apply to you?** Yes. `PRODUCT.md` "What it is" lists six packages, and the website pitch ("its own cloud desktop") is not the launch focus (the Driver).
- **Do before launch:** make the Show HN link go to the Driver README, not the monorepo root or the cloud homepage. Give it one sentence and one GIF.
- **Prepared answer:** "This post is about the Driver: let your agent use Mac apps in the background. Everything else in the repo is optional; the cloud is the paid part."

### 5. "Does it actually work past step 3? Computer-use agents still hallucinate and crawl."
- **How likely:** Likely. doesnt_work and claim_doubt each hit 3 of 6 comparables. You make strong claims ("any native macOS app", canvas apps, multiple cursors) with no success rate.
- **Seen on comparables:**
  - Happycapy thread: "biggest thing I've found building desktop automation is whether the agent actually reads the real UI state vs working off screenshots." ([Reddit](https://www.reddit.com/comments/1s7lwyn/_/oda7jo8/))
  - Agent Safehouse: "What happens when the agent hits something it can't resolve autonomously?" ([HN](https://news.ycombinator.com/item?id=47301554))
- **Does it apply to you?** Yes. The doc says the Driver "falls back to visual interaction where there is no Accessibility tree", which is exactly the screenshot path that commenter distrusts. No Driver numbers are published.
- **Do before launch:** run Understudy-Bench on a fixed task set with the Driver and publish the pass rate and median time per task [fill in]. Include one failure video.
- **Prepared answer:** "On [fill in: N] Bench tasks the Driver passes [fill in]%. In AX-tree apps it reads real UI state, and in canvas apps it falls back to screenshots and is weaker: [fill in example]. Every session is a replayable trajectory, so you can see exactly where it went wrong."

### 6. "So it's open-core with a cloud upsell. What will it cost, and who are you?"
- **How likely:** Possible. price_license hit 3 of 6. Funded comparables (Happycapy, KiloClaw) got pricing questions, but on Product Hunt more than HN.
- **Seen on comparables:**
  - Happycapy: "How does this math work? (i.e. \"Unlimited access to Claude Code\")" ([Product Hunt](https://www.producthunt.com/products/happycapy/launches/happycapy))
  - KiloClaw: "Once you move that into a hosted/cloud environment, you reintroduce the exact risk many users were trying to avoid" ([Product Hunt](https://www.producthunt.com/products/kiloclaw/launches/kiloclaw))
- **Does it apply to you?** Partly. The Driver is MIT and local. Cloud prices are "Not stated" and retention is "Not stated".
- **Do before launch:** put the prices on the Pricing page [fill in]. Say in the first comment that the Driver and Paddock are free and MIT with no account.
- **Prepared answer:** "We're Halyard, three people in San Francisco, accelerator-backed. The Driver, Paddock and the SDKs are MIT and need no account. We charge for cloud sandboxes: [fill in: price]."

### 7. Thread drift into macOS internals
- **What it looks like:** "Neat SkyLight hack. Anyway, here's how CGEventPostToPid / Accessibility actually works…"
- **How likely:** Possible. One comparable's technical write-up threads were taken over by the tech itself (Lightpanda's Zig posts). Your launch post is a macOS-internals deep-dive.
- **Seen on comparables:**
  - Lightpanda: "does it really matter to the end user what language it's in if it works well?" ([HN](https://news.ycombinator.com/item?id=46165691))
  - Lightpanda: "it's so tiring that every time there's a post about something being implemented in Zig or C or C++, the Rust brigade shows up" ([HN](https://news.ycombinator.com/item?id=46589482))
- **Does it apply to you?** Yes, if you submit the write-up rather than the product.
- **Do before launch:** submit the product (Show HN) and link the write-up in the first comment, not the other way round.
- **Prepared answer:** none needed. Answer internals questions, and point back to "here's what it does for you".

### 8. "Why run agents on my machine at all? Remote is better."
- **How likely:** Possible. One comparable drew it with replies, and you sell both local and cloud, so you can answer it.
- **Seen on comparables:**
  - Agent Safehouse: "I wonder why you believe that running agents locally is the best approach." ([HN](https://news.ycombinator.com/item?id=47303435))
  - Agent Safehouse (Cyqle pitch): "running agents in ephemeral cloud desktops removes the local risk surface entirely." ([HN](https://news.ycombinator.com/item?id=47316066))
- **Does it apply to you?** Partly. You have both options.
- **Do before launch:** nothing extra.
- **Prepared answer:** "Use the Driver when the job needs your apps, files and logins. Use a sandbox when it doesn't. Same SDK."

## Also likely to come up
1. "Isn't this just the co-op tool someone posted on r/LocalLLaMA in February?" A near-identical `npx … claude` co-op computer-use post is in the corpus (33 pts, [Reddit](https://www.reddit.com/comments/1qvtfyk/)). If it is your earlier project, say so; if not, expect the comparison.
2. "How does it click in a background window without bringing it forward, and does the app even redraw when it's occluded?" This is the mechanism question; answer it in one paragraph.
3. "Why OmniParser / UI-TARS and not just a frontier model's native computer use?" (why this component)
4. "Who needs this? Automator and AppleScript have driven Mac apps for 20 years." Premise; compare: "every single use case … could be done with … Zapier, Automator" ([HN](https://news.ycombinator.com/item?id=47219250)).
5. Two wishes, one line: a Windows/Linux host version of the Driver, plus per-app allowlists or "confirm before click" for sensitive apps.
6. "Can two agents and I really work at once? Who wins when we both type into the same app?" (what happens when…)
7. "Tried the installer on [my macOS version]: permission prompt loop / nothing happens." Day-one breakage, likely given the unstated permissions.
8. "Your demo video only shows Xcode and a simulated desktop. Show me Figma or Blender." (the showcase inspected; the website demo is "simulated")
9. "Running a full macOS VM per agent burns 8–32 GB each. Overkill for clicking a button." (overkill/cost)
10. "Apple's licence allows only two macOS VMs per Mac. How does cloud macOS scale?" (from general knowledge, not in the data) [check: your answer]
11. "AGPL in the `omni` extra; is the 'MIT' headline honest?" Possible; repo nitpick, raise only if asked.
12. "The name: there's already an Understudy [check: existing products, packages or trademarks named Understudy and Paddock]."

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | "This is amazing, thanks for sharing this." ([HN](https://news.ycombinator.com/item?id=47308408)); "Cool! I wonder if i can replace…" (121 pts, [Reddit](https://www.reddit.com/comments/1rui22u/_/oale6wg/)) | Yes |
| The problem is the right one (agents need safe environments) | "I honestly think that sandboxing is currently THE major challenge that needs to be solved" ([HN](https://news.ycombinator.com/item?id=47302296)) | Yes |
| Free and open source | Agent Safehouse case `why_tags`: "Free and open source"; MIT across the repo | Yes |
| macOS guests, not just Linux, for Mac/iOS work | Defenders' side of "why not a container": "That is also Linux VM on MacOS. They're not MacOS containers.. So it's completely pointless / useless for MacOS or iOS development" ([HN](https://news.ycombinator.com/item?id=47301496)); Paddock answers it | Yes |
| Safe place to experiment | "The sandbox environment is perfect for experimenting without breaking local setup." ([Product Hunt](https://www.producthunt.com/products/happycapy/launches/happycapy)) | Yes |
| Parallelism | "The parallel tool execution is a game changer." ([Product Hunt](https://www.producthunt.com/products/happycapy/launches/happycapy)); snapshot then fork into N clones | Yes |
| Works with the agent I already use | Agent Safehouse tactic: listing a dozen agents "reducing the 'will my agent work?' question" (case file) | Yes |
| The background moment: the agent works while you keep typing, with multiple cursors | Inferred from your product | Yes, if the demo shows it |
| Canvas apps with no AX tree (Figma, Blender) | Inferred from your product | Partly: unproven until shown |
| Trajectories you can replay | Inferred from your product | Yes |

## Launch route
**How the closest comparables spread:**

| Comparable | Route | What carried it |
|---|---|---|
| Agent Safehouse (closest) | GitHub (2026-02-09) → **HN** after 27 days; ignited by the community. The maker first mentioned it in related HN threads, and a user submitted it | "Agent Safehouse – macOS-native sandboxing for local agents": 823 points, 178 comments ([HN](https://news.ycombinator.com/item?id=47301085)). The maker then joined in candidly |
| Lightpanda (funded infra plus cloud) | Technical write-ups on **HN** first, then a Reddit launch, then X influencer threads | "Why we built Lightpanda in Zig": 212 points ([HN](https://news.ycombinator.com/item?id=46165249)); its thread argued about Zig. "We built an open-source headless browser that is 9x faster and uses 16x less memory than Chrome over the network": 1,003 points ([Reddit](https://www.reddit.com/comments/1rui22u)). X influencer post: 7,969 likes, 754k views ([X](https://x.com/thisdudelikesAI/status/2032020679827341603)) |
| Phantom (agent with its own computer) | **Reddit**, same day, posted by the maker | "I gave Claude its own computer and let it run 24/7. Here's what it built.": 1,412 points ([Reddit](https://www.reddit.com/comments/1s84l18)); X influencers followed |
| Happycapy / KiloClaw (cloud agent computers, funded) | **Product Hunt**, same day, with well-known hunters | Happycapy: 1,400 votes, #1 of the day, week and month. KiloClaw: 923 votes, #1 of the day, helped by its parent company's existing audience |
| Co-op-style computer-use post | r/LocalLLaMA, 2026-02-04 | 33 points ([Reddit](https://www.reddit.com/comments/1qvtfyk/)): a feature-list post with no story drew little |

Infra category baseline: first posts are split evenly across GitHub, HN and Reddit (6 each). Ignition is most often Reddit (7), then X (5), then HN and Product Hunt (4 each). 85% ignite within 7 days, median same day. So plan the whole sequence within one week.

**Recommended order:**
1. **Hacker News, Show HN, day 0.** Your closest comparable (macOS, local agents, open source) caught fire there. Your write-up is HN-shaped. HN is where the real criticism is (HN comments: 20.7% positive, 15.4% negative, 17.8% technically substantive), so answer objections 1–3 there first, in your own words.
   - Submit the **product**, not the essay. Lightpanda's essays scored about 200 points but turned into language debates.
   - If you already posted Paddock 0.2 and Bench on HN this year [check: which forums], don't re-post them. One Driver post only.
   - Be in the thread for the first several hours, candid the way the Safehouse maker was.
2. **Reddit, day 1–3, with a story and a video, not a feature list.**
   - r/ClaudeAI, Phantom pattern: "what my agent did while I kept working".
   - Then r/LocalLLaMA with the local-grounding angle (UI-TARS or Qwen locally, planner in the cloud). Lead with the Driver; the co-op post that ran there before got 33 points.
   - Expect "will it run on my Mac / macOS version" and "tried it, it failed" here.
3. **X, same day as HN, conditional.** If Halyard or a co-founder has a developer audience, post a 30–60 second clip of two agent cursors working in background windows while you type in the foreground. X praise is about 70% positive by default and tells you nothing. It mattered for Lightpanda and CLI-Anything only because influencer accounts reposted the demo; don't pay for that.
4. **Product Hunt, later and separately**, for the cloud sandboxes or Co-op once pricing is on the page. The Product Hunt comparables were hosted, broad-audience products with known hunters. Expect a warm thread (about 79% positive, about 39% questions) about price, "how do you eliminate security risks", and "how is this different from X".

**Title options** (modelled on what carried the comparables: name, then what it does, then for whom, with a concrete number or contrast; no "first", no "agent-native", no "multi-player"):
- HN: `Show HN: Understudy Driver – let agents use macOS apps in the background (MIT)`
- HN: `Show HN: Understudy – computer use for macOS that doesn't take over your cursor`
- HN, if you insist on the essay: `How we run multiple agent cursors in background macOS windows`. Expect drift (objection 7).
- r/ClaudeAI: `I let Claude Code drive Xcode and Figma in the background while I kept working. Open-sourced the macOS driver`
- r/LocalLLaMA: `We built an open-source macOS driver so local computer-use agents can work in background apps without touching your cursor`. Add a number if you have one, e.g. "[fill in: pass rate] on [fill in: N] tasks".

**First comment (HN), in this order, written by you, not generated:**
1. Who you are: Halyard, three people, accelerator-backed.
2. What the Driver does in two sentences.
3. That it uses private SkyLight, plus the tested macOS versions [fill in] and the fallback.
4. The exact permissions [fill in], and that screens stay local except for model calls.
5. What is free (everything MIT) and what is paid (cloud) [fill in: price].
6. Credit: some streaming parts build on Kasm; OmniParser is CC-BY-4.0.
7. The link to the SkyLight write-up.
8. One honest limitation (macOS-only, weaker in canvas apps [check]).

**Follow-ups I can do:** draft the Show HN post and first comment, draft the r/ClaudeAI story post, or go deeper on any objection.

## Pre-launch checklist
1. ★ Comparison table and short video: Driver vs Claude/Cursor computer use vs a VM (Paddock) vs a container.
2. ★ Permissions and data page: exact macOS permissions, minimum macOS, what is recorded and where, how to uninstall [fill in each].
3. ★ Private-API statement: tested macOS versions, fallback behaviour, SIP requirements [fill in].
4. Publish a Driver pass rate and time per task from your own Bench, with one failure shown.
5. A Driver-only landing section and README top. Point the Show HN link there, not at the cloud homepage.
6. A reviewable install path next to `curl | bash` [check: Homebrew or signed package].
7. Cloud prices on the Pricing page before any Product Hunt launch.
8. Credit to Kasm (and OmniParser) in the Driver and Co-op READMEs. If Co-op relates to the earlier CuaBot-style project, say so plainly.
9. Check the names "Understudy" and "Paddock" for existing products, packages and trademarks.
10. Demo, links and quickstart tested end to end on a clean Mac on the macOS versions you claim, including first-run permission prompts. Load-test free cloud sign-up for launch traffic.
11. One post per community. The maker writes the post and replies; the corpus has "this is 100% AI written" callouts ([Reddit](https://www.reddit.com/comments/1r6bh4d/_/o5s2bj5/)).
