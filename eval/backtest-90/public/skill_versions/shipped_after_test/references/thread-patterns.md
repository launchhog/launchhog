# What launch threads are made of

The reactions that fill launch threads for indie AI products, in nine groups. Walk the whole list once, after you have read the comparables. For every line decide **likely** (comparables drew it and this product is exposed), **possible**, or **no**. The names in brackets are `yb.py checklist` buckets to look at; follow up with `comments <ids> --grep`. A line being on this list is not evidence: the comparables' comments and the product's own facts are.

## 1. The point of it [value_taste, nothing_new, waste_dystopia]
- "Why would I want this?" The plain way is good enough: typing it, a script, search, a book, the built-in setting.
- "This is not new." An old idea with a new name; a known product already did it; "no moat", "the big vendor will add this".
- "Why does this need an LLM?" A deterministic tool (search, an index, a regex, a small classifier) would be smaller, cheaper and would not make things up.
- "Overkill." Tokens, energy or money burned on something trivial.
- "I do not want this in my life." De-skilling, work following you everywhere, a machine telling a person what to do, AI in one more place. Strong on HN when the product puts an AI between a person and a simple act.
- "Not for people like me." It needs hardware, a budget or a plan most readers do not have.
- The sums. Against what people already pay for (a flat-rate or subsidised subscription, a free tier, the open-source option), is it really cheaper or better?

## 2. Proof [claim_doubt, demo_scrutiny]
- "Benchmarks or it did not happen." No numbers, no held-out test, no baseline.
- "Your baseline is unfair." The thing you compare against was untuned, old or misconfigured; "I get the same from X when it is set up properly".
- "I cannot reproduce it." Method, hardware, settings or scripts are missing.
- "Your own numbers hurt you." A table, chart or example in the launch material that shows it failing often, gaining little, or sitting inside the noise. Readers turn the maker's material against the maker.
- "Is the effect real or noise?" Single runs, no statistics.
- "Is the demo real?" Edited video, hand-picked samples, output that only looks clean at thumbnail size.
- "Compared with the previous version, or with what I already run?"

## 3. Plain questions [how_it_works, use_case, requirements]
- "What is this for?" Use cases, who uses it and when. Asked whenever the pitch describes a capability and not a job.
- "Is this the same as <familiar thing>?" A word in the pitch that readers map to something else (is it an LLM? is it just RAG? is it the open version of X?).
- "How does <named mechanism> work?" Every mechanism the product names without explaining; every number without a method.
- "Will it work for me?" Minimum hardware, which variant to pick for my set-up, my OS, client or account, what I have to buy, physical set-up (where the device, microphone or camera goes).
- "What happens when…" it is wrong, an action fails, a token expires, I am offline, two things conflict. Can I preview, confirm or undo?
- "What does it cost to run?" Tokens per task, caching, rate limits, quota.

## 4. Why not X [why_not_x, named alternatives]
- The incumbent, or the best-known open-source project in the niche.
- The do-nothing alternative: a setting, flag or habit that makes the product unnecessary ("just turn the prompts off", "just use a smaller model that fits").
- The platform's own feature, shipped or announced.
- The neighbouring tool that community already runs.
- For model and infrastructure launches: the standard stack people will benchmark against.
Name them. One objection can carry several names.

## 5. Wishes [feature_request]
- A named client, model, provider or integration.
- Local or bring-your-own model for a hosted product; a hosted or API version of a local one.
- The neighbouring use: "the same thing for <another domain>".
- Gaps in the content or data the product ships with.
- Export, API, CLI, self-hosting, mobile, team use.
- Ideas for building it better (HN and r/LocalLLaMA readers propose architectures).
- On Product Hunt: discount codes, lifetime deals, free-plan limits, "when is <platform> coming".
- For free projects: "add a donate button", "how will you fund this".

## 6. It broke, or it is not good enough [doesnt_work, performance, site_signup, demo_scrutiny]
- Install or first run fails on a common set-up: Windows, an older CPU, low VRAM, a clean machine.
- Sign-up, login, rate limits or the hosted demo fall over under launch traffic.
- Quality in users' hands: worse than the incumbent on a concrete task, loses detail, loops, slow.
- The showcase gets inspected: flaws in the hero screenshot, the sample outputs, the example in the README.
- The landing page itself: scroll-jacking, broken on mobile, heavy, specifics hard to find.
- Weight: download size, Electron, memory.

## 7. Trust [privacy_security, legal_ethics, who_is_behind]
- What leaves the machine; keys; permissions; "how do I sandbox this?".
- Who is behind it: no team page, anonymous makers, where the company is based, a claimed backer or affiliation readers cannot verify.
- Licence, open-source status, whether it stays free.
- Safety of the act itself, when the tool approves things, spends money, or gives medical, legal or survival advice.

## 8. The post, the name, the hype [launch_post, name]
- "This reads AI-written": the post, the README, the landing page or the maker's replies; "vibe-coded".
- The name: taken, confusable, unsearchable, or part of a naming fashion people are tired of.
- Hype fatigue: one of many look-alikes in a wave; "wait and see"; "a week-old project".
- Suspected astroturf, paid promotion, bought stars; "how did this reach the front page".
- The community's self-promotion rules.
- Thread drift. When the product touches a sore subject (a vendor's limits or prices, AI replacing a craft), much of the thread argues about that subject and not the product. Say so, and prepare one neutral line.

## 9. Price [price_license]
- No price on the page, an unclear unit, "free now, and later?".
- Too expensive against a named alternative or a flat-rate plan.
- Free-tier limits.

## Where each group shows up
- Hacker News leads with 1, 2, 4 and 8.
- r/LocalLLaMA and similar subreddits: 2, 3 ("will it run on my card"), 4 and 6.
- Product Hunt: 3, 5 and 9, plus a polite comparison with one named rival.
- X: praise and reposts of the demo; criticism arrives as quote-posts about 1 and 8.
