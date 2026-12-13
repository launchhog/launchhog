# Launch review

**Product:** Ledgerleaf: a browser writing app that reads your whole book as you write and never writes a word of it for you.

## In one paragraph
Ledgerleaf is a browser editor for book-length writing. It reads the whole manuscript and points at characters, threads left open, facts that disagree between chapters, stumbles and repeated words. It never writes into your text. Short answer: **yes, you can share it publicly. A Show HN is the right first post for a solo maker with no audience.** Two unfunded solo makers with closely related ideas got there from nothing: Trails, an LLM reading 100 books (524 points), and Lathe, "use LLMs to learn, not skip past it" (402 points). Fix four things first, each about an hour to a day of work. (1) Say which AI provider gets the text and where books are stored. (2) Show findings on a text the model cannot already know, not only on a famous classic novel. (3) Make the AI reading tryable without an email or a paid plan. (4) Put the discount code in the post rather than behind an email. Expect a split thread. Hacker News is lukewarm to cold on AI (about 15% of replies are negative and about 9% are anti-AI in general, per `yb.py platforms`). The first things people will say: "the thinking is the point, keep AI out of my book"; "are these findings real or LLM noise?"; "which AI company reads my unpublished manuscript?"; and "why not paste it into Claude or Gemini?". Your "never writes a word" stance and the per-passage pointers are what will land.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, landing page or repo, so every statement about the product below comes from that document.
- **Comparable breakouts.** All five are in the dataset, and none is an AI writing app for authors, so these are the closest by stance and audience:
  - **Trails**: a solo, unfunded, closed Show HN. An LLM reads books and surfaces connections. Closest on "AI reads a long text and points out what it found" (132 comments).
  - **Lathe**: a solo, unfunded Show HN built on "use AI to strengthen the human, not replace them". Same premise as yours (74 comments).
  - **Littlebird**: a closed, paid, cloud AI that reads your private material. Closest on the privacy exposure (89 comments, from HN and Product Hunt). It is a funded startup, so I weighted it less.
  - **Humanizer**: the writing / AI-prose debate (255 comments, mostly Reddit and X).
  - **Paradigm**: a closed, paid consumer AI product on Product Hunt (61 comments). Used for buyer questions.
  - Also used: a Reddit post for **graphify-novel** (inside the `graphify` file), an open skill doing nearly your exact job for fiction writers.
- **What I ran:** `yb.py checklist` over the five, which scanned 372 HN and Reddit replies. I read about 90 comments in full: Trails, Lathe and Littlebird HN threads by engagement, Paradigm and Littlebird Product Hunt questions, and `comments all --grep` passes on manuscripts and fiction, de-skilling, subscriptions and model questions.
- **Data limits that matter here:**
  - No comparable is a writing tool for novelists, and the dataset has no writer communities (r/writing, r/fantasywriters and the like). Reaction from working writers is therefore inferred, not measured.
  - Every comparable succeeded.
  - Pricing pushback is thin in this data because most comparables were free.

## The product itself
- **Who it is for, and what they do today.** Novelists and long-form writers who want structural help without AI prose. Today they use:
  - Scrivener or Word, plus a hand-kept story bible or series bible, Plottr, or a spreadsheet
  - human beta readers and developmental editors
  - style checkers such as ProWritingAid or AutoCrit
  - more and more, pasting chapters into a long-context chatbot. (Tool names are from general knowledge; they are not in the data.)
- **Is the need real? Mixed.**
  - *For:* In the Trails and Lathe threads I read, about 8 replies were for the idea or described their own use. Examples: "feels like a sane way to use LLMs in this crazy time!" ([Lathe, HN](https://news.ycombinator.com/item?id=48435453)) and "I've been using Claude Code and ChatGPT for something similar" ([Trails, HN](https://news.ycombinator.com/item?id=46572713)). Someone also built graphify-novel for exactly your job: "which threads are still open? `graphify-novel` handles all of that" ([Reddit](https://www.reddit.com/comments/1sk9tds/)).
  - *Against:* About 7 replies questioned the value or the premise, for example "What is the point of having a machine do this "thinking" for us? The thinking is the point." ([Trails, HN](https://news.ycombinator.com/item?id=46573399)).
  - The need for continuity tracking is real. Whether writers will trust an LLM to do it is the open question.
- **Already out there:**
  - *Pasting the manuscript into Claude, Gemini or ChatGPT.* You are ahead on findings pinned to passages, the take up / set aside / deliberate loop, and not rewriting the text. You are behind on price for people who already pay for a chatbot (general knowledge).
  - *graphify-novel* (in the data). You are ahead as a finished app for non-technical writers. You are behind on being free and open.
  - *Scrivener plus a hand-kept story bible.* You are ahead on automatic detection. You are behind on trust, being offline and desktop, and the writer's existing habit.
  - *AI manuscript analysers such as AutoCrit or Marlowe* (general knowledge, not in the data). `[check: how they compare on continuity and open threads]`
  - *Sudowrite / NovelCrafter* (general knowledge). These write for you; your stance is the opposite, and that difference is your pitch.
- **What got the comparables picked up, and whether you have it:**
  - A one-line contrarian stance on AI. Lathe's case says "A contrarian positioning: use LLMs to learn a new domain instead of skipping it". You **have** this ("never writes a word").
  - A personal, first-person Show HN by a solo maker (Trails, Lathe). You **have** this.
  - Concrete, inspectable examples. Trails' trail pages drew the thread. You **partly** have this: the site shows three findings, but only on a famous novel.
  - Free to try at once. Trails and Lathe were free. You **partly** have this: a sample book and a 14-day trial of the Author plan.
  - Privacy concerns answered before anyone asks. This was the Littlebird case takeaway. You **partly** have this: no-training and private-book promises, but the provider and hosting are not stated.
- **What would stop a willing user:**
  - The AI reading is only in the €29/month Author plan; the free tier is the editor alone (PRODUCT.md, "Pricing").
  - The AI provider and hosting location are unstated.
  - Marking a book private turns off the core feature.
  - It is browser-only; desktop and mobile apps are "coming soon".
  - An account is required.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ The AI provider and data location are not disclosed for unpublished manuscripts | PRODUCT.md "How it works": "Which AI models or providers are used is not stated", and "Not stated" for hosting. Littlebird drew 23% privacy replies on HN. | Blocks adoption | Add a data page naming the provider(s), their retention terms, where books are stored, and encryption. Half a day. See Objection 3. |
| ★ No proof that findings are right on a book the model has not read | The only demo is "a sample classic novel". Trails' top replies attacked the quality of its output. | Hurts | Add a demo on an original or unpublished text, ideally with one finding the app got wrong. One to two days. See Objection 2. |
| ★ The core feature is behind the €29 plan | Free = editor plus one book; reading = Author plan with a 14-day trial | Blocks adoption | Let the free tier run the reading on one book up to a word cap, or make the trial start without a card `[fill in: does the trial need a card?]`. About a day. See Objection 6. |
| Private mode switches off the product | "Mark a book private and nothing of it goes to any AI" | Hurts | Say this plainly. Longer term, offer a bring-your-own-key or zero-retention provider option. Days to weeks. |
| No desktop, offline or mobile app | Desktop and mobile are "coming soon" | Hurts (writers write offline) | Say what works offline in the browser `[fill in]`; give a date or drop "coming soon". |
| The discount needs an email to the maker | "Launch offer: email the maker … for a code" | Cosmetic | Put the code in the post. Five minutes. |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five appeared in the real thread, and about one in three of the rest.

### 1. "The thinking is the point. Why put an AI between a writer and their own book?"
- **How likely:** Very likely. Trails and Lathe both drew it, and both are close on premise. HN is about 9% anti-AI in general, and you are putting AI into creative writing.
- **Seen on comparables:** 3 of 5 (Trails, Lathe, Humanizer).
  - Trails: "What is the point of having a machine do this "thinking" for us? The thinking is the point." ([HN](https://news.ycombinator.com/item?id=46573399))
  - Trails: "I think that this sucks the discreet joy out of reading and learning." ([HN](https://news.ycombinator.com/item?id=46570686))
- **Does it apply to you?** Partly. You never write prose, but the app does "notice" structure on the writer's behalf (PRODUCT.md, Features 3), and that noticing is part of the craft.
- **Do before launch:** Lead the post with the dialectic: the writer decides on every finding, and "deliberate" is a first-class answer. Show one example where the right response was "mark deliberate".
- **Prepared answer:** "Agreed that the thinking is the point. That's why it never writes or rewrites a word, and every finding is a question you answer: take it up, set it aside, or mark it deliberate. It's closer to a continuity editor's margin notes than to a co-writer. If it ever feels like it's doing your thinking, I want to hear where."

### 2. "These findings look like LLM noise. Is the app actually right?"
- **How likely:** Very likely. It was the head of the Trails thread, and Lathe's top critique was hallucination. Your only demo is on a classic novel the model has probably already read.
- **Seen on comparables:** 2 of 5, both at the top of their threads.
  - Trails: "looking over the LLM output, it's not clear what these "connections" actually mean, or if they mean anything at all." ([HN](https://news.ycombinator.com/item?id=46570547))
  - Lathe: "They hallucinate details which the student will not have the knowledge to challenge." ([HN](https://news.ycombinator.com/item?id=48437525))
- **Does it apply to you?** Yes. The site's three examples come from "a sample classic novel" (PRODUCT.md, Features 4), and no accuracy figures are claimed. Readers will open the sample and check each finding. A famous public-domain novel also invites "the model memorised it".
- **Do before launch:**
  - Run it on a text no model has seen (your own or a volunteer's chapter) and publish those findings alongside the classic.
  - Check every finding shown on the site by hand.
  - Say what a wrong finding looks like and how often you see one: `[fill in: your rough false-positive rate on your own tests]`.
- **Prepared answer:** "Fair. It will be wrong sometimes, which is why it points at the passage and never changes it, so you can check in seconds. On [fill in: test manuscript] it flagged [fill in] and was wrong on [fill in]. Paste a chapter of your own and tell me what it missed."

### 3. "Which AI company gets my unpublished manuscript, and where is it stored?"
- **How likely:** Very likely. Littlebird's HN thread was 23% privacy replies, and its top-engaged reply was this question. Your launch material names neither the provider nor the hosting.
- **Seen on comparables:** 2 of 5 at 3+ comments (Littlebird, Humanizer). Littlebird also drew it on Product Hunt.
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a cloud solution, regardless of any claims you make about encryption." ([HN](https://news.ycombinator.com/item?id=47494634))
  - Littlebird: "where does the screen data actually live? Local only, or does it go through your servers?" ([Product Hunt](https://www.producthunt.com/products/littlebird/launches/littlebird-2))
- **Does it apply to you?** Yes. PRODUCT.md, "How it works": providers "not stated"; hosting "Not stated in launch material". "Never used to train" is a promise you can only keep if the provider's terms guarantee it.
- **Do before launch:**
  - Publish a short data page with the provider(s), their retention and no-training terms (linked), the storage region, and encryption.
  - Say plainly that private books get no AI reading.
- **Prepared answer:** "Book text goes to [fill in: provider] under [fill in: zero-retention / no-training terms, link]. Books are stored in [fill in: region/host]. Nobody here reads them. Mark a book private and nothing goes to any AI, but then you don't get the reading either. Export or delete everything any time."

### 4. "Why not just paste the manuscript into Claude or Gemini, or use graphify-novel?"
- **How likely:** Likely. The "I already do this myself" reply appeared on Lathe and Trails, and long-context chatbots are the obvious do-nothing alternative.
- **Seen on comparables:** 4 of 5 drew why-not-X replies (Humanizer 7.5%, Lathe 4.1%).
  - Lathe: "I just use md files to plan questions, track my answers … from claude code." ([HN](https://news.ycombinator.com/item?id=48437753))
  - Lathe: "We have notebooklm at home? Is there any comparison between these two" ([HN](https://news.ycombinator.com/item?id=48436153))
- **Does it apply to you?** Yes. The Author plan costs €29/month, and many readers already pay for a chatbot that holds a whole novel in context (general knowledge).
- **Do before launch:** Put the difference in one line on the page: it stays in sync as you write, every finding is anchored to the passage, it remembers what you marked deliberate, and it never rewrites.
- **Prepared answer:** "You can, and for a one-off read it's fine. Ledgerleaf keeps reading as the book changes, pins each finding to the exact passage, remembers what you've already dismissed or marked deliberate, and never offers you prose. graphify-novel is a nice skill if you live in Claude Code; this is for writers who don't."

### 5. "The findings, and maybe the post, read like LLM prose."
- **How likely:** Likely. Two comparables drew it at the top of their threads (Trails, Humanizer). Your findings are generated text, and the post's wording is unknown.
- **Seen on comparables:** 2 of 5.
  - Trails: "It's interesting how many of the descriptions have a distinct LLM-style voice." ([HN](https://news.ycombinator.com/item?id=46569769))
  - Trails: "Well even the post itself reads to me as AI generated" ([HN](https://news.ycombinator.com/item?id=46570093))
- **Does it apply to you?** Partly. The findings are machine-written (PRODUCT.md, Features 3). For a product promising "never writes a word", an AI-sounding post or reply would be a gift to critics.
- **Do before launch:** Write the post and every reply yourself. Make findings terse and quote-led (passage, then one plain sentence), not essayistic.
- **Prepared answer:** "The post and these replies are mine. The findings are generated, which is why they're short and always lead with your own words rather than commentary."

### 6. "€29 a month, and the AI isn't in the free plan?"
- **How likely:** Possible. Pricing pushback is thin in this data (1% of replies across these comparables, which were mostly free), but your exposure is high.
- **Seen on comparables:** Paradigm, on Product Hunt: "How does pricing work once the 1,000 free tokens run out?" ([Product Hunt](https://www.producthunt.com/products/paradigm-3/launches/paradigm-3)). On Hacker News I found no direct example among these comparables.
- **Does it apply to you?** Yes. The free tier is "the writing app in the browser, with one book". The reading is Author-only, at €29/month with a 14-day trial (PRODUCT.md, "Pricing").
- **Do before launch:** Let the free book get the reading, capped by words; or make the trial reachable in one click with no card `[fill in]`; and post the 50% code in the thread.
- **Prepared answer:** "The reading costs real money per book, which is why it's on the paid plan. There's a 14-day trial [fill in: no card needed?] and the sample book is free. HN gets 50% off with code [fill in]."

### 7. "Browser only? I write offline, in Scrivener, on a laptop on a train."
- **How likely:** Possible. Littlebird was asked about platforms (19% of replies), and Lathe was asked for a different form factor. Desktop and mobile are "coming soon".
- **Seen on comparables:** 3 of 5 drew platform questions.
  - Littlebird: "Any plans for Windows ? It's my main workstation." ([HN](https://news.ycombinator.com/item?id=47493173))
  - Lathe: "the best place I learn and read through materials is when I'm commuting." ([HN](https://news.ycombinator.com/item?id=48438676))
- **Does it apply to you?** Partly. It works in any browser, but no native or offline app exists yet (PRODUCT.md, "Requirements").
- **Do before launch:** State what happens offline `[fill in]`, and whether the Scrivener import is one-way or round-trip `[fill in]`.
- **Prepared answer:** "Browser-only for now; desktop and mobile come after I learn what people actually use. Import from Scrivener / Word / Obsidian works today; export [fill in: formats]."

### 8. "First product from one person. Will my books still be here in a year?"
- **How likely:** Possible. Who-is-behind-it replies were light (Littlebird 3.8%, Trails 1.6%), but a paid home for an unfinished book raises the stakes.
- **Seen on comparables:** On Lathe: "I cannot really tell from this introduction whether you actually use and like it" ([HN](https://news.ycombinator.com/item?id=48435712)).
- **Does it apply to you?** Partly. The launch post says this is your first product, and no company is named.
- **Do before launch:** Name yourself in full on the site. Say how export works (format `[fill in]`) and what happens to books if Ledgerleaf shuts down.
- **Prepared answer:** "It's just me. That's why export of everything is a first-class feature. You can leave with your whole book as [fill in] at any time."

## Also likely to come up
1. "The demo is a book every model has memorised. Show it on something it hasn't seen." (demo scrutiny: Trails replies checked individual findings; your sample is a classic.)
2. "How does it actually read 100k+ words? Long context, chunking, a graph? What happens with context degradation?" (asked on Lathe, [HN](https://news.ycombinator.com/item?id=48437434); PRODUCT.md says only "one system".)
3. "Which model is it, and why that one instead of the biggest-context one?" (you don't say: PRODUCT.md "How it works".)
4. "Isn't this just ProWritingAid / AutoCrit with an LLM?" (from general knowledge, not in the data.)
5. "Will it flag intentional ambiguity, unreliable narrators and deliberate repetition as errors?" (Trails readers found mislabelled connections; you have a "deliberate" button, so show it.)
6. "Wishes: a Scrivener round-trip or plugin, an Obsidian plugin, and a bring-your-own API key or local model." (Littlebird readers asked for local and BYO endpoints, [HN](https://news.ycombinator.com/item?id=47495962).)
7. "I pasted chapter 3 and it said X was a contradiction, but it isn't." (Someone will post a wrong finding on day one.)
8. "Does it work for non-fiction or a thesis? You mention theorems; what about Lean?" (PRODUCT.md, Features 7: no Lean, not a focus.)
9. "How long before findings appear on a full novel, and is there a word limit?" (PRODUCT.md: "Time to first result: Not stated".)
10. "AI companies trained on pirated books, and now they want my manuscript too." Thread drift on training data (Trails: "AI that was illegally trained on them", [HN](https://news.ycombinator.com/item?id=46570910)). Prepare one neutral line.
11. "Nothing new, just a story bible with a chatbot." (the premise; graphify-novel shows the idea is already around.)
12. "Why should I email you for a discount code?" (the post and the site: PRODUCT.md, "Launch offer".)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | Lathe: "Love this idea, can't wait to try it. Thank you for sharing!" ([HN](https://news.ycombinator.com/item?id=48435359)) | Yes |
| The stance: AI that strengthens rather than replaces | Lathe: "feels like a sane way to use LLMs in this crazy time!" ([HN](https://news.ycombinator.com/item?id=48435453)) | Yes |
| The defenders' answer to the premise objection | Trails: "I have a literary education and I'm actually shocked at how good most of these threads are." ([HN](https://news.ycombinator.com/item?id=46574893)) | Yes, if the findings hold up |
| Look and feel of passage-linked output | Trails: "This is a beautiful piece of work." ([HN](https://news.ycombinator.com/item?id=46571393)) | Partly (`[check: the site's visual polish]`) |
| A personal use ("I already do this by hand") | Trails: "I've been using Claude Code and ChatGPT for something similar." ([HN](https://news.ycombinator.com/item?id=46572713)) | Yes |
| Works with no setup | Littlebird: "typed three words, got back a full breakdown … didn't brief it once." ([HN](https://news.ycombinator.com/item?id=47493173)) | Partly: import a draft, and it reads |
| The solo maker answering in the thread | Lathe's maker replied at length to critics ([HN](https://news.ycombinator.com/item?id=48437608)), and the thread stayed constructive | Yes, if you stay in the thread |
| "Never writes a word" as a single singled-out feature | Inferred from your product | Yes |
| No training on your writing, plus export and delete | Inferred from your product (PRODUCT.md, "How it works") | Yes |
| The "mark deliberate" response | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - Trails: HN → HN, same day, ignited by the maker. "Show HN: I used Claude Code to discover connections between 100 books", 524 points, 146 comments ([HN](https://news.ycombinator.com/item?id=46567400)).
  - Lathe: HN → HN, same day, ignited by the maker. "Show HN: Lathe – Use LLMs to learn a new domain, not skip past it", 402 points, 72 comments ([HN](https://news.ycombinator.com/item?id=48433756)); 1,724 GitHub stars followed.
  - Littlebird: Show HN (47 points), then Product Hunt #1 with 711 votes three days later, carried by a top hunter. It had an $11M seed round and named investors, an audience you don't have.
  - Paradigm: Product Hunt #1 (689 votes), featured by the platform, with a team of about 9.
- **Where to post, in order:**
  1. **Show HN first.** The two solo, unfunded comparables both caught fire there on day one with no prior audience, and HN is where substantive feedback comes from. That matches what you asked for in your post. Post on a weekday morning US time and stay in the thread for the first several hours.
  2. **Writer communities second, after HN, using what you learned.** The data does not cover them, so this step is inference. Read each subreddit's self-promotion and AI rules before posting; several writing communities restrict AI tools (general knowledge, `[check: current rules]`). Post once per community, framed as asking writers whether the findings are useful, with the "never writes" stance up front.
  3. **Product Hunt later, optional.** Both Product Hunt comparables had a team or a famous hunter. Without that, go when you have a few users who will show up. Prepare answers to the buyer questions there: price after the trial, where the data lives, and how it differs from a named rival.
  4. **X:** only if you already have followers there. You said you don't.
- **Title options modelled on the comparables:**
  - "Show HN: Ledgerleaf – An AI that reads your whole book and never writes a word of it" (Lathe's "X, not Y" stance)
  - "Show HN: I built a writing app where the AI reads your manuscript but can't write in it"
  - "Show HN: Ledgerleaf – Use AI to find the threads you left hanging, not to write your book"
- **What the first comment should say:**
  - Who you are, by name, and that this is your first product.
  - Why you built it: the worry that writing withers when AI does it.
  - What it does, in one short paragraph on the mechanism `[fill in]`.
  - Which provider sees the text, and the private-book option.
  - That it is wrong sometimes, and the "mark deliberate" loop.
  - The pricing in one line, with the trial and the discount code inline.
  - One specific ask: "try it on a chapter of your own and tell me what it got wrong."

## Pre-launch checklist
1. ★ Publish the data page: AI provider(s) and their no-training / retention terms, storage location, encryption, and what "private" turns off.
2. ★ Add findings from a text no model has seen; hand-check every finding shown on the site.
3. ★ Make the reading tryable without paying: free-tier reading on one capped book, or a no-card trial `[fill in]`.
4. Put the 50% code in the post and first comment, not behind an email.
5. Test the full path on a clean browser profile: Get started → sign up → import a real .docx, Scrivener project and Obsidian vault → first findings. Record how long a full novel takes `[fill in]`.
6. Check that the site and the sample book hold up under launch traffic, including sign-up and the AI queue.
7. Write the post and all replies yourself; keep findings terse and quote-led.
8. Prepare one-line answers for training-data drift and for "will my books survive if you shut down", including the export format.
9. Check that the name "Ledgerleaf" is not taken by an existing product or trademark in writing or publishing tools `[check]`, and that it is searchable.
10. Say what works offline and when "coming soon" apps are expected, or remove "coming soon".
