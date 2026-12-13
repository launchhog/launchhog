# Launch review: Grunt (Claude Code skill for stone-age, low-token replies)

## In one paragraph
Grunt is one Markdown skill file that makes Claude Code answer in clipped "stone-age" English, so it spends fewer output tokens on prose. It is aimed at Claude Code users who find the default replies padded and want to stretch their usage. Yes, there is a real market, but it is not exactly the one the pitch names. Wanting to "spend fewer Claude tokens" is one of the clearest demands in the 2026 data: RTK, Context Mode and a run of "token-saving tools" list threads all broke out on it. Grunt is the right shape for how this category spreads (one file, `npx skills add`, plugin marketplace, a funny before/after) and has nothing to install or trust. The weak point is the headline claim. "75% fewer tokens = 75% less cost", "100% accuracy" and "~3x faster" have no measurement behind them. Output prose is a small slice of what a Claude Code session costs, and the comparables' top replies were all some form of "does this make the model worse?" and "show me the real numbers". Expect warmth and laughs on X and in r/ClaudeAI. On Hacker News or r/ClaudeCode, expect the first replies to question the savings and the quality cost, not the joke. The product gaps to close before launch are about proof, not code: a measured before/after on real tasks, an honest cost framing, and evidence that the answers don't get worse.

## What I read
- **Your project:** `PRODUCT.md` (the only file. No skill file, README or repo was available, so every product fact below comes from that doc).
- **Comparable breakouts (5):**
  - RTK (rtk, token saving for Claude Code: closest on the pitch; 230 comments)
  - Context Mode (context-mode, a free local Claude Code plugin that cuts context use 98%: closest on the "big % saved" headline and the HN route; 156 comments)
  - Humanizer (humanizer, a single SKILL.md that changes how Claude writes, by a solo maker, same install paths: closest on form; 14 comments, mostly X)
  - Superpowers (superpowers) and Get Shit Done (get-shit-done), Markdown-only Claude Code skill and prompt packs that drew the "it's just a pile of Markdown" and "burns tokens" lines (123 and 532 comments)

  The `checklist` scanned 922 HN and Reddit replies. On top of that I read about 150 comments in full, plus cross-dataset grep passes on verbosity, output tokens, "token-efficient" tools and "caveman/grunt".
- **Data limits that matter here:**
  - No comparable is a pure "change the reply style to save output tokens" skill. The closest prior idea (the "talk like a caveman" observation the doc mentions) has no case file or comments in the dataset. Objections about output-only savings are inferred from input-side token tools (RTK, Context Mode), and labelled as inference.
  - RTK, Superpowers and Get Shit Done have no teardown (no "why it took off" text). Their launch routes come from their posts only.
  - All comparables succeeded. Their comments run January to April 2026. `PRODUCT.md` names 2026-04-04 as launch day. If launch is now later, model and pricing expectations will have moved.

## The product itself
- **Who it is for, and what they do today:** Claude Code users (individual developers on a Pro/Max plan or the API) who want shorter answers and fewer tokens used. What they do today:
  - put "be concise" in CLAUDE.md or AGENTS.md;
  - live with the default style;
  - install input-side savers (RTK, Context Mode, Headroom);
  - use Claude Code's own output-style settings (from general knowledge, not in the data).
- **Is the need real? Mixed, with a strong demand underneath.** The general wish to "spend fewer Claude tokens" is strong. Threads list tools because people are "frustrated with Claude usage limits" ("Seeing a lot of people frustrated with Claude usage limits lately", [Reddit](https://www.reddit.com/comments/1sbfpee/)). Users posted their own savings: "It’s made a sizable reduction in my token use." ([HN](https://news.ycombinator.com/item?id=47197578)). A rough regex count across RTK, Context Mode and Humanizer on HN and Reddit found 10 "I use it / need this / game changer" replies against 6 "why would / just use / I already do". Those are leads, not a poll. The weaker half is the specific mechanism: compressing Claude's *output prose*. Commenters pointed out that cost is dominated by other tokens and often isn't per-token at all: "I don’t have that many normal input and output tokens, but trillions of cache tokens." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o516476/)). And: "Most users who use Claude Code are paying a fixed monthly fee." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o50uyy5/)). So the pain is real, but whether this fix touches the expensive part is the open question.
- **Already out there:**
  - **"Be concise" in CLAUDE.md or AGENTS.md** (the do-nothing option). It costs nothing and people already do it ("Makefile with proper targets and AGENTS.md", [Reddit](https://www.reddit.com/comments/1r2tt7q/_/o5300q5/)). Grunt is ahead on a tested rule set, worked examples and an on/off switch. It is behind on being "one more thing to install for what one line in CLAUDE.md does".
  - **RTK, Context Mode, Headroom.** They cut *input* tokens (tool and terminal output), which is the bigger part of a session. Grunt is ahead on zero code, zero runtime, nothing that can break a command. It is behind on size of real savings and on in-tool proof (RTK has `rtk gain`; Context Mode posts its numbers).
  - **claude-token-efficient** (a token-saving CLAUDE.md repo named in a [Reddit list](https://www.reddit.com/comments/1sbfpee/)). This is the most direct rival in the data. Compare it yourself before launch: `[check: what it does and how Grunt differs]`.
  - **Claude Code's own output styles, and Anthropic tuning verbosity itself** (general knowledge, not in the data). A commenter already noted that "Anthropic has a very strong financial incentive to make their own tool token efficient." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o4ztm3c/))
- **What got comparables picked up:**
  - *Humanizer*: built on a public, accepted list (Wikipedia's "Signs of AI writing"), explained in one sentence, a maker post on X with 920K views on day 0, then `npx skills` and plugin marketplace installs.
    - You: **partly**. Same install paths and same one-sentence idea. But you build on an informal "widely shared observation" and don't credit it by name.
  - *Context Mode*: "quantify a pain point everyone hits into a set of before-and-after numbers", posted on HN in two rounds, maker answering "does it call an LLM / does it break the cache" in the thread.
    - You: **partly**. You have before/after examples (69 → 19 tokens), but no measurement across real sessions.
  - *RTK*: a Reddit post with the maker's own measured totals ("10.2M tokens saved (89.2%)"), then users posting their own `rtk gain` output.
    - You: **missing**. There is no measured total and no way for users to see their own savings.
- **What would stop a willing user:**
  - **Trust in quality.** "Will my answers get worse?" is unanswered in the doc.
  - **Doubt that it saves money.** This applies most to flat-plan users, where the case has to be "more work before you hit the limit", not "less cost".
  - **Readability.** Clipped fragments may be harder to read for non-native English readers and teammates. This is inferred: no comparable is a style change.
  - **Surprise activation.** The skill turns itself on for "be brief" and "whenever the user asks for token efficiency".

  Install friction is near zero: Claude Code plus `npx`, no keys.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No measurement behind 75% / 100% / ~3x (obj. 3) | `PRODUCT.md`, "Claims and numbers": "shows no benchmark method or test set behind them, only the paired examples". Context Mode was asked "can you confirm the token savings data?" | Hurts (it is the headline) | Run normal vs Grunt on a fixed set of real Claude Code tasks, `[fill in: number of tasks, model]`. Publish output tokens, total session tokens and task pass/fail, with the script, in the README. 1–3 days |
| ★ Cost claim counts output prose only (obj. 2) | "75% fewer tokens = 75% less cost on output". Input, cache and thinking tokens are untouched by design (doc, "How it works"). Commenters on RTK pointed at cache tokens and flat plans | Blocks adoption with sceptical readers | Replace with a real-session breakdown: "Grunt cut visible reply tokens by `[fill in]`%, which was `[fill in]`% of the whole session". For plan users, add a line on usage limits. Hours, after the eval |
| ★ No evidence it doesn't hurt answers (obj. 1) | "100% technical accuracy" is asserted, not tested. RTK's top reply was "How often have you found it’s been detrimental to The llm?" | Hurts | Add a quality check to the same eval (tests pass, reviewer rating). Say plainly when to switch it off (`[fill in: cases you found it worse]`). Add a lighter level if the eval shows losses. 1 day |
| Auto-activation on "be brief" / "token efficiency" (obj. 7) | Feature 4: "The skill description also tells Claude to turn it on by itself whenever the user asks for token efficiency" | Hurts (surprise, especially in shared repos) | Make it opt-in only (`/grunt`, "grunt mode"), or document this loudly. Minutes |
| Claude Code only (obj. 6) | Doc: "Dependencies: Claude Code (Anthropic)". Context Mode was asked for Codex and OpenCode and later expanded to 11 agents | Hurts reach | Ship the same rules as an `AGENTS.md` snippet and a Cursor rules file, `[check: which agents load SKILL.md natively]`. Hours |
| Name and credit (obj. 5, also-likely list) | "Grunt" is also a long-standing JavaScript task runner (general knowledge). RTK was hit with "Rtk is already a thing". The idea comes from "a widely shared observation" that the doc doesn't credit by name | Cosmetic, but cheap to fix | Credit the original observation by name and link in the README's first screen. Consider a searchable repo or skill name, e.g. `grunt-mode`. 30 minutes |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "Doesn't this make Claude dumber? There's a strangeness tax."
- **How likely:** Very likely. It was the top reply on RTK, and Context Mode drew it too. Grunt is fully exposed because it changes how the model itself writes, not just what it reads.
- **Seen on comparables (2 of 5):**
  - RTK: "Cool idea. How often have you found it’s been detrimental to The llm?" ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o4zil9a/), 46 pts, the top reply)
  - RTK: "There's a strangeness tax with LLMs, and it can be substantial." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o4zze0q/), 30 pts)
  - Context Mode: "The benchmarks assume the model always writes the right summarization code, which in practice it doesn't." ([HN](https://news.ycombinator.com/item?id=47204480))
- **Does it apply to you?** Yes. "Technical accuracy 100%" is a headline figure with no test behind it (`PRODUCT.md`, "Claims and numbers"). An inference from general knowledge, not in the data: commenters will also argue that the visible reply is where a non-thinking model "works things out", so cutting it may cost correctness on harder tasks.
- **Do before launch:** Run the quality half of the eval (gap 3) and publish where it held and where it didn't.
- **Prepared answer:** "Fair worry. Grunt only changes the explanatory English. Code, error messages, commits and PR text stay in normal style. On `[fill in: N tasks]` with `[fill in: model]`, tasks passed `[fill in]` vs `[fill in]` without it (script in the repo). Where it hurt: `[fill in]`. If you're debugging something subtle, say 'normal mode'."

### 2. "75% fewer output tokens isn't 75% less cost. Output prose is a rounding error, and I'm on a flat plan anyway."
- **How likely:** Very likely. It came up three times across RTK and Get Shit Done. Grunt's cost line is exposed word for word.
- **Seen on comparables (2 of 5):**
  - RTK: "I don’t have that many normal input and output tokens, but trillions of cache tokens." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o516476/))
  - RTK: "Most users who use Claude Code are paying a fixed monthly fee." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o50uyy5/))
  - Get Shit Done: "GitHub charges per-request, not per-token, so a verbose output and short output will be the same cost" ([HN](https://news.ycombinator.com/item?id=47422727))
- **Does it apply to you?** Yes. "75% fewer tokens = 75% less cost on output" (`PRODUCT.md`). By the doc's own account, the savings come "only from Claude writing shorter output". Input, cache and tool tokens are not touched.
- **Do before launch:** Drop "75% less cost" from the headline. Show one real session's full token breakdown with and without Grunt. For plan users, frame it as "more work before the limit" only if your numbers show that.
- **Prepared answer:** "Right, it only cuts reply prose, not input or cache. In my sessions that was `[fill in]`% of total tokens, so the real saving was `[fill in]`%. The bigger win for me is shorter replies to read. For input-side savings, use RTK or Context Mode alongside it."

### 3. "Where do 75%, 100% and 3x come from? One example isn't a benchmark."
- **How likely:** Very likely. Doubt about the claims appeared on 3 of 5 comparables (20% of Humanizer's replies, 7.8% of Context Mode's), and Grunt's numbers have no method at all.
- **Seen on comparables (3 of 5):**
  - Context Mode: "can you confirm the token savings data?" ([HN](https://news.ycombinator.com/item?id=47148209))
  - Get Shit Done: "I have yet to see one that proves in any meaningful way they improve anything." ([HN](https://news.ycombinator.com/item?id=47423339))
- **Does it apply to you?** Yes. The doc says it "shows no benchmark method or test set behind them, only the paired examples". The "~3x speed" figure and the "vibes" joke metric sit in the same chart, which invites people to read the whole chart as a joke.
- **Do before launch:** Publish the eval (gap 1). Either remove "~3x faster" or measure wall-clock time. Keep the joke metric visibly separate from the real ones.
- **Prepared answer:** "The 69→19 example is illustrative. The measured numbers are `[fill in]` on `[fill in: task set]`, and the script is in `[fill in: path]` so you can rerun it on your own sessions."

### 4. "Why not just write 'be concise' in CLAUDE.md, or use the built-in output style?"
- **How likely:** Likely. "Why not X" appeared on 4 of 5 comparables (6.3% of replies on average). The do-nothing option fits Grunt unusually well, since it is itself one instruction file.
- **Seen on comparables (4 of 5):**
  - RTK: "Been doing this for a long time but in a very simple way: Makefile with proper targets and AGENTS.md explaining how to do what" ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o5300q5/))
  - Get Shit Done: "eventually, Plan mode became enough and I prefer to steer Claude Code myself" ([HN](https://news.ycombinator.com/item?id=47418626))
- **Does it apply to you?** Yes. "The whole product is one skill file" with no code (`PRODUCT.md`, "How it works").
- **Alternatives to name:**
  - "be concise" in CLAUDE.md or AGENTS.md
  - claude-token-efficient (in the data)
  - Claude Code output styles (general knowledge, not in the data)
- **Do before launch:** Add a three-row comparison to the README: plain "be concise", Grunt, and normal, on the same prompt, with token counts.
- **Prepared answer:** "You can, and for some people that's enough. Grunt is the tested version: specific rules (articles, filler, hedging), worked examples so the model doesn't drift back, code and commits kept normal, and an on/off switch. In my runs a plain 'be concise' got `[fill in]` tokens vs Grunt's `[fill in]`."

### 5. "A Markdown file with a joke name, and the README is unreadable on purpose."
- **How likely:** Likely. Get Shit Done drew the name jab, and RTK's fourth-highest reply was about readability. Grunt is exposed twice: the README is written in broken English, and the name is a common word.
- **Seen on comparables (2 of 5):**
  - Get Shit Done: "This pile of Markdown files has the most cringe-inducing name I have seen in weeks." ([HN](https://news.ycombinator.com/item?id=47426551))
  - RTK: "The idea seems interesting. Your post however is close to unreadable. Fix your formatting." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o4zgvz9/), 26 pts)
- **Does it apply to you?** Partly. The doc says "the README itself is written in the same broken stone-age English" (`PRODUCT.md`, "What it is").
- **Do before launch:**
  - Keep the joke in the tagline and the examples, but write the install, the claims and the "how it works" section in plain English.
  - Write the launch post yourself, in normal English.
  - Credit the original observation in the first screen.
- **Prepared answer:** "The voice is the bit, but the README's facts section is plain English. The idea comes from `[fill in: original source]`. I packaged and tested it."

### 6. "Claude Code only? Does it work in Codex, OpenCode or Cursor?"
- **How likely:** Possible. Platform questions appeared on 3 of 5 comparables (2.6% of replies). Grunt names only Claude Code.
- **Seen on comparables:**
  - Context Mode: "nice, I'd love to se it for codex and opencode" ([HN](https://news.ycombinator.com/item?id=47148353))
  - Context Mode: "Does context mode only work with MCPs? Or does it work with bash/git/npm commands as well?" ([HN](https://news.ycombinator.com/item?id=47200893))
- **Does it apply to you?** Yes. The doc lists "Dependencies: Claude Code (Anthropic)".
- **Do before launch:** Ship an AGENTS.md / Cursor rules variant (gap 5).
- **Prepared answer:** "Built for Claude Code. The rules are plain Markdown, so `[fill in: which agents you have tested]` work by pasting them into AGENTS.md."

### 7. "It turned itself on when I said 'be brief', and now my explanations are fragments."
- **How likely:** Possible. Context Mode drew a reply about unreliable triggering. Grunt's auto-trigger is broad.
- **Seen on comparables:**
  - Context Mode: "Interesting approach, I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132))
  - Token-tool users on reliability: "neither of them is that reliable" ([Reddit](https://www.reddit.com/comments/1rvj76i/))
- **Does it apply to you?** Yes. Triggers include "be brief", "less tokens", and turning on "by itself whenever the user asks for token efficiency" (Feature 4).
- **Do before launch:** Make it opt-in, and say in the README how long it stays on (`[check: does the mode persist across sessions or after /clear?]`).
- **Prepared answer:** "It only turns on for `[fill in: final trigger list]`. 'normal mode' switches it off immediately."

### 8. "Anthropic will just ship a terse mode. No moat."
- **How likely:** Possible. 2 of 5 comparables drew it. Grunt is exposed because it has no code to defend.
- **Seen on comparables:**
  - RTK: "Anthropic has a very strong financial incentive to make their own tool token efficient." ([Reddit](https://www.reddit.com/comments/1r2tt7q/_/o4ztm3c/))
  - Context Mode: "I see some of these AI companies adopting some of these ideas sooner or later." ([HN](https://news.ycombinator.com/item?id=47198888))
- **Does it apply to you?** Yes. It is a free, MIT-licensed instruction file.
- **Do before launch:** Nothing to change.
- **Prepared answer:** "Great if they do. It's MIT and free; it exists because the default today is chatty."

## Also likely to come up
1. "How does a skill even get loaded: does it sit in context every turn and eat the tokens it saves? Does it break the prompt cache?" (Context Mode was asked "Does your technique break the cache?", [HN](https://news.ycombinator.com/item?id=47200169). `[check: skill file size in tokens]`.)
2. "Why stone-age English and not just a terse, standard style? Models handle normal compressed English better than a made-up dialect." (This is the RTK "TOON" argument applied to the dialect choice.)
3. "Does it shorten thinking tokens too, or only the visible reply?" (from general knowledge, not in the data. The doc says compression applies to prose only.)
4. "Why would I want this? I *read* those explanations. Saving 50 tokens a reply is pointless." (premise. Value/taste lines appeared on 2 of 5 comparables.)
5. "Overkill / wasteful the other way: you're optimising pennies while the agent burns millions on tool output." (Get Shit Done: "burn 10x more tokens", [HN](https://news.ycombinator.com/item?id=47418626).)
6. "Can I set the level: a lite mode that only drops pleasantries, and a full grunt?" plus "Codex/AGENTS.md version" plus "a token counter like `rtk gain`" (the three most likely wishes).
7. "I tried it and it still writes full paragraphs after a few turns / it grunted inside my code comments." (a day-one breakage someone will post. The doc doesn't say whether code *comments* count as code: `[check]`.)
8. "Your 69 → 19 example drops the explanation of *why* `useMemo` helps; a junior learns nothing." (showcase inspected. Humanizer's own example was picked apart: "In the example it seemed like it hallucinated what the updates were.", [HN](https://news.ycombinator.com/item?id=46721660).)
9. "Grunt is already a JavaScript task runner, and 'caveman Claude' was a meme before this." (name and "nothing new". General knowledge for the task runner.)
10. "Is the joke going to wear off after a day? I don't want my teammates reading this in PR threads." (taste. PR descriptions stay normal per the doc, but review comments in chat don't.)
11. "Does this work for non-English replies?" `[check: untested per the doc]`.
12. "How is this different from claude-token-efficient?" (named in a [Reddit list](https://www.reddit.com/comments/1sbfpee/).)

## What people will praise: from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The idea: saving Claude tokens / usage limits | "Seeing a lot of people frustrated with Claude usage limits lately" ([Reddit](https://www.reddit.com/comments/1sbfpee/)) | Yes |
| Plain goodwill and "trying it now" | "I'm so glad I found this Claude Code skill." (Humanizer, [X](https://x.com/aiedge_/status/2026137536943489175)) | Yes |
| Works when tried, with people posting their own result | "Reducing the entire output from 199 tests into a single line" (RTK, [Reddit](https://www.reddit.com/comments/1r2tt7q/_/o6bp4ng/)) | Partly: users can post before/after replies, but there's no built-in counter |
| Quick to get going: one line, a single skill file | Humanizer's spread rode `npx skills` and the plugin marketplace (case file) | Yes: `npx skills add orvanbek/grunt` |
| Free and open | Comparables' happy-user replies centre on free local tools: "It’s made a sizable reduction in my token use." ([HN](https://news.ycombinator.com/item?id=47197578)) | Yes (MIT) |
| The humour: "every code review becomes comedy" | inferred from your product (no comparable had a comic voice) | Yes |
| One feature singled out: code, commits and errors stay normal | inferred from your product | Yes |
| The stance: no code runs, no server, no telemetry | inferred from your product | Yes |
| The defenders' answer to objection 4: "it's the tested version of 'be concise'" | "Game changer" style replies on RTK ([Reddit](https://www.reddit.com/comments/1rjkf9r/_/o8ecks3/)) answer the same "I could do this myself" line | Partly: only once you publish the comparison |

## Launch route
- **How the closest comparables spread:**
  - **Humanizer:** X first, and ignited on X the same day through the maker's own post (920K views, 5,528 likes, per its case file). It then grew a long tail through "must-install skills" lists and the `npx skills` / plugin marketplace.
  - **Context Mode:** HN first, ignited on HN in 3 days by the maker. It started as a Show HN (84 points), then an architecture write-up titled "MCP server that reduces Claude Code context consumption by 98%" ([HN](https://news.ycombinator.com/item?id=47193064), 570 points, 107 comments), with the maker answering "does it break the cache" in the thread.
  - **RTK:** GitHub first. The post that carried it was r/ClaudeAI, "I saved 10M tokens (89%) on my Claude Code sessions with a CLI proxy" ([Reddit](https://www.reddit.com/comments/1r2tt7q/), 697 pts, 144 replies). Then X reposts, one with 313K views.
- **Recommended order for Grunt:**
  - If you already have an audience on X, start there, like Humanizer: a before/after screenshot of the same question is your demo, and X rewards the joke.
  - Otherwise, start on r/ClaudeAI or r/ClaudeCode with *measured* numbers, the way RTK did.
  - Go to HN only once the eval is published. HN leads with proof and the premise, and objections 1–3 will be the whole thread without it.
  - Post once per community, and write the post and your replies yourself in plain English.
- **First post, title options modelled on what worked:**
  - "I made Claude Code talk like a caveman: `[fill in: measured]`% fewer reply tokens across `[fill in]` real tasks" (Reddit, RTK style)
  - "Grunt: one Markdown file that makes Claude Code stop saying 'I'd be happy to help'" (X, Humanizer style, one sentence)
  - "Show HN: Grunt – a Claude Code skill that cuts reply tokens; here's what it costs in accuracy" (HN, Context Mode's "number in the title")
- **First comment:** where the idea came from (credit it), exactly what it does and doesn't touch (output prose only, not input or cache), the measured numbers and how to rerun them, and how to turn it off.

Follow-ups I can do: draft the three posts, or design the before/after eval.

## Pre-launch checklist
1. ★ Run a small eval on real Claude Code tasks: Grunt vs normal vs plain "be concise". Record reply tokens, total session tokens and pass/fail. Publish it with the script (gaps 1 and 3).
2. ★ Replace "75% less cost" with the share of the *whole session* saved. Say plainly that input, cache and thinking tokens are untouched (gap 2).
3. ★ Add a "when to turn it off" line and, if the eval shows losses, a lighter level.
4. Make activation opt-in, or loudly document the "be brief" / "token efficiency" auto-trigger. State whether the mode persists across sessions (`[check]`).
5. Credit the original "talk like a caveman" observation by name and link, in the README's first screen.
6. Write the facts section of the README (install, claims, how it works, limits) in plain English, and keep the grunt voice in the examples.
7. Check the name: "Grunt" collides with the Grunt JavaScript task runner. Consider a searchable repo or skill name.
8. Measure and state the skill file's own token cost when loaded, and answer "does it break caching" `[check]`.
9. Ship an AGENTS.md / Cursor rules variant, or say plainly it's Claude Code only.
10. On a clean machine, test both install paths end to end (`npx skills add orvanbek/grunt`; `claude plugin marketplace add orvanbek/grunt` + `claude plugin install grunt@grunt`), plus `/grunt` and "normal mode".
11. Remove "~3x faster" unless you measure it, and keep the "vibes" metric visibly separate from the real numbers.
