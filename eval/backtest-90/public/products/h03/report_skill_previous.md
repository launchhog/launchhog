# Launch review: Ledgerleaf

## In one paragraph
Ledgerleaf is a browser writing app for people working on books. It reads the whole manuscript and points at characters, threads left hanging, facts that don't agree between chapters, stumbling passages and repeated words. It never writes a word for you. It is for novelists and long-form writers who want structural help without AI prose. **Is it ready to share publicly? Yes for a Show HN, with four fixes first.** The idea and the stance ("strengthen your writing, don't replace it") are the kind of thing Hacker News rewards. The two closest comparables, Trails (books plus an LLM finding connections) and Lathe (use LLMs to learn, not to skip), were solo Show HN posts. They reached 524 and 402 points on day one with no prior audience. **Expect a mixed, argumentative HN thread, not a warm one.** Based on what the comparables drew, the first complaints will be:
1. Some of the AI's findings are wrong or meaningless.
2. People can't tell where the manuscript goes or which AI reads it.
3. A premise fight: "the thinking is the point".
4. The actual feature sits behind a sign-up and a 29 €/month plan.
5. "Why not just paste my book into Claude?"

None of these needs new features. They need the sample-book findings open without an account, a plain data-flow statement, and a post you wrote yourself.

## What I read
- **Your project:** `PRODUCT.md` (the only file; there is no code, README or landing page in the folder, so everything about the product below comes from that doc).
- **Comparable breakouts:**
  - **Trails**: solo, closed, free. Show HN, an LLM reads 100 books and surfaces connections. It is the closest match on "AI reads books and points at structure", and its thread is mostly about whether those findings mean anything.
  - **Lathe**: solo, Show HN. "Use LLMs to learn a new domain, not skip past it." It is the closest match on your stance against de-skilling.
  - **Littlebird**: small team, closed, freemium subscription. "Knows your work", sends your data to the cloud. It is the closest match on the privacy and pricing shape.
  - **Echo (Tracer)**: closed, Show HN with a sign-up wall and no model disclosure. It is the closest match on the sign-up and "which model?" risk.
  - Humanizer (writing tools, Reddit) was used for a cross-check only.
- **What I read:** the checklist scanned 372 HN and Reddit replies. I read about 80 closely (the head of each thread), plus corpus-wide `--grep` passes on de-skilling, sign-up walls, model disclosure, pricing and writing tools.
- **Data limits that matter here:**
  - No comparable is a fiction-writing tool, and the corpus has no writer subreddits (r/writing and similar). Predictions about how writers will react come from adjacent products and are labelled as inference.
  - Every comparable succeeded, so the data shows what breakouts were criticised for, not why other launches died.
  - Pricing complaints are thin in the corpus. The pricing prediction rests mostly on Echo plus the fact that all seven closed-source solo Show HN breakouts in the data were free or had a free core (see Launch route).

## Likely objections, most likely first

### 1. "Half of these findings are the LLM seeing connections that aren't there"
- **Seen on comparables:** This was the dominant theme on Trails and the main split on Lathe.
  - Trails: "It kinda seems like the AI found a bunch of loosely related things and mislabeled the group." ([HN](https://news.ycombinator.com/item?id=46570568))
  - Lathe: "They hallucinate details which the student will not have the knowledge to challenge." ([HN](https://news.ycombinator.com/item?id=48437525))
  - On Trails, the replies with the most votes and replies were about output quality, for example "The actual data or outputs seem to be more or less...trash?" ([HN](https://news.ycombinator.com/item?id=46571393)).
- **Does it apply to you?** Yes. The whole product is AI findings, and `PRODUCT.md` claims no accuracy figures ("No performance numbers, accuracy figures or benchmarks are claimed"). Your showcase is a classic novel that HN readers know. They will open the sample book and check every "facts that don't agree" finding against the text, just as Trails readers checked "Thanos committing fraud".
- **Do before launch:**
  - Go through every finding on the sample book yourself and remove or fix the weak ones. The sample is your hero screenshot.
  - Put a short "what it gets wrong" note on the site: unreliable narrators, deliberate contradictions, dialect repetition `[fill in: the false-positive cases you have actually seen]`.
  - Make sure "mark as deliberate" is visible in the sample, because it is your answer to this objection.
- **Prepared answer:** "Yes, it will flag things that aren't problems. That's why every finding points at the passage, and you can set it aside or mark it deliberate. It never changes the text. On the sample book, [fill in: rough share of findings you'd call real, if you have measured it]. Post the ones that are wrong and I'll look at them."

### 2. "Where does my manuscript go, and which AI reads it?"
- **Seen on comparables:** 2 of 4 drew it heavily (privacy was 23% of Littlebird's comments).
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a cloud solution, regardless of any claims you make about encryption." ([HN](https://news.ycombinator.com/item?id=47494634))
  - Echo: "No single signin. Privacy policy allows training. No try it first without credit card." ([HN](https://news.ycombinator.com/item?id=49027029))
  - Echo also drew: "No benchmarks, no info on which models are used" ([HN](https://news.ycombinator.com/item?id=49026989)).
- **Does it apply to you?** Yes. `PRODUCT.md` says "Which AI models or providers are used is not stated in launch material" and "Where data is stored / hosted: Not stated." Unpublished manuscripts are about as sensitive as personal text gets for your audience. Your strongest promise, "never used to train AI ... by anyone we work with", depends on your AI provider's terms. Readers will ask which provider that is.
- **Do before launch:** Add one plain paragraph to the site and the first comment covering:
  - which provider and model reads the book `[fill in]`;
  - that provider's retention and training terms for API traffic `[fill in]`;
  - where books are stored `[fill in: country / host]`;
  - exactly what "private" switches off (the reading and the side agent both, presumably `[check]`).

  Make sure the Privacy page says the same thing.
- **Prepared answer:** "Book text is sent to [fill in: provider/model] to produce the reading. Under [fill in: provider's API terms] it isn't used for training or kept beyond [fill in]. Books are stored in [fill in]. Mark a book private and none of it goes to any AI; you just lose the reading for that book. Export or delete everything at any time."

### 3. "The thinking is the point. Why would a writer want a machine reading their book for them?"
- **Seen on comparables:** It appeared on both books- and learning-adjacent comparables.
  - Trails: "What is the point of having a machine do this “thinking” for us? The thinking is the point." ([HN](https://news.ycombinator.com/item?id=46573399))
  - Trails: "I think that this sucks the discreet joy out of reading and learning." ([HN](https://news.ycombinator.com/item?id=46570686))
  - Lathe's thread also turned into a de-skilling debate ("if your power is LLM, what are you without it ???", [HN](https://news.ycombinator.com/item?id=48441533)).
- **Does it apply to you?** Partly. Your pitch is literally the answer ("strengthen ... not replace", the "dialectic"), so you start ahead of Trails. But the framing also invites the debate. On HN 9% of sampled comments are anti-AI in general (`yb.py platforms`), and part of the thread will argue about AI and writing rather than your product. My inference: noticing your own loose threads *is* the writer's craft, and some readers will say so.
- **Do before launch:** Put one concrete before/after from your own writing in the post: a thread you'd dropped that it caught, and what you then did yourself. That turns the stance into evidence.
- **Prepared answer:** "Agreed that the thinking is the point. That's why it never writes or rewrites anything. It points at a passage and you decide. It does the bookkeeping a second reader would, like who is where and what was promised in chapter 3, so you spend the thinking on the book. If you'd rather keep track of all of that yourself, you should."

### 4. "So the free tier is just an editor, and the actual feature is 29 €/month behind a sign-up?"
- **Seen on comparables:** Echo was hit hard on the sign-up wall.
  - "A “Message Echo” textbox that makes it look like you can get a response to a prompt without logging in, only to redirect to the sign-up page." ([HN](https://news.ycombinator.com/item?id=49032948))
  - Echo was also hit on price compared with flat-rate subscriptions: "1/3rd of the published API pricing is not very appealing." ([HN](https://news.ycombinator.com/item?id=49029061))
  - Data: 7 closed-source solo breakouts in the data launched with HN first. 6 were free or had a free core (Trails, Moltbook, isometric.nyc, voice-agent-ntik, Are You in the Weights, context-mode). The pricing of the seventh, Fablepool, is not recorded. None put its core feature behind a subscription.
- **Does it apply to you?** Yes. Per `PRODUCT.md`, the reading of the book is only in Author (29 €/month). Free is "the writing app in the browser, with one book". HN readers will also compare 29 €/month against a 20 $/month general chatbot plan that can read a whole manuscript (my inference). The launch discount needs an email to you, which means friction and an extra step.
- **Do before launch:**
  - Make the sample book and its findings viewable **without an account**. `[check: does "try the sample book first" currently require sign-in?]`
  - Say whether the 14-day trial needs a card `[fill in]`.
  - Consider a small free allowance of the reading on your own book (e.g. one chapter). That is a product decision for you, not a fact.
  - Put the discount code in the post instead of "email me".
- **Prepared answer:** "The reading costs me real AI usage per book, so it's in the paid plan. There's a 14-day trial [fill in: card or no card], and the sample book shows exactly what you'd get. HN code: [fill in]."

### 5. "Why not just paste the manuscript into Claude/ChatGPT and ask for plot holes?"
- **Seen on comparables:** "why not X" appeared on all 4 (4.2% of comments on average). The do-it-yourself version came up every time.
  - Lathe: "Not sure why I would try this over a hand-written promot." ([HN](https://news.ycombinator.com/item?id=48435712))
  - Trails: "I did something similar whereby I used pdfplumber to extract text from my pdf book collection." ([HN](https://news.ycombinator.com/item?id=46570929)). This was the most-replied comment in the Trails thread.
  - A free Claude skill that does nearly your feature list exists in the data: graphify-novel, "checks for contradictions, flags unresolved setups" ([Reddit](https://www.reddit.com/comments/1sk9tds/)).
- **Does it apply to you?** Yes. Named alternatives readers will cite:
  - From the data: graphify-novel, and plain Claude or ChatGPT with the book pasted in.
  - From general knowledge, not in the data: ProWritingAid and AutoCrit (repeated words, readability), Sudowrite and Novelcrafter (codex/story bible, though they also generate prose), Scrivener plus a hand-kept story bible, and human beta readers or an editor (the do-nothing alternative).
- **Do before launch:** Add one sentence on the site naming what you do that a chat window doesn't: findings pinned to passages that persist and update as you write, a take-up / set-aside / deliberate state, and private books. `[check: does it re-read incrementally as you edit? PRODUCT.md says "as you write"]`
- **Prepared answer:** "You can, and for one pass it works. Ledgerleaf is for the 40th pass: it keeps the reading current as the book changes, pins each finding to the passage, and remembers what you've already dismissed. Unlike Sudowrite or Novelcrafter, it never generates prose."

### 6. "The post reads AI-written. Do you actually use this on your own writing?"
- **Seen on comparables:** 2 of 4 drew it.
  - Trails: "Well even the post itself reads to me as AI generated" ([HN](https://news.ycombinator.com/item?id=46570093)).
  - Lathe: "I cannot really tell from this introduction whether you actually use and like it" ([HN](https://news.ycombinator.com/item?id=48435712)).
- **Does it apply to you?** Possibly. A post about a writing app will be read for prose quality more closely than most. You are a first-time solo maker, which is a plus if it's visible.
- **Do before launch:** Write the Show HN text and every reply yourself, with no AI polishing. Say who you are, that it's your first product, and what you are writing with it `[fill in]`.
- **Prepared answer:** "I wrote this post myself. [fill in: what you write and how you've used Ledgerleaf on it.]"

### 7. "How does it actually read a whole book? Context window, chunks, a graph?"
- **Seen on comparables:** 4 of 4 drew how-it-works questions.
  - Lathe: "How do you deal with context length degradation here?" ([HN](https://news.ycombinator.com/item?id=48437434))
  - Trails: "Do you have details of the tech stack?" ([HN](https://news.ycombinator.com/item?id=46576084))
- **Does it apply to you?** Yes. `PRODUCT.md` says only that there is one "system" behind the reading and the side agent; "no further detail is stated". The headline claim "knows your whole book" names a mechanism without explaining it.
- **Do before launch:** Write one paragraph you're willing to share: how the book is represented `[fill in]`, how long a manuscript it handles `[fill in]`, and how often it re-reads `[fill in]`.
- **Prepared answer:** Use that paragraph. Echo was criticised for not saying which models it used, and it declined to disclose its routing decisions even after adding an eval page. A straight technical answer is safer.

## Also likely to come up
1. "If you need software to find your plot holes, get a beta reader or an editor." (the premise, do-nothing alternative; inferred from the Trails "thinking is the point" thread)
2. "When I mark something deliberate, does it stop flagging it, and does it remember after I rewrite that chapter?" (how it decides; nothing in `PRODUCT.md` says)
3. "It flagged my unreliable narrator's lie as a continuity error." (wrong result someone will post; built-in weakness of LLM readers, which cannot tell intent from mistakes)
4. "Which model is this, and why not a local one so nothing leaves my machine?" (why this component; Littlebird drew "local-first" asks repeatedly, [HN](https://news.ycombinator.com/item?id=47495962))
5. "Let me bring my own API key or local model for private books." (wish, a knob)
6. "Export the findings back into Word as comments so I can send it to my editor." (wish, the next step in the job; inferred, as the editor step is where a manuscript goes next)
7. "Scrivener / Obsidian sync, not one-time import." (wish, a named integration; `PRODUCT.md` lists import only)
8. "My Scrivener project / Obsidian vault came in mangled." (day-one breakage, import edge cases; untested claims in the doc)
9. "The sign-up / reading queue fell over when HN arrived." (day-one breakage; also a cost risk, because each new Author trial triggers a full-book AI read `[check capacity]`)
10. "Theorems and proofs? Then add Lean." (you asked, and you have no Lean support; HN will answer)
11. "Does it work for non-English manuscripts?" (does it cover my corner)
12. "Who are you, where is this hosted, is it GDPR-compliant?" (the makers; euro pricing signals the EU, and Littlebird answered this unprompted with "SOC2, GDPR, and CCPA", [HN](https://news.ycombinator.com/item?id=47495289))
13. "What happens to my books if I stop paying for Writer: back to one book?" (price model; `PRODUCT.md` does not say `[fill in]`)
14. "Ledgerleaf: is that name taken, and can I search for it?" `[check: name not verified against existing products or trademarks]`

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The stance: AI that makes you better rather than doing it for you | Lathe broke out on exactly this positioning: "This is really good! ... it seems like this method of learning is working really well for me" ([HN](https://news.ycombinator.com/item?id=48450234)) | Yes |
| Plain goodwill toward a solo first-time maker asking for feedback | Present on every comparable; Trails and Lathe were both maker-ignited solo posts | Yes |
| The defenders' answer to the premise fight ("it never writes a word") | Trails drew defenders: "I have a literary education and I’m actually shocked at how good most of these threads are." ([HN](https://news.ycombinator.com/item?id=46574893)) | Yes |
| Works when tried: a concrete finding on the sample book | Littlebird: "tried this last week. typed three words, got back a full breakdown" ([HN](https://news.ycombinator.com/item?id=47493173)) | Partly (depends on objection 1) |
| How it looks: findings pointed at the exact words | Trails: "This is a beautiful piece of work." ([HN](https://news.ycombinator.com/item?id=46571393)) | Partly `[check: the site was not reviewed]` |
| A personal use: readers sharing their own book workflows | Trails: "Nice! I've been using Claude Code and ChatGPT for something similar." ([HN](https://news.ycombinator.com/item?id=46572713)) | Yes |
| One smart design choice singled out | Littlebird: "Screenreading is a smart way to solve the integration problem." ([HN](https://news.ycombinator.com/item?id=47496392)); yours is "never writes into your work" | Yes |
| Private books: mark one private and no AI sees it | Inferred from your product | Yes |
| Bring your existing draft: Scrivener, Word, Obsidian vault | Inferred from your product | Yes |
| The math angle: following theorem and proof dependencies | Inferred from your product; HN has a math audience | Partly |

## Launch route
- **How the closest comparables spread:**
  - **Trails:** HN, then HN, same day, maker-ignited, no audience. "Show HN: I used Claude Code to discover connections between 100 books", 524 points, 146 comments ([HN](https://news.ycombinator.com/item?id=46567400)).
  - **Lathe:** HN, then HN, same day, maker-ignited. "Show HN: Lathe – Use LLMs to learn a new domain, not skip past it", 402 points, 72 comments ([HN](https://news.ycombinator.com/item?id=48433756)).
  - **Littlebird:** a Show HN at 47 points, then Product Hunt #1 three days later, because a top hunter launched it. You can't copy that without an existing relationship.
  - **Echo:** Show HN, 484 points, but a hostile thread over sign-up, privacy and missing model info.
- **Across all 175 solo makers in the data:** 115 were ignited by the maker's own post, not by an existing audience. **Having no audience is the normal case here.** They mostly launched on Reddit (79 started and ignited there) and HN (19). Only 5 went Product Hunt to Product Hunt.
- **Recommended order for you:**
  1. **Show HN first** (your plan, and the right one). Your comparables prove the format works for a solo maker with no following, and HN is where the stance-against-de-skilling post did best. Post on a weekday morning US time `[general knowledge, not in the data]`, and stay in the thread answering for the first several hours.
  2. **Then writers' communities, one post each, a few days later,** written for writers rather than engineers: r/writing, r/fantasywriters, r/selfpublish, NaNoWriMo-type forums `[general knowledge, not in the data: the corpus has no writer communities]`. Check each subreddit's self-promotion rules before posting. Many writing subs ban promotion outright or allow it only in designated threads.
  3. **Product Hunt only later, if at all.** It is warm but rarely ignites solo makers in this data, and without a known hunter you'd be one of many.
  4. If you have even a small following on X or Bluesky among writers, post a 30-second clip of one finding there on the same day as Show HN. Otherwise skip it.
- **Title options, modelled on Trails and Lathe** (a first-person or stance-led title, no hype words):
  - "Show HN: Ledgerleaf – a writing app that reads your whole book but never writes a word of it"
  - "Show HN: I built an editor that finds loose threads in your novel without writing for you"
  - "Show HN: Use AI to keep track of your book, not to write it"
- **First comment, in your own words:**
  - who you are and that this is your first product;
  - the one finding on your own writing that convinced you;
  - the data-flow paragraph (objection 2);
  - what it gets wrong (objection 1);
  - the price and the HN code;
  - the theorem/proof question you want answered.

## Pre-launch checklist
- [ ] Sample book and its findings viewable without an account. Echo was punished for a sign-up wall disguised as a demo.
- [ ] Every finding on the sample novel checked by hand; weak ones removed. Readers will verify them against a book they know.
- [ ] Data-flow paragraph on the site and in the first comment: provider and model, retention and training terms, hosting location, what "private" disables `[fill in all]`.
- [ ] Trial terms stated (card or no card) and the HN discount code in the post, not by email.
- [ ] One-paragraph "how it reads a whole book" explanation, including the manuscript length limit `[fill in]`.
- [ ] One "what it gets wrong" note (deliberate contradictions, unreliable narrators).
- [ ] Sentence on what it does that pasting into a chatbot, graphify-novel or ProWritingAid doesn't.
- [ ] Launch post and replies written by you, unpolished by AI; say what you write with it.
- [ ] Imports tested end to end on a clean account: a real Scrivener project, a .docx with comments and footnotes, an Obsidian vault with links.
- [ ] Sign-up, trial start and first full-book reading load-tested, and a cap on your own AI spend if a few hundred trials start in an hour.
- [ ] Name check for "Ledgerleaf" against existing products, apps and trademarks `[check]`.
- [ ] Credit any open-source project or model the reading builds on, if any `[check]`.

Follow-ups I can do: draft the Show HN post and first comment, or go deeper on any objection (e.g. pull every de-skilling thread in the data).
