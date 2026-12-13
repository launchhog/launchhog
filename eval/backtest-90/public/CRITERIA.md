# Round 9 (final round): rules written before any report exists

Written 2026-12-11, before any report, theme table or judge result of this round was produced.

## Arms
- **B** — no skill. Same report headings (`template_B5.md`, which now also has the product section and the likelihood line).
- **D3** — the version in the project now (round-8 winner).
- **E1** — the candidate: objections text of C4, praise text of D3, plus a product section ("The product itself"), a likelihood label on each numbered objection, and buyer-style questions for Product Hunt-first launches.

Reports are written by Opus agents from a fictional product doc; the skill sees only data dated before that product's launch.

## What changed in the yardstick
1. **One theme table per product.** A separate Opus reader (`THEMES7.md`) turns the real reactions into themes once, before any review is read. Both judges (a = Sonnet, b = Opus) only match predictions against that fixed table (`JUDGE7.md`). Earlier rounds let each judge build its own table.
2. **Product section is scored** (fifth dimension, "diagnosis"), from the theme table: `need` (verdict strong/mixed/weak against the real reactions), `users` (who it is for against who showed up), `gap_prec` (share of listed gaps that match a real objection theme), `gap_top3` (share of the three most-engaged product-level major themes that a gap matches), `alt` (share of the named alternatives people really raised that the report names; computed for every arm), `ack` (share of the issues the maker conceded or promised to fix in the thread that the report addresses with a fix or a gap; computed for every arm, only for products where the maker's replies are known).
3. **Likelihood labels are scored:** share of numbered objections that match a real theme, separately for Very likely, Likely and Possible.
4. A ninth user question about the product itself is added to the rotation.

Unchanged: the four older dimensions and their formulas (objections = mean of major recall, objection precision, top-5 hit rate; route = first and ignition platform; praise = precision and recall; usefulness = 1–5 scores and rank), 95% intervals by resampling products (4,000 draws, seed 7), both judges pooled.

## Decisions
Taken on the full set (about 20 products, the first four included), both judges pooled.

**1. Does E1 replace D3 in the project?** Yes if every guard holds and at least one reason holds.
- Guards (E1 minus D3): major recall ≥ −3 points; praise recall ≥ −5 points; praise precision ≥ −4 points; usefulness dimension ≥ −0.05; fact errors per report ≤ +0.15.
- Reasons (any one):
  - objection precision ≥ +3 points with the interval excluding 0;
  - equal-length recall ≥ +4 points with the interval excluding 0;
  - `ack` ≥ +8 points with the interval excluding 0;
  - the product section earns its place: E1's diagnosis dimension is not below B's by more than 0.02. (The user asked for this section; it is adopted when it costs nothing elsewhere and is at least as good as a no-skill diagnosis.)
- If a guard fails, the project keeps D3 and the report says which guard failed. There is no further round.

**2. Is the skill shown to work?** For the version that ends up in the project, against B: major recall ≥ +8 points with the interval excluding 0, and ahead on at least 3 of the 4 older dimensions.

**3. Does the data help the diagnosis?** Reported, not a gate beyond 1: "yes" if E1's diagnosis dimension beats B's by ≥ 0.05 with the interval excluding 0.

**4. Do the likelihood labels carry information?** "Yes" if Very likely matches at a rate ≥ 15 points above Possible (E1, pooled). If not, the label line is removed from the template without a retest (removing a line cannot be tested further in this round).

**5. Route** is tested separately on a larger set of dataset products with only the route part; its rule is added here before that test runs.

## The first four products
h01, h02 (Hacker News, new launches) and w01, w02 (Product Hunt, from the dataset, unused before) run first to measure how much weekly quota the pipeline uses. Their scores are computed when they finish, to check the pipeline works. After that point E1, the judge and theme instructions and this file do not change. If a pipeline bug is found it is fixed for all arms, the affected judging is redone for all arms, and it is noted below.

## Test products
New launches are fetched read-only from public pages and kept under `eval/backtest-90/` only; the site data and the skill's data are not changed. No Reddit fetching.

## Addenda

### Addendum 1 — after the first four products (2026-12-11)
- Pipeline check done on h01, h02, w01, w02: 12/12 reports, 4/4 theme tables, 8/8 judges with both result files, no product recognised, no name leaks in the cut data.
- One fix, made before any judge ran and applied to all arms: the items extractor did not read the product section when the verdict sat inside the bold label ("**Is the need real? Mixed.**") or when alternatives were written as sub-bullets. Fixed in `extract.py`.
- Checked and left unchanged: counting gap-table predictions towards major recall would not change any arm's recall on these four products, so the recall formula stays as written.
- Scores on these four products (pooled, D3 / B / E1): major recall 84.2 / 52.6 / 73.7; objection precision 40.3 / 43.0 / 43.6; praise recall 72.2 / 47.2 / 72.2; diagnosis dimension – / 0.512 / 0.523. No decision is taken on four products.
- Quota used by this step: weekly all-models 34% → 36%, Fable 20% → 21%; subagent tokens 2.87M (briefs 0.22M, theme tables 0.28M, reports 1.51M, judges 0.85M).
- E1, JUDGE7.md, THEMES7.md and the rules above are frozen from here.

### Addendum 2 — two of the first four products are excluded; the final product list (2026-12-11, before any further report)
- **h01 (Yogurt) and h02 (Clawk) are excluded from every decision and from the published result.** They were held-out test products in round 7's final set. D3's wording was written in round 8 from what round 7's final set missed, so D3 has seen their real threads. My check before the first four ran only compared against round 8's final set; that was a mistake. Their files stay in the archive, marked as excluded. The quota measurement is unaffected. w01 and w02 were never used and stay.
- **Selection rule for the rest**, applied to everything left: never used as a test product in rounds 1–8 (checked three ways: real names in every earlier truth file, product ids in every earlier set/meta/list file, folder names); at least 40 real reactions after launch once the maker's own comments are removed; launch-day maker material of at least 600 words can be fetched; not a launch from a large established company; not named in the skill's own examples.
- **The 18 added products:** Product Hunt-first: velo, prodshort. X-first: flipbook, text-to-cad, mempalace. Other-first: talkie. GitHub-first: open-design, deepseek-reasonix, caveman, rea. Hacker News-first: apfel, and seven new launches fetched read-only (foolscap, marbleos, nobie, pulse-local, slotstream, whodunnit, wildstatic). Reserves, used in this order only if one of the 18 fails the material check: brila, in-the-weights, cua, krea-2, gbrain.
- Final set = w01, w02 + these 18 = 20 products. Questions rotate over the nine in `questions9.json`, assigned by position in the list before any report is written.
- Known limit, to be reported: ten of the 20 launched in April 2026 and some went viral, so a report-writing model may know them; judges record whether a report recognises the real product, and scores are also given without those products.

### Addendum 3 — material check and the final set of 16 (2026-12-11, before any further report)
- Dropped for failing the 600-word launch-day material rule: foolscap passed only after a live read of its site (kept, flagged as LIVE); marbleos (site has since changed to a different product), pulse-local (site behind a bot check, not bypassed), whodunnit, wildstatic, flipbook, prodshort, and reserves brila and in-the-weights (page text is rendered by script; under 600 words). deepseek-reasonix: no commit on or before the launch date is reachable.
- Reserves cua, krea-2 and gbrain passed and are added.
- **Final set, 16 products:** Product Hunt-first: w01 clera, w02 plurai, w03 velo. X-first: d03 text-to-cad, d04 mempalace, d12 gbrain. Other-first: d05 talkie, d11 krea-2. GitHub-first: d06 open-design, d08 caveman, d09 rea, d10 cua. Hacker News-first: h03 foolscap, h05 nobie, h07 slotstream, d01 apfel.
- Questions by index into `questions9.json`: w01 1, w02 7 (already run); w03 5, d03 0, d04 2, d12 8, d05 3, d11 4, d06 6, d08 8, d09 0, d10 1, h03 2, h05 3, h07 4, d01 6.
- The pool of unused products that meet the rules is now exhausted, so the set is 16, not 20.

### Addendum 4 — question fit (2026-12-11, before any further report)
- A question must not contradict the product doc it is asked about. "I'm a solo dev with basically no audience" goes only to one-person makers; "I'm posting this as a Show HN tomorrow" goes only to products that launched on, or took off on, Hacker News. Four assignments change: d03 0→3, h05 3→0, d05 3→2, h03 2→3. The rest stay as in Addendum 3. Every one of the nine questions is still used at least once.

### Addendum 5 — the launch-route test (2026-12-11, written before the sample is drawn or any route answer exists)
- **Why separate.** In the 16-product set almost every report gets the route right, so it cannot tell versions apart. Route is tested on its own, on more products, with mechanical scoring (no judge).
- **Which versions.** D3 against B (no skill). D3 and E1 have word-for-word the same route instructions, so one skill arm is enough and this test does not enter the E1-vs-D3 decision.
- **Products.** 40 dataset products never used as a test product in rounds 1–9, with at least 80 earlier products in the dataset on their launch day, known first and ignition platform. Drawn at random (Python `random.Random(9)`, ids sorted) within first-platform groups sized to the whole dataset's mix: Reddit 12, GitHub 9, Product Hunt 7, Hacker News 5, X 4, other 2, blog 1. No hand-picking; a product is replaced by the next draw only if its card cannot be built.
- **What each arm sees.** A short product card with no names: one neutral sentence on what it is (rewritten by a model that does not see the outcome, then checked for names and platform cues), category, tags, open source or not, pricing, maker type and team size, whether it has a repository and a website. The skill arm also gets the skill with the dataset cut to before that product's launch day and the product itself removed.
- **Question.** "Where should I launch this first, and on which platform is it most likely to take off?" Answer as two labels from: hn, reddit, x, product-hunt, github, youtube, blog, other.
- **Score per product.** `first` = 1 if the first label equals the platform the maker really started on. `takeoff` = 1 if the take-off label equals the platform where it really caught fire. Route score = mean of the two. Also reported: a fixed-answer baseline (always the most common platform), and results per group.
- **Rule.** "The skill improves route advice" only if D3 − B on the route score is at least +10 points and the 95% interval (bootstrap by product, 4,000 draws, seed 7) excludes 0. Anything else is published as "not shown to beat the model's own knowledge".
- **Known limit.** The real route is the one that worked for a product that did break out; it is not proof that it was the best possible route.
- Sample drawn. One replacement before any answer existed: r34 was a product named in the skill's own text (it appears there as an example), so it was replaced by the next draw in its group. Rule added: a product named in the skill's text cannot be a route-test product.

### Addendum 6 — a small data leak found and closed for the route test (2026-12-11, before any route answer)
- The skill's per-category summary (how many products in a category started and took off on each platform) was not re-cut in earlier rounds or in this round's main test: it was computed over the whole dataset, so it counted the test product itself (one product among roughly 30 to 60 in its category) and later launches. For the route test these summaries are recomputed from the products that remain after the cut. The main test's reports were already written when this was found; the effect there is limited to the route line and is disclosed, not corrected.

### Addendum 7 — extraction fix before the judges ran (2026-12-11)
- Four E1 reports put "who it is for" in sub-bullets, which the extractor read as empty. The extractor now also reads sub-bullets for that line. Applied to every arm, before any judge saw the new 14 products. w01 and w02 were judged earlier; their "who it is for" lines were already read correctly.

### Outcome (2026-12-11, after scoring; nothing above was changed afterwards)
- Main test: 16 products, 3 arms, 2 judges, 32 judge rows, 99 major objection themes per judge.
- **E1 vs D3:** every guard holds (major recall −1.5 points, praise recall −3.4, praise precision −3.1, usefulness +0.049, fact errors −0.094 per report). Reasons met: objection precision +3.8 points (95% interval 0.3 to 7.3); diagnosis dimension not below B. **E1 replaces D3.** The project skill is now byte-identical to `skill_E1` (SKILL.md and all three reference files).
- **"Skill shown to work" (pre-set bar: major recall at least +8 points over no skill, interval excluding 0, and ahead on 3 of 4 older dimensions): NOT met.** E1 − B major recall is +7.6 points (−0.5 to 16.8). E1 is ahead on 4 of 4 dimensions, three of them with intervals that exclude 0 (objections +0.070, praise +0.170, usefulness +0.391).
- **"Data helps diagnosis" (E1 − B at least +0.05, interval excluding 0): NOT met.** +0.033 (−0.016 to 0.080).
- **Likelihood labels:** Very likely 62.5%, Likely 61.7%, Possible 28.9% matched a real theme. Very likely is 33.6 points above Possible, so the labels carry information and stay.
- **Route test (40 products):** D3 47.5, B 33.8, fixed answer 32.5; D3 − B +13.8 points (−3.8 to 30.0). **Not shown** to beat the model's own knowledge.

### Change after the outcome (2026-12-11)
- The owner decided to remove the product section ("The product itself") from the skill, because it did not meet the "data helps diagnosis" bar and its need verdict matched less often than the no-skill arm's (0.594 against 0.734).
- The shipped skill is `skill_E1` without that section and without the sentence about it in the description. Nothing else was changed. This exact text was not re-run; all results above are for `skill_E1` as tested.
- The E1-over-D3 decision does not depend on the removed section: the precision reason holds on its own.
- Later the same day the owner chose to keep the one part of that section that was clearly ahead of the no-skill arm: the gap table (`gap_top3` +10.0 points, interval 3.3 to 16.7). The shipped skill is `skill_E1` with the product section reduced to that table. The two checks that feed it (what got comparables picked up, what would stop a willing user) stay as working steps, not as report lines. Not re-run.
- The skill was then rewritten around one review with three sources: the model's own judgement plus the web for the product scan and rivals; the dataset for reactions, gaps and route. The paragraphs on objections, likelihood labels, praise, the gap table and the launch route are word for word those of `skill_E1`. The product scan uses the model's own judgement, as the no-skill arm did. The web part cannot be backtested here, because the test products are public. The rewritten text was not re-run. One trial run on one product checked that the instructions can be followed; it is not evidence of quality.
