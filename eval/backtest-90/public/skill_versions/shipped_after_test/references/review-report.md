# launch-review.md — suggested structure

Adapt freely; drop sections that have nothing real to say. Say where each claim comes from: a dataset quote carries its link, anything from the web carries its link and "(web)", your own verdicts are marked as judgement.

```markdown
# Launch review: <product>

## In one paragraph
What it is, who it is for, and the honest verdict: what will land, what will get attacked first.

## What I read
- Your project: <files/folders read>
- Comparable breakouts: <name> (<why comparable>), …; roughly how many comments read in total
- Online: <what you searched for and which pages you read; or "no web access: rivals are from general knowledge, not checked online">
- Data limits that matter here (e.g. "few closed-source comparables", "no network: worked from summaries")

## The product itself
My judgement of the product, not a forecast that the launch will succeed.
- **Who it is for, and what they do today:** <the user and the job in one line; the tools or the manual way they use now>
- **Is the need real?** Strong / Mixed / Weak — <your reasoning, from what the product does and who would reach for it; not a count of dataset comments>
- **Already out there:** <rival or substitute> — ahead on <…>, behind on <…>; … (say for each: found online with link, named in comparables' comments, or general knowledge)
- **What would stop a willing user:** <price, install, dependency, account or key, trust: only the ones that apply, with the file or page>

## Product gaps to close first
| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
(3–6 rows about the product, not the post. Cost = blocks adoption / hurts / cosmetic. Mark the three to close first with ★. Where a gap is also an objection below, give its number.)

## Likely objections, most likely first
### 1. <objection in the words a commenter would use>
- **How likely:** Very likely / Likely / Possible — <n of m comparables drew it; how exposed you are>
- **Seen on comparables:** <how many comparables drew it> — <product> — "<verbatim quote>" ([HN](url)), <product> — "<quote>" ([Reddit](url))
- **Does it apply to you?** Yes / Partly / No — <evidence from their code, with file paths>
- **Do before launch:** <the concrete change, if one exists>
- **Prepared answer:** <2–4 honest sentences to post when it comes up; only facts the project shows, `[fill in: …]` where the maker must supply one>

### 2. …
(usually 6–8; two quotes per objection is enough. The first five are the ones you would bet on: each seen on two or more comparables, or on one close comparable where this product is clearly exposed. They should read like the top of the real thread.) Tell the maker how to weigh the list: in backtests against real launches about two in three of the first five appeared in the real thread, about one in three of the rest.

## Also likely to come up
One line each, 10 to 12, most likely first, worded as the commenter would: further objections, questions and wishes from your notes on `thread-patterns.md` — e.g. "Windows support? (asked on 3 of 4 comparables; you are macOS-only: `Package.swift`)". Spread them across the groups; do not repeat a worry already numbered above. When the comments support them, include at least one line each on: the premise ("why would I want this", "wasteful", "nothing new"), how it works under the hood, why this component and not the popular one, a named alternative, wishes (the two or three most likely asks, named exactly, on one line), day-one breakage or a wrong result someone will post, and the post, the name, the site or the makers. On a Product Hunt-first launch, write at least half of the lines as buyer questions to the maker (use only one part, separate accounts or workspaces, set-up effort, how fresh the sync is, what each connected tool sees, replace or assist the person, works with a named tool, versus a named rival, roadmap).

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
(8–10 rows, most certain first, only praise this product can earn: You = Yes or Partly. First what comparables were praised for that you also have, with a quote and link; then at most three rows for what is distinctive in this product, marked "inferred from your product". Cover the kinds a thread actually praises: plain goodwill, the idea, free/open/local, works when tried, quick to get going, look and feel, one singled-out feature, beats a named tool, the approach, the maker, a personal use, and the defenders' answer to your top premise objection. No praise for rigour or housekeeping unless comparables' commenters gave it. Things comparables were praised for that you lack go in the checklist.)

## Launch route
- How the closest comparables spread: first platform → where they ignited, days to ignite, who ignited it, the posts that carried them (title, metrics, link)
- Recommended order for this product, and why; conditional where it depends on the maker (existing audience, famous backer, demo-able or not)
- First post: title options modelled on what worked for comparables (not generic); what the first comment should say
- If you had web access: the current posting rules of each community you recommend (link), and anything they change

## Pre-launch checklist
Only items that came out of this review (e.g. "zero-key demo", "say plainly what data leaves the machine", "pricing on the page"). Always check: credit to any project this builds on; demo, links and quickstart tested end to end on a clean machine. Start with the three gaps marked ★.
```

Put the "why not just use <named alternative>?" objection near the top when comparables were hit on it. Good objections are specific ("needs my own OpenAI key before I can try anything"), not categories ("onboarding issues"). Rank by how often comparables were hit on it and how exposed this product is; name the alternatives ("why not just use <A> or <B>?"), from the comparables' comments first, then from general knowledge (say which). Before finishing, walk `references/thread-patterns.md` once more and make sure every line you marked likely is either in the objections, in "Also likely to come up", or consciously left out.
