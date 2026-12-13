<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/launchhog-wordmark-light.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/launchhog-wordmark.svg">
  <img alt="LaunchHog" src="assets/launchhog-wordmark.svg" width="320">
</picture>

**354 indie AI products that took off in 2026, 54,293 real comments about them, and an agent skill that uses both to predict what Hacker News and Reddit will say about your product before you launch.**

[🌐 Browse the site](https://launchhog.com/) · [⚡ Quick start](#quick-start) · [🧪 16-launch blind test](#does-it-actually-help) · [中文说明](README.zh-CN.md)

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![2026 breakouts: 354](https://img.shields.io/badge/2026_breakouts-354-black) ![Real comments: 54,293](https://img.shields.io/badge/real_comments-54%2C293-black) ![Agent skill for Claude Code, Cursor and Codex](https://img.shields.io/badge/agent_skill-Claude_Code_%7C_Cursor_%7C_Codex-black)

</div>

https://github.com/user-attachments/assets/10a12300-4879-4177-b3f4-93ee41fa985e

<p align="center"><sub>22-second demo: the site, a card draw, and the review the skill writes for your product.</sub></p>

## Quick start

Install the skill. It works with Claude Code, Cursor, Codex and other agents that load [Agent Skills](https://github.com/vercel-labs/skills):

```bash
npx skills add launchhog/launchhog
```

Then ask your coding agent, inside your project:

> Review my product before launch. I plan to post it as a Show HN.

It reads your code, finds comparable 2026 breakouts and what people really said about them, and writes one page, `launch-review.html`: the gaps to fix first, the objections you are likely to get (each with linked real quotes and a prepared answer), and a launch route.

No API key, no account. The helper script uses only the Python 3 standard library; it downloads public data files and uploads nothing.

<details>
<summary>Other ways to install (Claude Code plugin, by hand, Claude apps)</summary>

As a Claude Code plugin:

```bash
claude plugin marketplace add launchhog/launchhog
claude plugin install indie-launch-review@launchhog
```

By hand, for Claude Code:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/launchhog/launchhog
git -C launchhog sparse-checkout set skills
cp -r launchhog/skills/indie-launch-review ~/.claude/skills/
```

For the Claude apps: zip the `indie-launch-review` folder (the folder itself at the top of the zip) and upload it under Customize > Skills.

</details>

<details>
<summary>What it needs, and what leaves your machine</summary>

What it needs:

- Python 3.
- A network connection. The launch data is downloaded from the LaunchHog site as needed and cached in `~/.cache/indie-launch-review`.
- Optional: a web search tool, for looking up rivals. Without one the review still runs and says that rivals were not checked online.

What leaves your machine:

- The skill downloads public data files from the LaunchHog site, so its host (Cloudflare Pages) sees which files were requested. Nothing about your project is sent there.
- When your agent has web search, the skill tells it to search with category words and rival names, to keep your code and unreleased details out of queries, and to ask you before looking up your product's name.

The review draws on three sources and says which one each claim comes from: your project and the model's own judgement (what the product is, who it is for, whether the need is real), the web (rivals and substitutes), and the launch data (how people react to launches like yours, and how comparable products spread).

</details>

## Does it actually help?

### One blind example: Caveman (124k GitHub stars)

In the test, Caveman was renamed "Grunt". The skill saw only a product doc, with the data cut to the day before launch. Both judges matched its first three predicted objections to main themes of the real reaction, which included a 904-point Hacker News thread.

| Predicted before launch, blind | What people said after launch |
|---|---|
| "Doesn't this make Claude dumber? There's a strangeness tax." | The most repeated objection: tokens are units of thinking, so terse output makes the model less accurate. [“Someone didn't get the memo that for LLMs, tokens are units of thinking.”](https://news.ycombinator.com/item?id=47647907) |
| "75% fewer output tokens isn't 75% less cost. Output prose is a rounding error, and I'm on a flat plan anyway." | It only trims the visible output. Thinking and input tokens are the bulk of the bill. |
| "Where do 75%, 100% and 3x come from? One example isn't a benchmark." | Independent tests found little real reduction, and people asked for benchmarks. |

The full report, the real themes and both judges' matches are in [`eval/backtest-90/public/products/d08/`](eval/backtest-90/public/products/d08/).

### 16 launches, with and without the skill

For each launch, the same model (Claude Opus) answered the same founder question with the skill and without it, from a product doc with the names changed and the data cut to the day before launch. Two model judges (Claude Sonnet and Claude Opus) then checked the reports against what people really said after launch, without knowing which report was which.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/results.svg">
  <img src="assets/results.svg" width="100%" alt="Bar chart, with the skill against without it. Ranked best of three by a blind judge: 56% against 9%. Judges' usefulness score out of 100: 83 against 67. Real praise themes predicted: 49.4% against 31.5%. Main objections that got a usable fix: 49.0% against 34.3%. First five objection predictions that came true: 41.2% against 31.2%. The three most-discussed product problems, caught: 30% against 20%.">
</picture>

On the last five measures, the 95% interval of the gap excludes zero. Two other gains the test looked for did not show, and the test cannot tell you whether a launch will succeed.

<details>
<summary>What the test does not show</summary>

- **That a launch will succeed.** Every product in the data broke out. Nothing here measures failed launches.
- **Two gains it set out to show.** Predicting more of the main objections (50.5% against 42.9%) and picking the right launch platform (47.5 against 33.8, in a separate test on 40 products): for both, the interval includes zero.
- **Anything judged by people.** Themes and matches were made by models. The two judges' recall scores correlate at 0.95, but no human checked them.
- **Independence.** The test was designed and run by the skill's author, with an AI assistant. The rules were written before any report existed.
- **The newest parts of the skill.** After the test, the product section was changed to use the model's own judgement, web search for rivals was added, and the report became an HTML page. Those parts were not tested; the numbers above come from the tested version.

</details>

<details>
<summary>The same numbers as a table</summary>

| Measure | Without the skill | With the skill |
|---|---:|---:|
| Ranked best of three by a blind judge | 9% | 56% |
| Judges' usefulness score, out of 100 | 67 | 83 |
| Real praise themes predicted | 31.5% | 49.4% |
| Main objections that got a usable fix | 34.3% | 49.0% |
| First five objection predictions that came true | 31.2% | 41.2% |
| The three most-discussed product problems, caught | 20% | 30% |

</details>

The rules, every report, both judges' raw output, the scores and the scripts are in [`eval/backtest-90/public/`](eval/backtest-90/public/).

## The data and the site

No launch of your own yet? [Browse the site](https://launchhog.com/): every product with its launch route and comments, and a card draw that deals you a random breakout. Nine languages, no login. Agents can start from [`llms.txt`](https://launchhog.com/api/llms.txt).

What is in it: 354 AI products that took off on the English-speaking internet in 2026 (184 by solo makers, 67 by small teams, 93 by early-stage startups, 10 by open-source communities; 223 are open source) and 54,293 public comments from Hacker News, Reddit, X and Product Hunt. Launches from big companies and top labs are left out. Each product has a case file: where the first post went up, where it caught fire, how many days that took, who set it off, and what the comment section agreed and disagreed on.

Three things the comments show:

- **84%** of the comments in a Hacker News or Reddit thread arrive on its first two days, 53% on the first.
- On X, **62%** of what people post about these products reads as promotion. On Product Hunt, 79% of comments are positive and **29%** are polite filler. Praise there says little about how a product was really received.
- Reddit is not more negative than Hacker News (**15.8%** against **15.4%** of comments), but it is harsh more often (15.2% against 9.0%).

<sub>Timing: the 642 Hacker News and Reddit threads with five or more comments. Tone: a random sample of 2,177 comments, scored by a model (`platforms.json`).</sub>

<details>
<summary>Data files and repository layout</summary>

Static JSON under `https://launchhog.com/api/v1/`:

| File | Contents |
|---|---|
| `index.json` | One row per product. Start here |
| `cases/{id}.json` | One product's full case file |
| `comments/{id}.json` | Every collected comment for that product, with platform, author, date, score and link. About 7% carry topic and stance labels |
| `categories.json` | Launch patterns per category |
| `platforms.json` | How to read praise and criticism on each platform |
| `meta.json` | Counts and vocabularies |
| `llms.txt` | A plain-text guide for AI agents |

This repository has two branches:

```
main
  skills/indie-launch-review/   the skill: SKILL.md, reference files, helper script
  eval/backtest-90/public/      the evaluation: rules, reports, judge output, scores, scripts
  .claude-plugin/               marketplace file for the Claude Code plugin install
  assets/                       images for this README
site                            the site and the data files (api/v1/), as served at launchhog.com
```

The site needs no server and no build step: check out the [`site` branch](https://github.com/launchhog/launchhog/tree/site) and open `index.html`.

</details>

## Licence and takedowns

The code and the skill text are under the MIT licence (see [LICENSE](LICENSE)). The posts and comments quoted in the data are quoted from public pages for analysis, with the author's handle and a link to the original, and they remain the property of their authors. To have a comment or a product removed, open an issue.
