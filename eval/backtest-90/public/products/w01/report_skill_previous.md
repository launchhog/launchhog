# Launch review

**Pellar: an AI talent agent that introduces candidates to startup hiring managers so they don't have to apply**

## In one paragraph
Pellar is a closed-source, funded, three-founder startup service. Candidates chat with an agent over WhatsApp, iMessage, email or web chat, get matched against 600+ roles at VC-backed startups, and are introduced to the hiring manager. It is free for candidates, and companies pay on hire. **Where to launch first: Product Hunt**, with the $3M pre-seed announcement on X and LinkedIn going out the same day and pointing to it. Do not lead with Hacker News or Reddit. The closest comparables in the data are closed-source, funded "AI agent that connects people" launches (Tobira.ai, Naoma, Littlebird). All three took #1 of the day on Product Hunt, and none of them caught fire on HN. Pellar also has nothing an HN or Reddit reader can inspect: no code, no benchmark, no personal-build story. **The title to use is the reversal you already have:** "Pellar — Stop applying to startups. Start getting introduced." (options below). **Reception to expect:** a warm, question-heavy Product Hunt thread. In the data, PH comments are 79% positive, 2.5% negative and 39% questions. The goodwill will be easy to get. The questions will cluster on (1) how the matching actually decides, (2) your own numbers (79,000 "talent represented" against 600+ roles, "8 days", "0 people ghosted"), (3) where candidate conversations and data go, (4) whether it is only for US-remote engineers, and (5) what happens after you say yes. If you later post to HN or a careers subreddit, expect the reverse mood: "a recruiter with a chatbot", AI in hiring, and the candidate-to-role ratio picked apart.

## What I read
- **Your project:** `PRODUCT.md`, the only file. There is no code, landing page source or README, so every statement about the product below comes from that doc.
- **Comparable breakouts** (no recruiting marketplace like Pellar is in the dataset, so I matched on the closest shapes):
  - **Tobira.ai**: an AI agent network that finds out "if their humans should meet". Closed source, matchmaking, PH #1. 57 comments.
  - **career-ops**: an AI job-search agent. Same user and same pain, but it is open source and DIY. 292 comments, mostly Reddit.
  - **Naoma AI Demo Agent**: a funded startup whose AI agent replaces a human step in a funnel and books meetings. Its headline conversion number was questioned. PH #1. 64 comments.
  - **RentAHuman.ai**: a two-sided marketplace matching people to work, with a supply/demand ratio that HN picked apart. 268 comments.
  - **Littlebird**: a funded startup that announced its seed round with the launch, ran Show HN then Product Hunt, and was asked privacy questions throughout. 85 comments.
  - **Polsia**: a closed-source agent startup with big public numbers and a funding story, and heavy "is this real?" scrutiny. 348 comments.
  - About 450 comments read in total, plus checklist scans on HN/Reddit and on Product Hunt, and corpus-wide greps for recruiting and job-search talk.
- **Data limits that matter here:**
  - No comparable is a candidate-facing recruiting service. Recruiting-specific objections (recruiter incentives, ghosting, AI screening) rest on career-ops threads plus general knowledge, and are marked where they do.
  - Every comparable succeeded, so this shows what breakouts were questioned on, not why other launches failed.
  - PH and X praise is mostly polite or promotional. Real criticism sits on HN and Reddit.

## Likely objections, most likely first
Ranked for a Product Hunt launch, the recommended main platform.

### 1. "How does the matching actually work — what does it know about me, and how does it decide I'm a 'strong fit'?"
- **Seen on comparables:** "how it works" questions were 20% of PH comments across comparables (3+ on 4 of 5), and 50% on Tobira.
  - Tobira: "Curious how targeted the matching can get." ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai))
  - career-ops: "What are the 10 dimensions — and are they weighted equally" ([PH](https://www.producthunt.com/products/santifer-io/launches/career-ops-on-claude))
- **Does it apply to you?** Yes. `PRODUCT.md` names a "matching engine" that "looks for the best fit across 600+ startup jobs", but never says what signals it uses or how a "strong fit" is decided. "How do you know what I'm looking for?" is one of your own FAQ questions, and it is listed without an answer. The AI models used are "Not stated".
- **Do before launch:** Answer that FAQ on the site. Add one paragraph saying what the agent asks, what it reads (CV? LinkedIn?), and what it weighs (role, stage, comp, remote, dealbreakers).
- **Prepared answer:** "Pellar asks for your target role, dealbreakers and goals, and also talks to each hiring team about what they actually need. The engine ranks you against our 600+ open roles on [fill in: the signals used]. You only see roles above [fill in: threshold or rule], and nothing is sent to a company until you say yes."

### 2. "79,000 talent represented and 600 roles — so most people never get an intro? And how do you measure '8 days' and '0 ghosted'?"
- **Seen on comparables:** claim doubts showed up on 4 of 5 comparables on PH. Marketplace ratios were the sharpest HN critique of RentAHuman.
  - RentAHuman: "Instead we now have the number of bounties. 1/40th as many as registered humans." ([HN](https://news.ycombinator.com/item?id=47004525))
  - Naoma: "The 10-20% visitor-to-demo conversion stat is quite impressive - what was your sample?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - career-ops: one ambiguous number ("740+ offers") became the top of its Reddit thread: "We clearly have a different understanding of the term \"job offer\"" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefn2sk/), 115 points)
- **Does it apply to you?** Yes, strongly. `PRODUCT.md` lists "Roughly 79,000 'talent represented'", "600+ startup jobs", "8 days average time to first interview" and "0 people ghosted", with no definitions. The ratio works out to roughly 130 candidates per role (inference from your own numbers). The doc does not say what "represented" means, what the 8-day average is measured over, or what counts as "ghosted".
- **Do before launch:** Define each number on the page in one line, or drop the ones you cannot define. Word "talent represented" so it cannot be read as "people we will place".
- **Prepared answer:** "'Talent represented' means [fill in: definition]. '8 days' is the average from [fill in: first conversation / first intro] to first interview across [fill in: n] intros since [fill in: date]. '0 ghosted' means [fill in: e.g. every candidate who accepted an intro got a reply from the company]. Not everyone gets matched; we only suggest roles where we think you are a real fit."

### 3. "Where do my chats and profile go? Who sees them — my current employer?"
- **Seen on comparables:** privacy questions appeared on Littlebird, Tobira and Polsia on PH. On Littlebird they were among the most-voted questions.
  - Littlebird: "where does the screen data actually live? Local only, or does it go through your servers? That's usually the first thing people ask before they'll actually use something like this." ([PH](https://www.producthunt.com/products/littlebird/launches/littlebird-2))
  - Littlebird: "what are your data governance policies and ideas?" ([PH](https://www.producthunt.com/products/littlebird/launches/littlebird-2))
- **Does it apply to you?** Yes. "Data handling (where candidate profiles and conversations are stored, who sees them, retention): Not stated in launch material." Intake runs over WhatsApp and iMessage, and the people you serve are often currently employed. "Can I search quietly?" is the stake here (inference; not in the data for a recruiting product).
- **Do before launch:** Add a short plain-language data section next to the FAQ: what is stored and where, which AI provider sees the chats, what a company sees before and after you say yes, how to delete everything. Say whether your current employer can ever see you.
- **Prepared answer:** "Your conversations are stored [fill in: where / region] and processed by [fill in: model provider]. A company sees [fill in: exactly what] only after you reply yes to that role. You can delete your data with [fill in: how]. We will never [fill in: e.g. share your profile with your current employer]."

### 4. "Is this only for US-remote engineers? I'm in Europe / not in tech / senior."
- **Seen on comparables:** career-ops was asked on scope repeatedly; Tobira and Naoma were asked about regions and languages.
  - career-ops: "Does it work for every country? Including Europe?" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefjzlx/))
  - career-ops: "what if I am not interested in an AI company? I am an electrician looking for other kinds of jobs" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oeg8yos/))
  - Tobira: "how does the matching work for people in emerging markets where fewer agents are currently in the network?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai))
- **Does it apply to you?** Yes. Geographic availability is "Not stated". The example role is "Remote (US)" with a USD salary, while the company is based in Germany. Role buttons include non-engineering roles (Account Executive, Founders Associate), but the doc does not say how the 600+ roles split by function or region.
- **Do before launch:** Put on the homepage which countries, time zones and role families the 600+ roles cover.
- **Prepared answer:** "Right now the roles are [fill in: e.g. X% US, Y% EU; engineering / GTM / ops split]. If you are outside that, Pellar will tell you [fill in: what happens: waitlist, no match]."

### 5. "What happens when I say yes — and will this waste my time?"
- **Seen on comparables:** handoff and "what happens next" questions were among the top replies on Tobira. Polsia drew the walk-back question.
  - Tobira: "when two agents match, what does the actual handoff to humans look like?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai))
  - Polsia: "curious how Polsia handles situations where the AI makes a commitment on your behalf that you'd want to walk back." ([PH](https://www.producthunt.com/products/polsia/launches/polsia))
- **Does it apply to you?** Yes. Your own FAQ lists "Will this waste my time?", "What happens when I say yes to a role?" and "What if I'm not ready to move yet?" with no answers in the launch material. The doc shows the happy path ("Intro accepted · Meeting set for Thursday"), but not what the intro says about the candidate, whether the candidate sees it first, or what happens when a company declines.
- **Do before launch:** Answer all five unanswered FAQ items before launch day. Readers will paste them back to you. Show the intro message a candidate's yes produces.
- **Prepared answer:** "When you say yes, Pellar sends the hiring manager [fill in: what, and whether you see it first]. If they're interested, you're connected directly. If not, you hear [fill in: what, and when]. Nothing goes out without your yes."

### 6. "Companies pay you when I'm hired — so who are you really working for? What's the fee?"
- **Seen on comparables:** price and business-model questions came up on 3 of 5 comparables on PH.
  - Tobira: "Finally is it currenly free or there is a pricing plan?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai))
  - Naoma: "Curious to what average check is that tailored" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - The specific "agent paid by the other side" incentive worry is from general knowledge about recruiter fees, not in the data.
- **Does it apply to you?** Partly. Candidate pricing is clear ("companies pay us when they hire you"). The company fee "is not stated", and the doc does not say whether the fee depends on salary.
- **Do before launch:** Put the company pricing model on the Company side of the site, even if only as "X% of first-year salary" or "flat fee".
- **Prepared answer:** "Candidates never pay. Companies pay [fill in: fee model] when they hire through us, the same model as a recruiter. Our incentive is a hire that lasts, because [fill in: e.g. guarantee / refund period, if any]."

### 7. "Isn't this just a recruiter / a job board with a chatbot? Why not LinkedIn, Wellfound or a recruiter?"
- **Seen on comparables:** "why not X" appeared on 3 of 5 comparables on PH. On career-ops, the source of the jobs mattered more than the AI.
  - career-ops: "Everyone build similar tools, then everyone find out the source of jobs post is critical" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefhu9a/))
  - Tobira: "this is fascinating - basically LinkedIn but for AI agents?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai))
- **Does it apply to you?** Yes. The pitch itself says Pellar works "much like a human talent agent or recruiter". Named alternatives: LinkedIn (in the data). Wellfound, Otta/Welcome to the Jungle, YC's Work at a Startup and human agency recruiters come from general knowledge, not the data.
- **Do before launch:** Have one line ready that says what is different: roles only from companies you work with directly, a warm intro to the hiring manager, never an AI interview. Those three are in your doc.
- **Prepared answer:** "Job boards list everything and you apply cold. We only list roles where we know the hiring team, and every match is an intro to the hiring manager, not an application. It's closest to a recruiter, except [fill in: what the agent does that a recruiter doesn't, e.g. speed, always on, covers N companies]."

### 8. "Who's behind this, and who are the investors on the 'Startups backed by' strip?"
- **Seen on comparables:** "who is behind it" came up on 4 of 5 comparables on PH. Littlebird named its investors and founders' track record in its first comment. career-ops drew a pointed one: "Interesting that youre very active on LinkedIn but didnt post your new job." ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefqjz4/))
- **Does it apply to you?** Partly. The founders are named and the CEO is on video, which is good. The "Startups backed by" names are "not in the material", and the $3M pre-seed investors are not named.
- **Do before launch:** Name the investors in the round post, and say whose startups the backer strip refers to. In the first comment, say who the three founders are and why you built this.
- **Prepared answer:** "We're Jonas, Milo and Felix, based in Germany. The pre-seed was led by [fill in]. Before Pellar we [fill in: background]."

## Also likely to come up
1. "So you're putting an AI between me and a human recruiter — AI in hiring is exactly what's broken." This one is about the premise and would be loud on HN or Reddit, mild on PH. It is the mirror of career-ops' "they use ai against us to screen us" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oehdku6/)). Your answer: "No forced AI interviews."
2. "If everyone's agent is spamming founders, won't hiring managers start ignoring Pellar intros too?" This mirrors Tobira's "how do you make sure the conversations… don't just become automated spam?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)).
3. "Which model is talking to me — is it GPT/Claude under the hood?" Your doc says "AI models / providers used: Not stated".
4. "Does it work for senior and executive roles, where positioning matters?" Compare career-ops: "At Director/VP/SVP level, hiring managers read resumes personally" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/of2f9gu/)).
5. "Can it help me negotiate the offer?" This is the next step in the job, and it is already one of your own unanswered FAQ items. career-ops was asked about going "from interview to offers and comp negotiation coaching".
6. "Can I upload my CV or connect LinkedIn instead of typing it all in chat?" This is a named-integration wish. The doc does not say whether CV upload exists [check].
7. "Can I set it to passive — only ping me for $X+ roles while I'm employed?" This is a knob wish, tied to your own "What if I'm not ready to move yet?"
8. "How does a German company run iMessage intake — is that a phone number, an app, a business chat?" This is a mechanism question. The doc lists iMessage without saying how [check].
9. "I signed up and haven't heard back / got matched to a role that ignored my 'remote only' dealbreaker." This is day-one breakage under launch traffic: a wrong match someone will post. Tobira's day-5 update itself said "what broke".
10. "I clicked 'Chat with Pellar' — is there anything to read before I hand over my details?" Tobira was hit with "is there any landing page to learn more? I clicked and it just invites me to create my account right away" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)).
11. "What is the 'Earn $2,000' referral — do I get paid if a friend gets hired?" This is a site link with no description in your launch material.
12. "How many of the 600 roles are actually open right now, and how often is the list refreshed?" This is a how-does-it-decide and refresh question.
13. "Another AI recruiting startup this month — what's your moat when LinkedIn adds an AI agent?" This is the crowded-shelf / platform-will-add-it line, from general knowledge, not in the data.
14. "Is Pellar the same as [existing product with a similar name]?" [check: whether the name is taken or confusable; not verifiable here].

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill: congrats, "trying it tonight" | PH is 79% positive and 29% polite filler. Naoma: "Finally someone made it work, would like to try for our product, good luck with the launch!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes |
| The idea and the framing hitting a felt pain | Tobira: "The \"agents are blind to each other\" framing is so accurate." ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)). Naoma: "From a SaaS founder’s perspective, this is something I’d actually use." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes: "stop applying, start getting introduced" |
| Escaping LinkedIn noise and cold outreach | Tobira: "LinkedIn but your AI agent does the networking so you don't have to pretend you're 'thrilled to announce' anything." ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)) | Yes |
| Quality over volume (the defenders' answer to "AI in hiring") | career-ops: "As a recruiter, I'd much rather see 10 thoughtful applications than 200 generic  ones." ([Reddit](https://www.reddit.com/comments/1sd2f37/_/og9fn2p/)) | Yes: warm intros only, no mass applying |
| It does the work for non-technical people | career-ops: "99% of job seekers can't run this." ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oeonv87/)), praise of the idea with a wish for a no-setup version | Yes: chat over WhatsApp, no install |
| Works when tried: people post their own first result | Naoma: "Testing Naoma right now for our product, and it looks great!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Partly: depends on getting a match in launch week |
| Free for the user | Inferred from your product ("Completely free for candidates") | Yes |
| "No forced AI interviews" | Inferred from your product; likely to be singled out given the anti-AI-screening mood | Yes |
| Two-minute intake over the apps people already use | Inferred from your product (WhatsApp/iMessage/email) | Yes |

## Launch route
**How the closest comparables spread**
- **Tobira.ai:**
  - Route: Product Hunt → Product Hunt, same day, featured by the platform.
  - Post: "Tobira.ai — A network where AI agents find deals for their humans" got 731 votes, #1 of the day and 193 comments ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)).
  - It was hunted by a known hunter. The first comment told a small personal experiment rather than listing features, and the launch added a PH-only access code.
- **Naoma:**
  - Route: Product Hunt → Product Hunt, same day, by the makers.
  - Post: "Naoma AI Demo Agent — The video AI demo agent for B2B SaaS for immediate demos" got 663 votes, #1 and 382 comments.
  - The tagline was a reversal ("Book a demo → Get an AI demo now"), and the first comment told the founders' story.
- **Littlebird:**
  - Route: "Show HN: Littlebird – Screenreading is the missing link in AI" (47 points, 25 comments) → Product Hunt three days later.
  - The PH launch was hunted by Chris Messina: 711 votes and #1.
  - The seed round was announced alongside the launch, the investors were named, and privacy was answered in the first comment.
- **RentAHuman.ai:**
  - Route: X → X, same day. The maker posted signup counts daily, then went to HN (155 points) and PH.
  - It worked because the concept was a meme. The HN reaction then turned on its supply/demand numbers.
- **career-ops:**
  - It spread on Reddit from a personal story: "I built an AI job search system… landed me a job" got 2,245 points in r/ClaudeAI. A PH post followed (141 votes).
  - That route needs an open-source, build-it-yourself story, which Pellar does not have.
- **Polsia:** it caught fire through founder-told numbers on X and Indie Hackers. HN and Reddit then mostly questioned whether the numbers were real.

**Recommended order for Pellar**
1. **Product Hunt on launch day.** Three of the closest comparables (closed source, startup, "AI agent connects people", announced with funding) got their breakout there. PH's audience is founders and startup operators: your Company side, and many of your candidates. The mood will be warm and question-heavy, which suits a service whose weak spots are unanswered FAQs, not technical flaws. Get a well-known hunter if you can (Tobira, Littlebird).
2. **X and LinkedIn, the same morning,** with the $3M announcement linking to the PH page. If the founders or investors already have an audience on X, this is the amplifier. If not, do not expect X alone to carry it: in the data, X is 62% promotional in tone and mostly reposts.
3. **Hacker News: optional, and only after the FAQ, data and numbers fixes above are live.** Use a "Show HN" only if there is something technical to show (how the matching works). Otherwise skip it. On HN, 9% of comments are anti-AI in general and 9% are harsh, and a closed recruiting service with an unexplained "79,000" will get the RentAHuman/Polsia treatment.
4. **Reddit: not as a launch post.** Careers subreddits are strict about self-promotion (general knowledge, not in the data). career-ops worked there because it was a free, open personal build. A Pellar post would read as an ad.

**First post: title options** (modelled on Tobira's "A network where AI agents find deals for their humans" and Naoma's reversal)
- "Pellar — Stop applying to startups. Start getting introduced."
- "Pellar — An AI talent agent that gets you warm intros to startup hiring managers"
- "Pellar — Tell an AI agent what you want in 2 minutes; it introduces you to the hiring manager"

**What the first maker comment should say** (Milo writes it):
- One short, real story of why you built this: a founder's own bad job search or hiring experience, Tobira-style, not a feature list.
- What actually happens, step by step, including what a company sees and when.
- Definitions of your numbers.
- Where data goes.
- Who it is for right now (regions and roles).
- The founders' names and the investors.
- Your planned closing question ("would you use it, what's your biggest pain") is fine. Put it after the facts.

If you would like, I can draft the PH maker comment and the five FAQ answers next, or dig deeper into any objection above.

## Pre-launch checklist
- Answer the five unanswered FAQ items on the site: waste of time, how you know what I want, what happens on yes, negotiation, not ready to move.
- Define "talent represented", "8 days average to first interview" and "0 people ghosted" in one line each, or remove the ones you cannot back.
- Add a plain data section: storage, region, model provider, what companies see and when, deletion, current-employer visibility.
- State coverage on the homepage: countries and time zones, and the role families in the 600+.
- Put the company fee model on the Company side.
- Name the investors behind the $3M round and the "Startups backed by" strip.
- Explain the matching in one paragraph: signals used, and what a "strong fit" means.
- Give "Chat with Pellar" something to read first, so the first click is not a sign-up wall.
- Describe the "Earn $2,000" referral, or hide it on launch day.
- [check: the name "Pellar" against existing products and trademarks; not verifiable here.]
- Test end to end on launch day, on a clean phone and account: WhatsApp, iMessage, email and web-chat intake; a match; a "yes"; the dashboard showing the intro. Also check how the agent behaves when the role pool has nothing for someone (non-US, non-tech). Under PH traffic, that is the first failure people will post.
- No outside project to credit: the doc shows Pellar is not built on or ported from another project.
