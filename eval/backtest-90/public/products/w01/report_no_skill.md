# Launch review

**Product:** Pellar, an AI talent agent that gets candidates introduced to VC-backed startups so they don't have to apply.

## In one paragraph
Pellar is a free, chat-based AI "talent agent" for people who want a startup job. You say what you want over WhatsApp, iMessage, email or web chat. It matches you against 600+ roles at VC-backed startups it works with directly, and once you reply "yes" it introduces you warmly to the hiring manager. Companies pay a fee when they hire. It is aimed at startup-minded engineers, GTM people and generalists, and at the startups hiring them.

**Short answer to your question:** launch first on **Product Hunt, on the same day as the $3M announcement on LinkedIn and X**. Make LinkedIn the second channel, not an afterthought. Do **not** open with Hacker News or the big career subreddits. Use the title **"Pellar — Stop applying to startups. Get introduced."** Expect a friendly, network-driven day on Product Hunt with a handful of sharp questions. Expect skepticism or hostility on HN and Reddit if you go there first.

**What will land:** the "no applications, just warm intros" promise, two-minute intake on WhatsApp/iMessage, free for candidates, no forced AI interviews, and real salary ranges on role cards. **What gets attacked first:**
- "How is this different from a recruiter, Wellfound, Underdog.io or other AI recruiting agents?"
- The numbers don't add up: ~79,000 talent represented against 600+ roles.
- Nothing says where candidate conversations go.
- It isn't clear who can use it outside the US.

## What I read
- **Your project:** `PRODUCT.md` only, which is the product and launch doc. There is no code, no site, no launch video and no draft post text beyond what the doc describes.
- **Comparable products I know of** (from general knowledge, not checked against the web; status and features may have changed by now):
  - **Startup job marketplaces:** Wellfound (ex-AngelList Talent), YC's Work at a Startup, Welcome to the Jungle (ex-Otta), Underdog.io (apply once, get intros to startups).
  - **Reverse marketplaces, some now closed:** Hired, Triplebyte.
  - **Agency and contingency recruiting**, and recruiter marketplaces such as Paraform.
  - **Newer AI "recruiter agent" products** that interview or chat with candidates on one or both sides of the market (Jack & Jill-style agents, Mercor-style AI interviewing).
- **Limits of this review:**
  - I have no comment dataset, so nothing below is a real quote.
  - I could not see the site, FAQ answers, privacy policy or the role pool, and I can't verify the 79k / 8-day / "0 ghosted" numbers.
  - Reception estimates come from how comparable consumer recruiting and AI-agent launches usually go on each platform. They are not a forecast.

## The product itself
- **Who it is for, and what they do today:** strong candidates who want a startup role and are tired of cold-applying. Today they use Wellfound, YC Work at a Startup, LinkedIn Easy Apply, founder DMs, VC portfolio job boards, friends' referrals and inbound agency recruiters.
- **Is the need real?** **Strong** for the pain, **Mixed** for this fix.
  - The pain is real: cold applications into ATS black holes, ghosting, and AI-screened applications on both sides.
  - Warm intros are widely seen as the way startup hiring actually works, so the pitch will resonate.
  - The doubt is whether an AI middleman paid by companies is what candidates want. That is the classic agency-recruiter relationship, which many engineers distrust, now with an AI layer on top.
- **Already out there:**
  - **Wellfound / YC Work at a Startup:** ahead on role volume, brand and transparency (you browse everything yourself). Behind on hand-holding: you still apply cold.
  - **Underdog.io:** a very similar "apply once, get intros to startups" promise and long track record. Behind on chat-first intake and messaging channels.
  - **Human agency recruiters:** ahead on relationships, negotiation and trust built over time. Behind on speed and on candidates being able to say no cheaply.
  - **Other AI recruiting agents:** similar framing, some with AI interviews. Your "no forced AI interviews" stance is a real differentiator against them.
  - **Your own network / VC portfolio boards:** free and trusted, but limited to who you know.
- **What gets products like this picked up:**
  - Proof that intros turn into interviews (named companies, real outcomes): **partly** (8-day claim, no named companies in the material).
  - Instant, low-commitment try: **have** (WhatsApp/iMessage, about 2 minutes, no account needed to start).
  - Free for candidates: **have**.
  - Clear trust and privacy story: **missing**.
  - A known, visible role pool (which startups, which backers): **missing** in the launch material ("Startups backed by" has no names).
  - Founder credibility and funding: **have** ($3M pre-seed, CEO video).
- **What would stop a willing user:**
  - **Trust:** career conversations over WhatsApp/iMessage go to an AI, and data handling isn't stated.
  - **Geography:** roles look US-remote and USD while the company is German, and availability isn't stated.
  - **Fit:** "top candidates" positioning implies many people won't get matched, and nothing says what happens then.
  - **Incentives:** the company-paid fee isn't stated.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No stated data handling for career conversations (who sees chats, whether current employer could learn, retention, AI provider) | "Data handling: Not stated"; "AI models / providers used: Not stated" | Blocks adoption | A plain-language privacy section and FAQ answer before launch (small: 1–2 days to write; get legal review if needed) (Obj. 4) |
| ★ Role pool and companies are invisible; "Startups backed by" names missing | 600+ roles claimed, no named companies or investors in material | Blocks adoption | Show 10–20 named hiring companies and the backers, or a public Jobs page that works without login (small–medium) (Obj. 1, 2) |
| ★ Unanswered "Will this waste my time?" and no word on what happens if you aren't matched | FAQ questions listed without answers; "top candidates" positioning; 79k talent vs 600 roles | Hurts | Answer every listed FAQ; state expected response time and what a "no match" looks like (small) (Obj. 2, 6) |
| Geography and eligibility unstated | German company; US-remote USD examples; "Geographic availability: Not stated" | Hurts (wastes intake time for ineligible users) | One line on the homepage and in the post: where roles are, who can apply, visa and remote rules (small) (Obj. 5) |
| Company-side fee and incentives unstated | "Fee amount or percentage is not stated" | Hurts (with skeptical audiences) | State the model plainly, e.g. "a fee on hire, paid by the company, never taken from your salary"; consider stating the range (small) (Obj. 3) |
| Headline numbers unverifiable and in tension ("0 people ghosted", 79k represented, 8 days) | Claims list | Cosmetic → Hurts if challenged | Define each number in a footnote: what counts as "represented", the window and denominator for "8 days" and "0 ghosted" (small) (Obj. 2) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "So it's a recruiting agency with a chatbot. Why not just use Wellfound / Underdog / a recruiter?"
- **How likely:** Very likely. It's the first question on every recruiting launch, and the pitch ("much like a human talent agent or recruiter") invites it.
- **Why I expect it:** Startup-job audiences have seen many reverse marketplaces come and go. Several shut down, and that history makes people wary. An AI layer alone won't read as new.
- **Does it apply to you?** Partly. You do have real differentiators: direct relationships with every listed company, warm intros only, chat-native intake, and no forced AI interviews. But none of them is backed by named companies or outcomes in the launch material.
- **Prepared answer:** "Fair question. The difference is that we only list roles where we know the founder or hiring manager directly, so every match is a warm intro, not an application. You talk to us in two minutes on WhatsApp or iMessage, and we never put you through an AI interview. Here are some of the companies hiring through us today: [names]."

### 2. "79,000 candidates for 600 jobs? I'll never hear back." / "'0 people ghosted' isn't believable."
- **How likely:** Very likely on any audience that reads numbers closely (HN, Reddit, skeptical PH commenters).
- **Why I expect it:** The two numbers on the same page work out to about 130 candidates per open role. Absolute claims like "0 ghosted" get poked at.
- **Does it apply to you?** Yes. Both numbers are in the launch material, and "Will this waste my time?" is listed but unanswered.
- **Do before launch:** Define "talent represented" and "ghosted" (e.g. "everyone who opts into an intro gets a yes or no within X days"). Show the 8-day average with its denominator. Say honestly that not everyone will be matched now and what happens then (e.g. "we tell you, and keep you posted as new roles arrive").

### 3. "If companies pay you, you work for them, not me." / "A placement fee makes me more expensive to hire."
- **How likely:** Likely, especially from engineers and anyone who has dealt with agency recruiters.
- **Why I expect it:** "Free for candidates, companies pay on hire" is the agency model. People know the incentive is to place fast, not well, and that contingency fees can tip a decision toward a candidate who costs less.
- **Does it apply to you?** Partly. The model is stated, but the fee is not, and "Can Pellar help me negotiate?" has no answer.
- **Prepared answer:** "Yes, companies pay us when they hire, and you never pay. That only works long-term if the people we introduce stay and do well, so we only intro you to roles you've said yes to. [State the fee structure, or at least that it's below typical agency rates, if true.] On negotiation: [real answer]."

### 4. "You want my job search in WhatsApp/iMessage, going to an AI — where does that data go? Will my current employer find out?"
- **How likely:** Likely, and very likely on HN or in European audiences.
- **Why I expect it:** Job searches are confidential. The product's best feature (chat in your messaging app) is also its biggest trust question. You are a German company, so people will ask about GDPR.
- **Does it apply to you?** Yes. Data handling and AI provider are "Not stated"; the only reference is footer links.
- **Do before launch:** A short, plain FAQ: what is stored, who sees it (only the companies you say yes to?), whether your profile is ever shown without your opt-in, retention and deletion, which AI provider processes the chats, and where the data lives.

### 5. "Is this US-only? I'm in Europe / India / Canada."
- **How likely:** Likely on Product Hunt and X, where the audience is global.
- **Why I expect it:** A German founding team with US-remote USD role examples, and no stated availability.
- **Does it apply to you?** Yes. "Geographic availability: Not stated."
- **Do before launch:** One line in the PH description and first comment: where the roles are and who can be matched today.

### 6. "'Top candidates only' means the AI quietly filters me out."
- **How likely:** Possible to likely.
- **Why I expect it:** "Built for top candidates" plus AI matching reads, to many people, as a silent screen. That clashes with "an experience, not a screening funnel."
- **Does it apply to you?** Partly. The "no forced AI interviews" stance helps, but nothing says what a non-match looks like.
- **Prepared answer:** "We don't screen you out with an AI interview. If we don't have a role that fits right now, we tell you directly, and you stay in the loop as new roles come in. 'Top candidates' is about the experience we want to give, not a bar you have to clear to talk to us." Only say this if it is true.

### 7. "Another AI agent in hiring. Is a human ever involved?"
- **How likely:** Possible. AI fatigue in hiring is strong in 2026.
- **Why I expect it:** Candidates are already dealing with AI-screened applications. Some will see an AI agent sending intros as part of the problem.
- **Does it apply to you?** Partly. The doc doesn't say whether humans review matches or intros.
- **Prepared answer:** Say plainly where humans are involved (e.g. the team reviews intros before they go out, or relationships with hiring managers are human-run). If no human is involved, say how intro quality is checked.

### 8. "This is a funding announcement, not a launch." / upvote-ring suspicion
- **How likely:** Possible on PH and X.
- **Why I expect it:** The banner and post both point to the $3M round. Coordinated support on launch day from the network shows clearly.
- **Does it apply to you?** Partly.
- **Do before launch:** Lead the post and maker comment with the candidate experience and a real outcome. Mention the round once, near the end. Ask supporters to try it and comment on what happened, not to upvote.

## Also likely to come up
- "Can I use it while I'm employed without my profile being visible?" (passive / "not ready to move yet" FAQ is unanswered)
- "Do you cover non-engineering roles? What about junior people?"
- "Which VCs' portfolios? Can I see the company list?"
- "What does the $2,000 referral actually pay for, and to whom?"
- "Telegram / LinkedIn DM / Slack support?"
- "Can I upload my CV or link LinkedIn instead of chatting?"
- Company side: "What's the fee?" and "How do you vet candidates without interviews?"
- "Does the Resume Review / Salary Calculator need an account?"

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| "Stop applying, get introduced" | It names a widely felt pain in one line | Have |
| Chat in WhatsApp/iMessage in two minutes | Low effort, no form, no account to start | Have |
| No forced AI interviews | A direct contrast with AI-heavy hiring tools | Have (say it louder) |
| Salary ranges on role cards | People reward pay transparency | Have (in example; confirm it's on every role) |
| Free for candidates | Removes the price objection | Have |
| Real outcomes / named startups | The thing that turns interest into sign-ups | Missing in launch material |
| Clear privacy promise | Needed for confidential job searches | Missing |

## Launch route

**How products like this usually spread:**
- Consumer recruiting products grow through the people who need them right now: job seekers sharing what worked, founders and VCs reposting to their networks, and word of mouth after a good intro.
- Launch-day spikes from Product Hunt and X bring awareness and some early sign-ups.
- Durable growth for two-sided recruiting products usually comes from LinkedIn, VC portfolio channels and referrals, not from HN or Reddit. Those communities often react badly to recruiter-style products and to self-promotion.

**Where to launch first, and why:**

1. **Product Hunt, paired the same day with the founder posts on X and LinkedIn.** You already have the PH launch, maker comment, launch video, CEO intro video and funding news ready. PH rewards a polished consumer product with a clear one-liner, and your network can bring real people who try it.
   - **Expected reception:** generally warm. Lots of "congrats" from your network and makers who like the warm-intro idea, plus a handful of pointed questions on objections 1, 2, 4 and 5.
   - A strong placement on the day is plausible if you mobilize real users, but it depends on the competition that day and is not a forecast.
   - The comments that matter are the hard questions. Answer them fast and specifically.
2. **LinkedIn (same day and the following week).** Your candidates and companies both live there. Funding news travels well there.
   - Post from the CEO and all three co-founders, plus a candidate story post a few days later ("met the hiring manager in 8 days").
   - Ask partner VCs and the startups hiring through you to reshare to their portfolio and talent networks. That is likely to beat any community launch for real sign-ups.
   - **Expected reception:** positive and network-shaped. Little pushback; the main questions will be about geography.
3. **X (same day).** The funding thread and a short demo clip of the WhatsApp intake. Startup and VC X is your exact audience for both sides.
   - **Expected reception:** good if founders and investors quote-post it. Expect some "another AI recruiter" replies.
4. **Hacker News: later, and only as a Show HN with a concrete angle.** Go there once privacy is documented and you have named companies and outcomes.
   - HN audiences tend to be skeptical of recruiting middlemen, contingency fees, AI in hiring and growth numbers.
   - **Expected reception if you go now:** a thread dominated by objections 2–4, low upvotes or a negative top comment.
   - Better angles later: a technical write-up on how the matching works, or a Show HN with a fully transparent role list and privacy model.
   - Separately, don't post Pellar in the monthly "Who is hiring / Who wants to be hired" threads. They are for employers and candidates, and a promo there will likely be flagged.
5. **Reddit: mostly skip at launch.** Big career subs (e.g. r/cscareerquestions, r/jobs) generally ban self-promotion and tend to be hostile to AI recruiters, so a post there will likely be removed or downvoted.
   - If you use Reddit, use self-promotion threads in r/startups or similar, or answer genuine "how do I find a startup job" questions as a disclosed founder.
6. **Somewhere else that likely beats HN/Reddit for you:**
   - VC portfolio talent newsletters and job boards (your partner companies' investors).
   - Startup-job newsletters and communities (founder Slack and Discord groups, accelerator alumni networks).
   - European startup communities, if you serve European candidates.

**First post (Product Hunt):**
- **Title / tagline options** (name — tagline; keep the tagline under ~60 characters):
  1. **Pellar — Stop applying to startups. Get introduced.** (recommended: it's already your pitch, and it's clear)
  2. Pellar — Your AI talent agent for startup jobs
  3. Pellar — Text what you want, get warm intros to startups
  4. Pellar — Warm intros to 600+ startup roles, over WhatsApp
- **Description (first line):** "Tell Pellar the role you want over WhatsApp, iMessage or web chat. It matches you to roles at VC-backed startups we work with directly, then introduces you to the hiring manager. Free for candidates, no AI interviews."
- **First (maker) comment should say, in this order:**
  1. Who Milo is, and the pain in one sentence (cold applications that go nowhere).
  2. How it works in three steps, with "two minutes on WhatsApp" up front.
  3. What is different: direct relationships only, warm intros only, no forced AI interviews, free for candidates.
  4. Who it is for today: roles, regions and eligibility. Answer objection 5 before anyone asks.
  5. Privacy in two lines: what is stored and who sees it, with a link.
  6. How you make money: companies pay on hire, and you never pay.
  7. A few named companies hiring now, and one real candidate outcome.
  8. The $3M round, in one line near the end.
  9. A specific question instead of a generic one. Your current draft ends with "would you use it / what are your pain points." Try something like: "What's the one dealbreaker you'd tell an agent first?" or "What would make you trust an AI with your job search?" Specific questions get more substantive comments.

**If you later do Show HN, title options:**
- "Show HN: Pellar – describe the job you want over WhatsApp, get intros to startups"
- "Show HN: An AI talent agent that makes warm intros instead of applications"

Plain, no hype words. Lead the post with how it works and what data you keep.

## Pre-launch checklist
- [ ] Write and link a plain-language privacy answer: what's stored, who sees it, AI provider, retention, deletion, GDPR, and whether a current employer could ever see you (Obj. 4).
- [ ] Answer every FAQ question shown on the site, especially "Will this waste my time?", "Can Pellar help me negotiate?" and "What if I'm not ready to move yet?" (Obj. 2, 3).
- [ ] Say who can use it: regions, remote and visa rules, role types (Obj. 5).
- [ ] Name hiring companies and the "Startups backed by" investors on the page and in the post (Obj. 1).
- [ ] Define the 79k / 8-day / "0 ghosted" numbers, or drop the ones you can't back up (Obj. 2).
- [ ] State the fee model plainly in the post (Obj. 3).
- [ ] Say where humans are involved in matching and intros (Obj. 7).
- [ ] Lead the launch post with the product and an outcome, and keep the funding news to one line (Obj. 8).
- [ ] Have one real candidate story ready (with permission) for the maker comment and the LinkedIn follow-up.
- [ ] Brief partner VCs and hiring startups to share on LinkedIn on launch day.
- [ ] Test the full flow end to end on a clean phone and a clean browser: WhatsApp, iMessage, email and web chat intake, the match, "yes, intro me", the dashboard and login. Do this from a non-US number and a US number too.
- [ ] Check that every footer and section link works (Salary Calculator, Resume Review, Jobs, Companies, Acquihire, the referral page) and that pages linked from the launch don't dead-end behind a login.
- [ ] Credit any third-party models or services you rely on, where your terms or theirs require it.
