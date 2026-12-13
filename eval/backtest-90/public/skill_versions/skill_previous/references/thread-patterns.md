# What launch threads are made of

The reactions that fill launch threads for indie AI products, in nine groups. Walk the whole list once, after you have read the comparables. For every line decide **likely** (comparables drew it and this product is exposed), **possible**, or **no**. The names in brackets are `yb.py checklist` buckets to look at; follow up with `comments <ids> --grep`. A line being on this list is not evidence: the comparables' comments and the product's own facts are.

## 1. The point of it [value_taste, nothing_new, waste_dystopia]
- "Why would I want this?" The plain way is good enough: typing it, a script, search, a book, the built-in setting.
- "This is not new." An old idea with a new name; a known product already did it; "no moat", "the big vendor will add this".
- "Why does this need an LLM?" A deterministic tool (search, an index, a regex, a small classifier) would be smaller, cheaper and would not make things up.
- "Overkill." Tokens, energy or money burned on something trivial.
- "I do not want this in my life." De-skilling, work following you everywhere, a machine telling a person what to do, AI in one more place. Strong on HN when the product puts an AI between a person and a simple act.
- "That is not the bottleneck." The hard part of the job sits where the product does not reach: selling and trust, not operations; manufacturing, not layout; reviewing, not typing.
- "If it works, why are you selling it?" Asked of anything that promises to earn money or run something on its own: "why not run it yourselves", "show your own results".
- "A crowded shelf." The tenth one of these this month, most of them thrown together; why another?
- "Who pays for this trick?" When the product leans on a shared resource or on a gap in someone else's pricing (keeping a vendor's cache warm, a subscription used through a side door, scraping): "you make it worse for everyone else", "the vendor will close this".
- The whole category. When the product does something people hold to be human (writing, art, judgement, company, bringing up children), part of the thread is about AI itself and not this product: "LLMs only copy", "this is depressing", "more machine output for everyone to wade through". It deserves one line and a calm prepared answer, rarely a place in the first five.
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
- "How does it decide?" For every choice the product makes by itself (routes, picks, ranks, learns, remembers, fails over, sets priorities): the rule, and the edge. How it chooses when two things conflict, how far back or how much it keeps, how often it refreshes, what it does at the limit, how fine-grained the control is.
- "Does it fit what I already run?" The harness, config, file formats, skills and protocols readers already have; whether it speaks the standard its neighbours speak.
- "Does it cover my corner?" Niche, local, non-English or unusual cases of the job.
- "What does it cost to run?" Tokens per task, caching, rate limits, quota.

## 4. Why not X [why_not_x, named alternatives]
- The incumbent, or the best-known open-source project in the niche.
- The do-nothing alternative: a setting, flag or habit that makes the product unnecessary ("just turn the prompts off", "just use a smaller model that fits").
- The plainer mechanism: an operating-system feature, a second user account, a cron job, a shell alias, telling the existing tool to do it.
- The platform's own feature, shipped or announced.
- The neighbouring tool that community already runs.
- For model and infrastructure launches: the standard stack people will benchmark against.
Name them. One objection can carry several names; in a crowded niche list every rival a reader of that community would know, and say plainly what yours does that they do not.

## 5. Wishes [feature_request]
- A named client, model, provider or integration.
- The next step in the job. Where the product hands the work back, people ask it to carry on: from the layout to the assembled board, from dictation to meeting notes or driving the computer, from the agent run to a live view of what it is doing.
- A knob: "let me trade A for B" (more memory for speed, a longer context, a cheaper model).
- The other mode. If it does the thing for you, some want it only to assist; if it only assists, some want it to act.
- Team or shared use of a single-user tool.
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
- The weak spot of the part it is built on shows through: a small model that is poor at tool calls or code, an LLM rewrite that changes the meaning, jokes or personas that all sound alike or flatter the user, speech that mangles names, text that reads machine-translated. Name the component; users will post the example.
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
- The slogan read against you: the headline comparison turned around ("as fast as software": software is slow and bloated), a claimed backer or number picked apart.
- Hype fatigue: one of many look-alikes in a wave; "wait and see"; "a week-old project".
- Suspected astroturf, paid promotion, bought stars; "how did this reach the front page".
- The community's self-promotion rules.
- Thread drift. When the product touches a sore subject (a vendor's limits or prices, AI replacing a craft), much of the thread argues about that subject and not the product. Say so, and prepare one neutral line.

## 9. Price [price_license]
- No price on the page, an unclear unit, "free now, and later?".
- Too expensive against a named alternative or a flat-rate plan.
- Free-tier limits.
- The pricing model itself: "why keep paying for something that runs on my own machine?", a fee per device, per seat or per use for what feels like a one-off; people ask for a single price and what happens to their copy if they stop paying.

## Where each group shows up
- Hacker News leads with 1, 2, 4 and 8.
- r/LocalLLaMA and similar subreddits: 2, 3 ("will it run on my card"), 4 and 6.
- Product Hunt: 3, 5 and 9, plus a polite comparison with one named rival.
- X: praise and reposts of the demo; criticism arrives as quote-posts about 1 and 8.
