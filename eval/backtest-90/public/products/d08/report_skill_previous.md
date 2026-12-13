# Launch review: Grunt

## In one paragraph
Grunt is a single Claude Code skill (one Markdown file) that makes Claude answer in clipped "stone-age" English to cut output tokens. It is free and MIT-licensed, and it comes from one solo maker in the Netherlands. **Is there a market?** Yes for attention, and probably for installs. In March and April 2026, "Claude Code is eating my tokens / my usage limit" was one of the loudest threads in this space. Single-file skills and token savers became some of the most-starred repos of the year (data below). **How good is the fit?** It fits how these things spread very well: one-line install, a visible before/after, a joke people repost. It fits the actual pain less well. Grunt only shrinks Claude's *prose output*, and the comparables' commenters said their tokens go to context, reads and cache. A 75% cut in one slice of the bill is not a 75% cut in the bill. **What will land:** the joke, the zero-effort install, and the before/after example. **What will be attacked first** on Reddit and HN: "does talking like a caveman make it dumber?", "where is the benchmark behind 75% / 100% / 3x?", "output tokens aren't where my tokens go", "why not one line in CLAUDE.md?", and the name. Expect a warm, repost-heavy reception on X and a sceptical, numbers-first one on r/ClaudeAI, r/ClaudeCode and HN. The biggest gaps are in the product itself: no measurement, a rule that removes uncertainty signals, unverified triggering and persistence, and support for only one tool. All four can be fixed before launch day. The checklist at the end says how.

## Is there a market, and how good is the fit?
**Demand (data):**
- RTK (CLI proxy that cuts token use) has 88,763 GitHub stars. Its r/ClaudeAI launch post, "I saved 10M tokens (89%) on my Claude Code sessions with a CLI proxy", got 697 points and 144 replies ([Reddit](https://www.reddit.com/comments/1r2tt7q/)).
- context-mode (an MCP server that keeps tool output out of context, solo maker) reached 570 points on HN with the title "MCP server that reduces Claude Code context consumption by 98%" ([HN](https://news.ycombinator.com/item?id=47193064)).
- Single-file skills spread as widely as anything in the dataset. Humanizer (one SKILL.md, solo maker) has 76,925 stars, and its launch post on X drew 924,016 views. The Karpathy-inspired single CLAUDE.md has 238,449 stars.
- The pain was peaking just before your launch date. On 2026-03-31 HN ran a thread titled "Claude Code users hitting usage limits 'way faster than expected'". On 2026-04-03 a r/ClaudeCode post opened with "Seeing a lot of people frustrated with Claude usage limits lately" and listed six token-reduction tools ([Reddit](https://www.reddit.com/comments/1sbfpee/)).

**Fit, problem side (data plus inference):**
- Every token-saving comparable here targets *input*: tool output, command output, context. Commenters said that is where their tokens go: "I don’t have that many normal input and output tokens, but trillions of cache tokens." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o516476/)).
- Grunt targets the other side. *Inference:* the cost and usage-limit story is weaker than the README claims. Grunt does have one real but unclaimed benefit: shorter replies also mean less context carried into later turns. Measure that and lead with it.
- Many readers are on flat-rate plans. For them, "75% less cost" means nothing; "fewer usage-limit hits" might. Some are billed per request: "GitHub charges per-request, not per-token, so a verbose output and short output will be the same cost" ([HN](https://news.ycombinator.com/item?id=47422727)).

**Fit, audience side:** a large group of developers find Claude's default replies padded. The product doc names them as a target. Grunt is the cheapest possible thing for them to try. *Inference:* the durable market is "people who want terse answers". The "save money" crowd is the louder, more sceptical one. Position for the first and give honest numbers to the second.

**Verdict:** there is a real, hot market for "make Claude Code cheaper or less wasteful". Grunt will get attention there. As written, it overclaims on the axis that market cares most about. Fix the claims and the gaps below and the fit is good. Leave them, and the launch thread will be about your numbers, not your skill.

## What I read
- **Your project:** `PRODUCT.md` (the only file; there is no code, README or skill file in the folder, so everything below about the product rests on that document).
- **Comparable breakouts:**
  - RTK: token savings for Claude Code, same audience, headline percentage claim. 230 comments.
  - context-mode: token/context savings, solo maker, HN launch, headline percentage. 156 comments.
  - Humanizer: a single SKILL.md that changes Claude's writing style, solo maker, same install routes (`npx skills`, plugin marketplace). 14 comments plus the case file.
  - Get Shit Done (GSD): a Markdown-only Claude Code system, solo maker, playful name, HN and Reddit threads. 532 comments.
  - Superpowers: a Claude Code skills plugin. 123 comments.
  - Karpathy-inspired CLAUDE.md: one Markdown file that changes Claude's behaviour. Case file only.
  - About 920 replies scanned by `yb.py checklist`, about 150 read in full, plus greps across all products for "output tokens", "verbose/concise/fluff", "CLAUDE.md", "caveman/grunt", benchmarks and usage limits.
- **Data limits that matter here:**
  - No product in the dataset is an output-style or "talk briefly" skill, and "caveman" or "grunt" never appears in the comments. The closest comparables are input-side token savers and style skills, so the objections are inferred across that gap.
  - This snapshot holds 162 cases and about 16,000 comments. Several case files are cut off at 2026-04-04 ("still spreading").
  - Every product here succeeded. The data shows what breakouts were criticised for, not what sank other launches.

## Likely objections, most likely first

### 1. "Does making it talk like a caveman make it dumber?"
- **Seen on comparables:** RTK's single most-upvoted reply, and the theme of its third.
  - RTK: "Cool idea. How often have you found it’s been detrimental to The llm?" ([Reddit, 46 pts](https://www.reddit.com/comments/1r2tt7q/_/o4zil9a/))
  - RTK: "There's a strangeness tax with LLMs, and it can be substantial." ([Reddit, 30 pts](https://www.reddit.com/comments/1r2tt7q/_/o4zze0q/))
  - context-mode: "The hooks seem too aggressive." ([HN](https://news.ycombinator.com/item?id=47204480))
- **Does it apply to you?** Yes, and more directly than for RTK.
  - Your rule list includes "No hedging". That removes the words Claude uses to say it is unsure, so a wrong answer arrives sounding as confident as a right one (inference).
  - Claude also reads its own clipped replies back as context in later turns. That is the "strangeness tax" scenario (inference).
  - When Claude runs without extended thinking, some of its reasoning happens in the visible prose. Cutting that prose may cut reasoning (general knowledge, not in the data). `[check: whether this holds for current Claude models with and without thinking]`
- **Do before launch:**
  - Replace "No hedging" with "one short flag when unsure (e.g. `unsure:` / `verify:`), no padding". Grunt keeps the signal and drops the filler.
  - Add a rule that Grunt switches to normal prose for explanations the user explicitly asks for, for security warnings and for multi-step reasoning.
  - Run a small side-by-side (below) and publish where Grunt did worse, not just where it did better.
- **Prepared answer:** "Fair worry. Grunt only changes the explanatory English. Code, commits, PRs and quoted errors stay normal (`[link to skill file section]`). I ran `[fill in: N]` tasks both ways and found `[fill in: result, including where it was worse]`. If it ever drops something you needed, say 'normal mode' and it switches back."

### 2. "75% fewer tokens, 100% accuracy, 3x faster: where's the benchmark?"
- **Seen on comparables:** claim doubts were 20% of Humanizer's replies, 7.8% of context-mode's and 4.7% of RTK's. That is 3 of 5 comparables with three or more such comments.
  - context-mode: "can you confirm the token savings data?" ([HN](https://news.ycombinator.com/item?id=47148209))
  - GSD: "I have yet to see one that proves in any meaningful way they improve anything." ([HN](https://news.ycombinator.com/item?id=47423339))
- **Does it apply to you?** Yes. `PRODUCT.md` says the 75%, 100% and ~3x figures have "no benchmark method or test set behind them, only the paired examples".
  - "Technical accuracy 100%" is a claim nobody can measure with a handful of examples. HN will treat it as proof the numbers are made up.
  - The README also lists "vibes" as a metric next to them, which makes the real-looking numbers harder to take seriously.
- **Do before launch:**
  - Build a small, public eval: 20–50 real Claude Code questions, each answered in normal mode and in Grunt mode.
  - Record output tokens with the same tokenizer, total session tokens, wall time, and a correctness check (a fixed checklist per answer, or tests passing).
  - Publish the script, the median and the spread, not the best case.
  - Delete "100% accuracy". Replace "~3x faster" with a measured end-to-end time, or drop it. Total latency also includes tool calls and input processing (general knowledge).
  - Keep "vibes" as a joke, but put it visibly apart from the measured numbers.
  - Say how the 69 → 19 example was counted: `[fill in: tokenizer / how tokens were counted]`.
- **Prepared answer:** "The numbers come from `[fill in: N]` prompts run both ways with `[fill in: method]`; the script and raw results are in `[fill in: path]`. Median output reduction was `[fill in]`, range `[fill in]`. The 69 → 19 example is the best case, not the average."

### 3. "Output tokens aren't where my tokens go"
- **Seen on comparables:** the main argument in the token-saver threads (RTK, context-mode, GSD). People said context, reads and cache dominate, and that savings were small in practice.
  - RTK: "I don’t have that many normal input and output tokens, but trillions of cache tokens." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o516476/))
  - RTK: "Tried https://github.com/rtk-ai/rtk to compress cli output but some commands started failing and the savings were minimal." ([HN](https://news.ycombinator.com/item?id=47592022))
- **Does it apply to you?** Yes. `PRODUCT.md` frames the saving as "75% less cost on output". The launch claims also say "less token = less cost" with no qualifier.
  - In an agentic Claude Code session, the prose Claude writes to you is a small share of the tokens processed (inference, consistent with the comments above).
  - The skill file itself is loaded into context once active. That is an input cost against the saving: "It pollutes context with too many skill definitions." ([Reddit](https://www.reddit.com/comments/1r9y2ka/_/o6gg5p9/)).
- **Do before launch:**
  - In the eval, measure **whole-session** tokens (input + cache + output) as well as output alone, and report both.
  - Keep the skill file short, and state its size in tokens: `[fill in]`.
  - Rewrite the headline from "75% less cost" to what the data supports, e.g. "replies ~X% shorter; whole sessions ~Y% fewer tokens".
  - Add the second-order benefit if it measures out: shorter replies mean less history carried into later turns.
- **Prepared answer:** "Right, Grunt only shortens Claude's prose. It does nothing about tool output or file reads; pair it with an input-side tool for those. In my runs it cut whole-session tokens by `[fill in]`, mostly because shorter replies also shrink the history later turns carry. If your sessions are dominated by big reads, expect less."

### 4. "Why not just put 'be concise' in CLAUDE.md, or use an existing token saver?"
- **Seen on comparables:** "why not X" was 12.1% of context-mode's replies, 8.5% of GSD's and 7.4% of RTK's. People repeatedly said a plain instruction or their own workflow was enough.
  - RTK: "Been doing this for a long time but in a very simple way: Makefile with proper targets and AGENTS.md explaining how to do what" ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o5300q5/))
  - GSD: "eventually, Plan mode became enough and I prefer to steer Claude Code myself" ([HN](https://news.ycombinator.com/item?id=47418626))
- **Does it apply to you?** Yes. The whole product is instructions in one Markdown file, so the do-nothing alternative is one line in your own CLAUDE.md.
  - Named alternatives from the data: RTK, context-mode, Headroom, distill and `claude-token-efficient` (all listed side by side in the 2026-04-03 r/ClaudeCode list post). `[check: what claude-token-efficient does; if it is also an output-style file, it is your nearest rival]`
  - From general knowledge, not in the data: Claude Code's own output-style setting, and simply asking for brief answers.
- **Do before launch:**
  - Add a "Grunt vs one line in CLAUDE.md" row to the eval. If Grunt does not beat "Be concise." clearly, say so and lead with the joke and the consistency instead.
  - Add a short "how this differs from RTK / context-mode" line: they cut what goes *into* Claude, Grunt cuts what comes *out*, and they stack.
- **Prepared answer:** "You can, and for some people that's enough. In my test, 'be concise' in CLAUDE.md gave `[fill in]` vs Grunt's `[fill in]`. Grunt's rules are more specific and it keeps code and commits normal. RTK and context-mode trim input; Grunt trims output; they work together."

### 5. "Grunt is already a thing"
- **Seen on comparables:** naming complaints came in on RTK and GSD, both close neighbours in this space.
  - RTK: "Extremely poor choice for naming. Rtk is already a thing." ([HN](https://news.ycombinator.com/item?id=47191276))
  - RTK: "The fact that they added a disclaimer as the first part of their readme about another project with the same name says they should probably just change the project name." ([HN](https://news.ycombinator.com/item?id=47194130))
  - GSD: "This pile of Markdown files has the most cringe-inducing name I have seen in weeks." ([HN](https://news.ycombinator.com/item?id=47426551))
- **Does it apply to you?** Yes (general knowledge, not in the data).
  - Grunt is a long-established JavaScript task runner, and `grunt` is its npm package name. Developers, your exact audience, know it.
  - "grunt" is also a common English word, so "grunt claude" will be hard to search. `[check: npm, GitHub and skills-registry name collisions for "grunt"]`
- **Do before launch:** pick a name that is free on npm, GitHub and the skills registry, and searchable. Keep the stone-age theme in the tagline, not in a name that collides with a well-known dev tool. If you keep the name, put a one-line "not the JS task runner" note at the top of the README, but RTK's thread shows that note becomes the complaint.
- **Prepared answer (if kept):** "Yes, not Grunt the task runner. This is a Claude Code skill; the install is `npx skills add orvanbek/grunt`."

### 6. "Does it actually turn on, and does it stay on?"
- **Seen on comparables:** context-mode was hit on activation reliability, and Superpowers users said you have to keep reminding Claude.
  - context-mode: "I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132))
  - Superpowers: "Yeah. Be sure to constantly tell Claude." ([Reddit](https://www.reddit.com/comments/1qgkupf/_/o0dgv54/))
- **Does it apply to you?** Partly, and unverified.
  - Grunt relies on skill triggers ("be brief", "less tokens"), and its description tells Claude to turn on "by itself whenever the user asks for token efficiency".
  - Nothing in `PRODUCT.md` shows it was tested for staying on in long sessions or after compaction. `[check]`
  - "be brief" is a phrase people use for one answer, not for a mode. Auto-activation on it may surprise users (inference).
- **Do before launch:**
  - Test: turn it on, run 30+ turns including tool-heavy work and a `/compact`, and note when it drifts back.
  - Document the result and the fix, e.g. re-run `/grunt`. `[fill in]`
  - Consider dropping "be brief" as a sticky trigger, or making it one-reply-only.
- **Prepared answer:** "`/grunt` is the reliable switch; phrase triggers depend on Claude picking up the skill. In my tests it held for `[fill in]` turns and `[fill in: behaviour after /compact]`."

### 7. "Claude Code only? What about Codex, Gemini CLI, Cursor, OpenCode?"
- **Seen on comparables:** asked on RTK and GSD. Humanizer shipped for Claude Code *and* Codex, and context-mode expanded to 11 agents after launch (case files).
  - RTK: "How would this work on other agents? Gemini for example eats tokens like crazy." ([HN](https://news.ycombinator.com/item?id=47195139))
  - GSD: "Its cc only from what I know but there are some forks." ([Reddit](https://www.reddit.com/comments/1qf6vcc/_/o039v07/))
- **Does it apply to you?** Yes. `PRODUCT.md` lists Claude Code as the only dependency.
- **Do before launch:** a skill that is pure instructions is the cheapest thing in the world to port. Ship an `AGENTS.md`-style snippet and a note for Codex, Gemini CLI and Cursor rules on day one, even if Claude Code stays the main target. `[check: which of these load SKILL.md natively]`
- **Prepared answer:** "The rules are plain text, so they work anywhere you can add instructions; `[fill in: path]` has copy-paste versions for Codex, Gemini CLI and Cursor."

### 8. "It's just a prompt, and it's not even a new idea"
- **Seen on comparables:** GSD and planning-with-files were called prompt wrappers or old ideas.
  - GSD: "This is essentially a prompt wrapper, pre-written instructions as slash commands." ([Reddit](https://www.reddit.com/comments/1qf6u3f/_/o033wu6/))
  - planning-with-files: "Using .md as persistent memory is something that people have been doing since the inception of claude code." ([Reddit, 74 pts](https://www.reddit.com/comments/1q8fera/_/nyn5xp2/))
- **Does it apply to you?** Yes. It is one Markdown file, and `PRODUCT.md` says the idea "comes from a widely shared observation".
- **Do before launch:**
  - Credit the observation and whoever made it popular, with a link, at the top of the README. `[fill in: source]`
  - Humanizer's case shows that crediting a public source openly *helped*. Its one-sentence origin (built from Wikipedia's list of signs of AI writing) was the pitch.
- **Prepared answer:** "Yes, it's a prompt, and the idea isn't mine: `[fill in: source]` showed it works. Grunt packages it with rules that keep code, commits and errors intact, a test set, and a one-line install."

## Also likely to come up
1. "Readable for my team? Half our devs aren't native English speakers." Broken English is harder for them, and the comparables were hit on readability: "Your post however is close to unreadable. Fix your formatting." ([RTK](https://www.reddit.com/comments/1r2tt7q/_/o4zgvz9/))
2. "The README is written in grunt-speak, so I can't tell what it does": "rather than just “magic token usage reduction”" ([RTK](https://www.reddit.com/comments/1r2tt7q/_/o518tia/)). Write the install, rules and numbers section in plain English.
3. "Does switching it on mid-session break the prompt cache?" ([context-mode drew exactly this](https://news.ycombinator.com/item?id=47200169)) `[check]`
4. "How does it decide when to turn itself on? I said 'be brief' once and now everything is grunted."
5. "I'm on Max, so I don't pay per token. Does this help my usage limit at all?" Answer with session-level numbers, not dollars.
6. Wish: "Add levels: lite / full / ultra." A knob between terse and normal.
7. Wish: "Make it the default for subagents and tool-heavy runs only, normal prose when I'm talking to it."
8. Wish: "Show me how many tokens it saved this session." Users posted RTK's `rtk gain` stats unprompted, which is the precedent ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o6gxfhq/)).
9. Wrong result someone will post: a Grunt answer that dropped a caveat ("works on Postgres ≥ X", "this deletes data") and was confidently wrong. Your no-hedging rule makes this the likely screenshot.
10. "This is a joke repo; wait two weeks and nobody will use it." Hype fatigue in a month full of Claude Code add-ons.
11. "Every one of these skills just burns more tokens." The premise objection against the category: GSD "absolutely tore through tokens" ([HN](https://news.ycombinator.com/item?id=47418128)).
12. "Reads AI-written." If the launch post or replies are generated, HN will say so. Write them yourself, in normal English.
13. "Who's behind this?" One anonymous-looking personal handle. Say who you are in the first comment.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill / "trying it now" | RTK: "I installed this earlier today and have been using it throughout my working day" ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o6bp4ng/)) | Yes |
| It cuts my usage, in my own hands | RTK: "I just started using it and its definitely help keep my usage a bit lower than normal." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o6gxfhq/)); context-mode: "It’s made a sizable reduction in my token use." ([HN](https://news.ycombinator.com/item?id=47197578)) | Partly: only if real sessions show it |
| Simple, obvious idea | GSD: "it is so simple to understand too" ([Reddit](https://www.reddit.com/comments/1qf6vcc/_/o04l6wb/)) | Yes |
| A skill that fixes a known LLM habit | Humanizer: "a skill that helps avoid some of the common LLM “tells”" ([HN](https://news.ycombinator.com/item?id=47134882)) | Yes: padding and pleasantries |
| One-line install, nothing to run | Humanizer's case lists single SKILL.md, `npx skills` and plugin marketplace as why trying it "costs almost nothing" | Yes |
| Free and open source | All comparables MIT/Apache and free; no price complaints aimed at them as products | Yes (MIT) |
| The maker's personality | GSD: "I’m checking it out just because he came in swinging." ([Reddit](https://www.reddit.com/comments/1q4yi2u/_/nxwx0rp/)) | Yes, if you write the post yourself |
| Defenders' answer to "is it dumber?": "I don't need the fluff; code stays normal" | Inferred from your product (code, commits and errors kept normal) | Yes |
| The joke itself: reposts of the before/after | Inferred from your product; Humanizer's one-image, one-sentence X post shows the format travels | Yes |
| "Finally, no more 'I'd be happy to help'" | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - Humanizer (single skill, solo): X first and caught fire on X the same day, ignited by the maker. One post explained the origin in a sentence: 924,016 views, 5,528 likes. It then spread through "must-install skills" lists and Reddit.
  - RTK: GitHub first, then the r/ClaudeAI post "I saved 10M tokens (89%) on my Claude Code sessions with a CLI proxy" (697 pts, 144 replies). Its HN post got only 18 points.
  - context-mode (solo): a Show HN on 02-25, "Show HN: Context Mode – 315 KB of MCP output becomes 5.4 KB in Claude Code" (84 pts). Three days later, an architecture write-up, "MCP server that reduces Claude Code context consumption by 98%" (570 pts, 107 comments). The maker answered "does it call an LLM / does it break the cache" in-thread.
  - GSD (solo): Reddit first ("I've Massively Improved GSD", 345 pts), HN later (473 pts), then YouTube and X influencers.
- **Recommended order:**
  1. **If you already have an audience on X:** post there first with one before/after image (the React or auth example) and one sentence of origin, crediting the observation. That is Humanizer's playbook, and Grunt is the most repostable thing in this review.
  2. **Otherwise:** start on r/ClaudeCode or r/ClaudeAI with a measured, first-person post in RTK's style. Lead with your session numbers and the eval link; put the joke second. Expect objections 1–4 there.
  3. **HN only after the eval exists**, as a Show HN that leads with the measurement. context-mode shows HN rewards a number plus a mechanism and punishes an unsupported one. Without the eval, skip HN.
  4. One post per community. Answer in the thread yourself, in normal English.
- **First post title options** (modelled on what carried the comparables; fill in measured numbers):
  - "I made Claude Code talk like a caveman. Replies [X]% shorter, sessions [Y]% fewer tokens (benchmark inside)"
  - "Show HN: [name] – a Claude Code skill that cuts reply tokens [X]% without touching code blocks"
  - X: before/after image + "Same fix, [X]% fewer words. One line to install. Idea from [credit]."
- **First comment:** who you are; where the idea came from (credit); what it does *not* do (input/tool output); the eval method and median, including where Grunt did worse; how to turn it off.

Follow-ups I can do: draft the Reddit post and the Show HN, or design the eval set.

## Pre-launch checklist
The product gaps, biggest first, with how to close each:
1. **No measurement behind 75% / 100% / 3x.** Build and publish a 20–50 prompt eval (normal vs Grunt vs "be concise" in CLAUDE.md). Report output tokens, whole-session tokens, time and correctness. Drop "100% accuracy"; measure or drop "3x".
2. **"No hedging" removes uncertainty signals.** Replace it with a one-word uncertainty flag. Add switch-to-prose rules for warnings, destructive operations and explicit "explain" requests.
3. **Cost claim overreaches.** Reword to "replies X% shorter / sessions Y% fewer tokens". Say plainly that Grunt does not touch input or tool output and stacks with RTK or context-mode. State the skill file's own token size.
4. **Trigger and persistence untested.** Test 30+ turns, tool-heavy work and `/compact`. Document it. Reconsider "be brief" as a sticky trigger.
5. **Claude Code only.** Ship copy-paste versions for Codex, Gemini CLI and Cursor rules.
6. **Name collides with Grunt (JS task runner)** and is unsearchable. Rename, or check collisions and accept the cost knowingly.
7. **Credit** the observation Grunt is built on, with a link, at the top of the README.
8. **README in plain English** for install, rules, limits and numbers; keep the grunt voice for the examples and tagline.
9. **Add an intensity knob** (lite / full) and, if cheap, a "tokens saved this session" readout.
10. **Demo and install tested end to end on a clean machine:** `npx skills add orvanbek/grunt` and both plugin-marketplace commands, then `/grunt`, then "normal mode". `[check: both install paths work on launch day]`
11. **Write the launch post and replies yourself**, say who you are, and post once per community.
