# The report: review JSON → launch-review.html

The review ends in exactly one file in the user's project: `launch-review.html`, a self-contained page (no network requests, opens by double-click). You do not write HTML. You write the review as JSON, then:

```bash
python3 scripts/yb.py render /tmp/launch-review.json --out launch-review.html
```

Write the JSON to the system temp folder (`/tmp` on macOS and Linux, `%TEMP%` on Windows), not the user's project, so the HTML is the only thing the review leaves behind. `render - --out launch-review.html` reads the JSON from stdin instead. `render` checks the JSON and stops with a message naming the field to fix; it also compares every quote with the comment at its url and lists any that do not match verbatim: fix those and render again. Then tell the user the path and open it if you can (`open` on macOS, `xdg-open` on Linux, `start` on Windows).

The page shows, top to bottom: a dark **roast card** made to be screenshotted (your verdict, the first three objections, the need, the top three praise rows, the first gap marked ★), then "What people will say" (the first five objections and top three praise), the product itself, gaps, every objection in full, also likely, praise, launch route, checklist, what you read, and a footer that explains the method and the backtest. The card is built from the rest of the JSON, so order everything most important first.

## Format

Every field is plain text in the report's language (quotes stay in their original language). Inline markup works in any text: `` `code` ``, `**highlight**` (pink), `[label](https://…)`, and gaps for the maker `[fill in: …]` / `[check: …]` (in Chinese `[填写：…]` / `[核实：…]`), which are highlighted. Write commenter lines without surrounding quotation marks; the page adds them.

```json
{
  "lang": "en",
  "product": "Name",
  "tagline": "what it is, in a few words",
  "platform": "HN",
  "facts": ["Main launch: Reddit → Show HN", "Read ~480 comments on 5 comparables"],
  "verdict": "One blunt sentence; wrap the sharpest phrase in **…**",
  "mood": "optional: how the thread will feel, e.g. HN cold and sceptical, Reddit warmer",

  "product_scan": {
    "who": "who it is for, and what they do today",
    "need": {"level": "Strong | Mixed | Weak", "why": "your reasoning in a line or two"},
    "exists": "rivals and substitutes: ahead on …, behind on …",
    "blockers": "what would stop a willing user, with the file or page"
  },

  "gaps": [
    {"gap": "…", "evidence": "file/page, and the comparable hit on it (see objection 2)", "cost": "blocks | hurts | cosmetic",
     "fix": "…", "size": "half a day", "first": true}
  ],

  "objections": [
    {"says": "the objection in a commenter's own words",
     "likelihood": "very_likely | likely | possible",
     "why": "a few words: how many comparables drew it, how exposed this product is",
     "quotes": [{"text": "verbatim", "url": "https://…", "from": "comparable's name"}],
     "applies": "yes | partly | no",
     "exposure": "the fact in this product, with file paths",
     "before_launch": ["the concrete change"],
     "answer": "2–4 honest sentences to post; [fill in: …] where the maker must supply a fact"}
  ],

  "also": [{"says": "worded as the commenter would", "note": "short evidence"}],

  "praise": [
    {"what": "praised for", "quote": {"text": "verbatim", "url": "https://…", "from": "comparable"}, "have": "yes | partly", "note": "short"}
  ],

  "route": {
    "headline": "optional: the finding in one line",
    "basis": "how the closest comparables spread (first platform → ignition, days, who ignited it)",
    "steps": [{"when": "Day 0", "where": "r/LocalLLaMA", "what": "what to post and why"}],
    "titles": [{"where": "Show HN", "text": "title modelled on posts that carried comparables"}]
  },

  "checklist": [{"text": "…", "first": true}],

  "read": {
    "comparables": [{"name": "…", "why": "why comparable"}],
    "sources": ["your project: files and folders read", "web pages read, with links"],
    "limits": ["what you could not check: no web access, name not checked online, no network for comments …"]
  }
}
```

Required: `product`, `verdict`, `objections` (each with `says` and `likelihood`). Everything else is shown when present. English and Chinese have built-in page headings; for another language add `"labels": {…}` with the headings translated (the keys are in `LABELS['en']` in `scripts/report.py`; any you leave out stay English).

## What goes in each part

- **verdict**: the honest verdict in one sentence: what will land, what gets attacked first. It sits on the shareable card, so make it specific to this product, never generic.
- **product_scan**: your four answers from step 2. `need.level` is your judgement, not a count of dataset comments.
- **gaps**: 3–6 rows about the product, not the post, biggest first. Mark the three to close first with `"first": true`. Where a gap is also an objection, say "see objection N" in `evidence`.
- **objections**: usually 6–8, most likely first; two quotes each is enough. The first five are the ones you would bet on: each seen on two or more comparables, or on one close comparable where this product is clearly exposed. They should read like the top of the real thread, and the first three go on the card. Put "why not just use <A> or <B>?" near the top when comparables drew it, naming the alternatives. Good objections are specific ("needs my own OpenAI key before I can try anything"), not categories ("onboarding issues"). Do not mark everything `very_likely`.
- **also**: 10–12, most likely first: further objections, questions and wishes from your notes on `thread-patterns.md`, e.g. `{"says": "Windows support?", "note": "asked on 3 of 4 comparables; macOS-only: Package.swift"}`. Spread them across the groups; do not repeat a worry already numbered. When the comments support them, include at least one line each on: the premise, how it works under the hood, why this component and not the popular one, a named alternative, wishes (the two or three most likely asks, named exactly, on one line), day-one breakage or a wrong result someone will post, and the post, the name, the site or the makers. On a Product Hunt-first launch, write at least half as buyer questions to the maker.
- **praise**: 8–10 rows, most certain first, only praise this product can earn. The first three go on the card. First what comparables were praised for that this product also has, with a quote; then at most three rows for what is distinctive in this product, without a quote. Cover the kinds a thread actually praises: plain goodwill, the idea, free/open/local, works when tried, quick to get going, look and feel, one singled-out feature, beats a named tool, the approach, the maker, a personal use, and the defenders' answer to your top premise objection. No praise for rigour or housekeeping unless comparables' commenters gave it. What comparables were praised for and this product lacks goes in the checklist.
- **route**: based on how the closest comparables actually spread, conditional where it depends on the maker ("if you already have an audience on X, start there; otherwise …"). Titles modelled on the posts that carried them. If you checked a community's posting rules online, say what they change.
- **checklist**: only items that came out of this review. Always check: credit to any project this builds on; demo, links and quickstart tested end to end on a clean machine. Start with the three gaps marked `first`.
- **read**: comparables picked and why; roughly how many comments you read; files and web pages read; what you could not check.

Before rendering, walk `references/thread-patterns.md` once more and make sure every line you marked likely is in `objections`, in `also`, or consciously left out.
