# Launch review

**Product:** Pellar

## In one paragraph
Pellar is a free-for-candidates AI "talent agent". You tell it over WhatsApp, iMessage, email or web chat what startup role you want. It matches you against 600+ roles at VC-backed startups it works with directly and makes a warm intro to the hiring manager. Companies pay only when they hire. **Short answer to your question: launch first on Product Hunt, on the same day as the $3M pre-seed post on X and LinkedIn. Do not make Hacker News or Reddit the first stop.** Every close comparable in the data that was a funded, closed-source startup with a hosted product (Lovon, Naoma, Tobira, Littlebird) caught fire on Product Hunt on day 0. The only HN-heavy comparable in this space (RentAHuman) got a thread about ethics and an empty marketplace. Expect a warm Product Hunt thread: about 79% of Product Hunt comments in the data are positive and about 39% are questions. The top of the thread will be buyer questions, not attacks: how the matching works and what data it uses, who the 600 companies are and whether there is anything outside the US, what happens after "yes", and who sees my chat. Your numbers will draw some pointed doubt: "79,000 talent" against 600 roles, "0 people ghosted" and "8 days to first interview". Answer those in the first comment before anyone asks.

## What I read
- **Your project:** `PRODUCT.md` only. There is no code, landing page or repo in the folder, so every fact below about Pellar comes from that doc.
- **Comparable breakouts:**
  - career-ops: AI job search agent, the only job-search product in the data. Open source, solo maker. Reddit thread of 2,245 upvotes and 175 replies.
  - Lovon AI Therapy: consumer conversational AI, funded startup, Product Hunt #1.
  - Naoma AI Demo Agent: a "book X → get X now" reframe, pre-seed startup, Product Hunt #1 with 382 comments.
  - Tobira.ai: an AI network that decides "should these humans meet", Product Hunt #1.
  - Littlebird: seed-funded startup that launched with its round. Show HN first, then Product Hunt #1.
  - RentAHuman.ai: two-sided AI-to-human jobs marketplace, startup. Launched on X, then went to HN twice.
- Ran `checklist` twice: once on HN/Reddit across 4 comparables (389 replies), once on Product Hunt across 5 (228 replies). Also read case files and targeted grep passes, about 450 comments in total.
- **Data limits:**
  - No AI recruiting marketplace or "talent agent" in the dataset. career-ops is a candidate-side tool, not an intermediary, so the comparables are close in either audience or mechanism, not both.
  - Every product here succeeded, so this is not a forecast.
  - The data is English-speaking internet only.

## The product itself
- **Who it is for, and what they do today:** People who want a startup job, especially "top candidates" for roles like Founding Engineer or Account Executive. Today they apply on job boards and startup boards, cold-message founders on LinkedIn, ask for referrals, or work with agency recruiters. A growing group runs their own AI pipeline (career-ops and its forks).
- **Is the need real? Mixed.**
  - The job-seeker pain is strong. career-ops' launch post got 2,245 upvotes, and replies describe people building their own: "I’ve been building similar and have been having great results." ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefgsau/)). A recruiter in the same thread backs your "fewer, better intros" angle: "I'd much rather see 10 thoughtful applications" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/og9fn2p/)).
  - The other side is that intermediaries get doubted. On RentAHuman, commenters asked whether anyone was actually on the other side of the market: "find it empty other than marketing ploys designed by humans" ([HN](https://news.ycombinator.com/item?id=47005167)). On career-ops: "it's a one time use thing" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefs4vp/)).
  - A regex pass for "spam / who needs this / one-time" matched only 7 of 292 career-ops comments, so the premise itself is rarely attacked. The intermediary's credibility is what gets attacked.
- **Already out there:**
  - Do-it-yourself AI pipelines (career-ops, from the data). Ahead: no setup, and warm intros instead of cold applications. Behind: they cover any company, while you cover only 600+ partner roles.
  - Startup job boards and talent marketplaces such as Wellfound, Otta/Welcome to the Jungle and YC's Work at a Startup (from general knowledge, not in the data). Ahead: conversational intake and a direct intro. Behind: far larger role pools and long-standing trust.
  - Agency recruiters (general knowledge). Ahead: speed and no gatekeeping. Behind: human judgement and negotiation, which your own FAQ lists unanswered ("Can Pellar help me negotiate?").
  - The plain way: a referral or a direct note to the founder.
- **What got comparables picked up:**
  - A founder who answers in the thread all day (Lovon's case file says its comment count more than doubled similar products). You: [fill in: who staffs the PH thread all day].
  - A one-line reframe of a familiar step (Naoma: "Book a demo → Get an AI demo now"). You have it: "stop applying to startups, start getting introduced."
  - Credibility before features in a trust-sensitive category (Lovon's takeaway). You: partly. You have the round and the CEO video, but backer names and privacy details are missing from the material.
  - A small real story in the first comment (Tobira). You: missing. The planned maker comment asks the community for opinions instead of telling one story.
  - An exclusive PH code or perk (Lovon, Tobira). You: [fill in: any PH-only perk, e.g. priority intros].
- **What would stop a willing user:** It costs nothing and needs no install. What remains is trust:
  - Where WhatsApp/iMessage conversations go, who sees them, and whether a current employer could find out. "Not stated in launch material" (`PRODUCT.md`, How it works).
  - Geography. All examples are US-remote with USD salaries, and availability is not stated.
  - Whether your role type is in the pool of 600.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No stated data handling for candidate conversations over WhatsApp/iMessage/email | `PRODUCT.md`: "Data handling … Not stated in launch material". Littlebird and Tobira drew privacy questions on PH (8.3%, 7.1% of comments) | Blocks adoption for employed candidates | A short "what we store, who sees it, how to delete it, we never contact your current employer" block on the site and in the first comment (1 day) (Obj. 3) |
| ★ The role pool is opaque: no visible company list, no coverage by role or geography | "600+ roles", but the Jobs/Companies pages are links only; availability "Not stated". career-ops was hit on narrow coverage and country | Hurts: candidates cannot judge whether it is worth 2 minutes | Publish a breakdown by role family, location and stage, plus 10–20 named companies that agreed (1–2 days) (Obj. 2) |
| ★ Headline numbers have no method | "79,000 talent represented", "8 days average", "0 people ghosted" (`PRODUCT.md`, Claims). Naoma was asked for its sample, RentAHuman's counter was mocked on HN | Hurts credibility | Footnote each number (period, denominator, what counts) or drop it (hours) (Obj. 4) |
| FAQ answers missing for the questions people will ask first | "Will this waste my time?", "What happens when I say yes?", "Can Pellar help me negotiate?", "What if I'm not ready to move yet?" are listed without answers | Hurts | Write the five answers before launch (hours) (Obj. 5) |
| No visible incentive safeguard: companies pay you on hire | `PRODUCT.md`, Pricing: companies pay when they hire, fee not stated | Hurts trust with sceptical candidates | State how matching avoids steering to whoever pays most (fee is the same across companies? [fill in]) (Obj. 6) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
Your main platform is Product Hunt, so these are written for a warm thread: questions and doubts, not attacks. In backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "How does the matching actually work, and what happens after I say yes?"
- **How likely:** Very likely. How-it-works questions were 19% of PH comments across comparables, with 3+ comments on 4 of 5 of them. Your FAQ lists "What happens when I say yes to a role?" unanswered.
- **Seen on comparables:** Tobira: "when two agents match, what does the actual handoff to humans look like?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)). Lovon: "what happens when Anna doesn't know how to respond?" ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)).
- **Does it apply to you?** Yes. "Matching engine" and "AI models / providers: Not stated" (`PRODUCT.md`, How it works).
- **Do before launch:** Add one paragraph on the site: what signals the match uses, what the company sees in the intro, and what the candidate sees back.
- **Prepared answer:** "You chat for about two minutes about role, dealbreakers and goals. We rank you against the 600+ open roles from startups we work with directly, using [fill in: signals]. When you say yes, we send the hiring manager [fill in: what the intro contains]. If they say yes too, you are connected directly. If they pass, [fill in: what you are told]."

### 2. "Which companies are these, and is it only US/remote engineering?"
- **How likely:** Very likely. Network size was asked on Tobira, country on career-ops, and languages/regions on Naoma, Tobira and Lovon. You show only US-remote, USD examples, and availability is not stated.
- **Seen on comparables:** Tobira: "curious how many companies are in the network already?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)). career-ops: "Does it work for every country? Including Europe?" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefjzlx/)).
- **Does it apply to you?** Yes. "Geographic availability: Not stated in launch material." You are based in Germany but show US roles (`PRODUCT.md`), so Europeans in the thread will ask.
- **Do before launch:** Publish the role breakdown (role family × location × stage), and name the companies that allow it.
- **Prepared answer:** "Right now the 600+ roles are [fill in: split by region and role]. We only list roles where we know the hiring team, so the pool is narrower than a job board by design. If your area isn't covered yet, [fill in: what happens, waitlist or 'not ready yet' flow]."

### 3. "Who sees my WhatsApp chats, and can my current employer find out?"
- **How likely:** Likely. Privacy was raised on 2 of 5 PH comparables (Littlebird 8.3%, Tobira 7.1%) and is the top doubt on Littlebird overall. Your exposure is high: intake runs over personal messaging, and data handling is not stated.
- **Seen on comparables:** Tobira: "can users see the conversation that happened between the agents?" ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)). Littlebird: "If you thought Slack logs were damning in discovery, wait til someone suing or prosecuting you figures out that everything you typed and looked at, etc., is in the cloud" ([HN](https://news.ycombinator.com/item?id=47494592)).
- **Does it apply to you?** Yes. `PRODUCT.md`: "Data handling … Not stated in launch material."
- **Do before launch:** Put a plain privacy block on the Talent page. Cover what is stored, for how long, who at the company sees it, and that nothing goes to a company before you say yes [check: is that true?]. Mention the existing Bug Bounty page.
- **Prepared answer:** "Your conversation is stored [fill in: where, how long]. No company sees your profile until you reply yes to a specific role. You can delete everything by [fill in]. We never contact your current employer."

### 4. "79,000 talent for 600 jobs? And '0 ghosted', '8 days' measured how?"
- **How likely:** Likely. Claim doubt showed up on 3 of 5 PH comparables (Naoma's conversion stat was asked about directly). On HN, RentAHuman's own counters were turned against it. Your exposure: three unsourced headline numbers.
- **Seen on comparables:** Naoma: "The 10-20% visitor-to-demo conversion stat is quite impressive - what was your sample?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). RentAHuman: "Note how the number advertising how many bots actually use RentAHuman has vanished from their website." ([HN](https://news.ycombinator.com/item?id=47004525)). career-ops' top Reddit replies were about one misworded number: "We clearly have a different understanding of the term "job offer"" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oefn2sk/)).
- **Does it apply to you?** Yes. `PRODUCT.md`, Claims: "Roughly 79,000 'talent represented'", "8 days average time to first interview", "0 people ghosted". No method is given for any of them.
- **Do before launch:** Define each number in a footnote. Check that "talent represented" means what a reader will assume, and if it doesn't, rename or drop it. A ratio of roughly 130 candidates per role invites "so most people get nothing".
- **Prepared answer:** "'Talent represented' means [fill in]. The 8 days is the average across [fill in: period, n] intros that led to a first interview. 'Ghosted' means [fill in: definition]."

### 5. "Will this waste my time? What if I'm not a fit for any of the 600?"
- **How likely:** Likely. Your own FAQ predicts it and leaves it unanswered. Use-case and "who is it for" questions appeared on 3 of 5 PH comparables.
- **Seen on comparables:** Lovon: "Who’s your primary user today?" ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)). career-ops: "but what if I am not interested in an AI company?" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oeg8yos/)).
- **Does it apply to you?** Yes. Your positioning is "top candidates", and the FAQ items "Will this waste my time?" and "What if I'm not ready to move yet?" have no answers (`PRODUCT.md`, Features §9).
- **Do before launch:** Answer all listed FAQ items on the site, and say what a candidate hears when there is no match.
- **Prepared answer:** "If none of the current roles fit, we tell you so in chat instead of pushing you into one, and [fill in: we keep you on file / notify you when one opens]."

### 6. "Companies pay you, so whose agent are you really?"
- **How likely:** Possible. This is from general knowledge about recruiter incentives plus the "losing human touch" concern on Naoma. The comparables did not draw it directly, but your FAQ already has to answer "Is this actually free?"
- **Seen on comparables:** Naoma: "Another concern here is (obviously) losing human touch with your potential customers." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)).
- **Does it apply to you?** Partly. The model is placement fees from companies, amount not stated (`PRODUCT.md`, Pricing).
- **Do before launch:** Decide whether to disclose the fee model. At minimum, say whether all partner companies pay on the same terms.
- **Prepared answer:** "Companies pay us only when a hire happens, so we only earn when the match is good for both sides. [fill in: fee structure is the same across companies / how ranking is kept independent of fees]."

### 7. "Isn't this just a spam cannon / another AI layer in hiring?"
- **How likely:** Possible on PH, likely if you post on Reddit or HN. On career-ops it came from a few low-scored replies. RentAHuman on HN drew "needlessly dehumanizing".
- **Seen on comparables:** career-ops: "so you're telling me it's not just a fancy spam cannon" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oepb3cx/)). RentAHuman: "This is needlessly dehumanizing." ([HN](https://news.ycombinator.com/item?id=46885260)).
- **Does it apply to you?** Mostly no. You do the opposite of mass applying ("Warm intros only", "No forced AI interviews"). Lead with that.
- **Prepared answer:** "We don't apply anywhere for you. Every intro goes to a hiring team we know, only after you say yes, so companies get fewer, better-fit candidates."

## Also likely to come up
1. "Can Pellar help me negotiate the offer?" Comp coaching was asked for on career-ops PH. Your FAQ lists it unanswered.
2. "Do you support non-engineering roles, e.g. design, ops, marketing?" career-ops was hit for being engineer-centric: "It's designed for software engineers though" ([Reddit](https://www.reddit.com/comments/1seyx2x/)).
3. "Which languages / countries, and is it EU-friendly?" You are a German company showing US roles.
4. "What does the company side cost, and how is it different from Wellfound or Work at a Startup?" (named rivals from general knowledge, not in the data)
5. "Is there a landing page before I have to chat? I just want to browse the roles." Tobira was asked this ("it just invites me to create my account right away").
6. "What model runs the agent, and does it ever hallucinate a role or salary?" AI models are "Not stated".
7. "Wishes: a Telegram/Slack channel, a 'passive mode' for people not ready to move, and LinkedIn import instead of typing my history."
8. "I said yes and nothing happened / the dashboard login didn't work." Day-one support load. Lovon's PH critique was "support is not responding to messages".
9. "Who are the backers in 'Startups backed by'?" The names are missing from the material. Who-is-behind questions were 5.7% of PH comparables' comments.
10. "Isn't this a one-time thing? I switch jobs every few years." career-ops: "it's a one time use thing".
11. "The 'Earn $2,000' referral looks like growth hacking. What are the terms?" The referral offer is a link only in the material.
12. "Is the CEO video / launch post AI-written?" This was raised on Tobira's PH thread (launch-post bucket 14%). Write the first comment yourselves.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill ("congrats on the launch") | Nearly every PH comment on Lovon and Naoma opens this way, e.g. "Congratulations on the launch. Looks really cool." ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)) | Yes |
| The idea hits a felt pain | Tobira: "The part about no more LinkedIn flooded with AI-written messages is superb. That's the pain everyone feels." ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)) | Yes: "stop applying, get introduced" |
| The reframe of a dreaded step | Naoma: "The "instant demo vs. wait 5 days" reframe is spot on." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes |
| Conversational format feels natural | Lovon: "Voice-first therapy feels way more natural than typing that alone is a big UX win." ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)) | Yes: WhatsApp/iMessage intake |
| A personal use ("I wish I'd had this") | Lovon: "This hits home. Went through a tough time a few years ago" ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)) | Yes: job-search stories will appear |
| Solves a real problem, not a demo | career-ops: "most people build demos but you built something that actually solved a real problem" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/oehadrq/)) | Partly: only if you show real intro outcomes |
| Quality over volume (defenders' answer to "spam cannon") | Recruiter on career-ops: "I'd much rather see 10 thoughtful applications" ([Reddit](https://www.reddit.com/comments/1sd2f37/_/og9fn2p/)) | Yes |
| Looks polished and professional | Naoma: "I especially like the aesthetics, Naoma looks very nice and professional" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | [check: site design] |
| Free for candidates | Inferred from your product (FAQ "Is this actually free?" → yes) | Yes |
| "No forced AI interviews" stance | Inferred from your product | Yes |

## Launch route
**How the closest comparables spread:**
- **Lovon:** Product Hunt → ignited on PH, day 0, by the maker. Posted "Lovon AI Therapy — Talk it out and feel better": 826 votes, #1, 269 comments ([PH](https://www.producthunt.com/products/lovon/launches/lovon-ai-therapy)). The co-founder posted it himself, disclosed the $850K pre-seed in the first comment, gave out a PH-only code and replied all day.
- **Naoma:** Product Hunt → PH, day 0, by the maker. "The video AI demo agent for B2B SaaS for immediate demos": 663 votes, #1, 382 comments ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). It launched a month after its $440K pre-seed and was relaunched later.
- **Tobira:** Product Hunt → PH, day 0, featured by the platform. "A network where AI agents find deals for their humans": 731 votes, #1, 193 comments ([PH](https://www.producthunt.com/products/tobira-ai/launches/tobira-ai)). A well-known hunter posted it, and the first comment told a small personal experiment.
- **Littlebird:** Show HN → ignited on Product Hunt, day 0, through an influencer post. It launched alongside an $11M seed. "Show HN: Littlebird – Screenreading is the missing link in AI" got only 47 points ([HN](https://news.ycombinator.com/item?id=47492649)). Three days later Chris Messina hunted it on PH: 711 votes, #1 ([PH](https://www.producthunt.com/products/littlebird/launches/littlebird-2)).
- **RentAHuman:** X → X, day 0, by the maker posting daily signup counts. Its HN posts drew ethics debates and a Wired piece that found the marketplace empty ([HN](https://news.ycombinator.com/item?id=47004319)).
- **career-ops:** GitHub plus a maker-story Reddit post in r/ClaudeAI ("I built an AI job search system with Claude Code that scored 740+ offers and landed me a job. Just open sourced it.", 2,245 upvotes, [Reddit](https://www.reddit.com/comments/1sd2f37/)). That route works for a free open-source tool. It does not transfer to a VC-backed closed service, where the same post reads as an ad ("Get out of here with your bullshit self promotion." [Reddit](https://www.reddit.com/comments/1sd2f37/_/oehvpb4/)).

**Recommended order:**
1. **Product Hunt, launch day.** All four funded, closed, hosted comparables ignited there on day 0, and its audience is the right buyer: founders, early employees and job-curious builders. If you can get a well-known hunter, do it. Tobira and Littlebird both rode one. Otherwise post it yourselves like Lovon and Naoma. Staff the thread all day with all three founders, named.
2. **X and LinkedIn, the same morning:** the $3M pre-seed announcement, linking to the PH page. This is what you already plan. If the founders or investors have a real audience on X, that post can carry more than PH. If not, treat it as a credibility signal, not a distribution channel. RentAHuman's X route only worked because of a meme-able premise and daily public numbers.
3. **Reddit: not as a launch.** Most job-search subreddits restrict self-promotion [check each community's rules]. Only post there later as a founder story with real outcome data, never as a product post.
4. **Hacker News: optional, later, and only with substance.** Littlebird's Show HN got 47 points while its PH launch hit #1. HN reads 15% negative and 9% anti-AI in general (`yb.py platforms`), and recruiting intermediaries are a sore subject there (general knowledge). If you go, post a technical write-up (how matching works, what you learned from N intros) rather than "Show HN: Pellar". Expect objections 4, 6 and 7 to lead.

**First post: title options (Product Hunt name — tagline)**
- "Pellar — Stop applying to startups. Get introduced." Your own reframe, built like Naoma's "Book a demo → Get an AI demo now".
- "Pellar — An AI talent agent that intros you to startup hiring managers." Plain-capability style, like Tobira and Lovon.
- "Pellar — Tell it what you want on WhatsApp. Get warm intros to startups."

**First comment (from a named founder, written by you, not generated):**
- Open with one real story: one candidate, one intro, how many days to the meeting. Do this instead of asking "would you use it?" Tobira's takeaway was that a real small story beats a grand vision.
- Then add, in this order: who you are (three founders, Germany, $3M pre-seed, named backers if allowed); how matching works in three sentences; the privacy block; where the 600 roles are; and the footnoted numbers.
- End with a PH-only perk [fill in: e.g. priority intros this week], as Lovon and Tobira did.

## Pre-launch checklist
1. ★ Privacy block: what is stored from WhatsApp/iMessage/email chats, who sees it, retention, deletion, and "no company sees you before you say yes" [check].
2. ★ Role-pool transparency: breakdown by role family, region and stage, and named companies where allowed. State geographic availability.
3. ★ Footnote or drop "79,000 talent represented", "8 days", "0 ghosted".
4. Answer every FAQ listed on the site ("waste my time", "what happens when I say yes", "negotiate", "not ready yet").
5. Say how the company fee is structured, or at least that it does not affect ranking [fill in].
6. Fill the "Startups backed by" section with names, or remove it.
7. Explain the "Earn $2,000" referral terms, or hide the link on launch day.
8. Test end to end on a clean phone: "Chat with Pellar" on the web, WhatsApp, iMessage and email intake, login and dashboard. Do the same from a non-US number.
9. Plan support capacity for launch day. Lovon's top PH critique was unanswered support.
10. Check that the name "Pellar" is not taken by a known product or trademark in recruiting or AI [check: not verifiable from the project].
11. Write the PH first comment and all thread replies yourselves, with a named founder on each.

Follow-ups I can do: draft the PH first comment and the five prepared answers in full, or go deeper on the HN option.
