# The tool

`scripts/yb.py` — Python 3 standard library, no install. Run from this skill's folder or with its full path. Add `--json` to any command for structured output.

```bash
python3 scripts/yb.py info                                   # counts, vocabularies, data version, where data loads from
python3 scripts/yb.py search local tts voice cloning --limit 8
python3 scripts/yb.py search --brief --limit 400             # every product, one line each (~9k tokens)
python3 scripts/yb.py search --category coding --open-source --platform hn
python3 scripts/yb.py case openclaw
python3 scripts/yb.py comments kitten-tts fish-audio --platform hn,reddit --no-mentions --limit 40
python3 scripts/yb.py comments openclaw --grep "price|token|cost|expensive" --max-chars 0
python3 scripts/yb.py comments openclaw --thread "Clawdbot - open source"   # one thread: HN title, Reddit post title or post id
python3 scripts/yb.py comments all --grep "qwen3.?tts" --platform hn,reddit   # across every product (first run downloads ~35 MB)
python3 scripts/yb.py comments openclaw --stance negative,question     # labelled subset only
python3 scripts/yb.py checklist strata colibri ds4 omlx    # pushback buckets, named alternatives, launch routes across comparables
python3 scripts/yb.py category agentext
python3 scripts/yb.py platforms
python3 scripts/yb.py render /tmp/launch-review.json --out launch-review.html   # the report: references/review-report.md
```

`checklist` scans the replies under a set of comparables (HN and Reddit by default) and sorts them into recurring kinds of pushback — the launch post itself, "why not X", platform/format support, doubts about the headline claim, "tried it and it failed", feature requests, price/licence, privacy/security, performance, "what's the point", "not new", use-case questions, "will it run for me", who is behind it, the name, the website and sign-up, the showcase inspected, "wasteful or dystopian", legal — with each bucket's share of comments, top examples with links, the alternatives commenters named, the most-engaged replies on each comparable (`--head N`), and how each comparable launched. The buckets are regex matches: treat them as leads to read, not as findings.

`comments` options: `--platform`, `--grep` (regex on text, thread and post title), `--thread` (one thread), `--kind` (comment, post, mention, maker_reply, official_account), `--no-mentions` (drop threads where the product was only mentioned in passing), `--stance`, `--topic`, `--top-level`, `--min-score`, `--min-length`, `--sort score|replies|date|length`, `--limit`, `--offset`, `--max-chars` (0 = full text), `--include-maker` (maker replies and official accounts are excluded by default). Search matches words, not meaning: if results look off, list everything with `--brief` and pick by judgement.

Direct access instead of the tool: the same files are served as static JSON under the base URL in `data/source.json` (`yb.py info` prints it): `meta.json`, `index.json`, `search.json`, `cases/{id}.json`, `comments/{id}.json`, `categories.json`, `platforms.json`, `llms.txt`. Fetch them with curl or Python rather than a web-page reader, which may summarise or cut them. `meta.json` carries the data `version`; `YB_API=<url or local folder>` points the tool somewhere else. Field meanings are below.

# Field reference

## index.json / search rows
| Field | Meaning |
|---|---|
| `id` | stable product id, used in every command and file name |
| `category` | `assistant` AI assistants & agents · `coding` coding & dev tools · `agentext` agent extensions & skills · `models` models & local inference · `media` design, image, video & audio · `work` work, research & productivity · `infra` infrastructure · `consumer` entertainment, consumer & hardware |
| `maker_tier` | solo indie · small team · startup · open-source community |
| `heat_score` | 0–100 within this dataset, from cross-platform volume after cleaning |
| `rank` | position on the cross-platform top list (only products hot on 2+ platforms) |
| `hot_on` | platforms where it clearly took off |
| `first_platform` | where the first launch post went up |
| `ignition_platform` | where it actually caught fire |
| `ignited_by` | maker · maker_famous (maker already had an audience) · kol (an influencer post) · community · platform (featured by the platform) · media · bigco |
| `trigger` | launch · trend (rode a hot ecosystem) · demo (a demo went viral) · release · organic · news |
| `days_to_ignite` | days from first launch to ignition; 0 = same day |
| `why_tags` | why it took off, from a fixed list |
| `comment_count` | comments available in comments/{id}.json |
| `has_teardown` | case file has timeline, tactics, sourced results, praise/critique |

Platforms: `hn` Hacker News · `reddit` · `x` · `ph` / `product-hunt` · `github` · `youtube` · `blog` · `appstore` · `other`.

## cases/{id}.json (adds)
- `why_hot`, `playbook`: prose summaries of why and how it spread.
- `route.platforms_in_order`: the order it appeared on platforms.
- `heat`: per-platform volume (`x` posts, `hn` points, `reddit` upvotes, `youtube` views, `product-hunt` votes, `github` stars), best 30-day star gain.
- `teardown`: `timeline` (dated events), `tactics`, `results` (each with `source` url), `praise` / `critique` (one real quote each with url), `controversy`, `takeaway`.
- `posts`: the posts that carried it — platform, date, title, author, url, `metrics` (views/likes/reposts/comments/points/upvotes), a note on why it worked, sometimes quoted replies.
- `comment_summary`: `consensus`, `main_split`, `per_platform_summary`, `labelled_topics` counts, `representative` quotes (with topic/stance and url).
- `github`, `funding`, `team`: public facts.

## comments/{id}.json
`comments[]`: `platform`, `kind` (`post` = a thread starter, `mention` = a thread where the product was only mentioned in passing, `maker_reply` = the maker answering in their own thread, `official_account`; absent = a normal comment), `thread` (HN post title or subreddit), `post_title` (Reddit: title of the post the comment sits under), `author`, `date`, `score` (points/upvotes/likes; HN comments have none), `replies`, `views` (X), `depth` (0 = top-level reply), `url`, `text` (full), and on the labelled subset `topic` + `stance`.

Topics: features · performance_cost · pricing_business · privacy_security · vs_competitors · onboarding_ux · open_source_license · implementation · hype_skepticism · bugs · use_cases · launch_promotion · other.
Stances: positive · neutral · negative · question.

## categories.json
Per category: `first_platform`, `ignition_platform`, `ignited_by`, `trigger` counts; `ignited_within_7d_share`, `p75_days_to_ignite`; `why_tags`; `labelled_comment_topics` (topic × stance counts) and `most_pushback_topics` (negative + question); `product_ids_by_heat`.

## platforms.json
Per platform and community (`hn:showhn`, `reddit:localllama`, …): share positive/negative, harsh or hostile, promotional tone, polite filler, technical substance, hands-on use, questions. Use it to weigh feedback: 70% positive on X is the baseline, not a signal.
