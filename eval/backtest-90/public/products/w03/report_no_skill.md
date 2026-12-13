# Launch review

## Launch review: Reelnote (Pellucid Labs)

## In one paragraph
Reelnote takes a rough screen recording, an existing video (Zoom, Loom, MP4), a slide deck, or just a live URL, and turns it into a polished video message. It rewrites the script, generates an AI voiceover, adds automatic zooms and cursor effects, and can put an AI avatar of you on screen. The launch headline is "agentic screen recording": a browser agent that records a web flow by itself from plain-language instructions. It is for founders, sales, support, product marketing and course creators who need to show software but do not want to re-record twelve times. My honest verdict: the before/after demo and the "I stumble when I record" pain will land, because almost everyone who has recorded a demo knows that feeling. What gets attacked first: "how is this different from Clueso / Trupeer / Guidde / Descript / Loom AI?" (the polish-a-screen-recording category is crowded), then trust around the face-and-voice avatar clone, which has no stated data, consent or retention policy, then "the only video messaging tool you'll need" as overclaiming, and price, which is not on the launch page. The agent recording is the only part that is clearly differentiated, so the launch should lead with it and show it working on a real, messy site.

## What I read
- **Your project:** `PRODUCT.md` only (the product doc: features, audience, pipeline, pricing outline, launch claims and launch assets). No code, no website, no pricing page, no privacy policy text, no example videos. Everything below about the product comes from that doc. Where it says "Not stated in launch material", I treat it as a gap visitors will notice too.
- **Comparable products I know of** (from general knowledge up to mid-2026; no web access for this review, so I could not check current pricing, features or recent launches):
  - *AI polish for screen recordings:* Clueso, Trupeer, Guidde, Supademo/Arcade (interactive demos), Tella, Screen Studio (auto-zoom on macOS), Descript (script-based editing, AI voice, Overdub), Loom (now with AI features), Camtasia/Snagit.
  - *AI avatar video:* Synthesia, HeyGen, Colossyan, D-ID, Tavus (personalised sales video).
  - *Sales video:* Vidyard, Bonjoro, Sendspark.
  - *Browser agents:* general computer-use / browser-use agents (OpenAI Operator-style tools, open-source browser-use frameworks). I am not aware of a widely known product whose main pitch is "an agent records the demo for you", but I cannot rule out that one launched recently.
  - **Limits:** I have no comment dataset from these launches. Statements like "comparables were hit on X" are my read of recurring patterns in launch discussions, not counted data, and nothing below is a real quote.

## The product itself
- **Who it is for, and what they do today:** People who need to show software or slides on video (founders, sales reps, support/onboarding, product marketing, educators). Today they record in Loom or OBS and re-take until it is good enough, edit in Descript, Camtasia or Screen Studio, use Clueso/Trupeer/Guidde for AI-narrated docs videos, use Arcade/Supademo for click-through demos, or pay an agency or freelancer.
- **Is the need real?** **Strong** for the core job: "I know my product, but I sound bad on video and every recording takes five takes." That is a widely felt pain, and AI voiceover plus script rewrite answers it directly. **Mixed** for the avatar: buyers in sales and L&D like it, but a large part of the maker/indie audience dislikes AI avatars in outreach. **Unproven but interesting** for the browser agent: it removes the recording step, but people will doubt it can handle logins, real data, timing and edge cases.
- **Already out there:**
  - **Clueso / Trupeer** are ahead on being established for exactly the "screen recording → AI script + voiceover + zooms" job, docs/article export and translations (as I know them). Reelnote is ahead on URL-only agent recording, avatar presenter, and accepting Zoom/Loom/MP4 and slides as input.
  - **Loom (with AI)** is ahead on distribution, workspace sharing, viewer analytics, comments and habit. It is behind on polish (no rewritten voiceover, limited auto-effects).
  - **Descript** is ahead on deep editing, multitrack, voice cloning maturity and trust. It is behind on one-step automation from raw recording to finished message.
  - **Screen Studio** is ahead on beautiful auto-zoom on Mac with a one-off price and local files. It is behind on script/voice/avatar.
  - **Synthesia / HeyGen** are ahead on avatar quality, languages and enterprise compliance. They are behind on screen-recording-first workflow.
  - **Arcade / Supademo** are ahead on interactive (clickable) demos and conversion analytics. They are behind on narrated video.
- **What gets products like this picked up:**
  - A jaw-drop before/after in the first 10 seconds: **you have** it ("Without vs With" on the site).
  - One magic, demonstrable new trick: **partly**. The agent recording is the trick, but the doc does not say whether it is shown end to end on a real site.
  - Instant free trial with no sales call: **have** ("Try for free"). Free-plan limits are not stated.
  - Clear price: **missing** from the launch material (Pro/Ultra exist but prices are not stated).
  - Trust on data and the voice/face clone: **missing**.
  - Sharing and analytics for sales use (who watched, how long): **not stated**.
  - Output quality that does not sound like AI: **unknown**. It depends on the voice and the script rewrite; people will judge from the demo.
- **What would stop a willing user:**
  - Chrome-only extension (Safari/Firefox/Arc users, and "captures entire desktop" from a Chrome extension will be questioned).
  - Account sign-up before trying anything.
  - Price unknown, plus possible watermark or export limits on free.
  - Trust: uploading customer calls (Zoom recordings) and their face/voice to an unknown startup, with no stated storage, retention, training use or consent policy.
  - For the agent: whether it can use logged-in apps (cookies, credentials) and whether it acts only on what it is told.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No stated data handling for recordings, voice and face (storage, retention, training, deletion, consent for cloning) | "Where data goes … Not stated in launch material"; avatar built from user's face and voice; Zoom-call uploads | Blocks adoption (teams, sales, anyone uploading customer calls) | Short plain-language "Your data" page + avatar consent/deletion flow note; 1–3 days, plus legal review (Obj. 3, 4) |
| ★ Differentiation from Clueso/Trupeer/Descript/Loom not stated; the headline feature (agent recording) needs to be proven | Positioning is "The only video messaging tool you'll need", a feature list overlapping many rivals | Hurts (launch gets read as "another AI video tool") | Lead with an unedited agent run on a real site; one-line comparison; 2–5 days (Obj. 1, 2) |
| ★ No price on the launch material; free-tier limits unknown | "prices are on the website's pricing page but not stated in launch material" | Hurts (people bounce or assume enterprise pricing) | Put Pro/Ultra prices and free limits (minutes, watermark, avatars) in the listing and first comment; hours (Obj. 5) |
| No known limitations stated, so claims read as overclaims (agent "no recording needed", "hyper-realistic", "in minutes") | "Known limitations: None stated" | Hurts credibility | Add an honest "What it can't do yet" list: auth flows, long videos, languages, render time; 1 day (Obj. 2, 6) |
| Agent safety and scope unclear (runs in the user's browser, "reads the user's clicks", logged-in sessions) | Feature 3 description | Hurts (security-minded users, IT) | Explain what the agent can access, that it is confined to a tab, and how it handles login; 1–2 days (Obj. 4) |
| Chrome-only; desktop-wide capture claim via an extension | "Screen capture runs through a Chrome extension"; other platforms not stated | Hurts some users | State platform support and the roadmap; verify the desktop capture claim; hours (Also likely) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "How is this different from Clueso / Trupeer / Guidde / Descript / Loom AI? This space is crowded."
- **How likely:** Very likely. Every AI screen-recording launch I know of gets this in the first hour, and the feature list (script rewrite, AI voice, auto-zoom, brand kit) matches several well-known tools.
- **Why I expect it:** The tagline describes a category, not a difference. "The only video messaging tool you'll need" invites people to name the tools they already use.
- **Does it apply to you?** Partly. The URL-driven browser agent, multi-input (Zoom/Loom/MP4, PDF/PPT, URL) and avatar presenter in one tool are real differences, but the doc does not put them in a comparison.
- **Prepared answer:** "Clueso and Trupeer are great at polishing a screen recording you've already made. Reelnote does that too, but it also accepts a Zoom/Loom file, a deck, or just a URL, and with the browser agent you don't have to record at all: you describe the flow and it records it. If you only polish recordings, those tools may be all you need; Reelnote is for when recording itself is the bottleneck."

### 2. "Does the agent actually work on a real app, or only on a clean demo site?"
- **How likely:** Very likely. It is the headline, and agent demos get stress-tested in comments because people have seen many that only work in the demo.
- **Why I expect it:** Real web apps have logins, pop-ups, cookie banners, loading delays and dynamic data. Viewers will ask about all of these.
- **Does it apply to you?** Yes. The doc claims "no manual recording needed" and lists no limitations.
- **Do before launch:** Record one unedited, real-time agent run on a well-known public SaaS (with a cookie banner and a multi-step flow) and post it in the first comment. List what it can't do yet (e.g. 2FA, CAPTCHAs, very long flows) and how a user can step in or correct it.

### 3. "You want my face and voice to clone me — where does that go, and who else can use it?"
- **How likely:** Likely. Voice/face cloning reliably draws questions on consent, deepfakes and training use, and the product offers clones "from an input image".
- **Why I expect it:** "Input image → make it alive" means someone could animate a photo of another person. Sales use (sending a cloned you to prospects) raises disclosure questions.
- **Does it apply to you?** Yes. Storage, retention, training use and consent checks are all "Not stated".
- **Do before launch:** Publish a short plain-language page: where avatar data is stored, whether it is used to train models, how to delete it, and how you verify that the face/voice belongs to the person uploading it. If there is no consent check yet, say so, and say what is planned.

### 4. "I'm not uploading customer Zoom calls / letting an extension read my clicks without knowing where data goes."
- **How likely:** Likely, especially from sales, support and anyone in a B2B company.
- **Why I expect it:** The product asks for broad Chrome permissions, desktop capture, and uploads of calls that contain other people's data. The browser agent "reads the user's clicks".
- **Does it apply to you?** Yes. Data flow, model providers and retention are not stated; only links to legal pages.
- **Do before launch:** One paragraph in the listing: what leaves the machine, which third-party AI providers process it (by category if not by name), retention, deletion, whether data trains models, and SOC 2/GDPR status (even if "in progress"). Explain the extension's permissions in plain words.

### 5. "What does it cost? Is the free plan watermarked?"
- **How likely:** Likely. Missing prices are among the most common complaints on launch pages, and AI video (voice, avatar rendering) is known to be expensive, so people expect credits or minute limits.
- **Why I expect it:** The launch offer ("20% off first month on Pro or Ultra") mentions plans without numbers.
- **Does it apply to you?** Yes.
- **Do before launch:** Put the monthly price of Pro and Ultra, the free limits (minutes/exports/watermark/avatar access) and what the 20% means in currency in the first comment.

### 6. "AI voiceover and avatars feel fake — I'd rather get a real, slightly messy Loom."
- **How likely:** Likely. This is the standard taste objection to AI avatars and AI voice in outreach and async messages, especially among makers.
- **Why I expect it:** Loom's appeal is human authenticity. A rewritten script in a synthetic voice can feel like a sales bot, and prospects may react badly to AI-cloned outreach.
- **Does it apply to you?** Partly. The "enhanced voiceover" may be the user's own cleaned-up voice or fully synthetic; the doc is unclear. Avatars are optional.
- **Prepared answer:** "Avatars are optional, and most people use Reelnote for the cleanup: your words, tightened, with your [cloned/enhanced] voice, synced to the screen. You can keep the original tone or rewrite only the lines you fumbled. For tutorials and docs, clear beats raw; for a personal note, a plain recording might still be the right call."

### 7. "'The only video messaging tool you'll need' — that's a big claim."
- **How likely:** Possible. Superlatives and "only" claims draw pushback, particularly from users of Loom (sharing, comments, analytics) and Descript (editing).
- **Why I expect it:** Video messaging usually implies viewer analytics, comments, reactions and workspace sharing; the doc only lists link sharing and download.
- **Does it apply to you?** Yes. No viewer analytics, team workspace or integrations (CRM, Slack, help-center) are mentioned.
- **Do before launch:** Replace the line with a specific promise (e.g. "From rough recording, deck or URL to a finished demo in minutes"), or add the missing sharing features to the list if they exist.

### 8. "How long does rendering take, and does the script rewrite change what I meant?"
- **How likely:** Possible. "In minutes" with avatars and AI voice will be tested; people who explain technical products worry about the AI rewriting facts.
- **Why I expect it:** An AI rewrite of a product walkthrough can invent or drop details.
- **Does it apply to you?** Partly. Script editing exists (tone, swap lines, full rewrite), but render times and accuracy are not stated.
- **Prepared answer:** "You see and edit the script before anything is rendered: swap lines, change tone, or keep your own words. A typical [N]-minute video renders in about [M] minutes; avatar videos take longer." (Fill in real numbers.)

## Also likely to come up
- "Chrome only? What about Safari, Firefox, Arc, or a desktop app for macOS/Windows?" And how a Chrome extension captures "the entire desktop".
- "Which languages? Can it translate and dub the video?" (rivals push localisation hard).
- "Can I export to MP4 in 4K / vertical for social, and do I own the output?"
- "Viewer analytics, CTA buttons, CRM (HubSpot/Salesforce) integration for sales?"
- "Can it produce a step-by-step written guide or interactive demo from the same recording?" (Scribe/Guidde/Arcade users).
- "Which AI models do you use for voice and avatar?" (quality and data questions).
- "Team plan, SSO, shared brand kit across a workspace?"
- "Does it work on long videos (30–60 min course lectures) or only short messages?"

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Before/after demo that shows a mumbled recording becoming a clean video | Everyone has felt the "five takes" pain; the contrast sells it in seconds | **Have:** "Without vs With" comparisons on the site; put one in the gallery first |
| "It recorded the demo by itself" | New and visual; it's the part people will share | **Partly:** the claim exists; prove it with an unedited real-time run |
| Fixing what you said without re-recording | Removes the biggest pain (retakes) | **Have:** transcribe → rewrite → re-voice, with line-level edits |
| Many inputs in one tool (recording, Zoom/Loom/MP4, deck, URL) | Saves stitching tools together | **Have** |
| Auto-zoom and cursor effects | Screen Studio–style polish without editing | **Have** |
| Brand kit for teams | Consistent output across a company | **Have** |
| Fair, clear pricing and a usable free tier | Lowers the bar to try | **Unknown:** not in launch material |
| Honest maker who explains limits | Builds trust on a crowded category | **Missing:** no limitations stated; add them |

## Launch route
- **How products like this usually spread:** AI screen-recording and demo tools mostly spread through short before/after clips on X and LinkedIn, Product Hunt launches (where this category regularly does well among founders and marketers), YouTube/creator reviews, and word of mouth among founders, PMMs and support leads. Hacker News is lukewarm to hostile on closed-source AI video SaaS, avatars and "only tool you'll need" claims. Sales and L&D buyers are reached through LinkedIn and demos, not launch sites.
- **Recommended order for this product, and why:**
  1. **Before launch (1–2 weeks):** Fix the top three gaps (data/avatar policy, comparison line + proven agent demo, prices). Post 2–3 short agent clips on X and LinkedIn from the founders' accounts ("I typed one sentence and it recorded this demo"), and line up 10–20 existing users and creators to try it and leave honest comments on launch day.
  2. **Product Hunt (launch day, 12:01 a.m. PT, Tue–Thu):** It is your best-fit audience (founders, makers, marketers who record demos), and the doc already plans it. Lead with the agent, not the feature list.
  3. **X and LinkedIn the same day:** a 30–45 second before/after and an unedited agent run. LinkedIn matters more for sales, support and L&D buyers; tag no one who has not agreed to it.
  4. **Communities in the following 1–2 weeks, as value posts, not ads:** r/SaaS, r/startups, r/EntrepreneurRideAlong, indie maker communities, support/CS and PMM communities (e.g. Slack groups), and creator communities for course makers. Lead with a how-to ("How we make product demos without retakes") and follow each group's self-promotion rules.
  5. **Creator outreach (week 2+):** YouTube/TikTok creators who review AI tools; give them free Ultra access and let them test the agent on their own sites.
  6. **Hacker News: optional and last, only as a Show HN focused on the agent mechanism** (how the browser agent decides what to click, how it handles timing), once there is a technical write-up and data handling is documented. Skip if you can't answer deep questions about models and data.
- **First post: title options**
  - Product Hunt name: **Reelnote**. Tagline options (≤60 characters):
    - "Turn a URL into a finished product demo video" (leads with the differentiator)
    - "Agentic screen recording: describe it, Reelnote records it"
    - "Rough recording in, polished demo video out" (safer, broader; weaker on difference)
  - X/LinkedIn post: "I typed one sentence. Reelnote opened our app, clicked through the flow and made this video. No recording, no retakes." + unedited clip.
  - Show HN (if used): "Show HN: Reelnote – a browser agent that records product demos from plain-English instructions".
- **What the first comment should say** (Marcus, short, in this order):
  1. The founding pain in one or two sentences (you explain well live, but recordings take many takes).
  2. What's new versus tools people already know, in one line: you don't have to record at all. Describe the flow and the agent records it; or bring a recording, Zoom/Loom file or deck.
  3. A link to an unedited agent run on a real site.
  4. Honest limits: what the agent can't do yet, Chrome only, render times, languages.
  5. Data in plain words: where recordings and avatar data go, whether they train models, how to delete; avatar consent.
  6. Pricing in numbers, the free tier's limits, and the 20% offer.
  7. One specific question for the audience (e.g. "What flow would you want the agent to record first?") rather than a generic "feedback welcome".

## Pre-launch checklist
- [ ] Plain-language "Your data" section: what leaves the machine, which AI providers process it, retention, deletion, training use.
- [ ] Avatar consent and deletion: how you check that a face/voice belongs to the uploader; what happens with "input image" avatars of other people.
- [ ] Unedited, real-time agent run on a real, non-demo site (with a cookie banner and multi-step flow), linked in the first comment.
- [ ] "What it can't do yet" list (agent with logins/2FA/CAPTCHAs, platforms, languages, video length, render time).
- [ ] One-line difference from Clueso/Trupeer/Descript/Loom ready to post.
- [ ] Pro/Ultra prices, free-tier limits (watermark, minutes, avatar access) and the 20% offer in currency, in the listing and first comment.
- [ ] Replace or justify "The only video messaging tool you'll need"; verify "one-click recording across the entire desktop" from a Chrome extension.
- [ ] Clarify whether the "enhanced voiceover" is the user's own voice, a clone or a stock AI voice.
- [ ] Explain the Chrome extension's permissions and that the agent stays within a tab.
- [ ] Credit any open-source project or model this builds on (e.g. a browser-agent framework or voice/avatar model), if any.
- [ ] Demo, links, sign-up, extension install, free trial and quickstart tested end to end on a clean machine and a fresh Chrome profile, including the PH discount code.
- [ ] Prepared answers for objections 1, 6 and 8 with real numbers filled in.
