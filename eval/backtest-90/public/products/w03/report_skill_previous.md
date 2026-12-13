# Launch review

# Launch review: Reelnote

## In one paragraph
Reelnote is a closed-source SaaS (web app plus Chrome extension) from Pellucid Labs that turns screen recordings, existing videos, slide decks or a live URL into a finished video message. It rewrites the script, adds an AI voiceover, auto-zooms and an optional AI avatar of you. The launch headline is "agentic screen recording": a browser agent records a web flow by itself from plain-language instructions. It is aimed at founders, sales, support, marketing and educators. The plan is Product Hunt first, and every close comparable in the data started and caught fire there on day one. **Expect a warm thread.** On Product Hunt, 79% of comments are positive, 39% are questions and under 3% are negative (`yb.py platforms`). So the risk is not being attacked. The risk is a thread full of questions you cannot answer: what the agent does when it gets a page wrong, how this differs from Loom or HeyGen, where your face and voice data go, what Pro and Ultra cost, and which languages work. Your launch material leaves every one of those open today ("Not stated in launch material" appears eight times in `PRODUCT.md`). What will land: the pain of re-recording, the paste-a-URL agent as a demo moment, and "no setup, works in my browser". Fill the gaps before launch day and Product Hunt will mostly be a stream of goodwill and feature wishes.

## What I read
- Your project: `PRODUCT.md`, which is the only file there. There is no code, so every claim about Reelnote below comes from that document.
- Comparable breakouts, all closed-source and all launched and ignited on Product Hunt the same day:
  - **Naoma AI Demo Agent**: AI video avatar that runs product demos. It is the closest match on avatar plus product walkthrough plus B2B sales, and the closest on maker size (small startup, pre-seed).
  - **Visual Translate by Vozo**: AI video editing for tutorials, slides and explainer videos.
  - **Happycapy**: agent that runs in the browser. It is the closest match for your headline feature.
  - **PostSyncer**: AI content maker with UGC avatars and video generation.
  - **Pandada AI**: turns uploaded files into polished, shareable output.
- I ran `checklist` on all five with `--platform ph` (281 replies scanned), read every Product Hunt comment on Naoma and Vozo (118), and ran targeted greps on Happycapy, PostSyncer and Pandada (about 35 more). I also searched the whole corpus for Loom, HeyGen, Synthesia, Descript, Screen Studio, avatar and deepfake. In total I read roughly 180 comments closely.
- Data limits that matter here:
  - No comparable is a direct "AI Loom" product. The video-messaging rivals named below are partly from general knowledge and are marked that way.
  - Product Hunt praise is mostly polite, so treat it as the baseline and not as a signal.
  - The comparables have almost no HN or Reddit threads, so the HN and Reddit predictions in "Launch route" are inference.
  - All five comparables had funding, a famous maker or a well-known hunter. Nothing in the data shows what an unhunted first launch gets.

## Likely objections, most likely first

### 1. "How is this different from Loom / HeyGen / Synthesia? You say it's 'the only video messaging tool you'll need'."
- **Seen on comparables:** "why not X" came up in 3+ comments on 4 of 5 comparables, averaging 6.8% of replies. Examples:
  - Vozo: "I’m curious what’s the difference between your product and HeyGen?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - Pandada: "How does this differ from other AI data analyst agents?" ([PH](https://www.producthunt.com/products/pandada-ai/launches/pandada-ai))
  - Happycapy: its own "OpenClaw alternative" tagline drew a 15-point question asking for the limitations against OpenClaw ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy)).
- **Does it apply to you?** Yes, strongly. `PRODUCT.md` uses the phrases "The only video messaging tool you'll need" and "Share anything as video messages", and it lists features that each map to a well-known tool. Rivals from general knowledge (not in the data):
  - Loom: async video messages.
  - Screen Studio: auto-zoom and cursor effects.
  - Descript: rewriting a script and regenerating the voice.
  - HeyGen and Synthesia: AI avatars.
  - Arcade and Supademo: product-demo walkthroughs.
  - Tella: polished screen recordings.
  - The do-nothing alternative: record it in Loom and re-take it twice.
- **Do before launch:** Add a short "vs." block to the first comment and the site. It should name two or three of these tools and say in one line each what Reelnote does that they do not. The defensible lines from your own doc are: (a) the agent records the flow for you from a URL, (b) it rewrites what you said instead of only trimming it, and (c) recording, script, voice, effects and avatar happen in one pass. Consider dropping "the only video messaging tool you'll need". Product Hunt readers turn absolute taglines into questions, as Happycapy's "No security risks" showed.
- **Prepared answer:** "Loom captures what you say. Reelnote rewrites it, re-voices it and adds zooms, so you record once, badly, and still send something clean. Avatar tools like HeyGen start from a script. We start from your real screen and your rough take. And with a URL you don't have to record at all: the agent does it. [fill in: one thing a Loom or Screen Studio user loses by switching, said honestly]"

### 2. "How does the browser agent know what to click? What happens when it gets the flow wrong, the page needs a login, or my UI changes?"
- **Seen on comparables:** how-it-works questions appeared on 5 of 5 comparables, 18% of replies on average and the largest bucket. Examples:
  - Naoma: "How does Naoma know how to interact with the product which it is selling?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Naoma: "when the SaaS pushes a new UI, does Naoma automatically learn the new flows or does someone need to retrain it?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Happycapy: "if it is hosted in a browser on my laptop, what happens when I step away? Does it still run tasks for me?" ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy))
- **Does it apply to you?** Yes. The agent is your launch headline, and `PRODUCT.md` describes the mechanism in a single sentence ("interprets the intent, navigates and records the flow by itself"). It does not say:
  - which model drives it;
  - whether it works behind a login;
  - whether you can preview or correct the path before rendering;
  - what happens when a step fails.

  The doc also says two different things about where the agent runs: it records "on its own" from a URL, and it runs "inside the user's browser … reading the user's clicks".
- **Do before launch:** Add one paragraph to the docs and the first comment covering how the agent picks its steps, whether it runs in your own logged-in browser tab or in a cloud browser, and how a user corrects a wrong step (re-prompt, edit the step list, or re-record that part). Pin an unedited screen capture of the agent recording a real flow, including one correction.
- **Prepared answer:** "You describe the flow in plain words. The agent [fill in: runs in your own Chrome session / a hosted browser], so [fill in: it can / cannot reach pages behind your login]. If it takes a wrong turn you [fill in: correction mechanism] before anything is rendered. When your UI changes you just run the prompt again: nothing is trained on your product."

### 3. "Does the AI voice actually sound like me, or like dubbing? Won't people notice it's an avatar?"
- **Seen on comparables:** 3 of 5 comparables drew questions about whether synthetic voice, avatars or AI-generated content come across as real. Examples:
  - Vozo: "Does it preserve Voice and emotion? or it sounds like Netflix's international movie dubbing ? :)" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - Naoma: "Curious how prospects are reacting to the avatar-led demos so far?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Naoma: "Does the demo feel scripted, or can it actually respond to what the prospect cares about?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - PostSyncer: "Can't wait to test out whether AI-generated UGC videos can actually go viral." ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3))
- **Does it apply to you?** Yes. You claim a "hyper-realistic" avatar with "natural expressions, lip sync, eye blinks and hand gestures", plus an "enhanced voiceover". A video message is usually valued because it is personally you, which is the "losing human touch" worry Naoma drew. The models behind voice and avatar are not stated.
- **Do before launch:** Put one unedited side-by-side in the gallery: the raw take, the Reelnote voiceover and the avatar version of the same clip, with no music bed hiding artefacts. Say whether the voiceover is a clone of the user's voice or a stock voice by default.
- **Prepared answer:** "By default the voiceover is [fill in: your cloned voice / a stock voice you pick], and you can keep your original audio if you prefer. The avatar is optional. Most people use it for courses and async updates, not for 1:1 sales notes. Here is an unedited example: [link]."

### 4. "You build an avatar from my face and voice and the extension reads my clicks. Where does that data go, and who can use my likeness?"
- **Seen on comparables:** Happycapy, the closest comparable for a browser agent, had 11.7% of replies on security. Example: "since it's browser-based, are there any limitations or security risks when it comes to accessing local files or sensitive system tasks?" ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy)). PostSyncer drew "AI content compliance: Will content generated by Sora/Veo be flagged? How are copyright and metadata risks handled?" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3)).
- **Does it apply to you?** Yes, and you are more exposed than any comparable. You collect face and voice data for avatars, capture the whole desktop, and run an extension that reads clicks. `PRODUCT.md` says storage, retention and data flow are "Not stated in launch material". The site also offers public avatars and "Input image → make it alive", which invites the question of whose face can be animated.
- **Do before launch:** Add a short plain-language data page with these points:
  - what is uploaded and where it is stored;
  - how long it is kept;
  - whether recordings or face and voice data train any model;
  - how to delete an avatar;
  - what consent you require before building an avatar from someone's picture.

  List the Chrome extension's permissions and what each one is for.
- **Prepared answer:** "Recordings and avatar data are stored [fill in: where] and kept [fill in: how long]. They are [fill in: never / not by default] used for training. You can delete your avatar at any time from [fill in]. To build an avatar from a face we require [fill in: consent check]."

### 5. "What do Pro and Ultra cost, and what are the limits: minutes, avatar renders, exports?"
- **Seen on comparables:** price or business-model comments appeared on 5 of 5 comparables, with 3+ on 2 of them. Examples:
  - Naoma: "Wow! this is super great. I'm a bit stuck with the pricing?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - PostSyncer: "does the Pro plan have a hard cap on video generation minutes per month?" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3))
  - Happycapy: "How does this math work? (i.e. "Unlimited access to Claude Code")" ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy))
- **Does it apply to you?** Yes. `PRODUCT.md` names Pro and Ultra and a 20%-off offer but no prices, no free-tier limits and no usage caps. Avatar and voice rendering are compute-heavy, which is exactly what PostSyncer was asked about.
- **Do before launch:** Put the prices, what the free tier includes, and the monthly caps (video minutes, avatar renders, agent runs) in the first comment. PostSyncer stated its $19 and $49 tiers in its first comment and took #1.
- **Prepared answer:** "Free: [fill in]. Pro: [fill in: price, minutes, avatar renders]. Ultra: [fill in]. Product Hunt gets 20% off the first month on either plan."

### 6. "What languages does it support?"
- **Seen on comparables:** Naoma and Vozo, the two video comparables, both drew it:
  - Naoma: "What languages does Naoma support?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)), plus the warning "I wouldn't overpromise on this "in any language" :) Beyond major languages AI can get really sloppy." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Vozo: asked about Hebrew and about Romanian diacritics ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)).
- **Does it apply to you?** Yes. Languages for transcription, script rewrite, voiceover and avatar lip sync are not stated anywhere in `PRODUCT.md`.
- **Do before launch:** List the supported input and output languages on the site, and say whether you can record in one language and output in another.
- **Prepared answer:** "Transcription works in [fill in], voiceover and lip sync in [fill in]. Quality is best in [fill in]."

### 7. "How much do I have to fix afterwards? Does the rewrite change what I actually meant?"
- **Seen on comparables:**
  - Vozo: "How much manual cleanup is usually needed after auto visual translation?" and "What scenarios do you think Vozo works best for today, and where does it struggle the most?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - Pandada: "How does Pandada handle really messy PDFs with tables and scans?" ([PH](https://www.producthunt.com/products/pandada-ai/launches/pandada-ai))
- **Does it apply to you?** Yes. Uploaded recordings get a script written "from scratch". An LLM rewrite of a technical walkthrough can drop or change a detail, a feature name or a number. `PRODUCT.md` lists "Known limitations: None stated", which will read as evasive when this is asked.
- **Do before launch:** Write three honest "works best / struggles with" lines. Make sure the editor shows the original transcript next to the rewritten script.
- **Prepared answer:** "You see your original transcript next to the rewrite and can swap any line back. It is strongest on [fill in] and weakest on [fill in]."

## Also likely to come up
These are numbered for reference, most likely first.

1. "Is it Chrome only? What about Safari, Firefox, a Mac or Windows desktop app, or mobile?" You confirm only Chrome; everything else is "Not stated". Vozo drew "Which video formats does it support?" and Happycapy users asked about mobile.
2. "Which models do you use for the voice, the avatar and the agent? Is this a wrapper?" Not stated in `PRODUCT.md`. On PostSyncer one commenter named the models by asking about "Sora 2 and Veo 3 integration".
3. "Do you have an API?" Vozo was asked twice ("Wondering if you offer an open API?").
4. "Can my team review and comment before it's sent, and is there an edit history?" Vozo drew "is there an edit history" and "Does Vozo support collaborative review".
5. "Can it use a glossary so the voiceover says our product names right?" The text-to-speech weak spot is mangling names and jargon. Vozo was asked "Can Vozo reference a glossary or brand terminology list?" and PostSyncer about "brand voice consistency".
6. "Why would I send an AI avatar instead of just recording myself? The point of a video message is that it's me." This is the premise objection. Naoma drew "losing human touch with your potential customers".
7. "Isn't this just Arcade or Supademo for interactive product demos?" (Named from general knowledge, not in the data.) It applies to the URL-agent feature.
8. "How long does a render take, and does it hold up today with all of Product Hunt trying it?" Vozo drew "How long does it take to process a video". Your claim is "in minutes".
9. "The voiceover pronounced my product name wrong / the rewrite dropped a step." This is the likely first posted failure. [check: run 10 real recordings with product names and numbers before launch]
10. "Who is it best for: sales, courses or support?" Your doc lists nine audiences. Vozo drew "Does Vozo work better for educational videos or marketing videos?"
11. "Is the 20% a launch price that goes up later?" PostSyncer drew "is the Pro Plus plan at an introductory price that will go up".
12. "Can I make an avatar from any photo? What stops someone animating another person?" This follows from the "Input image → make it alive" example.
13. "So many 'congrats, upvoted' comments: is this a vote ring?" PostSyncer's launch-post bucket was 8.9%, mostly team tag-and-upvote replies. Your team of about ten should not post canned congratulations.
14. "Is 'Reelnote' taken?" [check: search for existing products, extensions and trademarks named Reelnote or ReelNote before launch]

## What people will praise: from comparables and from your product

| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | Naoma: "Congratulations on the launch 🎉 🎉 !!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). About 29% of Product Hunt comments are polite filler. | Yes |
| The pain is real ("finally someone did this") | Naoma: "Finally someone made it work, would like to try for our product, good luck with the launch!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes: re-recording "several times" is your founding story |
| No install, works in the browser | Happycapy: "I didn’t have to install anything or figure out a complicated setup, I just opened it in my browser and started working." ([PH](https://www.producthunt.com/products/happycapy/launches/happycapy)) | Partly: web app, but recording needs the Chrome extension |
| The demo itself | Naoma: "Wow, great demo, guys!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes, if the hero video shows a real agent run |
| Works when tried, output looks natural | Vozo: "Translations seem super natural! 🎉" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)) | Partly: depends on voice and avatar quality (objection 3) |
| A personal use for it | Vozo: "I can see this being really useful for product demos with lots of on-screen UI." ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)) | Yes |
| Look and feel | Naoma: "I especially like the aesthetics, Naoma looks very nice and professional" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes: brand kit, polished gallery |
| Defenders' answer to "losing the human touch": it is cheap and scales | Naoma: "you are practically dropping the threshold to mere dollars, not hundreds of dollars per demo." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes: "without twelve takes", "without a production team" |
| The singled-out moment: paste a URL and get a finished video | Inferred from your product | Yes |
| Before/after proof | Inferred from your product ("Without vs With" comparisons on the site) | Yes |

## Launch route

### How the closest comparables spread
All five started on Product Hunt and ignited there the same day (0 days). The difference was who carried the launch.

| Product | Who carried it | Result |
|---|---|---|
| [Naoma](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent) | The makers themselves. Second Product Hunt launch after a #2 with an earlier product; the first comment told the pivot story. | #1 of the day, 663 votes, 382 comments |
| [Vozo](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo) | Hunted by Chris Messina; third Product Hunt launch, one new feature each time. The team posted a YouTube video of a real translated talk in the comments. | #1 of the day, 771 votes, 249 comments |
| [Happycapy](https://www.producthunt.com/products/happycapy/launches/happycapy) | Hunted by a former Product Hunt product lead. | #1 of the day, week and month; 1,400 votes, 590 comments |
| [Pandada](https://www.producthunt.com/products/pandada-ai/launches/pandada-ai) | Hunted by Chris Messina; gave a month of Pro to early sign-ups. | #1 of the day, 657 votes |
| [PostSyncer](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3) | A famous maker with an X audience. | #1 of the day, 782 votes |

Their spillover went to YouTube, not to HN or Reddit. Naoma's YouTube volume was 961 and Vozo's 31,463. Elser AI, an AI video tool, was carried by YouTube reviews after Product Hunt.

### Recommended order
1. **Product Hunt, launch day.** This is your first Product Hunt launch, you have no stated famous maker, and the comparables won with a well-known hunter, so line one up if you can. If you cannot, follow Naoma: the makers post, and the CTO's first comment carries a true origin story.
   - Answer every question in the thread yourselves, in your own words.
   - Have the team post substance, not "upvoted 🚀". PostSyncer's thread was flagged for exactly that.
2. **X, same day:** a 30–45 second clip of the agent recording a flow from one sentence, linking to Product Hunt. On X, criticism mostly arrives as quote-posts. Expect praise and reposts, which is useful for votes.
3. **YouTube, days 1–14:** a real finished Reelnote video of something people already want to watch, the way Vozo used a known talk. Also send it to creators who review AI video tools.
4. **Later Product Hunt launches, split by feature.** Vozo (third launch), Naoma (V2 took #1 again) and Chronicle 2.0 all relaunched one capability at a time. If the avatar or slides-to-video is not fully ready, hold it for launch #2 rather than crowding launch #1.
5. **HN and Reddit: not on day one.** This is inference; the comparables have no real HN or Reddit threads. HN comments are 15% negative and 9% anti-AI in general (`yb.py platforms`), and a closed SaaS with avatars of your face invites the premise and deepfake arguments. If you go, post a technical write-up of how the browser agent works rather than a product pitch. On Reddit, post once per community and follow its self-promotion rules.

### First post: title options
Product Hunt titles are "Name — tagline". The winners used a before/after twist ("Book a demo → Get an AI demo now"), a "without the pain" line ("Translate text in your videos without recreating visuals", "AI presentations without the AI slop"), or a "for the rest of us" frame.

- **Reelnote — Paste a URL, get a narrated product demo video.** This leads with the agent, your one feature nobody else in the thread will have.
- **Reelnote — Polished video messages without the twelve takes.** This is your own sales line, in the "without X" pattern that worked for Vozo and Chronicle.
- **Reelnote — Record once, badly. Send it polished.** A before/after twist like Naoma's.

Avoid "The only video messaging tool you'll need" as the tagline (objection 1).

### First comment (CTO)
In this order:
1. The re-recording story, in two or three plain sentences.
2. What the four inputs are.
3. One honest line on what it is not yet good at.
4. The vs. Loom / HeyGen line.
5. Prices and caps.
6. A link to the data page.
7. The 20% offer.
8. One concrete question back to the community, which Chronicle used to draw feature requests.

## Pre-launch checklist
- Prices, free-tier limits and monthly caps (minutes, avatar renders, agent runs) on the pricing page and in the first comment.
- A plain-language data page: storage, retention, training use, avatar deletion, consent for building an avatar from a photo, and the Chrome extension's permissions.
- One paragraph on how the browser agent works, including login pages, correcting a wrong step, and where it runs. Resolve the two descriptions in `PRODUCT.md` (records on its own vs. runs in your browser reading your clicks).
- An unedited agent run and an unedited raw / voiceover / avatar comparison in the gallery.
- Supported languages listed.
- A short "vs. Loom / HeyGen / Screen Studio" note. Replace or soften "the only video messaging tool you'll need".
- Three honest "works best / struggles with" lines to replace "Known limitations: None".
- Name check for "Reelnote" (products, Chrome Web Store, trademarks).
- Test the demo, links and quickstart end to end on a clean machine and a fresh Chrome profile: sign-up, extension install, first recording, first agent run, first render. Then confirm rendering capacity for launch-day load.
- Credit any third-party model or service the pipeline is built on, if your terms or the provider require it. [check: which models power transcription, voice, avatar and agent]
- Brief the team: answer questions in your own words, and no canned "congrats, upvoted" replies.

Follow-ups I can do: draft the Product Hunt first comment and the X launch thread, or go deeper on any objection above.
