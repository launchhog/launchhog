# Launch review: Grunt

## In one paragraph
Grunt is a single Claude Code skill file that makes Claude reply in clipped "stone-age" English (no articles, filler, pleasantries or hedging) while keeping code, commits, PRs and error messages normal. It is for Claude Code users who find default replies padded and want lower output-token spend. **Is there a real market?** Yes, but it is narrower than the pitch suggests. The annoyance with padded answers is widespread and real. The joke gets it attention. The install cost is near zero, so plenty of people will try it. What is weaker is the money story. Output prose is a small share of a typical agentic Claude Code bill, which is mostly input/context tokens, tool calls and (where enabled) thinking. So "75% less cost" will be read as an overclaim by the people most likely to comment. **Fit:** strong for "I want terse answers and I like the bit". Weak for "I want to cut my Claude bill". **What will land:** the before/after table, the one-line install and the humour. **What gets attacked first:** the unbenchmarked 75% / 100% / 3x numbers, whether "output tokens" matter much to total cost, and whether dropping hedges and words hurts answer quality. The biggest product gaps are measurement, a quality guardrail and a non-joke mode. All three can be closed before launch with a few days of work.

## What I read
- **Your project:** `PRODUCT.md` only. It covers the product description, features, how it works, install, pricing, launch claims, stated limitations and launch assets. There is no code, skill file, README text or benchmark data in the folder, so I am judging the product as described, not as written.
- **Comparable products you know of, and the limits of your knowledge:** Comparables are other Claude Code skills, output styles and "be concise" system prompts. Claude Code ships its own output-style mechanism, and many users already put "be terse, no preamble" in `CLAUDE.md`. The "talk like a caveman to save tokens" prompt circulated widely as a meme. I also recall at least one open-source Claude Code skill built on this same caveman/telegraphic idea that got a lot of attention in spring 2026. The criticisms below follow the pattern that drew: total-cost skepticism, missing benchmarks, and "brevity hurts reasoning". I had no web access and no comment dataset. Nothing here is a real quote, and my recall of specific threads may be incomplete. Note too that the doc gives launch day as 2026-04-04, which is before today's date (2026-12-11). If that date is stale, update it. If a near-identical skill is already public, the "why not just use X?" objection gets much sharper (see #2).

## The product itself
- **Who it is for, and what they do today:** These are Claude Code users who want short, dense answers and lower spend. Today they write "be concise / no preamble" in `CLAUDE.md` or the prompt, pick a built-in or custom output style, or put up with the padding and skim.
- **Is the need real?** **Mixed, leaning Strong on the annoyance and Weak on the cost.** Annoyance at "Sure! I'd be happy to help…" padding is common and easy to recognise, which is why the before/after example works. The cost need is shakier. In agentic coding, most tokens are input: file reads, tool results, conversation history and the system prompt. Explanatory prose is a minority of output, and output in turn is a minority of total tokens in long sessions. So a 75% cut to *prose* becomes a much smaller cut to the *bill*. The speed benefit is real but modest for the same reason, since most wall-clock time goes to tool calls and file reads. The strongest real need is readability and focus: less to read per turn.
- **Already out there:**
  - **`CLAUDE.md` line ("be terse, no filler, no hedging"):** ahead on zero install and no joke voice. Behind on consistency and on having a curated rule set with examples.
  - **Claude Code output styles (built-in or custom):** ahead on being first-party, persistent per project and documented. Behind on not shipping a ready-made aggressive-compression style or the comic packaging.
  - **The viral "talk like a caveman" prompt and copycat skills:** ahead on prior awareness. If one is already public, it may also be ahead on stars, levels or benchmarks. Grunt has to show what it does better: sharper boundaries (code, commits and errors stay normal), measurement, or a serious mode.
  - **Doing nothing and skimming:** ahead on no risk to answer quality. Behind on reading time.
- **What gets products like this picked up:**
  - Instantly legible before/after demo — **have** (69 → 19 tokens table).
  - Humour and shareability — **have**. It is the main distribution engine.
  - One-line install, no key — **have** (`npx skills add`, plugin marketplace).
  - Credible numbers that survive scrutiny — **missing** (no method, no test set).
  - Proof that quality does not drop — **missing**.
  - A version people can use at work without the joke — **missing**.
  - Clear differentiation from a one-line `CLAUDE.md` — **partly** (the boundaries for code, commits and errors are a real asset but are not framed as the differentiator).
- **What would stop a willing user:** the comic voice in a work or team setting (shared transcripts, screen-shares, juniors reading it), and not wanting a jokey dependency. A real worry that terser answers mean worse or overconfident answers. Auto-activation on phrases like "be brief", which could switch on the full grunt voice when someone only wanted a shorter answer. Readers whose English is a second language may find broken English harder, not easier, to parse. `npx` is a minor hurdle for people without Node, and the plugin path covers them.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ 1. Headline numbers (75% tokens, 75% cost, 100% accuracy, ~3x speed) have no method or test set behind them | "The launch material shows no benchmark method or test set behind them, only the paired examples" | Blocks adoption (credibility collapses in the first comments; objections #1, #3) | Small eval: 20–40 real Claude Code prompts, normal vs Grunt, report output tokens, *total session* tokens and cost, wall time. Publish the script and raw numbers. Restate claims honestly ("~X% fewer output tokens on prose; ~Y% of a typical session bill"). 1–3 days |
| ★ 2. No guardrail or evidence on answer quality; "no hedging" can delete real uncertainty | Rule "No hedging"; "Technical accuracy 100%" is asserted, not tested | Blocks adoption for careful users (objection #4) | Change the rule to "no *filler* hedging; keep real uncertainty as a short marker (`unsure:`, `verify:`)". Keep warnings, security and destructive-action caveats in full. Add a quality check to the eval (blind grading or a correctness checklist). 1–2 days |
| ★ 3. Only one intensity, and it is the joke | Single mode; README pitches comedy | Hurts (blocks team or work use; objections #5, #6) | Add levels: `lite` (no filler or pleasantries, normal grammar), `full` (current), optionally `ultra`. Make `lite` the recommended default for work. Keep the joke in the README, not forced in output. ~1 day |
| 4. Weak differentiation from a one-line `CLAUDE.md` / output style | Product is "a Markdown skill file with instructions, nothing more" | Hurts (objection #2) | Lead with what a one-liner does not give: tested boundaries (code, commits, PRs, errors untouched), measured savings, levels, an off switch. Optionally ship an output-style variant too. Half a day of docs, plus gap 3 |
| 5. Persistence and trigger behaviour untested: drift back to verbose over long sessions or after context compaction; over-eager auto-trigger on "be brief" | Triggers include "be brief" and "less tokens"; skill tells Claude to self-activate on token-efficiency requests; no stated testing | Hurts (objection #7) | Test 50+ turn sessions and post-compaction behaviour. Narrow auto-trigger to explicit phrases, or make "be brief" map to `lite`. Document a status cue. ~1 day |
| 6. Skill's own token overhead not stated | Skill file holds rules and examples that load into context | Cosmetic to hurts (objection #3) | Measure skill-file tokens. Report net savings after overhead, and break-even reply length. Trim examples if heavy. Hours |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first
### 1. "Output tokens are a tiny fraction of the bill. 75% fewer output tokens is nowhere near 75% less cost."
- **How likely:** Very likely. It is the first thing anyone who has looked at their Claude Code usage will say.
- **Why I expect it:** Agentic sessions are dominated by input/context tokens (file reads, tool output, history). Output prose is small, and code blocks, which Grunt leaves alone, are often a large part of the output. A launch line of "75% less cost on output" invites a correction.
- **Does it apply to you?** Yes. The claim "75% fewer tokens = 75% less cost on output" is technically scoped, but the chart says "tokens saved 75%" without scope, and readers will hear "75% cheaper".
- **Do before launch:** Measure whole-session token and cost change on real tasks and publish it next to the prose-only figure. Rewrite the headline to the scoped number. If the honest bill saving is small, lead with readability and speed of reading, and give cost as a secondary benefit.

### 2. "Why not just put 'be terse, no filler' in CLAUDE.md, or use an output style?"
- **How likely:** Very likely. The product is self-described as one instruction file, and comparable prompt-only skills always draw this.
- **Why I expect it:** Developers discount anything that looks like a prompt they could write in a minute. If a similar caveman skill is already public, expect "isn't this just X?" too.
- **Does it apply to you?** Partly. The mechanism is the same. The value is in the curated rules, the boundaries (code, commits, PRs and quoted errors untouched) and the packaging.
- **Prepared answer:** "You can. Grunt is that line plus the parts that are easy to get wrong: code, commit messages, PR text and error messages stay normal, there's a clean on/off, and [levels]. Here's the measured difference against a plain 'be concise' instruction: [numbers]. If the one-liner works for you, use it." Back this up by including a "plain be-concise" baseline in the eval.

### 3. "Where's the benchmark? 75%, 100% accuracy and 3x are made up from one example."
- **How likely:** Very likely. "100% accuracy" and a "vibes" chart beside it invite it.
- **Why I expect it:** Headline percentages with only paired examples are a standard target. "100%" is unfalsifiable and reads as marketing.
- **Does it apply to you?** Yes. The doc states there is no method or test set.
- **Do before launch:** Ship the eval from gap 1 with a reproducible script. Drop "100%" or replace it with the measured result. Replace "~3x speed" with measured wall-time per reply, and note that tool-call time dominates whole tasks.

### 4. "Making the model talk less makes it think less / dropping hedges makes it confidently wrong."
- **How likely:** Likely. "Tokens are compute" is a common belief among LLM-literate developers, and removing hedging is a visible red flag.
- **Why I expect it:** People will argue that terse output degrades reasoning on non-thinking turns. They will also point out that "might be worth considering" sometimes carries real information about uncertainty.
- **Does it apply to you?** Partly. With extended thinking, reasoning happens before the reply, so style matters less. But the "no hedging" rule does strip genuine uncertainty, and accuracy has not been tested.
- **Do before launch:** Fix the rule (gap 2). Run the quality check, and say plainly in the README when to turn Grunt off (design discussions, unfamiliar codebases, anything where you need the reasoning spelled out).

### 5. "Funny for five minutes, I'm not using this at work."
- **How likely:** Likely. The joke is the hook and the barrier at the same time.
- **Why I expect it:** Novelty-voice tools get stars and get uninstalled. Teams sharing transcripts or pairing will not want "brain still big" in their output.
- **Does it apply to you?** Yes. There is only one mode, and it is the comic one.
- **Do before launch:** Ship `lite` (gap 3) and position it as the work default, with grunt as the fun mode.

### 6. "Broken English is harder to read, especially for non-native speakers."
- **How likely:** Possible to Likely.
- **Why I expect it:** Dropped articles and fragments can be ambiguous ("Token expiry check use `<` not `<=`": which should it be?). Brevity is not always clarity.
- **Does it apply to you?** Partly. Technical terms are kept, but the grammar rules work against clarity for some readers.
- **Prepared answer:** "Fair. Grunt trades some grammar for fewer words, and that isn't right for everyone. `lite` keeps normal grammar and only cuts filler and pleasantries. Ambiguity is a bug: if a grunt reply is unclear, file an issue with the example."

### 7. "It forgets after a while / it switched on when I just said 'be brief'."
- **How likely:** Possible. These come up once people use it for real, a few days after launch.
- **Why I expect it:** Style instructions tend to fade over long sessions and after compaction. Broad triggers surprise users.
- **Does it apply to you?** Unknown, because it is untested. The trigger list is broad, and self-activation is built in.
- **Do before launch:** Run the long-session and compaction test (gap 5). Narrow or soften the auto-trigger. Document the on/off phrases prominently.

### 8. "The skill file itself costs tokens every turn. Net savings?"
- **How likely:** Possible.
- **Why I expect it:** Token-savvy readers check overhead.
- **Does it apply to you?** Partly. The rules and examples are loaded into context when the skill is active.
- **Prepared answer:** "The skill is ~N tokens when loaded. Measured net saving after that overhead is X% on [task set], and it breaks even after about M words of reply." Fill in from the eval.

## Also likely to come up
- "Can it compress input too: file reads, tool output, CLAUDE.md?" (feature request; out of scope, so say so).
- "Does it work with Cursor / Codex / other agents?" (portable as a prompt; say what is supported).
- "Can I make it the default for one project only?" (document project-level install or output-style use).
- "Does it change thinking-token use?" (answer honestly: no or unknown, it targets visible output).
- "Add a German / Dutch / pirate / other-voice variant" (fun requests; a cheap community hook).
- "What about subagents? Do they grunt too?" (state the behaviour).
- "Licence and credit for the original caveman-prompt idea?" (credit the observation; see checklist).
- "Will it be used in commit messages by accident?" (point to the tested boundary).

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| The before/after table | Instantly shows the value; easy to screenshot | Have (69 → 19 tokens; auth-bug example) |
| Humour and theme | Shareable; makes a prompt file memorable | Have (README voice, mammoth jokes) |
| Code, commits and errors left untouched | Shows thought about where terseness breaks things | Have, so make it more prominent |
| Zero-friction install, free, MIT | No key, no account, no telemetry | Have (`npx skills add`, plugin marketplace) |
| Honest, reproducible numbers | Rare in this genre; turns skeptics | Missing (gap 1) |
| A serious mode for work | Lets people keep it installed after the joke wears off | Missing (gap 3) |
| No data leaves the machine beyond normal Claude Code | Trust | Partly (true, but not stated in launch material) |

## Launch route
- **How products like this usually spread:** A screenshot of the before/after on X/Bluesky, then a GitHub-trending bump, then a Show HN or Reddit (r/ClaudeAI, r/ChatGPTCoding) thread. On HN and Reddit the comments argue about the numbers, so the repo has to survive that read. Skill and plugin directories and "awesome-claude-code" lists give a long tail.
- **Recommended order for this product, and why:**
  1. Ship the eval, the `lite` level and the honest claims first. The technical audience will test the headline within an hour.
  2. Post on X/Bluesky with the before/after image and the measured number. Humour travels best there, and early stars help.
  3. Post to r/ClaudeAI the same or next day. This audience is most sympathetic to the padding complaint.
  4. Do Show HN once the README carries the eval and the "vs CLAUDE.md" baseline. That is where objections #1–#4 will be sharpest.
  5. Submit to skill/plugin directories and awesome lists.
- **First post: title options:**
  - "Show HN: Grunt – a Claude Code skill that cuts Claude's prose by ~X% (code untouched)"
  - "Grunt: make Claude Code talk like a caveman. Fewer words, same fix"
  - "I measured what 'talk like a caveman' actually saves in Claude Code"
- **What the first comment should say:** what it is (one skill file, no code, no telemetry). The measured numbers with their scope (prose output vs whole-session bill) and a link to the eval script. What stays normal (code, commits, PRs, errors). The `lite` mode for work. When *not* to use it. Credit to the original caveman-prompt observation. An invitation to post examples where a grunt reply was wrong or unclear.

## Pre-launch checklist
- [ ] Reproducible eval: output tokens, whole-session tokens and cost, wall time, against both normal and a plain "be concise" `CLAUDE.md` baseline. Publish the script and raw results.
- [ ] Rewrite headline claims to measured, scoped figures. Remove "100% accuracy" and "~3x" unless measured.
- [ ] Change "no hedging" to "no filler hedging; keep real uncertainty and safety warnings".
- [ ] Add a quality check to the eval and report it.
- [ ] Add a `lite` level (normal grammar, no filler) and make it the recommended work default.
- [ ] Test persistence over long sessions and after compaction. Narrow or soften the "be brief" auto-trigger.
- [ ] State the skill's own token overhead and net savings.
- [ ] README section: "why not just a CLAUDE.md line?" and "when to turn Grunt off".
- [ ] Say plainly: no code runs, no data leaves the machine beyond normal Claude Code traffic to Anthropic.
- [ ] Credit the original "talk like a caveman" observation, and any prior skill the wording builds on.
- [ ] Confirm the launch date (the doc says 2026-04-04).
- [ ] Test both install paths (`npx skills add orvanbek/grunt`, plugin marketplace), `/grunt`, and "normal mode" end to end on a clean machine. Check all README links.
