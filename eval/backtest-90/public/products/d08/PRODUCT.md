# Grunt — a Claude Code skill that makes Claude answer in stone-age grunt-talk, so it uses far fewer output tokens

## Makers
One indie developer working alone and publishing from a personal GitHub account (fictional handle: `orvanbek`). The launch material names no company, team or funding. Country: Netherlands. Launch day: 2026-04-04, when the repo is public and installable.

## What it is
Grunt is a single **Claude Code skill**: a Markdown skill file with instructions, nothing more. With it switched on, Claude writes its answers in a clipped, broken-English "stone-age" voice. It drops articles, filler words, pleasantries and hedging, and writes in short fragments. Technical content stays exact. The goal is to cut the output tokens Claude spends on prose, which cuts cost and time, without losing technical accuracy.

The joke is part of the product. The README itself is written in the same broken stone-age English ("less token = less cost", "brain still big"), and the theme runs through it: rock emoji, mammoth jokes. The idea comes from a widely shared observation that making an LLM talk in this primitive, telegraphic way cuts its token use a lot without losing technical substance. Grunt packages that observation as a one-line install.

## Who it is for
- Claude Code users who want shorter, denser answers and lower output-token cost.
- Developers who find Claude's default replies padded ("Sure! I'd be happy to help…").
- People who will enjoy the comic tone. The README pitches it as "fun — every code review becomes comedy."

## Features
1. **Grunt mode (compressed reply style).** When the mode is on, Claude follows these grammar rules:
   - Drop articles (a, an, the).
   - Drop filler words (just, really, basically, actually, simply).
   - Drop pleasantries (sure, certainly, of course, happy to).
   - Use short synonyms ("big", not "extensive"; "fix", not "implement a solution for").
   - No hedging (no "it might be worth considering").
   - Sentence fragments are allowed; full sentences are not required.
   - Reply pattern: `[thing] [action] [reason]. [next step].`
2. **Technical accuracy kept.** Technical terms stay exact ("polymorphism" stays "polymorphism"). Error messages are quoted exactly. Only the explanatory English is compressed.
3. **Code and artifacts stay normal.** Code blocks are written normally: the grunt style goes around code, not inside it. Git commit messages and PR descriptions are also written in normal style.
4. **Triggers.** Users turn the mode on with the `/grunt` slash command or phrases such as "talk like a grunt", "grunt mode", "use grunt", "less tokens please", "less tokens" or "be brief". The skill description also tells Claude to turn it on by itself whenever the user asks for token efficiency.
5. **Off switch.** Saying "stop grunt" or "normal mode" makes Claude go back to its normal style right away.
6. **Examples shipped in the skill file.**
   - React re-render question. The normal answer is 69 tokens: a full paragraph about new object references, shallow comparison and a suggestion to use `useMemo`. The Grunt answer is 19 tokens and amounts to "New object ref each render. Inline object prop = new ref = re-render. Wrap in `useMemo`."
   - Auth bug. The normal answer is "Sure! I'd be happy to help you with that. The issue you're experiencing is most likely caused by your authentication middleware not properly validating the token expiry…". The Grunt answer amounts to "Bug in auth middleware. Token expiry check use `<` not `<=`. Fix:".
   - PostgreSQL connection pool question. The answer is a normal JS code block (`new Pool({ max: 20, idleTimeoutMillis: 30000, connectionTimeoutMillis: 2000 })`), followed by a clipped note: max = concurrent connections, keep it under the DB limit, idle timeout kills stale connections.

## How it works
- The whole product is one skill file: YAML front-matter (name and a description listing the trigger phrases) followed by Markdown instructions (core rule, grammar rules, reply pattern, examples, boundaries).
- Claude Code loads the skill when one of the triggers fires. From then on, Claude's own model writes in the compressed style. There is no separate model, no API, no server, no telemetry and no code that runs.
- The token savings come only from Claude writing shorter output. The README points to phrases normal LLM answers waste tokens on: "I'd be happy to help you with that" (about 8 tokens), "The reason this is happening is because" (about 7), "I would recommend that you consider" (about 7), and "Sure, let me take a look at that for you" (about 10).
- Dependencies: Claude Code (Anthropic). It installs through the `npx skills` installer (Node.js / npx) or through Claude Code's plugin marketplace system.
- Data handling: the product itself sends no data anywhere. Prompts go to Anthropic exactly as they do in normal Claude Code use. The launch material says nothing explicit about privacy.

## Getting started
Requirements: Claude Code with an account that can use Claude, plus Node.js/npx for the first install option. No extra keys or accounts are needed beyond Claude Code itself.

Option A, one line:
```bash
npx skills add orvanbek/grunt
```

Option B, through the Claude Code plugin system:
```bash
claude plugin marketplace add orvanbek/grunt
claude plugin install grunt@grunt
```

Then, in Claude Code, type `/grunt` or say "grunt mode". Claude answers in the compressed style from that point on. Say "normal mode" to turn it off. First result: the next reply after you turn it on, so seconds after install. The README sums it up as "one rock" and done.

## Pricing and licence
- Free and open source.
- MIT licence.
- The only cost is the user's normal Claude usage. Grunt aims to lower it.

## Claims and numbers we will make at launch
- About **75% fewer tokens**, with full technical accuracy kept. Stated as "same fix, 75% fewer words."
- The headline example goes from 69 tokens to 19.
- The README's summary chart: tokens saved 75%, technical accuracy 100%, speed increase about 3x, and "vibes" as a joke metric.
- "75% fewer tokens = 75% less cost on output."
- Faster replies, because there are fewer tokens to generate.
- "All technical info kept, only fluff removed."
- The 75%, 100% and ~3x figures are presented as headline claims. The launch material shows no benchmark method or test set behind them, only the paired examples.

## Known limitations (only what the makers themselves state)
- By design, the compression applies only to explanatory English. Code, git commits, PR descriptions and quoted error messages are left in normal style.
- The cost claim is framed as savings on **output** tokens.
- The makers state no other limitations.

## What we have ready for launch
- Public GitHub repo with a README: logo (rock emoji), tagline, before/after comparison table, install commands, usage triggers, a "what it does" table, a "why" chart and a "how it works" section.
- The skill file itself, with grammar rules, examples and boundaries.
- Install paths through `npx skills add` and the Claude Code plugin marketplace.
- MIT licence.
- No website, demo video or separate docs are mentioned in the launch material.
