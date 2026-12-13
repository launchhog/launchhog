# Does the `indie-launch-review` skill help? A blind backtest on 16 real launches

The skill reads a product before launch and predicts what people will say about it, using a dataset of 354 indie AI launches. This folder holds one test of that claim: the rules written before the test, every report, every judge's output and the scripts.

Short answer: reports written with the skill were preferred blind and predicted praise and top objections better than reports written without it. Two things the test set out to show were **not** shown: a clear gain in how many of the main objections are predicted, and better launch-route advice. Both are reported below as misses.

## What was compared

For each real product, the same model (Claude Opus) answered the same founder question three times:

| Arm | What it had |
|---|---|
| No skill | The product doc and a report template with the same headings |
| Skill, previous version | The skill and its dataset, cut to before that product's launch day |
| Skill, current version | The same, plus a product-fit section and a likelihood label on each objection |

The model never saw the real product. It saw a product doc with fictional names, written from what the maker had published on launch day. The dataset was cut to the day before launch, the product itself was removed and its real names were scrubbed.

After launch, the real public reactions (up to 220 per product, most-engaged first) were grouped into themes by a separate model that saw no report. Two judges (Claude Sonnet and Claude Opus) then matched each report's predictions against that fixed theme table without knowing which report came from which arm.

## Results

16 products, 2 judges, 32 judge rows, 99 main objection themes per judge. Differences are the current skill minus no skill, with a 95% interval from resampling products.

| Measure | No skill | Skill, previous | Skill, current | Difference (95% interval) |
|---|---|---|---|---|
| Main objections predicted | 42.9% | 52.0% | 50.5% | +7.6 points (−0.5 to 16.8) |
| Top-five predictions that came true | 31.2% | 45.0% | 41.2% | +10.0 (2.5 to 16.3) |
| Share of all predictions that came true | 33.3% | 32.9% | 36.8% | +3.4 (−0.7 to 7.6) |
| Main objections with a usable fix | 34.3% | 46.5% | 49.0% | +14.6 (7.3 to 22.7) |
| Praise predictions that came true | 32.6% | 51.9% | 48.7% | +16.1 (5.2 to 26.9) |
| Real praise themes predicted | 31.5% | 52.8% | 49.4% | +18.0 (8.6 to 28.9) |
| Ranked best by a blind judge | 9% | 41% | 56% | |
| Factual errors per report | 0.09 | 0.13 | 0.03 | |
| Report length (words) | 3,493 | 4,099 | 4,541 | |

Of the 198 main-theme checks, 71 were predicted by no arm at all. The two judges' recall scores correlate at 0.95.

### Against the rules written in advance

The full rules are in [CRITERIA.md](CRITERIA.md). They were written before any report existed; later additions are dated and each was made before the data it governs was seen.

| Question | Bar set in advance | Result |
|---|---|---|
| Does the skill predict more of the main objections than no skill? | At least +8 points, interval excluding 0 | **Not met.** +7.6 points, interval −0.5 to 16.8 |
| Is the skill ahead on the four older dimensions? | Ahead on 3 of 4 | Met. Ahead on 4 of 4; objections, praise and usefulness have intervals that exclude 0, route does not |
| Does the new product-fit section beat the model's own? | At least +0.05, interval excluding 0 | **Not met.** +0.033, interval −0.016 to 0.080. After the test the section was cut down to its gap table |
| Do the likelihood labels mean anything? | "Very likely" at least 15 points above "Possible" | Met. 62.5% against 28.9% came true |
| Should the current version replace the previous one? | No loss beyond set limits, plus one clear gain | Met. Precision +3.8 points (0.3 to 7.3); no guard broken |
| Does the skill give better launch-route advice? | At least +10 points, interval excluding 0 | **Not shown.** +13.8 points, interval −3.8 to 30.0 |

### What shipped after the test

The product-fit section as a whole did not beat what the model writes on its own, and its verdict on whether the need is real matched less often (0.59 against 0.73). One part of it did clearly better: its table of product gaps caught 30% of the three most-discussed real product problems, against 20% without the skill (+10.0 points, interval 3.3 to 16.7).

The shipped skill differs from the tested one in three ways. Its text is in `skill_versions/shipped_after_test/`.

- The parts that rest on the dataset (objections, likelihood labels, praise, the gap table, the launch route) are word for word as tested.
- The product section now asks for the model's own judgement instead of a count of dataset comments, as the no-skill arm did in the test (need verdict 0.73 and target user 0.77 there).
- When a web search tool is available, the skill also looks up rivals online and, where the dataset has no close match, reads a rival's launch thread. This backtest cannot test that part: the test products are real and already launched, so a search would find the answer.

The shipped text as a whole was not run again. The numbers above come from the tested version.

### Launch-route test

Route advice was tested apart, on 40 other products drawn at random to match the dataset's mix of first platforms, with mechanical scoring. Each arm saw a short name-free product card and named one platform to start on and one where it would take off.

| | First platform right | Take-off platform right | Route score |
|---|---|---|---|
| Skill | 45.0% | 50.0% | 47.5 |
| No skill | 35.0% | 32.5% | 33.8 |
| Always answer "reddit" | 30.0% | 35.0% | 32.5 |

The skill was much better on products that started on Reddit (50 against 12) and Product Hunt (86 against 29), and worse on products that started on GitHub (28 against 50) and X (38 against 62). Without the skill, the model guessed X as the take-off platform for 20 of 40 products.

## What this does and does not show

It shows that, for these 16 launches, a report written with the skill names more of what people really praised, puts more real objections in its first five, offers a fix for more of the real objections, and is preferred by judges who cannot tell the arms apart.

It does not show:

- **That a launch will succeed.** Every product in the dataset and in the test broke out. Nothing here measures failed launches.
- **A clear gain in main objections predicted.** The measured gain is +7.6 points and the interval reaches zero.
- **Better route advice.** The gain is not separable from chance on 40 products.
- **Anything judged by people.** Themes and matches were made by models. Two different models agreed closely, but no human checked them.
- **Independence.** The test was designed and run by the skill's author, with an AI assistant. The rules were fixed in advance to limit that, and everything needed to check the work is here.

Other limits:

- 16 products is a small sample. Results per platform group (2 to 4 products each) are not reliable.
- Ten of the 16 launched in April 2026 and some were widely discussed, so the report-writing model may have known them. Judges flagged three products where a report seemed to recognise the real product; without those three the main result is +10.4 points (0.0 to 21.7).
- Two of the first four products run (Yogurt, Clawk) had been test products in an earlier round whose misses shaped the previous skill version. They are excluded from every number above and kept in `excluded/`.
- One small leak was found late: the skill's per-category summary counts were computed over the whole dataset, so they included the test product as one among roughly 30 to 60. This was fixed for the route test. For the main test it could only have touched the route line.
- Products were chosen by a written rule (never used in an earlier test, at least 40 real reactions, enough launch-day material), not at random. The pool of products meeting it was used up, which is why the set is 16.

## What is in this folder

| Path | Contents |
|---|---|
| `CRITERIA.md` | The rules, with dated additions and the outcome |
| `products.json` | The 16 products (and the 2 excluded): real name, fictional name, launch date, platforms, question |
| `products/<code>/` | Product doc, question, the three reports, the real theme table, both judges' matches and scores, which blind letter was which arm, and an index of the real reactions (platform, date, link) |
| `excluded/` | The same for the two excluded products |
| `scores/` | Pooled scores, and scores for each judge, each platform group, the no-recognition subset and the excluded pair |
| `route/` | The 40 product cards, both arms' answers, real routes and scores |
| `method/` | Task texts given to the report writers, the theme-maker and the judges; the nine questions |
| `skill_versions/` | The text of both skill versions as tested, and the version shipped after the test |
| `scripts/` | The scripts that cut the data, built the tasks, extracted predictions and computed scores |

Real comments are not copied here in bulk. `real_reactions_index.json` lists each one by platform, date and link so the theme tables can be checked against the sources.

## Reproducing it

The scripts expect the site's data API folder and a working folder; paths were replaced with `<REPO>` and `<WORK>`. The order is: `finalize9.py` (test files per product), `prep9.py` (cut the dataset at launch day and build the real-reaction list), `r9.py mk` (task folders), run the report agents, `r9.py collect`, run the theme-maker, `r9.py blind`, run the judges, `r9.py score`. For the route test: `route9.py sample`, `cards`, `mk`, run the agents, `score`.

Reports and judgements come from language models, so a rerun will not reproduce the numbers exactly.
