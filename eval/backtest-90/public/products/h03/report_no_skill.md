# Launch review

**Product: Ledgerleaf**

## In one paragraph
Ledgerleaf is a browser writing app for book-length work. It reads the whole manuscript as you write and points out characters, threads left open, facts that contradict each other, passages a reader may trip on, and repeated words. Every finding is tied to your own sentences, and the app never writes a word for you. It is for novelists and other long-form writers who want help keeping a book consistent and who don't want AI prose. **Verdict: yes, it is ready to share as a Show HN asking for feedback. It is not yet set up to turn that attention into users.** The positioning is the strongest part and will be praised, both "it never writes for you" and pointing every finding at the writer's own words. The first attacks will come from three places. First, the price: the only feature that matters, the reading of the book, sits behind the €29/month Author plan. Second, "why not just paste my manuscript into Claude or ChatGPT?" Third, where the text actually goes, because no AI provider, hosting location or retention policy is named. The free tier is just an editor, which nobody needs from you. Close those three gaps (or have honest answers ready) before you post, and a solo maker with no audience can get a useful first wave from HN and then go where writers actually gather.

## What I read
- **Your project:** PRODUCT.md only, covering features, pricing, the privacy claims, what's ready for launch and the plan for a Show HN. I saw no website, sample-book output, Terms or Privacy page, so anything I say about them depends on how PRODUCT.md describes them.
- **Comparable products I know of, and the limits of that knowledge:** Scrivener, ProWritingAid, AutoCrit, Grammarly, Sudowrite, NovelCrafter, Plottr, Campfire, World Anvil, and the general-purpose long-context assistants (ChatGPT, Claude, Gemini, NotebookLM). This comes from my training knowledge. I had no web access and no dataset of launch comments, so I can't quote what people said about those launches and I can't confirm their current prices or features. The objections below are reasoned from how these product types and these communities usually react. They are not quotes.

## The product itself
- **Who it is for, and what they do today:** Novelists and long-form authors who need to keep a 60k–150k-word manuscript consistent. Today they rely on story bibles and series bibles kept by hand (Scrivener notes, spreadsheets, Plottr, Campfire, Obsidian), on beta readers and editors who catch continuity errors, on ProWritingAid or AutoCrit for repeated words and style, and more and more on pasting chapters or whole drafts into ChatGPT, Claude or Gemini to ask "what did I contradict?"
- **Is the need real?** Strong for the continuity and "loose threads" part. Continuity errors and dropped threads are a well-known pain, they're expensive to fix with a human editor, and they get worse with length and with series. Mixed for repeated words and "passages a reader may stumble on", because ProWritingAid, AutoCrit and Grammarly already cover that. The "AI that strengthens your thinking rather than replacing it" stance is real and timely: many writers are openly hostile to generative AI. That same hostility also means some of your audience will reject any AI reading their manuscript.
- **Already out there:**
  - *ChatGPT / Claude / Gemini / NotebookLM with the manuscript pasted in:* ahead on price (often already paid for), flexibility and the size of model people trust. Behind on persistence (no living view of the book that updates as you write), on anchoring findings to exact passages, on the take up / set aside / deliberate workflow, and on the "never writes" guarantee.
  - *ProWritingAid / AutoCrit:* ahead on maturity, style and grammar depth, Word and Google Docs integrations, and an established writer user base. Behind on whole-book structure, threads and cross-chapter contradictions.
  - *Sudowrite / NovelCrafter:* ahead on AI story-bible features and an existing fiction community. Behind on your core promise, since both are built around generating or assisting prose, which is exactly what your audience is trying to avoid.
  - *Scrivener + manual story bible / Plottr / Campfire:* ahead on trust, offline local files and one-time or low price (Scrivener). Behind because none of them read the book for you.
- **What gets products like this picked up:**
  - A clear, opinionated stance writers can repeat ("doesn't write for you"). You **have** this.
  - A "wow" moment on the writer's *own* manuscript in minutes. **Partly.** The sample book shows the idea, but the real thing is paywalled behind Author (trial terms unclear).
  - Trust about where the manuscript goes. **Partly.** There are good promises (no training, nobody reads it, private mode) but no named provider, hosting or retention.
  - Fitting the writer's existing tool. **Partly.** Import from Word, Scrivener, Docs, Markdown and Obsidian is good, but there's no way to keep writing elsewhere and sync, and no desktop or offline app.
  - Word of mouth inside writer communities. **Missing.** There's no presence there yet, and HN is not where most novelists are.
- **What would stop a willing user:** price (€29/month for the core feature, compared with tools they already pay for); trust (a third-party AI gets their unpublished book, with the provider unnamed); an account plus a browser-only, online-only app for their most precious file; and a 50% code that needs an email to the maker.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Core feature is only in the €29/mo Author plan; the free tier is an editor with one book (Obj. 1) | Pricing section: "Author … plus the app's reading of the book"; Free = "the writing app … with one book" | Blocks adoption | Put limited reading in Free (e.g. one book up to N words, or one full read per month), or make the 14-day trial card-free and say so on the page. Small (pricing/config) |
| ★ No named AI provider, hosting location or retention terms (Obj. 3) | "Which AI models or providers are used is not stated"; "Where data is stored / hosted: Not stated" | Blocks adoption | Add a one-screen "Where your book goes" page: provider(s), zero-retention or retention terms, hosting region, subprocessors. Small |
| ★ No answer to "why not just use ChatGPT/Claude?" shown in the product or post (Obj. 2) | Launch material has no comparison; demo uses a classic novel | Hurts | Show a side-by-side on the same chapter set, and use an original or modern sample text the models haven't memorized. Small–medium |
| Demo is on a public-domain classic that models likely know already (Obj. 5) | "A sample book (a classic novel)" | Hurts | Add a second sample: an original, unpublished-style manuscript with planted inconsistencies. Small–medium |
| No accuracy evidence; false positives on a 100k-word book will annoy (Obj. 4) | "No performance numbers, accuracy figures or benchmarks" | Hurts | Publish a small honest test: planted contradictions, how many were caught, and a sample false-positive rate. Medium |
| Browser-only, online-only, closed source, solo maker (Obj. 6) | Desktop/mobile "coming soon"; proprietary; one developer | Hurts | Spell out the export formats (docx/Markdown) and what happens to data if the service shuts down. Small |

This is a read of how people are likely to see the need and the product. It is not a forecast of success.

## Likely objections, most likely first

### 1. "€29 a month just to have it read my book, and the free plan doesn't even include the AI part?"
- **How likely:** Very likely. Pricing is the first thing HN and writers check, and here the gap between the headline feature and the free tier is stark.
- **Why I expect it:** Writers compare subscriptions against Scrivener's one-time price and against ChatGPT or Claude subscriptions they already have. A free tier that's "an editor with one book" reads as a demo of the part nobody came for. €12 for Writer with no AI analysis will also look odd, since sync and ebook export are commodity features.
- **Does it apply to you?** Yes. By your own pricing the reading of the book is Author-only.
- **Do before launch:** Give the free tier a real taste, for example one book up to a word cap with full reading, or one full read. At minimum, state plainly that the 14-day trial includes the reading and whether it needs a card. Put the 50% code directly in the post instead of "email me". **Prepared answer:** "Fair point. The reading runs large language models over your whole book every time you write, so it costs me real money per book, which is why it isn't free yet. The 14-day trial includes it in full, [no card needed]. For HN, code X gives 50% off. I'm genuinely unsure the tiers are right and would like to hear what you'd pay for."

### 2. "Why not just paste my manuscript into Claude / ChatGPT / Gemini and ask it for continuity errors?"
- **How likely:** Very likely. Long-context models make this the default substitute, and on HN it's the standard question for any "AI wrapper".
- **Why I expect it:** Products built on general models usually get asked this first, and many commenters will have tried it themselves.
- **Does it apply to you?** Partly. Your real advantages are persistence (it keeps reading as you write), findings pinned to exact passages, the take up / set aside / deliberate workflow so dismissed issues don't come back, and the "never writes" guarantee. None of that is shown side by side yet.
- **Do before launch:** Make a short comparison on the same manuscript: what a one-shot chat gave, and what Ledgerleaf gave and kept up to date after edits. **Prepared answer:** "You can, and for a one-off pass it works reasonably well. What I'm building is different: it keeps the reading up to date while you write, ties every finding to the exact sentence, remembers what you marked deliberate so it doesn't nag again, and never offers to rewrite anything. If a chat window is enough for you, that's a fine answer."

### 3. "Which AI is my unpublished book being sent to, and do they keep it?"
- **How likely:** Very likely. Unpublished manuscripts are sensitive, writers are already angry about books used to train models, and HN reads privacy pages closely.
- **Why I expect it:** "Never used to train AI" and "nobody here reads it" are promises about you. People will ask about the third party that receives the text.
- **Does it apply to you?** Yes. The provider, hosting and retention are all "not stated". Private mode avoids it only by switching off the product's main feature.
- **Do before launch:** Name the provider(s), the data-retention terms you have with them (e.g. zero-retention API terms, if that's true), the hosting region (relevant for EU users, given euro pricing), and list the subprocessors. Make sure the Privacy and Terms pages match the landing-page promises word for word.

### 4. "How often is it wrong? I don't want 200 false 'contradictions' in my 120k-word novel."
- **How likely:** Likely. Commenters who know LLMs will point to hallucination, and writers worry about noise.
- **Why I expect it:** Any tool that claims to find inconsistencies gets judged on precision, and you make no accuracy claim at all.
- **Does it apply to you?** Yes. "No performance numbers, accuracy figures or benchmarks."
- **Do before launch:** Run one honest test (planted errors in a sample manuscript, count caught versus false alarms) and publish it with its limits. **Prepared answer:** "It does get things wrong. That's why every finding links to the passages it's based on, and you can set it aside in one click. I haven't benchmarked it formally yet. Here is a small test I ran: [numbers]."

### 5. "The demo is on a classic novel the model has already read. Show it on something it hasn't seen."
- **How likely:** Likely on HN. It's a sharp, easy objection to make.
- **Why I expect it:** Public-domain classics are almost certainly in the training data, so impressive findings could come from memory rather than reading.
- **Does it apply to you?** Yes. The only sample is "a classic novel".
- **Do before launch:** Add an original sample text (even a short novella you write or commission) with planted contradictions and open threads.

### 6. "Browser-only, closed source, one dev, and it's my manuscript. What happens when you shut down?"
- **How likely:** Likely. HN reflexively prefers local-first tools, and writers fear losing work.
- **Why I expect it:** A solo, proprietary, cloud-only tool holding someone's book triggers lock-in and longevity worries, and "desktop apps coming soon" invites the question.
- **Does it apply to you?** Partly. Export and delete at any time is a good answer, but the export formats aren't stated, there's no offline mode, and there's no shutdown commitment.
- **Prepared answer:** "You can export everything at any time as [docx/Markdown], and you can keep writing in your own tool and import again. If I ever shut down, I'll give at least [N] months' notice and keep export working. Desktop apps are coming, but I'd rather not promise a date."

### 7. "Any AI touching creative work is a no for me, however you frame it."
- **How likely:** Likely in writer communities, possible on HN.
- **Why I expect it:** Large parts of the fiction-writing world have hardened against generative AI. Some will lump you in with prose generators regardless of the stance.
- **Does it apply to you?** Partly. Your stance is the best available answer to this crowd, but the product still sends their text to an AI.
- **Prepared answer:** "I understand, and that worry is why I built it this way. It never writes, rewrites or suggests prose. It works more like a very attentive reader pointing at your own sentences. If you'd rather no AI ever sees a book, private mode does exactly that. I'd also understand if this just isn't for you."

### 8. "So what do I get beyond ProWritingAid / AutoCrit?"
- **How likely:** Possible. This comes from writers who already pay for those tools.
- **Does it apply to you?** Partly. Repeated words and stumbling passages overlap with them. Whole-book threads and contradictions don't.
- **Prepared answer:** Lead with the cross-chapter findings, and say plainly that you aren't trying to be a grammar checker.

## Also likely to come up
- "Can I keep writing in Scrivener, Word or Obsidian and have it sync, instead of moving into your editor?"
- "Does it handle series, meaning continuity across several books?" (multiple books are Writer and up, but cross-book reading isn't mentioned)
- "Does it work for non-fiction or academic writing, and for languages other than English?"
- "Math people: is there Lean or LaTeX support?" Say clearly that it isn't a focus, and invite interest without promising anything.
- "How long does a full read of a 100k-word book take, and does it re-read everything on each edit?"
- "Is there a timeline view or character relationship map?"
- "Export to Scrivener or back to .docx with my notes?"
- "Is a team or editor mode possible, so my editor can see the findings?"

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| "AI that doesn't write for you" | A rare, welcome stance amid generative-AI fatigue | Yes. It's the clearest message in the doc |
| Findings tied to the writer's own words | Easy to verify, so fewer hallucinations go unchecked | Yes |
| Take up / set aside / mark deliberate | Respects the author's intent | Yes |
| Concrete examples (contradicting facts, an unconfirmed detail, a word used four times in a sentence) | Easy to grasp in one glance | Yes, but on a classic novel (see Obj. 5) |
| Import of whole Obsidian vaults and Scrivener projects | Low switching cost | Yes |
| Clear privacy stance (no training, private mode) | Trust | Partly. Provider and retention are missing |
| Solo maker asking for feedback honestly | HN likes this | Yes |

## Launch route
- **How products like this usually spread:** Writing tools grow through writer communities, word of mouth between authors, author newsletters, podcasts and YouTube channels, and occasionally a viral demo on a book people recognise. HN brings a burst of technical, sceptical feedback and some early adopters, but few novelists. For a maker with no audience, the job of each post is to collect real users and testimonials you can reuse in the next one.
- **Recommended order for this product, and why:**
  1. **Show HN first** (as planned). It's the best place to get the technical and privacy objections out early and to look for early adopters among technical writers, and it suits a "first product, want feedback" post. Post on a weekday morning US time, and be there to answer for the first several hours.
  2. **Obsidian community** (forum "Share & showcase" and r/ObsidianMD). Vault import is a concrete hook, and that audience writes long-form. Check each community's self-promotion rules first.
  3. **Writer communities where AI scepticism is an advantage for you:** r/selfpublish, r/writing and genre subs like r/fantasywriters (most allow tools only in specific threads, so read the rules), the Absolute Write forums, and Scrivener user communities (r/scrivener). Lead with the stance and a finding on an original text, not with the product name.
  4. **Indie author circles** such as large self-publishing Facebook groups, plus author newsletters and podcasts: offer free Author access to a handful of authors in exchange for honest feedback.
  5. **Product Hunt later**, once you have a few writer testimonials and the free-tier change is in place. It works better with some social proof.
  - *Timing:* early January ("this year I finish the book") is a natural moment for writer-community posts. Late-autumn writing-month drafts are also now heading into revision, which is exactly when continuity checking matters.
- **First post — title options:**
  - "Show HN: Ledgerleaf – a writing app that reads your whole book but never writes a word"
  - "Show HN: I built an AI reader that finds plot holes and loose threads, not prose"
  - "Show HN: Ledgerleaf – continuity and loose-thread checking for novelists, no AI-written text"
- **What the first comment should say:** who you are (solo, first product), why you built it (worry that AI writing makes people's writing and thinking wither), what it does in three lines, and exactly what to try (sample book, no signup if possible). Then a plain "where your text goes" paragraph naming the provider and retention, honest pricing including the trial and the HN code (paste the code, don't make people email you), the known limitations (first version, browser-only, accuracy not benchmarked, math is experimental), and the specific feedback you want ("Does the free tier make sense? Which findings are noise?").

## Pre-launch checklist
- [ ] Free tier or card-free trial that includes the reading of the book, stated clearly on the pricing page
- [ ] A "where your book goes" page naming the AI provider(s), their retention and no-training terms, the hosting region and the subprocessors; consistent with Privacy and Terms
- [ ] An original (not public-domain) sample manuscript with planted inconsistencies, ideally viewable with no signup
- [ ] A short side-by-side: one-shot chat assistant compared with Ledgerleaf on the same text
- [ ] A small, honest accuracy test (caught versus false alarms) ready to link
- [ ] Export formats named (docx/Markdown?) and a shutdown/data commitment written down
- [ ] HN discount code in the post itself, not by email
- [ ] Credit any open-source projects or models the product builds on (editor framework, import libraries, model providers), on the site and in the post
- [ ] Demo, sign-up, import (Word, Scrivener, .docx from Google Docs, Markdown, Obsidian vault), sample book, export and delete tested end to end on a clean machine and in a fresh browser profile
- [ ] Stress-test on a full-length (100k+ word) manuscript: time to first findings, and behaviour if HN traffic spikes the AI costs
