# Launch review

# Launch review: Reelnote

## In one paragraph
Reelnote turns rough screen recordings, existing videos (Zoom, Loom, MP4), slide decks, or a live URL into a polished video message. It rewrites the script, generates an AI voiceover, adds automatic zooms and cursor effects, and can add an optional AI avatar. The launch headline is "agentic screen recording": a browser agent records a web flow on its own from plain-language instructions. It is aimed at founders, sales, support, product, marketing teams, creators and educators. The launch plan is Product Hunt first, which the closest comparables also did; all five launched there and caught fire there the same day. **Expect a warm, polite thread.** Product Hunt comments in this dataset are 79% positive and only 2.5% negative. The people who engage will mostly ask questions rather than attack. What will land is the pain ("I re-record five times and it still feels wrong"), the before/after comparisons and the no-recording browser agent. What will get pushed on first is how the agent actually works and what happens when it goes wrong, how Reelnote differs from the tool people already use (Loom, HeyGen, Synthesia), what Pro and Ultra cost and what the caps are, whether the AI voice and avatar sound like a person, and which languages it supports. None of these is answered in the launch material yet. Every product in this dataset succeeded, so read this as a guide to how people will react, not a prediction of how the launch will go.

## What I read
- **Your project:** `PRODUCT.md` (the whole file). There is no code, website copy, pricing page or privacy policy in the project, so every claim about the product below comes from that doc.
- **Comparable breakouts** (all closed-source SaaS, all launched first on Product Hunt):
  - **Naoma AI Demo Agent**: an AI video agent that demos a B2B product. Closest on the job (product demos as video) and on the agent plus avatar pitch. 663 votes, #1 of the day.
  - **Visual Translate by Vozo**: AI video editing of existing footage, aimed at creators, educators and marketers. 771 votes, #1 of the day.
  - **Chronicle 2.0**: AI presentations, "without the AI slop". Close on the slides-to-polished-output job. 766 votes. It has only 2 collected comments, so I used its case file only.
  - **PostSyncer**: an AI content maker for creators, with UGC avatars and Sora/Veo video. 782 votes, #1.
  - **SuperX**: a creator tool on Product Hunt. Used mainly for launch-thread behaviour.
  - I read roughly 270 Product Hunt replies across these, plus about 50 more from cross-dataset searches for Loom, HeyGen, avatar, voiceover and "slop".
- **Data limits that matter here:**
  - No close comparable has meaningful HN or Reddit discussion, so anything I say about a later HN or Reddit post is inference, labelled as such.
  - Product Hunt praise is mostly polite. It shows what people ask, not how they really receive a product.
  - Naoma, PostSyncer and SuperX had either a famous maker or a previous Product Hunt #1/#2. Reelnote has neither: it is the team's first Product Hunt launch.
  - Without web access I could not check whether the name "Reelnote" is taken.

## The product itself
- **Who it is for, and what they do today:** Anyone who must "show" something asynchronously: a demo, a walkthrough, a pitch, a tutorial. Today they use Loom or a similar recorder and re-record until it is good enough. Or they edit in Descript, Camtasia or Screen Studio, or use avatar tools such as Synthesia or HeyGen (names from general knowledge, not in the data, except HeyGen). Or they simply send the raw take.
- **Is the need real? Mixed, leaning strong.** In the comparables' Product Hunt threads I counted about 17 comments that state the need or describe their own use. On Naoma, for example: "From a SaaS founder’s perspective, this is something I’d actually use." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)); on Vozo, the clay-sculpting seller who used to translate her videos by hand ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)). About 4 push back on the premise. For example: "when a cost per demo can be $250-600 do you think it's reasonable to delegate it to an AI bot?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). On PostSyncer: "struggle to see how the Swiss Knife for creators can be helpful" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3)). Why only "leaning strong": that evidence is for neighbouring jobs (live demos, localization), and Product Hunt is positive by default.
- **Already out there:**
  - **Loom** (from general knowledge): the default for video messages. Reelnote is ahead on the rewritten script, the AI voice and the no-retake promise. It is behind on habit, distribution and "it's just me talking", which is what many people want from a video message.
  - **HeyGen / Synthesia** (HeyGen named on Vozo's thread: "I’m curious what’s the difference between your product and HeyGen?", [PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)). They are ahead on avatars. Reelnote is ahead on the screen-capture and URL-to-video workflow.
  - **Screen Studio / Descript / Tella-style editors** (general knowledge): they are ahead on manual control. Reelnote is ahead on automation.
  - **Interactive demo tools such as Arcade or Supademo, and AI demo agents such as Naoma**: Naoma is live and interactive, where Reelnote produces a finished video.
  - **The do-nothing alternative:** send the unedited Loom. Many buyers think it is "authentic enough".
- **What got comparables picked up:**
  - A sharp twist tagline ("Book a demo → Get an AI demo now"; "without the AI slop"; "without recreating visuals"). You: **partly**. "Share anything as video messages" is generic, and "agentic screen recording" is the twist, but it is not yet in tagline form.
  - A real case shown in the thread (Vozo posted a translated Geoffrey Hinton talk). You: **partly**. There is a gallery, but nothing named as a flagship case.
  - Prior ranking, a user count or a famous maker in the first comment (PostSyncer: "23,000 creators"; Chronicle: 200K+ users). You: **missing**.
  - A well-known hunter (Vozo: Chris Messina; Chronicle: Ben Lang). You: **unknown**, `[fill in: hunter]`.
  - A low-friction trial (Vozo: Gmail sign-up). You: **partly**. There is a free trial, but the sign-up requirements are not stated.
  - Prices stated outright in the first comment (PostSyncer: $19 and $49 tiers, 7-day trial). You: **missing**. The prices are not in the launch material.
- **What would stop a willing user:**
  - Price and caps are unknown (`PRODUCT.md`, "Pricing and licence").
  - Chrome-only recording, with other browsers not stated.
  - Uploading face and voice to build a personal avatar, with data retention not stated in the launch material.
  - Trust that an AI rewrite of "my words" still sounds like me.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No price or limits in the launch material | `PRODUCT.md`: "prices are on the website's pricing page but not stated in launch material". Naoma: "I'm a bit stuck with the pricing?"; PostSyncer: hard cap on video minutes? (objection 3) | Blocks adoption | Put the Pro/Ultra prices, the free-tier limits and the minutes or credits per plan into the first comment and the listing (hours) |
| ★ Browser agent limits undefined | `PRODUCT.md` "Known limitations: None stated". The doc describes the agent both as navigating "by itself" and as "reading the user's clicks". Naoma's thread asked how the agent knows the product and what happens off-script (objection 1) | Hurts | Write one paragraph on what the agent can and cannot record (log-in pages, a failed click, retries, preview before render) and make the two descriptions agree (a day) |
| ★ Languages and voice quality unproven | No language list anywhere in `PRODUCT.md`. Language questions on Naoma and Vozo (objections 4 and 5) | Hurts | State the supported languages for transcription and voiceover; add one non-English before/after to the gallery (a day) |
| Face and voice data and extension permissions not explained | `PRODUCT.md` "Where data goes … Not stated in launch material". PostSyncer was asked about "copyright and metadata risks" (objection 8) | Hurts trust | A short FAQ: what the extension can see, where recordings and avatar data are stored, how to delete them, consent for avatars (a day, plus legal review) |
| No API, integrations or export targets named | Vozo was asked about an API twice, PostSyncer once (objection 7) | Cosmetic at launch | Say what exists, or "on the roadmap", `[fill in: API/integrations]` (minutes) |
| No social proof for a first launch | Comparables opened with a prior #1/#2, a user count or a famous maker. Reelnote is "our first Product Hunt launch" | Hurts reach | Line up a hunter and early users with real stories; show one named customer case (a week) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest. On Product Hunt these arrive as polite questions, not attacks, but unanswered ones cost conversions.

### 1. "How does the browser agent know what to click, and what happens when it gets it wrong?"
- **How likely:** Very likely. "How it works" is the largest bucket on every comparable with enough comments (15.6% on average, 3 or more comments on 4 of 5). The agent is your headline.
- **Seen on comparables:**
  - Naoma: "How does Naoma know how to interact with the product which it is selling?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Naoma: "when the SaaS pushes a new UI, does Naoma automatically learn the new flows or does someone need to retrain it?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Vozo drew the same "what happens when…" shape: "What happens when the translated text is longer than the original space allows?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
- **Does it apply to you?** Yes.
  - `PRODUCT.md` describes the agent two ways: it "navigates and records the flow by itself", but also runs inside the user's browser "listening to instructions and reading the user's clicks".
  - It names no limits: log-in-gated pages, pop-ups, a click that misses, or the length of a flow.
- **Do before launch:** Make the two agent descriptions agree. Add a short "what the agent can and can't do" note and a preview/retry step if one exists, `[fill in: can the user preview or correct the agent's path before rendering?]`. Record one launch-day video of the agent working on a well-known public site, uncut.
- **Prepared answer:** "You give it a URL and a plain-language goal; it [fill in: how it plans and executes steps, e.g. reads the page and clicks through]. It works on [fill in: public pages / pages you're logged into in your own Chrome]. If it takes a wrong turn you can [fill in: re-run / edit the steps / record that part yourself], and nothing is rendered until you approve it [check]."

### 2. "How is this different from Loom / HeyGen / Synthesia?"
- **How likely:** Likely. A named rival comparison appeared on 3 of 4 comparables with comments ("why not X" averaged 3.4%). "The only video messaging tool you'll need" invites it directly.
- **Seen on comparables:**
  - Vozo: "I’m curious what’s the difference between your product and HeyGen?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - PostSyncer: "But how is it different from Blaze | AI That Does Marketing For You" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3))
- **Does it apply to you?** Yes. The feature list overlaps with Loom (recording, link sharing), HeyGen/Synthesia (avatars) and Screen Studio/Descript (zooms, cursor effects, script editing). Loom, Synthesia, Screen Studio and Descript come from general knowledge and are not named in the data.
- **Do before launch:** Add a one-line "vs Loom" and "vs HeyGen" to the first comment or the FAQ. Lead with what neither does: a finished video from a URL with no recording, and re-scripting an existing Loom/Zoom file.
- **Prepared answer:** "Loom captures what you said; Reelnote rewrites and re-voices it, so you don't need a clean take. You can even upload your existing Loom. HeyGen starts from an avatar; we start from your screen, or from a URL our agent records for you. The avatar is optional."

### 3. "What do Pro and Ultra cost, and is there a cap on minutes?"
- **How likely:** Very likely. Price questions came up on 4 of 4 comparables with comments (PostSyncer 7.1%, Naoma 6.0%), and your launch material states no price.
- **Seen on comparables:**
  - Naoma: "Wow! this is super great. I'm a bit stuck with the pricing?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - PostSyncer: "does the Pro plan have a hard cap on video generation minutes per month?" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3))
  - PostSyncer also drew "Is there no long-term free version available?" and "is the Pro Plus plan at an introductory price that will go up". SuperX was told: "at least you should consider to keep a top nav name 'pricing'." ([PH](https://www.producthunt.com/products/superx/launches/superx))
- **Does it apply to you?** Yes. `PRODUCT.md`: "Free to try. Paid plans named Pro and Ultra; prices … not stated in launch material." Rendering, voice and avatar generation are compute-heavy, so people will expect caps.
- **Do before launch:** State the prices, the free-tier limits and the per-plan video minutes or credits in the first comment. Say whether the 20% discount covers only the first month (it does, per the doc) and whether it needs a code.
- **Prepared answer:** "Free plan: [fill in: limits, watermark?]. Pro: [fill in: $/mo, minutes, avatars]. Ultra: [fill in]. Product Hunt gets 20% off the first month on either. [fill in: what happens when you hit the cap]."

### 4. "Will the AI voice and avatar sound like me, or like a robot? Don't I lose the human touch?"
- **How likely:** Likely. Raised on 2 comparables (Naoma and Vozo), and you lean harder on this than they did ("hyper-realistic", your own face and voice).
- **Seen on comparables:**
  - Naoma: "Another concern here is (obviously) losing human touch with your potential customers." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Vozo: "Does it preserve Voice and emotion? or it sounds like Netflix's international movie dubbing ? :)" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - Naoma also got "Curious how prospects are reacting to the avatar-led demos so far?"
- **Does it apply to you?** Yes. The voiceover is "enhanced" and AI-generated by default, and the script is rewritten. The whole video-message category sells on authenticity.
- **Do before launch:** Put a side-by-side in the gallery: the original voice, the enhanced voice, and the user's cloned voice. Make it clear in the editor whether the user can keep their own voice and only clean it up, `[fill in: is "keep my original audio" an option?]`.
- **Prepared answer:** "You choose: keep your own voice cleaned up [check], use a voice cloned from yours, or a stock voice. The avatar is off by default [check]. The script is a draft you edit line by line, so it says what you mean, just without the retakes."

### 5. "Which languages does it support?"
- **How likely:** Likely. Asked on both video comparables (Naoma and Vozo, several times on Vozo). Your doc is silent on it, and the audiences you list (creators, courses, sales) are international.
- **Seen on comparables:**
  - Naoma: "What languages does Naoma support?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Naoma: "I wouldn't overpromise on this \"in any language\" :) Beyond major languages AI can get really sloppy." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
  - Vozo: "Do you have Hebrew?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
- **Does it apply to you?** Yes. `PRODUCT.md` names no input or output language for transcription, rewrite or voiceover, and no translation feature.
- **Do before launch:** List the languages, separately for input (transcription) and output (voiceover). Say whether you can record in one language and output in another.
- **Prepared answer:** "Transcription: [fill in]. Voiceover: [fill in]. Recording in one language and sending in another is [fill in: supported / not yet]."

### 6. "What is it best at, and who is it really for?"
- **How likely:** Likely. Use-case questions came up on Naoma (6%) and Vozo (3.4%), and you list nine audiences.
- **Seen on comparables:**
  - Vozo: "What scenarios do you think Vozo works best for today, and where does it struggle the most?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - Naoma: "Great product. Wondering if it’s applicable for consumer products?" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent))
- **Does it apply to you?** Yes. The "Who it is for" section names founders, teams, creators, support, sales, product, marketing and educators, and the use cases are "anything you need to show someone".
- **Do before launch:** Pick one hero use case for the listing (the doc's headline suggests product demos and walkthroughs from a URL). Move the others to the gallery.
- **Prepared answer:** "It's strongest on [fill in: e.g. product walkthroughs and feature updates], where the screen carries the story and the words are the hard part. It's weaker on [fill in: e.g. talking-head content, long lectures]."

### 7. "Can I edit the result: the script, the timing, the zooms?"
- **How likely:** Possible. Seen on Vozo and PostSyncer. You do have an editor, so this is mostly a chance to show it.
- **Seen on comparables:**
  - Vozo: "Can I manually adjust line breaks or positioning after translation?" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo))
  - PostSyncer: "Can I fine-tune AI-generated content (like adjusting video style, tone, or length) to match my brand?" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3))
- **Does it apply to you?** Partly. `PRODUCT.md` lists tone, line swaps, a full rewrite, cursor style, brand kit and background. Manual control over zoom and timing is not stated.
- **Do before launch:** Show the editor in the gallery, not only finished videos.
- **Prepared answer:** "Yes: tone, individual lines or the whole script, the brand kit, cursor style, background and music. Zooms are [fill in: auto only / adjustable]."

### 8. "Where do my recordings, face and voice go?"
- **How likely:** Possible. Privacy drew little on these Product Hunt comparables (0.4%, one PostSyncer comment on copyright and compliance), but you are far more exposed: a Chrome extension that captures the desktop and "reads the user's clicks", plus avatars built from the user's face and voice.
- **Seen on comparables:** PostSyncer: "AI content compliance: Will content generated by Sora/Veo be flagged? How are copyright and metadata risks handled?" ([PH](https://www.producthunt.com/products/postsyncer-2/launches/postsyncer-3)). The bucket was thin on Product Hunt. On HN it would rank much higher (inference: HN shows about 9% anti-AI-in-general comments in `yb.py platforms`).
- **Does it apply to you?** Yes. `PRODUCT.md`: data storage and retention "Not stated in launch material".
- **Do before launch:** Write a three-line FAQ covering what the extension accesses, where recordings and avatar data are stored, and how to delete them. Say whether anyone else can create an avatar of a person from a photo; the "Input image → make it alive" example invites this.
- **Prepared answer:** "Recordings are stored [fill in: where, how long]; avatar face and voice data [fill in: storage, never used to train shared models?]; delete anytime from [fill in]. Personal avatars require [fill in: consent/verification step]."

## Also likely to come up
1. "Can I use just the browser agent, or just the voiceover cleanup, without the rest?" (Vozo: "Is visual translation a separate module or part of the main workflow?")
2. "How long does a 5-minute video take to render?" (Vozo: "How long does it take to process a video in multiple languages at once?"; your claim is only "in minutes")
3. "Does it work in Safari, Firefox or Edge, or as a Mac/Windows app?" (`PRODUCT.md`: other browsers, desktop and mobile "Not stated")
4. "Do you have an API, or Slack, Notion and HubSpot integrations to send these from where I work?" (API asked twice on Vozo and once on PostSyncer: "Is there an API available to integrate your platform into my platform?"; the specific tools are my inference)
5. "Does the agent record pages behind my log-in, e.g. our staging app?" (the plain question behind objection 1; nothing in the doc answers it)
6. "Does it have workspaces, so my team shares one brand kit and can review videos before they go out?" (PostSyncer: "Can you create custom approval workflows within each workspace?")
7. "Wrong word in the transcript, so the rewritten script states something false about my product; who catches that?" (the day-one wrong result: AI rewrite of a technical demo; inference from the pipeline)
8. "Isn't an AI-polished video message the opposite of why I send a personal video?" (the premise; Naoma's "losing human touch"; SuperX: "every tool I've tried nudges you toward the same engagement-bait patterns that ultimately flatten your voice", [PH](https://www.producthunt.com/products/superx/launches/superx))
9. "What models do you use for the voice, the avatar and the agent?" (why this component; `PRODUCT.md`: "Not stated in launch material")
10. "Sign-up spinner won't load / extension won't install" (SuperX on launch day: "trying to login but keep on showng loader only", [PH](https://www.producthunt.com/products/superx/launches/superx); test the full trial flow on a clean Chrome profile)
11. "158 upvotes omg"-style vote cheerleading and comments that read AI-written (launch-post bucket on 3 of 5 comparables, e.g. [SuperX](https://www.producthunt.com/products/superx/launches/superx)). Ask supporters to say what they used it for, not to cheer, and write your own replies.
12. "What's next on the roadmap: translation, an interactive demo mode, mobile?" (inference from Vozo's localization questions and Naoma's interactive pitch)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and congratulations | Naoma: "Congratulations on the launch 🎉 🎉 !!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). About 30% of Product Hunt comments are polite filler | Yes |
| The pain is real ("I've wanted this") | Naoma: "From a SaaS founder’s perspective, this is something I’d actually use." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Yes: your "twelve takes" story |
| Tried it and it worked | Naoma: "Just took Naoma for a spin—the instant, personalised demo flow is incredibly smooth"; Vozo: "Congrats on the launch! Just tried it and loved it." ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)) | Yes, if the free trial works first time |
| Saves time and production cost | Vozo: "saves so much time and production cost" ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)) | Yes |
| A personal use posted by the commenter | Vozo case file: the clay-sculpting seller's own workflow ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)) | Yes: creators, courses, support |
| Cheaper than a human doing it | Naoma: "you are practically dropping the threshold to mere dollars, not hundreds of dollars per demo." ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Partly: sales pitches and support videos without a production team |
| Defenders' answer to "human touch" | Naoma: "But if you are drowning in demo requests and can't handle the volume, great tool!" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Partly |
| Look and feel | Naoma: "I especially like the aesthetics, Naoma looks very nice and professional" ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)) | Partly: depends on the editor and gallery |
| "Paste a URL, get a finished demo, no recording" | Inferred from your product: the one capability no comparable or named rival offers | Yes |
| The before/after comparisons | Inferred from your product: the website's "Without / With" pairs are what people will screenshot | Yes |

## Launch route
- **How the closest comparables spread:** all five went Product Hunt first and caught fire on Product Hunt the same day (0 days to ignite). None needed HN or Reddit.
  - Naoma, ignited by the maker: "Naoma AI Demo Agent — The video AI demo agent for B2B SaaS for immediate demos", 663 votes, #1, 382 comments ([PH](https://www.producthunt.com/products/naoma/launches/naoma-ai-demo-agent)). The first comment told the pivot story and cited the previous #2. A V2 took #1 again later.
  - Vozo, ignited by the platform and hunted by Chris Messina: "Visual Translate by Vozo — Translate text in your videos without recreating visuals", 771 votes, #1 ([PH](https://www.producthunt.com/products/vozo/launches/visual-translate-by-vozo)). This was its third launch, each one about a single capability. The team posted a real case video (a translated Hinton talk) in the comments. YouTube followed with about 31K views.
  - Chronicle 2.0, ignited by the maker and hunted by Ben Lang: "AI presentations without the AI slop", 766 votes. The first comment gave the prior ranking and 200K+ users and offered a free month of Pro.
  - PostSyncer and SuperX were ignited by a famous maker (the Tweet Hunter founder), whose X audience delivered the first-day votes. PostSyncer's first comment stated the $19/$49 prices and "23,000 creators".
- **Recommended order for Reelnote:**
  1. **Before launch day (1–2 weeks):** close the three ★ gaps. Line up a known hunter if you can (2 of the 5 used one), `[fill in: hunter]`. Ask a handful of real users to post what they made, not "congrats".
  2. **Launch day, Product Hunt.** Post the CTO's first comment within minutes. If you already have an audience on X or LinkedIn, post the hero before/after clip there the same morning and link the Product Hunt page. That is the PostSyncer/SuperX pattern. If you don't, the launch depends on the listing and the hunter, as with Vozo and Naoma. The X volume for every comparable was tiny (1–2 posts), so don't plan around X going viral.
  3. **Days 1–7: YouTube.** Post a 2–3 minute uncut agent run, plus one real customer case. Vozo, Naoma and Chronicle all drew YouTube views after Product Hunt.
  4. **Later, optional: a second Product Hunt launch for one capability.** For example, hold back or re-launch AI avatars or URL-to-video as their own launch, as Vozo and Naoma did; both took #1 on repeat launches.
  5. **HN/Reddit: only with care, and this is inference, not data.** No close comparable broke out there. HN averages 15% negative and 9% anti-AI, and r/SaaS has open "slop" fatigue ("This sub is a slop dumpster fire", [Reddit](https://www.reddit.com/comments/1sdxqm3/)). If you go, it should be a technical Show HN about how the browser agent works, with a no-sign-up demo. Expect the premise and privacy objections to lead there.
- **First post, title options** (modelled on the twist taglines that carried Naoma, Vozo and Chronicle; check Product Hunt's length limit):
  - "Reelnote — Paste a link, get a finished product video"
  - "Reelnote — Video messages without the twelve takes"
  - "Reelnote — Agentic screen recording: it clicks, you narrate nothing"
  - "Reelnote — Turn your rough Loom into a polished video"
- **What the first comment should say:**
  - Marcus's one-line story: explaining something in person is easy; recording it takes five takes.
  - The four inputs in one line each.
  - Prices, limits and the 20% offer.
  - How the agent works and what it can't do yet.
  - The languages.
  - What happens to recordings and avatar data.
  - One question back to readers (Chronicle asked for feature requests).
  - Plainly who the team is: two co-founders, about ten people, San Francisco.
- Follow-ups I can do: draft the Product Hunt listing and first comment, write the FAQ answers once the `[fill in]` facts exist, or go deeper on any objection.

## Pre-launch checklist
1. ★ Prices, free-tier limits and minutes or credits per plan in the listing and first comment.
2. ★ One paragraph on what the browser agent can and can't do (log-in pages, wrong clicks, preview/retry). Make "navigates by itself" and "reading the user's clicks" describe one behaviour.
3. ★ The supported languages, for input and voiceover.
4. A data FAQ: extension access, storage and retention of recordings, face and voice data, deletion, and the consent step for personal avatars.
5. "vs Loom" and "vs HeyGen" lines ready.
6. Sign-up, extension install, the first recording and the agent run tested end to end on a clean Chrome profile, under load if possible. Links in the listing, gallery and docs all work.
7. One uncut agent run, plus voice samples (original vs enhanced vs cloned) in the gallery.
8. Check that "Reelnote" isn't already a known product, extension or trademark `[check: name availability]`, and that the Chrome Web Store listing is live under that name.
9. Credit any third-party models or services you build on if you name them, `[fill in: which, if any]`.
10. Write the maker replies yourselves, and ask supporters for use stories rather than cheers.
