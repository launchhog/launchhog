# Launch review

**Product:** Kestrel (Kestrel Labs): custom evals and guardrails for AI agents, trained from a plain-language policy description ("vibe-training").

## In one paragraph

Kestrel takes a plain-language description of what your agent should and should not do. From it, the platform generates and validates training data, then trains and deploys a small model that works as an eval or a real-time guardrail. The pitch is that this beats an LLM-as-judge on accuracy, cost and speed. It is for teams already running agents in production. The launch is planned for Product Hunt, so expect a warm thread: on PH about 79% of comments are positive and about 39% are questions (`yb.py platforms`). The idea, the research record and "no labelled data" will land well. You will not be attacked so much as questioned, and the questions will hit exactly what PRODUCT.md marks "Not stated in launch material": how to integrate it, where customer traffic goes, what it costs, and how it differs from the LLM judge or guardrail library a team already runs. The weakest asset is the claims block: the baseline is named two different ways (GPT-5 versus GPT-5-mini), and the three Simulation multipliers come with no context. PH will mostly let that pass. HN or Reddit, if you go there, will not.

## What I read

- **Your project:** `PRODUCT.md`, the only file. There is no code, site or docs, so every statement below about the product comes from that document.
- **Comparable breakouts.** None of the 354 products is an evals or guardrails platform, so I matched on launch shape: closed-source, B2B tools for developers and AI builders that launched on Product Hunt (or reached it) and took #1.
  - **Kilo Code Reviewer:** an automatic AI check on every PR, the closest analogue to "an evaluator on every interaction"; #1 on PH with 788 votes.
  - **Supaboard:** promises "accurate answers"; enterprise and SOC 2 positioning; #1 with 716 votes.
  - **AgentMail:** infrastructure for agents; YC; Launch HN, then PH.
  - **Anything API:** "describe it, we build it and deploy it", the same describe-to-artifact shape as vibe-training; #1 with 672 votes.
  - **Blink Agent Builder:** for agent builders, sold with a "vibe" tagline; #1 with 553 votes.
  - **gstack:** agent verification and guardrail tooling. Its maker is famous, so I weighted it less.
- **Volume read:** the checklist scanned 247 PH replies; I read about 180 of them plus about 20 targeted HN and Reddit comments.
- **Data limits that matter here:**
  - No direct evals or guardrails comparable exists in the data, so "is the need real" rests on adjacent threads.
  - Every comparable succeeded.
  - Four of the six had YC or a famous hunter behind them.
  - PH praise is mostly polite, so treat it as a baseline, not a signal.

## The product itself

- **Who it is for, and what they do today:** teams shipping chat, voice or document agents who need to score or block agent behaviour in production. Today they do one of three things:
  - run an LLM-as-judge (GPT-5 or GPT-5-mini) on a sample of traffic;
  - write rule-based or regex checks;
  - use a guardrail or eval library or platform. From general knowledge, not in the data: Guardrails AI, NVIDIA NeMo Guardrails, Llama Guard / other safety classifiers, LangSmith, Braintrust, Arize/Phoenix, Galileo.
- **Is the need real? Mixed, with thin direct evidence.**
  - No comparable is an eval product. Still, several PH commenters on agent products asked unprompted for exactly this:
    - Blink: "best practice is a run ledger (all tool I/O + model/version pinning), budgeted tool policies (timeouts/quotas), and eval gates before deploy" ([PH](https://www.producthunt.com/products/blink-21/launches/blink-agent-builder))
    - Supaboard: "How do you address hallucinations and protect users from plausible but incorrect data? Do you use guardrails?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
    - AgentMail: "what happens if an agent gets compromised or starts acting weird? How do you stop it from sending spam or leaking data?" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail))
  - The other side is "I can build this myself" (AgentMail on HN): "I am 99% certain I could build to parity in a weekend using Cloudflare without the the pricing limitations." ([HN](https://news.ycombinator.com/item?id=46815746))
  - Inference: the worry is widely shared, but the willingness to pay for a separate platform is not shown in this data.
- **Already out there:**
  - **LLM-as-judge with a frontier model:** zero setup and flexible. You are ahead on cost per call and on coverage of all traffic (your claim). You are behind on familiarity, and on the fact that a judge prompt is editable in seconds.
  - **Guardrail libraries** (Guardrails AI, NeMo Guardrails; general knowledge): open source and self-hostable. You are ahead on custom policies without writing rules; behind on openness and self-hosting (not stated).
  - **Off-the-shelf safety classifiers** (Llama Guard and similar; general knowledge): free and local, but generic categories. You are ahead on business-specific policy.
  - **Eval/observability platforms** (LangSmith, Braintrust, Arize; general knowledge): they own the tracing and dataset workflow. You are ahead on trained per-policy models; behind on integrations and ecosystem.
  - **Do-nothing:** sample 1–5% of traffic with a cheap judge and accept the miss rate.
- **What got comparables picked up:**
  - **A pain stated in one line and tied to a trigger** (Kilo: "runs automatically when you open a PR"). You: partly. "Train an eval from a description" is clear; the trigger, i.e. where it sits in the agent loop, is missing.
  - **Free to use on day one** (Kilo: free with open models). You: have ("free to try"), but limits are not stated.
  - **Existing users vouching in the thread** (Kilo's extension users; Supaboard's customers). You: `[fill in: do you have design partners who will comment?]`
  - **A big-name hunter or #1 by platform feature** (Garry Tan hunted Blink and Anything API; fmerian hunted Kilo and Supaboard). You: unknown.
  - **A PH-only offer** (Supaboard: an extra 30 days for sign-ups within 24h). You: missing.
  - **Enterprise trust markers** (Supaboard showed SOC 2 / HIPAA notes and customer logos). You: missing from launch material.
- **What would stop a willing user:**
  - no stated integration path (SDK/API/frameworks);
  - no statement of where traffic and policies are stored or whether self-hosting exists;
  - no published prices;
  - a closed, hosted model sitting inline on every production request (latency and availability dependency).

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No integration story: how the guardrail sits in the agent loop, SDK/API, supported frameworks | PRODUCT.md: "Integration method … Not stated"; Supaboard drew "Do we have to integrate it into our tool? Or how does it work?" (obj. 2) | Blocks adoption | A quickstart page with a 10-line code sample and framework list `[fill in]`; 1–3 days |
| ★ No data-handling or hosting statement | PRODUCT.md: "Hosting and where data goes: Not stated"; Supaboard drew a top-voted privacy question (obj. 3) | Blocks adoption (enterprise) | One paragraph: where models run, retention, training on customer data, VPC/self-host `[fill in]`; 1 day |
| ★ Headline numbers are inconsistent and unsourced | GPT-5 (post) vs GPT-5-mini (site); LLM judge "around 100ms" vs yours "under 100ms"; Simulation 15x/7x/100x "without further context" (obj. 6) | Hurts credibility | Pick one baseline, link the paper's table, state dataset and failure definition; drop or footnote multipliers you cannot source; 1 day |
| No way shown to correct a wrong guardrail (false positives, feedback, override) | Not in PRODUCT.md; Kilo drew false-positive and "learn from rejections" questions (obj. 4) | Hurts | Document the edit/retrain/threshold loop, or say it is not there yet `[fill in]`; docs 1 day |
| No demo video or zero-signup example | PRODUCT.md: "Demo video and docs: Not stated" | Hurts | 60-second video: policy text → trained guardrail → blocked example; 2–3 days |
| No visible prices or free-tier limits | Pricing page exists, but prices not given (obj. 7) | Hurts | Put per-call or per-model price and free limits on the page; 1 day |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first

Expect a warm PH thread. Most "objections" will arrive as polite questions under a "Congrats on the launch!" opener. Backtests against real launches put two in three of the first five in the real thread, and about one in three of the rest.

### 1. "How is this different from just using GPT-5 as a judge, or Guardrails AI / NeMo Guardrails / Llama Guard / LangSmith evals?"
- **How likely:** Very likely. Four of the six comparables drew "why not X" with three or more comments, and you are entering a named, crowded category.
- **Seen on comparables:** 4 of 6.
  - AgentMail: "So how is this different from just using SES or Sendgrid? I've been hacking together SES for an agent project and it kinda works but feels like im fighting it the whole time. What am I missing here" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail))
  - Anything API: "What the difference between this and just asking claud code to create an api for this this site?" ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
- **Does it apply to you?** Yes. PRODUCT.md argues only against LLM-as-judge and names no other alternative. The rival names above are from general knowledge, not in the data.
- **Do before launch:** add a short comparison on the site against (a) a frontier LLM judge, (b) rule/library guardrails, (c) generic safety classifiers. A Supaboard commenter asked for exactly this: "Maybe you should add a comparison with other AI BI solutions?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
- **Prepared answer:** "An LLM judge works, but it is expensive and slow enough that most teams only score a sample. Kestrel trains a small model for your specific policy, so it can run on every interaction. Against GPT-5-mini as judge we measured [fill in: exact numbers, dataset, link to paper]. Libraries like [fill in] are great for generic checks. We're for business-specific policies you can describe but not easily write rules for."

### 2. "How do I plug this in? SDK, API, does it work with LangGraph / OpenAI Agents SDK / my voice stack?"
- **How likely:** Very likely. how_it_works was the top bucket, at 28% of comments on average and on all six comparables. Your integration method is "Not stated".
- **Seen on comparables:** 6 of 6 drew how-it-works questions.
  - Supaboard: "sounds great! Do we have to integrate it into our tool? Or how does it work?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
  - Supaboard: "Sounds amazing. Context is the most important factor. Can you share what platforms do you connect with?" (8 pts, [PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
- **Does it apply to you?** Yes. PRODUCT.md: "Integration method (SDK, API, supported agent frameworks): Not stated in launch material."
- **Do before launch:** publish a quickstart showing the guardrail call inline (request → Kestrel → allow/block) and the eval call offline, plus a list of supported frameworks and voice platforms.
- **Prepared answer:** "You call the deployed model via [fill in: REST API / SDK in Python, TS] before the agent's response goes out (guardrail) or on logged interactions (eval). We have examples for [fill in: frameworks]. Quickstart: [fill in: link]."

### 3. "Where does our agent traffic go? Do you store it, train on it, can we run it in our VPC?"
- **How likely:** Likely. It was a top question on Supaboard (7 pts) and drew comments on 5 of 6 comparables, though it was heavy on only one. You are clearly exposed: you sit on every production interaction and hosting is "Not stated".
- **Seen on comparables:**
  - Supaboard: "What about data and safety? How do you operate with information and its storage?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
  - AgentMail: "what gets indexed, what stays private, and how does it compare to just storing raw emails" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail))
- **Does it apply to you?** Yes. PRODUCT.md: "We do not say whether models run in our cloud or can be self-hosted, or how customer agent traffic and policies are stored."
- **Do before launch:** a "Security & data" section covering where models run, retention, whether customer data trains anything, self-host/VPC availability, and compliance status.
- **Prepared answer:** "Models run in [fill in]. We keep [fill in: what, how long] and [fill in: do / do not] use customer traffic to train anything except your own model. Self-hosting / VPC is [fill in: available on enterprise / on the roadmap]. Compliance: [fill in]."

### 4. "What happens when the guardrail is wrong and blocks a legit user? Can I correct it, and does it learn from that?"
- **How likely:** Likely. Kilo drew it twice in the same thread. For a blocker sitting in production, a false positive is user-facing, so you are more exposed than a PR reviewer.
- **Seen on comparables:**
  - Kilo: "also how it handles false positives. nothing worse than an ai reviewer flagging stuff that's actually fine." ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
  - Kilo: "How does the AI understand our team’s specific coding standards and architectural decisions over time? (And can it learn from accepted vs. rejected suggestions?)" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
- **Does it apply to you?** Yes. PRODUCT.md describes no threshold, override, feedback or retraining loop, and "Known limitations: None stated."
- **Do before launch:** document how a user edits the policy and retrains, whether there is a confidence threshold or a "flag, don't block" mode, and whether flagged examples can be fed back. If none exist yet, say so.
- **Prepared answer:** "You can [fill in: adjust the threshold / switch to flag-only / add examples and retrain in minutes]. We recommend starting in eval mode on live traffic before turning on blocking. Feedback-driven retraining is [fill in: available / planned]."

### 5. "How does 'vibe-training' actually work? How do you know the synthetic data is right, and what does 'multi-agent debate' check?"
- **How likely:** Likely. Mechanism questions came up on all six comparables. Your doc names three mechanisms (synthetic data, multi-agent debate, SLM training) without explaining any of them.
- **Seen on comparables:**
  - Anything API: "This is pretty cool. Btw when the agent generates the API endpoint, how deterministic is the execution layer? Is the AI only used during the build phase and the runtime stays fully scripted?" ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
  - Supaboard: "Congrats on the launch! How do you address hallucinations and protect users from plausible but incorrect data? Do you use guardrails?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
- **Does it apply to you?** Yes. Base model "not stated beyond" the NVIDIA Nemotron/NIM blog; debate validation undescribed.
- **Do before launch:** one paragraph in the maker comment and on the site: what the debate agents check, what base model size the SLM is, and how a user can inspect the generated training examples. Link the April 28 paper.
- **Prepared answer:** "From your policy we generate positive and negative examples, including edge cases. Several model agents argue over each label and we drop the ones they can't agree on. We then fine-tune a [fill in: size/base] model. You can [fill in: review/export the generated data]. Full method: [fill in: paper link]."

### 6. "43% fewer failures versus what: GPT-5 or GPT-5-mini? On whose data? And isn't 100ms already your number?"
- **How likely:** Possible on PH, Likely if you post to HN or Reddit. claim_doubt was only 0.8% of PH comments across the comparables, but bold claims did get named ("The "100% accuracy" claim is bold"). Your own material is inconsistent.
- **Seen on comparables:**
  - Supaboard: "The "100% accuracy" claim is bold - I like it!" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
  - Blink: "The claim about recreating Cursor and Perplexity in minutes is bold. Does it actually generate production ready code, or does it need significant cleanup and debugging afterward?" ([PH](https://www.producthunt.com/products/blink-21/launches/blink-agent-builder))
- **Does it apply to you?** Yes, on three counts:
  - The post says GPT-5 as judge and the site says GPT-5-mini.
  - The LLM judge is described as "around 100ms per call" while yours is "under 100ms", which reads as roughly equal speed.
  - The Simulation figures (15x, 7x, 100x) are "stated without further context".
- **Do before launch:** pick one baseline and use it everywhere. State the benchmark and what counts as a "failure". Give both latencies with conditions. Footnote or remove the Simulation multipliers unless you can source them.
- **Prepared answer:** "The comparison is against [fill in: GPT-5 / GPT-5-mini] as judge on [fill in: dataset, n]. 'Failure' means [fill in]. Latency: [fill in: p50/p95] vs [fill in] for the judge. The full table is in [fill in: paper link]."

### 7. "What does it cost after the free trial: per call, per model, per seat?"
- **How likely:** Possible. price_license was 3.8% on average, with three or more comments on only one comparable. But you show no numbers, and a Supaboard user later publicly balked at cost.
- **Seen on comparables:**
  - Supaboard: "spending 5k a month on data analytics is quite costly" ([Reddit](https://www.reddit.com/comments/1r3jsvx/))
  - Kilo was praised for the opposite: "Love the open source angle of Kilo Code and the transparent pricing model" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
- **Does it apply to you?** Yes. "Specific prices were not given in the launch material."
- **Do before launch:** put the unit price and free-tier limits on the Pricing page, and state the cost per million calls next to the "8x lower cost" claim.
- **Prepared answer:** "Free tier: [fill in: limits]. After that [fill in: price per 1k calls / per trained model]. Enterprise adds [fill in]."

### 8. "Is this two products? Do I need Simulation to use Evals & Guardrails?"
- **How likely:** Possible. This is inferred from your two product lines plus the PH habit of asking "can I use just one part". Kilo drew a per-repo configuration complaint, but no comparable drew this exact question.
- **Seen on comparables:** Kilo: "I can't seem to find a way to have different reviews for different repos with different options/models/prompts." ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
- **Does it apply to you?** Partly. PRODUCT.md calls Simulation "the second product line", and its "Detailed inputs and outputs" are "Not stated".
- **Do before launch:** make the PH page about Evals & Guardrails only, with one line saying Simulation exists separately.
- **Prepared answer:** "Yes, Evals & Guardrails stands alone. Simulation is a separate product for pre-production testing; [fill in: whether they share an account or plan]."

## Also likely to come up

1. "Can I keep separate guardrails per agent, per environment or per customer workspace?" Buyer question; Kilo drew the per-repo version.
2. "How long from writing the policy to a deployed model, really? What does 'in minutes' mean?" Buyer question. A Supaboard commenter asked "What do you mean by no waiting? What time is needed still to provide a result?"
3. "Does it work with voice agents, e.g. Vapi / Retell / LiveKit, and on transcripts or audio?" Buyer question. The doc says "voice … agents" but names no platform. Rival names are from general knowledge.
4. "Does it replace our human QA reviewers, or just triage for them?" Buyer question on replacing versus assisting the person.
5. "Can I see what training data it generated and export the model or the data?" Buyer question, and also the "how it works under the hood" line.
6. "Why train a small model at all, rather than a classifier on embeddings or a cheaper judge like GPT-5-nano?" This is "why this component, not the popular one"; the rival names are general knowledge.
7. "Isn't this just Llama Guard fine-tuned with synthetic data?" The "not new" premise line; general knowledge, possible.
8. Wishes: "Slack/PagerDuty alerts when a guardrail fires; a dashboard of blocked interactions; self-hosted weights." Supaboard drew a Slack-alerts request; the rest are inferred.
9. "What's on the roadmap: more modalities, simulation-to-guardrail loop, open weights?" Buyer question.
10. "I tried it and the guardrail flagged my perfectly fine test message." The day-one wrong result someone will post; inferred from obj. 4. Test your own demo policies hard.
11. "'Vibe-training' is a cringe name for fine-tuning." This one is about the post and the name. Blink's "vibe code" tagline went to #1 on PH, so the risk there is low; on HN it is higher (inferred).
12. "Who is behind this and what's your funding?" Low on PH; the doc says "Funding: Not stated". Your public papers answer most of it.

## What people will praise — from comparables and from your product

| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | Nearly every PH thread opens this way. Supaboard: "Congrats to the team on shipping this!" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard)) | Yes |
| The idea: a real problem for agent builders | AgentMail: "Ok this is actually solving a problem we hit last month." ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)) | Yes |
| Works when tried: a concrete catch | Kilo: "Literally yesterday, Kilo Code Reviewer saved me from pushing a silly but hard-to-notice bug to our production docs system!" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)) | Partly: only if early users post real blocked cases `[fill in]` |
| The approach: hybrid and production-minded | Anything API: "The hybrid approach of combining deterministic scripts with AI reasoning is really smart for production reliability." ([PH](https://www.producthunt.com/products/notte/launches/anything-api)) | Yes: small trained model instead of a big judge |
| Quick to get going: describe it, get the artifact | Anything API: "I just used this for my platform One Pager and I gotta say wow!" ([PH](https://www.producthunt.com/products/notte/launches/anything-api)) | Yes: "in minutes", no labelled data |
| Free to start | Kilo's first comment led with "completely free" models ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)) | Yes ("free to try") |
| A personal use for it | Kilo: "This could be huge for junior devs on my team." ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)) | Yes |
| Covers every interaction, not a sample | Inferred from your product; defenders' answer to obj. 1 | Yes |
| Research-backed team with public papers | Inferred from your product (public papers and earlier open framework) | Yes |
| Business-specific policies, not generic scorers | Inferred from your product | Yes |

## Launch route

- **How the closest comparables spread:**
  - Kilo Code Reviewer: PH-first → ignited on PH, day 0, featured by the platform. 788 votes, 144 comments; hunted by fmerian. The first comment named the trigger, stressed free models, and asked "what's your biggest code review pain?".
  - Supaboard: PH-first → PH, day 0, platform. #1 with 716 votes and 126 comments. The first comment opened with "we spoke to hundreds of data teams", and a 24-hour PH-only extra 30 days of trial drove sign-ups.
  - Anything API and Blink: PH #1 (672 and 553 votes), both hunted by Garry Tan.
  - AgentMail: Launch HN, 169 points and 169 comments → ignited on X via an influencer demo; PH later.
  - Pattern: four of the six started and caught fire on PH on day 0. The one HN-led launch needed YC backing and a viral demo on X.
- **Recommended order:**
  1. **Product Hunt first**, as planned. It matches the comparables and your enterprise/demo-booking funnel. If you can get a known hunter, use one; otherwise rely on the platform feature, as Kilo and Supaboard did.
  2. **Then, only after fixing the claims (gap ★3), a Show HN or r/MachineLearning post about the April 28 research**, framed as the method rather than the product. HN will check the baseline and the numbers; do not go there with GPT-5 on one page and GPT-5-mini on the other.
  3. **If someone on the team already has an X audience in the agent space**, post a 60-second clip of policy text → trained guardrail → a blocked bad reply. That kind of demo carried AgentMail.
- **First post:**
  - Title options:
    - "Kestrel — Describe a policy, get a trained guardrail for your AI agent"
    - "Kestrel — Evals and guardrails that run on every agent interaction"
    - "Kestrel — Replace LLM-as-judge with a custom small model in minutes"
  - First comment (from Noam, written by him):
    - the pain in one line (judges are too costly to run on all traffic, so failures go unseen);
    - the three steps (describe → we train → deploy);
    - one honest number with its baseline and a link to the paper;
    - where it plugs in;
    - what data you keep;
    - free-tier limits;
    - a PH-only offer `[fill in]`;
    - and a question back to readers, e.g. "what policy does your agent break most?".

## Pre-launch checklist

1. ★ Publish an integration quickstart: SDK/API, code sample, supported frameworks and voice platforms.
2. ★ Publish a data and hosting statement: where models run, retention, training use, VPC/self-host, compliance.
3. ★ Make the numbers consistent: one baseline (GPT-5 or GPT-5-mini), dataset and failure definition, both latencies with conditions, and a link to the paper. Source or footnote the Simulation 15x/7x/100x figures.
4. Document what happens when a guardrail is wrong: threshold, flag-only mode, edit and retrain.
5. Put prices and free-tier limits on the Pricing page.
6. Record a 60-second demo video, and prepare one example policy a visitor can try without setting anything up.
7. Add a short comparison against LLM-as-judge, guardrail libraries and safety classifiers.
8. Scope the PH page to Evals & Guardrails; mention Simulation in one line.
9. Test sign-up, policy → model training and the "minutes" claim end to end on a fresh account, under load.
10. Check the name. "Kestrel" is also the name of ASP.NET Core's built-in web server (general knowledge, not in the data). Make sure searches and the PH page say "Kestrel AI agent guardrails" or similar `[check: trademark and domain]`.
11. Credit what you build on: if the launch-day SLMs use NVIDIA Nemotron or another base model, say so `[check]`.
12. Line up design partners or early users who can post a real blocked or caught case in the thread `[fill in]`.

Follow-ups I can do: draft the PH first comment and tagline, or go deeper on any objection (e.g. a Show HN plan for the research paper).
