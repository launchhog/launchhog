# Launch review

**Product:** Kestrel: Evals & Guardrails. You describe a policy in plain language and get back a custom small-model eval or guardrail.

## In one paragraph
Kestrel is a hosted, closed-source platform for teams running AI agents in production. You write in plain language what your agent should and should not do. Kestrel then generates training data, checks it with a "multi-agent debate", trains a small language model (SLM) and deploys it as an evaluator or a real-time blocker (`PRODUCT.md`, "Features" and "How it works"). The main launch is Product Hunt (`PRODUCT.md`, "What we have ready for launch"), and Product Hunt threads are warm: 79% positive and only 2.5% negative in the dataset's platform benchmark. **Expect a friendly thread made mostly of questions, not attacks.** The idea will land with people who have felt the pain of LLM-as-judge: no labelled data, "minutes" to a model, cheap enough to run on every interaction. Your own launch material is the weak point. The doc gives no integration method, no hosting or data-flow statement, no prices, no false-positive rate and no limitations. It also names the baseline as GPT-5 in the post but "GPT-5-mini" on the website. Its latency argument undercuts itself: it describes the LLM judge as "around 100ms per call" and your guardrail as "under 100ms". On Product Hunt those gaps turn into the top questions ("how do I plug it in, where does my data go, how is this different from just using a cheap LLM judge?"). If you also post to Hacker News, the same gaps turn into the top attacks: benchmark doubt, "fine-tune it yourself in a weekend" and "who checks the checker?". Most of the fixes are edits to the launch page and the first comment, not product work.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, landing page, docs or demo to check, so every statement below about Kestrel comes from that document.
- **Comparable breakouts.** The dataset has no evals or guardrails product, so I matched on closed-source, hosted developer infrastructure from funded startups that make accuracy, speed or cost claims and launched on Product Hunt or HN:
  - **Mercury 2** (Inception Labs): a closed, research-led startup selling a faster and cheaper model tier against bigger LLMs, which is the same shape as your "SLM beats GPT-5 judge" claim. 222 comments; HN 351 points.
  - **AgentMail** (YC): a closed infrastructure API for agent builders. Launched on HN and Product Hunt. 677 comments.
  - **Kilo Code Reviewer:** an automated quality check for AI-era development. Launched on Product Hunt (#1 of the day, 788 votes). 53 comments.
  - **Anything API** (Notte, YC): "describe what you need → we build and deploy it". This has the same describe-to-artifact shape as yours. Product Hunt #1, 672 votes. 69 comments.
  - **Supaboard:** a closed tool that claims "accurate answers" and launched on Product Hunt. 74 comments, used for Product Hunt question patterns only. Its Reddit comments look promotional and I ignored them.
  - I scanned about 735 HN and Reddit replies and 179 Product Hunt replies with `checklist`. I read about 150 comments in full and ran cross-dataset greps for "judge", "guardrail", "eval" and "fine-tune".
- **Data limits that matter here:**
  - No comparable is an evals, guardrail or observability product, so objections specific to that niche (false-positive rates, "who evaluates the evaluator") are inferred from the closest neighbours and marked as such.
  - The cross-dataset grep found almost no discussion of LLM-as-judge. The alternatives I name in that space come from general knowledge, not from the data.
  - All comparables succeeded, and most had funding or a known backer: YC, a $50M seed, the GitLab co-founder.
  - The doc dates the research paper "the day before launch (April 28, 2026)", but this review is written in December 2026. Model generations moved during 2026: comparables' commenters already cite Opus 4.6, Sonnet 4.6 and GPT-5.3-Codex by February. A GPT-5 or GPT-5-mini baseline may read as dated by your launch day. `[check: actual launch date, and whether the baseline is still current]`

## Likely objections, most likely first
Ranked for a Product Hunt launch, where the Product Hunt comment patterns of the comparables were: how-it-works questions 26.5% of comments (3+ comments on 4 of 5 comparables); "tried it and it failed" 18.5%; "why not X" 14%; price 10.7%. HN would add benchmark doubt and "no moat" (objections 5 and 8).

### 1. "What's the difference between this and just using GPT-5-mini (or Llama Guard / Guardrails AI) as a judge?"
- **Seen on comparables:** Product Hunt and HN both drew it on 3 of 5 comparables.
  - Supaboard: "Could you tell me what's the difference between supaboard and creating such ai knowledge base in manus ai or chat gpt for example?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard))
  - Anything API: "What the difference between this and just asking claud code to create an api for this this site?" ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
  - AgentMail drew the same on PH, "So how is this different from just using SES or Sendgrid?" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)), and as the top HN reply: "The moat for SaaS is gone." ([HN](https://news.ycombinator.com/item?id=46815746), 12 replies).
- **Does it apply to you?** Yes, strongly. Your whole pitch is defined against something people already run: a frontier LLM as judge (`PRODUCT.md`, "What it is"). The alternatives readers will name, *from general knowledge, not in the data*:
  - the do-nothing option: keep the LLM judge and sample traffic, or switch to a cheaper mini or flash judge;
  - open guardrail models such as Llama Guard and ShieldGemma;
  - guardrail frameworks such as NVIDIA NeMo Guardrails and Guardrails AI. Readers will notice the overlap, because your own blog uses NVIDIA NIM (`PRODUCT.md`, "Infrastructure").
  - eval platforms such as Braintrust, LangSmith, Arize, Patronus, Galileo, Promptfoo and DeepEval;
  - prompt-injection filters such as Lakera;
  - DIY fine-tuning. Unsloth Studio, which *is* in the dataset, was praised on Reddit for bringing synthetic data generation and training into one tool.
- **Do before launch:** Add a three-column "vs. LLM judge / vs. off-the-shelf guardrail model / vs. Kestrel" block to the launch page and the first comment. Say plainly what only you do: a model trained on *your* policy from a description, with no labelled data. Do not write "state of the art"; it invites the next objection.
- **Prepared answer:** "An LLM judge is the right starting point, and we used one too. Our issue was that at production volume you end up sampling, so failures in the unsampled traffic go unseen. Off-the-shelf guardrail models cover generic categories; Kestrel trains a model on your own policy text. On our comparison it had [fill in: failure-rate and cost numbers, with the exact baseline model and dataset]."

### 2. "How does it actually work? It trains on data it generated itself, so who checks the checker?"
- **Seen on comparables:** On Product Hunt, how-it-works questions were the largest bucket on 4 of 5 comparables.
  - AgentMail: "How do semantic search and reply/quote extraction work end-to-end for an agent developer—what gets indexed, what stays private" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail))
  - Anything API, asking the exact "where is the AI and where is the deterministic part" question your pipeline invites: "how deterministic is the execution layer? Is the AI only used during the build phase and the runtime stays fully scripted?" ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
- **Does it apply to you?** Yes. The doc names three mechanisms and explains none of them (`PRODUCT.md`, "How it works"):
  - "automatic training data generation": by which model?
  - "multi-agent debate validation": which agents, and what happens when they disagree?
  - "custom SLM": which base model and what size? The doc says "not stated beyond" Nemotron/NIM.

  A model trained on synthetic data from an LLM, and validated by LLMs, will draw "so it inherits the teacher's blind spots" from technical readers. That last point is inferred; I found no comparable thread on it.
- **Do before launch:** Put a one-paragraph mechanism and a diagram in the first comment: description → generated examples (by [fill in: model]) → debate (by [fill in: how many agents, which models, decision rule]) → SLM ([fill in: base model, size]) → deploy. Link the April paper from that paragraph, not only from the Research section.
- **Prepared answer:** "The generator writes examples on both sides of your policy, including near-misses. A debate step [fill in: rule, e.g. majority or adjudicator] discards examples the agents disagree on. We then fine-tune [fill in: base model]. The method is in our paper [link]. You can [fill in: inspect / edit / add] the generated examples before training."

### 3. "How do I plug this into my agent, and where do my agent's conversations go?"
- **Seen on comparables:** Product Hunt drew the integration question and the data question on 3 of 5 comparables.
  - Supaboard: "What about data and safety? How do you operate with information and its storage?" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard)), and on the same page: "Do we have to integrate it into our tool? Or how does it work?"
  - Anything API: "How would this work with internal tools? What level permissions are required to create APIs for an admin panel or a CMS?" ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
  - Kilo Code Reviewer: "Does it work as a browser extension or more like Grammarly?" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
- **Does it apply to you?** Yes, and you are more exposed than any comparable. A guardrail sits *inline* on every agent interaction, yet the doc states "Integration method (SDK, API, supported agent frameworks): Not stated" and "Hosting and where data goes: Not stated … We do not say whether models run in our cloud or can be self-hosted, or how customer agent traffic and policies are stored" (`PRODUCT.md`, "How it works"). Your target buyers handle chat, voice and document traffic for enterprises (`PRODUCT.md`, "Who it is for"), and they cannot try a hosted inline blocker without this answer.
- **Do before launch:** Publish a "How to integrate" page with one code snippet (API call or SDK) and the frameworks you support. Add a "Data" paragraph covering where inference runs, what you store and for how long, whether the trained model can be exported or self-hosted, and whether customer traffic is used for training.
- **Prepared answer:** "You call the deployed guardrail via [fill in: API / SDK, frameworks]. Inference runs in [fill in: region / your VPC / our cloud]. We store [fill in] for [fill in], and we do [fill in: do / do not] train on your traffic. Self-hosting: [fill in]."

### 4. "What happens when the guardrail is wrong? False positives block real users. Can I correct it?"
- **Seen on comparables:** Kilo Code Reviewer, the closest "automated quality gate" comparable, drew it repeatedly on Product Hunt.
  - "also how it handles false positives. nothing worse than an ai reviewer flagging stuff that's actually fine." ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
  - The learning-from-feedback version: "How does the AI understand our team’s specific coding standards and architectural decisions over time? (And can it learn from accepted vs. rejected suggestions?)" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer))
  - AgentMail drew the runtime-failure version: "what happens if an agent gets compromised or starts acting weird? How do you stop it from sending spam or leaking data?" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail))
- **Does it apply to you?** Yes. The headline metric is "43% fewer failures", but the doc gives no false-positive rate, no precision or recall, and no word on what a block looks like to the end user. "Known limitations: None stated" (`PRODUCT.md`). A real-time blocker that is wrong is worse than an eval that is wrong, and readers will make that distinction.
- **Do before launch:** Publish precision and recall (or the FP and FN rate) next to the 43% figure. In the first comment, state what happens on a block (fallback message? human handoff? log-only mode?) and whether users can label mistakes and retrain.
- **Prepared answer:** "On [fill in: benchmark], the guardrail's false-positive rate is [fill in] versus [fill in] for the LLM judge. You can run it in [fill in: monitor-only / shadow] mode before blocking. Wrong calls can be [fill in: flagged and fed back into retraining / edited in the policy]."

### 5. "43% fewer failures vs. *which* model? Your post says GPT-5, your site says GPT-5-mini, and 100x / 15x / 7x have no source."
- **Seen on comparables:** Product Hunt drew little benchmark doubt (0.5%), but Mercury 2, the closest "small and fast beats big" comparable, drew it on HN and Reddit.
  - "it seems like they're talking about agentic stuff with benchmarks comparing it to small models, which seems like a pipe dream. I care less about speed with agents and more about correctness." ([Reddit](https://www.reddit.com/comments/1re0zus/_/o7glb5n/))
  - "Other labs like Google have them but they have simply trailed the Pareto frontier for the vast majority of use cases" ([HN](https://news.ycombinator.com/item?id=47146114))
  - One HN commenter listed what Mercury's launch lacked, and a defender conceded the last point: "> testimonials that don't actually read like something used in production … Fair point." ([HN](https://news.ycombinator.com/item?id=47146123))
- **Does it apply to you?** Yes, and here your own numbers hurt you, which is why this makes the top five on one close comparable.
  1. The baseline is inconsistent: "the launch post says … GPT-5 LLM-as-judge; the website labels it 'vs GPT-5-mini'" (`PRODUCT.md`, "Claims and numbers").
  2. You call the LLM judge "too slow … (around 100ms per call)" and sell your guardrail at "under 100ms" (`PRODUCT.md`, "What it is" vs. "Features" 6). Read side by side, the latency advantage disappears. `[check: what the real LLM-judge latency figure is; 100ms looks low for a frontier model and may be a typo]`
  3. The simulation figures "15x … 7x … 100x" are "stated without further context."
  4. "State of the art accuracy" has no benchmark name.
- **Do before launch:**
  - Pick one baseline and use it everywhere, with model version, prompt and date.
  - Name the evaluation set, and say whether it is held out from data your generator produced.
  - Fix the latency sentence, or give both p50/p95 numbers.
  - Remove the three simulation multipliers from launch-day material, or footnote each with its source.
  - Link the paper's results table directly.
- **Prepared answer:** "The baseline is [fill in: exact model + version], prompted with [fill in], on [fill in: dataset, size, held-out or not]. Results: [fill in]. The full table and method are in [paper link]. You can reproduce it by [fill in]."

### 6. "'Free to try', but what does it cost per model and per call? And what happens to my model if I stop paying?"
- **Seen on comparables:** On Product Hunt, price questions came up on 4 of 5 comparables.
  - AgentMail: "What's the actual hard part here that justifies paying for it?" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)), and later on the same page: "Also where can I find the coupon code for developers?"
  - Kilo Code Reviewer was *praised* for the opposite: "Love the open source angle of Kilo Code and the transparent pricing model" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)).
- **Does it apply to you?** Yes. "The website has a Pricing page, but specific prices were not given in the launch material"; only "free to try" and a negotiated enterprise tier are stated (`PRODUCT.md`, "Pricing and licence"). You claim "8x lower cost" with no unit a reader can check.
- **Do before launch:** Put the free-tier limits (number of models, calls per month) and a per-call or per-1k-calls price on the Pricing page. Add one line on model export and ownership. Prepare a Product Hunt-day offer, because Product Hunt threads ask for one.
- **Prepared answer:** "The free tier includes [fill in]. After that it is [fill in: unit price]. The 8x is [fill in: cost per 1k evaluations, ours vs. baseline]. The models you train are [fill in: exportable / hosted only]."

### 7. "I tried it and it didn't work / your server is down."
- **Seen on comparables:** "Tried it and it failed" came up on Product Hunt on 3 of 5 comparables (18.5% of comments).
  - Anything API: "The product itself did not work for me, after trying it twice for the same task." ([PH](https://www.producthunt.com/products/notte/launches/anything-api))
  - Mercury 2's free demo on launch day: "resulted in: "The server is currently overloaded. Please try again in a moment."" ([HN](https://news.ycombinator.com/item?id=47147387))
  - AgentMail's site broke for an HN reader: ""Application error: a client-side exception has occurred while loading www.agentmail.to" ([HN](https://news.ycombinator.com/item?id=46812828))
- **Does it apply to you?** Likely. Your free self-serve flow trains *and deploys a model per user* "in minutes" (`PRODUCT.md`, "Getting started"). That is GPU work per sign-up, and launch-day traffic will queue it. The doc says nothing about training capacity, queueing, or what a user sees while waiting.
- **Do before launch:**
  - Load-test sign-up → describe → train → deploy at launch-day volume.
  - Show a progress state with an honest time estimate.
  - Ship 3–5 pre-trained example guardrails (e.g. "no refunds over $X", "no medical advice") that visitors can test immediately, with no wait.
  - Test every link on a clean browser with WebGL off and on mobile.
- **Prepared answer:** "Training is queued today because of launch traffic. Current wait is [fill in]. Meanwhile, the example guardrails at [link] are live and you can test them right away."

### 8. (HN, if you post there) "No moat. I can generate synthetic data and fine-tune a classifier myself in a weekend."
- **Seen on comparables:** AgentMail's most-replied HN comment: "The moat for SaaS is gone. I am 99% certain I could build to parity in a weekend using Cloudflare without the the pricing limitations." ([HN](https://news.ycombinator.com/item?id=46815746)), echoed on PH: "couldn't you just build this on top of Cloudflare email workers + SES in a weekend?" ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)). Anything API on HN: "This does feel something that I can trust more if it was open source personally" ([HN](https://news.ycombinator.com/item?id=46797065)).
- **Does it apply to you?** Partly. The method is public (your April paper), so readers can see the recipe. The product is closed (`PRODUCT.md`, "Pricing and licence").
- **Do before launch:** Say in the post which parts are open (the paper, and the "Open source" section `[check: does any of it cover the data-generation or debate code?]`) and what the hosted product adds: the debate validation, training infrastructure, serving at <100ms and monitoring.
- **Prepared answer:** "You can. The method is in our paper. What we sell is the part that is tedious to keep running: [fill in: generation + validation + retraining + low-latency serving + monitoring]."

## Also likely to come up
1. "Who is it for? Do I need this if I'm one developer with a chatbot?" (the site speaks to enterprises *and* individuals, `PRODUCT.md`, "Who it is for"; Mercury drew "Genuine question: what kinds of workloads benefit most from this speed?" [HN](https://news.ycombinator.com/item?id=47145486))
2. "Which base model is the SLM, and how big? Why Nemotron and not Qwen / Llama / Gemma?" (the doc says base models are "not stated beyond" the NVIDIA post)
3. "How does it decide? When two rules in my policy conflict, which wins? Is it one model per policy or one per rule?"
4. "Does it work on voice agents? You say voice, but is the guardrail text-only? What's the latency including speech?" (voice is named in "Who it is for"; Mercury drew a voice-latency question, [HN](https://news.ycombinator.com/item?id=47148244))
5. Wish: "Let me see and edit the generated training examples before you train." (inferred from your describe-to-model flow; Kilo users asked for the same kind of control: "I can't seem to find a way to have different reviews for different repos with different options/models/prompts.")
6. Wish: "Integrations with LangSmith / Langfuse / Braintrust traces so I can run it on my existing logs." (named integrations from general knowledge, not in the data)
7. Wish: "Let me export the model and self-host it in my VPC." (Product Hunt and HN readers asked comparables for bring-your-own-cloud; AgentMail's enterprise BYOC was praised on [HN](https://news.ycombinator.com/item?id=46813376))
8. "Does it handle non-English traffic?" (nothing in `PRODUCT.md` says which languages are supported)
9. Premise: "If an LLM writes the training data and LLMs validate it, you've distilled the same judge into a smaller model, with the same blind spots." (inferred; no comparable thread on it)
10. Premise: "Evals aren't my bottleneck. Writing the policy precisely is." (inferred from your describe-to-model premise; "that is not the bottleneck" is a standard HN reaction)
11. Weak spot of the part: "Small classifiers are easy to jailbreak or paraphrase around. Did you red-team it against prompt injection?" (general knowledge about small guardrail models)
12. Post and name: "'Vibe-training'? We're tired of 'vibe-' everything." (term from `PRODUCT.md`, "What it is"; "vibe-coded" fatigue is a known reaction; no comparable comment found on this exact term)
13. Name: "Kestrel is already the ASP.NET Core web server." (general knowledge; `[check: name collision and searchability before launch]`)
14. The post: "This reads like it was written by an LLM." Mercury 2 drew "Reading such obvious LLM-isms in the announcement just makes me cringe a bit too" ([HN](https://news.ycombinator.com/item?id=47146185)). Lines such as "eliminate the speed vs. safety tradeoff" and "trust platform for AI agents" read like stock marketing copy.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and congratulations, which nearly every Product Hunt comment contains | Supaboard: "Congrats to the team on shipping this!" ([PH](https://www.producthunt.com/products/supaboard-ai/launches/supaboard)) | Yes |
| "This solves a pain I had last month" | AgentMail: "Ok this is actually solving a problem we hit last month." ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)) | Yes, from teams that sample their LLM-judge traffic today |
| A simple idea that unlocks a lot | AgentMail: "Giving each AI agent its own inbox is a simple idea, but it unlocks a lot." ([PH](https://www.producthunt.com/products/agentmail/launches/agentmail)) | Yes: "describe it, get a model" |
| The approach: AI to build it, a fast fixed model to run it | Anything API: "The hybrid approach of combining deterministic scripts with AI reasoning is really smart for production reliability." ([PH](https://www.producthunt.com/products/notte/launches/anything-api)) | Yes: a big model at build time, a small model at runtime |
| It caught a real bug or failure for me | Kilo Code Reviewer: "Literally yesterday, Kilo Code Reviewer saved me from pushing a silly but hard-to-notice bug to our production docs system!" ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)) | Partly: only if beta users post their own catches. `[check: do you have beta users who will comment?]` |
| Speed that changes what you can do (the defenders' answer to "why not an LLM judge") | Mercury 2: "you can essentially do multi-shot prompting (+ nudging) and the user doesn't even feel it" ([HN](https://news.ycombinator.com/item?id=47145428)) | Yes: <100ms makes inline blocking and 100% coverage possible |
| Cheap per check | Kilo Code Reviewer: "Played around with MiniMax M2.1 and spending a couple of cents for feedback was fantastic." ([PH](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer)) | Partly: "8x lower cost" earns this only once prices are visible |
| The makers answer technical questions in the thread | Mercury 2's chief scientist's comment drew 11 replies: "Co-founder / Chief Scientist at Inception here. If helpful, I’m happy to answer technical questions" ([HN](https://news.ycombinator.com/item?id=47146336)) | Yes, if the research authors show up, not only Noam |
| No labelled data, no annotation pipeline | Inferred from your product (`PRODUCT.md`, Features 1–2) | Yes |
| A public research trail behind the product | Inferred from your product: the April 2026 guardrail paper, the January 2025 agent-eval framework and the December 2025 satisfaction study (`PRODUCT.md`, "Makers") | Yes |

## Launch route
- **How the closest comparables spread:**
  - **Kilo Code Reviewer:** Product Hunt first and ignited there the same day (by the platform). [#1 of the day, 788 votes, 144 comments](https://www.producthunt.com/products/kilocode/launches/kilo-code-reviewer). Existing users filled the comments with first-hand catches.
  - **Anything API:** a small [Show HN](https://news.ycombinator.com/item?id=46779864) first (36 points), then ignited on Product Hunt 36 days later when Garry Tan hunted it: [#1, 672 votes, 129 comments](https://www.producthunt.com/products/notte/launches/anything-api).
  - **AgentMail:** [Launch HN (YC S25)](https://news.ycombinator.com/item?id=46812608) (169 points, 169 comments) the day after an influencer's X repost of a demo. Product Hunt came later.
  - **Mercury 2:** company blog and press release, then the community put it on [HN](https://news.ycombinator.com/item?id=47144464) (351 points, 128 comments), where the chief scientist answered questions. Product Hunt the next day was a sideshow (#8).
  - Across the infrastructure category, 85% ignited within 7 days.
- **Recommended order:**
  1. **Product Hunt as planned, but only after objections 1–7 are fixed on the page.** Product Hunt rewards closed, free-to-try developer tools with a clear one-liner. Both Product Hunt winners above had users in the comments describing what it caught for them. Line up `[fill in: number]` beta users to post their own results.
  2. **If the research authors are willing to answer in the thread, post the paper to HN as a separate, technical post** a few days later. Make the paper the subject, not the product (Mercury's route). Expect objections 5 and 8 at the head of that thread.
  3. **If you have a hunter or backer with an audience, use them** (Anything API's Product Hunt ignition, AgentMail's influencer repost). `[fill in: do you?]`
  4. **Skip r/LocalLLaMA for a hosted, closed product.** Mercury 2's most-upvoted Reddit reply there was a complaint that the post was a for-profit ad: "There are plenty of other subs where companies can advertise their for-profit services." ([Reddit](https://www.reddit.com/comments/1rep5bg/_/o7fufyl/))
- **First post:**
  - **Product Hunt title options** (modelled on Kilo's one-line trigger and AgentMail's inversion):
    - "Kestrel — Describe your agent's rules, get a custom guardrail model in minutes"
    - "Kestrel — Evals and guardrails that run on every interaction, not a sample"
  - **HN title options** (plain, as on Mercury's post):
    - "Turning a policy prompt into a small guardrail model [paper]"
    - "Show HN: Kestrel – train a guardrail model from a plain-language policy"
  - **What the first comment should say** (Kilo's pattern of the trigger, then the free option, then a question):
    - who you are and that the research is public;
    - the one-paragraph mechanism (objection 2);
    - one integration snippet link (objection 3);
    - the single baseline with its numbers (objection 5);
    - the free-tier limits (objection 6);
    - a link to the live example guardrails (objection 7);
    - and end with "what policy would you want to test first?"

    Write it yourselves, in plain words (see "Also likely" 14).

## Pre-launch checklist
- [ ] One baseline everywhere (GPT-5 *or* GPT-5-mini, with version), evaluation set named and held out; fix the "100ms LLM judge vs. <100ms guardrail" contradiction (`PRODUCT.md`, "What it is" / Features 6).
- [ ] Remove or source the 15x / 7x / 100x simulation figures and "state of the art accuracy".
- [ ] Publish false-positive and false-negative rates next to "43% fewer failures"; describe monitor-only / shadow mode if it exists.
- [ ] Integration page: API or SDK snippet, supported frameworks.
- [ ] Data page: where inference runs, what is stored and for how long, training on customer data yes or no, export or self-host yes or no.
- [ ] Prices on the Pricing page: free-tier limits and per-call unit; a Product Hunt-day offer.
- [ ] One-paragraph mechanism with the generator model, the debate rule and the SLM base model and size; link the paper from it.
- [ ] 3–5 pre-trained example guardrails testable without sign-up or training wait.
- [ ] Load-test sign-up → train → deploy at launch volume; progress state with honest ETA.
- [ ] Demo video: `PRODUCT.md` says "Demo video and docs: Not stated". Have both ready.
- [ ] Credit: state plainly which base models (Nemotron or others) and which NVIDIA tooling the product builds on.
- [ ] Name check: "Kestrel" vs. the ASP.NET Core web server and other products `[check]`; reconsider "vibe-training".
- [ ] Rewrite the post and maker replies in your own words; have the paper's authors in the thread.
- [ ] Test every link, the quickstart and the site on a clean browser and on mobile on launch morning.
- [ ] Confirm the launch date and that the "day before launch" research date in the material is still accurate.

Follow-ups I can do: draft the Product Hunt first comment and the HN post, or go deeper on any objection (for example the false-positive question) with more quotes.
