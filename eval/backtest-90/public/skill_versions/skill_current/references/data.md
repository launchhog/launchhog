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
