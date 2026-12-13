# Launch review: Quillet

## In one paragraph
Quillet is a free, MIT-licensed desktop app (Mac, Windows, Linux) that records both sides of a call without a bot, transcribes it with whisper.cpp (or Apple SpeechAnalyzer), and writes summaries and answers questions with a local llama.cpp model, with nothing leaving the machine. It is for people who want Granola-style notes but will not send meeting audio to a cloud. **Short answer to your question: the market is real, the fit is good for a narrow and vocal group, and you are entering a crowded field.** The comparables show people asking for exactly this ("Meeting notes are one of the last parts of my workflow that still depend heavily on cloud tools"), and privacy is a hard blocker for cloud rivals on HN. But the same threads are full of people who already built or use a local meeting-notes stack (Meetily, Anarlog, Minutist, Kimiko, home-made Whisper + Ollama scripts). Your product gaps are mostly about proof and quality, not features: no evidence that local summaries are good enough, Whisper picked where commenters expect Parakeet, speaker separation that is only clearly explained on Mac, and a heavy first run (Electron, multi-GB models, an unsigned Windows installer). On Show HN, expect a sceptical, comparison-heavy thread: "why this and not X", "why Whisper", "are local summaries actually good", "Windows/Intel Mac?". The privacy stance, zero accounts and polish will get the praise.

## What I read
- Your project: `PRODUCT.md` (the only file; no code, so every product fact below comes from that doc, and anything it does not state is marked `[fill in: …]`).
- Comparable breakouts:
  - **Ghost Pepper**: local, MIT, macOS speech-to-text with meeting transcription; Show HN, 467 points. The closest match on positioning and audience.
  - **Fathom**: the bot-free AI meeting notes incumbent with MCP into Claude/ChatGPT. Its comment file also holds the r/LocalLLaMA thread "Anyone using a local AI meeting notes setup instead of Fathom?", which is the most direct evidence for your market.
  - **Littlebird**: a cloud "knows your work" assistant that records meetings; its HN thread is a referendum on cloud vs local-first.
  - **Voicebox**: a local-first open-source voice desktop app; shows how r/LocalLLaMA reacts to one-click installers, model downloads and Electron vs Tauri.
  - **Moonshine** and **Whistle (Cactus)**: local speech-to-text launches on HN; this is where the Whisper vs Parakeet arguments live.
  - Plus a corpus-wide search for Granola, meeting-notes and note-taker threads, Electron, Whisper hallucinations and diarization.
  - In all, `checklist` scanned 1,190 HN and Reddit replies, and I read roughly 250 comments in full.
- Data limits that matter here:
  - Every product in the dataset took off, so this shows how people react, not why launches fail.
  - There is no open-source local meeting-notes app among the 354 breakouts. Your direct rivals appear only as plugs inside threads, which itself says something about how hard it is to break out in this niche.
  - Fathom is a funded startup (YC, acquired by Superhuman in September 2026), not a solo comparable. Weight Ghost Pepper higher.

## The product itself

- **Who it is for, and what they do today:** people who take a lot of calls and want notes without a bot and without uploading audio. Today they do one of four things. (a) They pay for Granola, Fathom, Otter or Fireflies and live with the cloud. (b) They use a rival local app (Meetily, Anarlog, Minutist, Kimiko, A9 Voice, all named in one r/LocalLLaMA thread). (c) They glue Whisper + Ollama + markdown together themselves. (d) They type three bullets after the call.
- **Is the need real? Strong for the need, crowded for the supply.** These are my counts from the comments I read on the comparables.
  - **About 9 commenters say they want local or private meeting notes**, or that cloud is a deal-breaker. Examples: "Meeting notes are one of the last parts of my workflow that still depend heavily on cloud tools." ([Reddit, r/LocalLLaMA](https://www.reddit.com/comments/1wwnpxj/)); "soon as I saw that all data gets sent to the cloud, It was a blocker." ([HN, Littlebird](https://news.ycombinator.com/item?id=47496507)); "Now paying Granola $18/mo to upload my meeting audio to their servers. So I built my own thing. It's 7 MB. Everything runs locally." ([X, 501 likes](https://x.com/MatSilverstein/status/2035032792854409601)).
  - **Several dozen Fathom users on Product Hunt describe a daily meeting-notes habit** (coaches, sales teams, people with ADHD).
  - **About 7 say the opposite**: "who needs it", "I already do this" or "too many of these". Examples: "Overhyped: AI meeting note-takers. They generate a wall of text nobody reads." ([Reddit](https://www.reddit.com/comments/1tkailk/_/on774tv/)); "right? every on-device demo somehow ends up being a meeting notes app" ([Reddit](https://www.reddit.com/comments/1wbn7f4/_/p8sazi6/)); "The actual transcription and summarization is easy." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdwhxzg/)).
  - **Inference:** the job is proven and paid for. The privacy segment is real and loud on HN and r/LocalLLaMA. The risk is not "nobody wants this" but "I already have three of these".
- **Already out there:**
  - **Granola**, which you name as your target. You are ahead on privacy, price (free) and no account. You are behind on summary quality from frontier models `[check: your own side-by-side]`, sharing notes with others, and mobile and team use (general knowledge about Granola, not in the data). In the data, Granola is "great for personal notes" ([Reddit](https://www.reddit.com/comments/1va7qr2/)).
  - **Fathom**: generous free tier, bot-free since 3.0, MCP into Claude/ChatGPT, cross-meeting "Ask Fathom", templates, CRM/Asana integrations, org-wide search and video replays. You match it on bot-free and MCP and beat it on privacy. You are behind on cross-meeting Q&A `[check: does Quillet's chat span meetings, or only one?]`, templates, integrations and team search.
  - **Meetily (the "ActuallyFree" fork), Anarlog, Minutist, Kimiko, A9 Voice, Meet2Notes**: local and free or open-source rivals plugged in the threads.
    - Meetily already uses Parakeet live, Whisper after the call, Pyannote/Nemotron diarization, mic/system de-duplication and silence filtering ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/peii7cc/)).
    - Anarlog is MIT, bot-free and local ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdtlxsh/)).
    - Your stated edge over them is calendar integration, MCP, no account and polish. Commenters will test the polish claim directly.
  - **DIY**: "Whisper large v3 for the transcript, a local model for the summary, and keep everything as plain markdown in one folder." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdmr7aq/)). You win on setup effort. You lose on "my files are plain markdown in my folder", unless you offer that too.
  - **Do-nothing options** (general knowledge, not in the data): the call app's built-in transcript and summary (Zoom, Meet, Teams), Apple's built-in call recording and transcription, or typing three bullets after the call.
- **What got comparables picked up:**
  - **Ghost Pepper**: "data never leaves your computer, MIT open source, with PRs invited", plus the maker showing how he uses it daily (case file). You **have** the first two. You **partly** have the third: the doc shows no personal story of your own use.
  - **Fathom 3.0**: two hooks in the title ("bot-free", "in ChatGPT & Claude") and a long free tier. You **have** both hooks (bot-free, MCP) and free.
  - **Littlebird**: answered privacy doubts before anyone asked and gave users one concrete thing to try. You **have** the privacy answer built in. You are **missing** the one concrete first task, such as "record your next 1:1, then ask it what you promised".
  - **Voicebox**: "no conda, one executable, models download themselves". You **have** this (auto model setup, no keys). Voicebox's model-download failures ([Reddit](https://www.reddit.com/comments/1qq401x/_/o2dvpzw/)) are the warning.
- **What would stop a willing user:**
  - Hardware: Apple Silicon only on Mac (Intel Macs excluded), x64 only on Windows/Linux, 8 GB minimum. The best model is about 14 GB (64 GB Mac) or about 63 GB (96 GB+), and notes wait until the notes model has downloaded.
  - The Windows installer is unsigned, so SmartScreen shows "Windows protected your PC".
  - Linux may need FUSE 2, and GNOME needs AppIndicator for the tray icon.
  - Trust: the company footer says Y Combinator-backed, but the product is free and the business model is not stated.
  - Calendar and speaker names from call apps are Mac only.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No proof that local summaries match Granola. The core thesis ("you don't need a frontier model") has no example, model name or comparison | `PRODUCT.md` "Claims" names no model and gives no sample. The Littlebird founder: "the local LLMs are dumb". r/LocalLLaMA: small models summarising an hour in one go "feel worse than Fathom". See objection 3 | Blocks adoption: it is the reason to switch | Publish one real meeting (or a public recording) with the Quillet summary per hardware tier next to the Granola summary. Name the models. Make sure long meetings are summarised in chunks `[fill in: does it chunk?]`. 2–4 days |
| ★ Transcription engine and accuracy: Whisper is what commenters call outdated, and its silence hallucinations are well known | Feature 2 (whisper.cpp). Ghost Pepper and Moonshine threads: "Parakeet is significantly more accurate and faster than Whisper". r/LocalLLaMA meeting thread on silence hallucinations. See objection 2 | Hurts: wrong lines in notes are the day-one bug people will post | Add voice-activity filtering (drop silent chunks before decoding) if it is not there `[fill in: is VAD on?]`. Offer Parakeet as an option, or state why Whisper. 1–2 weeks |
| ★ Who-said-what off Mac: speaker names from call apps are Mac only, and the doc does not say how speakers are split elsewhere | Feature 11 and "Known limitations". r/LocalLLaMA: "diarization is the weak link"; "without a headset we got every remote sentence twice". See objection 5 | Hurts: action items get assigned to the wrong person | At least label "me vs them" from the separate mic and system tracks on every OS `[fill in: do you record them as two tracks?]`. Document how echo reduction (feature 7) handles speakers without headphones. About 1 week |
| Heavy, rough first run: Intel Macs excluded, unsigned Windows `.exe`, multi-GB downloads, notes unavailable until the notes model arrives | "Getting started" and "Known limitations". Voicebox: "models cannot be downloaded. It just throws errors." See objection 4 | Blocks adoption for part of the audience | Sign the Windows installer. Show download sizes and expected time before setup starts. Resume failed downloads. Test on clean machines on all three OSes. Signing takes days to weeks (certificate); the rest about 3 days |
| Notes stay inside the app: no plain-markdown folder, templates or sharing | Features 14 (copy/export) and 12 (MCP read-only). Fathom users praise templates ("SPICED+MEDDPICC") and searching a year of meetings. DIY users keep "plain markdown in one folder" | Hurts retention for Obsidian and DIY users | Optional "mirror notes as .md to a folder", plus 2–3 summary templates. 3–5 days |
| Language support not stated | Not in `PRODUCT.md`. Ghost Pepper user: Chinese speech came out "as translated output". Fathom praised for "multi-language capabilities" | Cosmetic to hurts, depending on the user | State the supported languages and test one non-English meeting `[fill in: languages]`. 1 day |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first

In backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest. Weigh the list that way.

### 1. "How is this different from Meetily / Anarlog / Hyprnote / my Whisper + Ollama script? This is the tenth one of these."
- **How likely:** Very likely. Ghost Pepper's thread was led by it (top reply, 15 replies); the r/LocalLLaMA meeting thread listed 6+ rivals; your exposure is direct.
- **Seen on comparables:** 5 of 6 drew "why not X". Ghost Pepper: "This thread is a support group for people who have each independently built the same macOS speech-to-text app." ([HN](https://news.ycombinator.com/item?id=47667921)). Fathom's r/LocalLLaMA thread: "it captures device audio without a bot, and you can keep transcription, summaries, and storage local with on-device or local models. it’s MIT-licensed" ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdtlxsh/)), a rival's plug.
- **Does it apply to you?** Yes. `PRODUCT.md` positions Quillet against "other open-source note-takers" on calendar, MCP, no account and polish. None of those is visible in a screenshot or measurable.
- **Do before launch:** Add a short comparison table to the README and site against Meetily, Anarlog and Granola. Include only facts you have checked about each: bot-free, account, OS, diarization, MCP, calendar, licence. Lead the Show HN text with the one thing nobody else does `[fill in: the one thing]`.
- **Prepared answer:** "Fair, there are several. I tried [fill in: which ones] and stopped because [fill in: concrete reason]. Quillet's bet is a no-account app that feels finished on all three OSes, with calendar context and a read-only MCP server so you can still use Claude on your notes when you choose to. If Meetily works for you, keep using it."

### 2. "Why Whisper? Parakeet is faster and more accurate, and Whisper hallucinates on silence."
- **How likely:** Very likely. It was drawn on Ghost Pepper, Moonshine and Whistle, and in the r/LocalLLaMA meeting thread; you use whisper.cpp.
- **Seen on comparables:** 4 of 6. Ghost Pepper: "Parakeet is significantly more accurate and faster than Whisper" ([HN](https://news.ycombinator.com/item?id=47666292)). Moonshine: "Does your evaluation account for Whisper's notorious hallucination loops during silences (the classic 'Thank you for watching!')" ([HN](https://news.ycombinator.com/item?id=47146766)). In the meeting thread: "the silence hallucinations were the weirdest part. dropping the silent chunks before decoding fixed most of it for us" ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pds46ko/)).
- **Does it apply to you?** Yes. "How it works" lists whisper.cpp, or Apple SpeechAnalyzer on supported Macs. The Whisper model size and any silence filtering are not stated.
- **Do before launch:** Confirm that silence or VAD filtering is on, and say so in the docs. Decide whether to offer Parakeet. If not, write one honest line on why (for example languages; Whisper "is still old reliable" for one HN user).
- **Prepared answer:** "Quillet uses whisper.cpp [fill in: model size] on Windows/Linux and Apple's on-device SpeechAnalyzer on supported Macs. Silence is [fill in: handled how]. Parakeet is [fill in: planned / not planned, and why]."

### 3. "Local 8B models write mediocre summaries. Show me it next to Granola."
- **How likely:** Likely. Drawn on Littlebird (by the founder himself), in the r/LocalLLaMA meeting thread, and in Fathom PH comments about weak AI. Your headline claim invites it, and no sample is shown.
- **Seen on comparables:** 3 of 6. Littlebird's founder: "And the local LLMs are dumb." ([HN](https://news.ycombinator.com/item?id=47494955)). r/LocalLLaMA: "Asking a small model to summarise an hour-long transcript in one go is where local setups usually feel worse than Fathom." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdmuisx/)).
- **Does it apply to you?** Yes. "You don't need a frontier model" is a launch claim, but the doc names no model and shows only a screenshot of one meeting. 8 GB machines get the smaller notes model `[fill in: which]`.
- **Do before launch:** Publish a side-by-side on one public recording: the Quillet summary on an 8 GB laptop, on a 64 GB Mac, and the Granola (or Claude) summary. Name the models. If summaries of long meetings are not chunked, fix that first.
- **Prepared answer:** "Here is the same 45-minute call summarised on [fill in: machines] next to [fill in: rival]: [link]. On small machines it is [fill in: honest verdict]. If you want a frontier model, the MCP server lets Claude read your notes, and only then does anything leave your machine."

### 4. "Intel Mac? ARM Windows? Calendar on Windows? Also, the Windows installer is unsigned."
- **How likely:** Very likely. platform_support is the largest bucket, at 15% of replies, drawn on 6 of 6 comparables. You exclude Intel Macs and ARM, and calendar and speaker names are Mac only.
- **Seen on comparables:** 6 of 6. Ghost Pepper: "always mac. when windows? why can you just make things multios" ([HN](https://news.ycombinator.com/item?id=47667704)). Fathom: "Like the concept but the desktop app appears to only be available for macos. Is there any plan to add support for linux at some stage?" ([Product Hunt](https://www.producthunt.com/products/fathom/launches/fathom-3-0)).
- **Does it apply to you?** Partly. You ship all three OSes, which is a real edge. But "Getting started" requires Apple Silicon and macOS 14.4+, x64 only, and 8 GB. "Known limitations" lists calendar and speaker names as Mac only and the Windows installer as unsigned.
- **Do before launch:** Sign the Windows build if you can. Put a plain requirements table at the top of the README, including the download sizes.
- **Prepared answer:** "Mac (Apple Silicon, 14.4+), Windows 10 2004+ x64 and Ubuntu 22.04+ x64 all work today. Calendar and speaker names are Mac only for now because [fill in: reason]. Intel Mac and ARM are [fill in: plans]. The Windows installer is unsigned because [fill in]; the build is reproducible from source in the repo."

### 5. "Who said what? Without headphones I get every remote sentence twice."
- **How likely:** Likely. It was the most technical theme of the r/LocalLLaMA meeting thread, and of the "vibe-coded notetaker" thread. You are exposed off Mac.
- **Seen on comparables:** Fathom's r/LocalLLaMA thread (several replies): "Honest caveat: diarization is the weak link." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdm6g57/)); "without a headset we got every remote sentence twice." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pemi3r7/)).
- **Does it apply to you?** Partly. You have echo detection/reduction (feature 7) and speaker attribution in the UI (feature 2). Speaker names come from call apps on Mac only. How speakers are separated on Windows/Linux is not stated.
- **Do before launch:** Test a laptop-speaker call (no headset) on each OS and fix any duplicated lines. Document how attribution works.
- **Prepared answer:** "Quillet records your mic and the call audio [fill in: as separate tracks?], so it always knows which lines are yours. Echo reduction removes [fill in]. On Mac it reads speaker names from [fill in: supported call apps]; elsewhere it labels [fill in]."

### 6. "Electron plus a 63 GB model, for meeting notes? Someone did this in 7 MB."
- **How likely:** Possible. Drawn on Voicebox (praised for avoiding Electron) and in a widely liked X post. Your app is Electron and the best model is up to about 63 GB.
- **Seen on comparables:** Voicebox: "Love the Tauri/Rust approach - avoiding Electron bloat is huge for performance." ([Reddit](https://www.reddit.com/comments/1qq401x/_/o2f1f8l/)). Corpus: "So I built my own thing. It's 7 MB. Everything runs locally." ([X](https://x.com/MatSilverstein/status/2035032792854409601)).
- **Does it apply to you?** Yes. "App shell: Electron"; model sizes are in "Claims and numbers".
- **Do before launch:** State the app size and idle memory `[fill in]`. Make clear that the 63 GB model is opt-in for big machines and that 8 GB machines get a small one.
- **Prepared answer:** "Electron so one codebase ships on Mac, Windows and Linux. The app itself is [fill in] MB. Models are sized to your hardware; the big one only downloads on 96 GB+ machines and you can [fill in: decline it?]."

### 7. "Northpane Labs is YC-backed and this is free. What's the catch, and will it stay free?"
- **How likely:** Possible. who_is_behind showed up on Fathom (6% of replies) and Littlebird; the YC footer will be noticed.
- **Seen on comparables:** 2 of 6. Littlebird answered with compliance claims: "We are SOC2, GDPR, and CCPA compliant btw." ([HN](https://news.ycombinator.com/item?id=47495289)). On Fathom's thread, a commenter opened with "Disclosure: I'm one of the founders of [Kimiko.app]" ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pf0xrng/)), the disclosure norm readers expect.
- **Does it apply to you?** Yes. "Makers" says one developer built it in their free time, under a YC-backed company's org, with no funding stated for Quillet.
- **Do before launch:** One sentence in the README and the first comment: who Dana is, how Quillet relates to Northpane Labs, and what keeps it free.
- **Prepared answer:** "I'm Dana; I built this on my own time. It's published under Northpane Labs because [fill in]. It's MIT, so even if we stopped, the code is yours. No paid tier is planned [fill in: true?]."

## Also likely to come up
1. "Overhyped: AI meeting notes are a wall of text nobody reads." The premise, drawn in Fathom's threads; answer with the next-steps-by-person view.
2. "How does the hardware auto-sizing decide which model I get, and which model is it?" The mechanism; the doc says "based on what your hardware can handle" and nothing more.
3. "Why llama.cpp and not Ollama/LM Studio? Can I point it at the model I already run?" Why this component, plus a bring-your-own-model wish (Ghost Pepper: "I hope there will be a way to plug in other models").
4. Wishes, named: a Markdown/Obsidian folder export, summary templates (sales/1:1/interview), and a mobile or in-person recorder.
5. "Is Ask-what-you-missed per meeting only, or can I ask across all my meetings like Ask Fathom?" `[check: scope]`.
6. "Setup downloaded the model and then failed / my 8 GB laptop was told it's too slow." Day-one breakage, the Voicebox and first-run pattern.
7. "It transcribed my non-English call as English." A wrong result someone will post (Ghost Pepper drew the Chinese-to-English case).
8. "What about consent laws? Recording people without a bot means they don't know." Group 7 (trust). Not drawn in the data, but your site already reminds users, so link that.
9. "MCP into Claude means it isn't private anymore." Your own doc concedes this; say "off by default, read-only, your choice" first.
10. "Apple already records and transcribes calls / Zoom has summaries built in." The do-nothing alternative (general knowledge, not in the data).
11. "Another 'Granola but open source' post; how long until it's abandoned?" The post and maker group (hype fatigue: "every on-device demo somehow ends up being a meeting notes app").
12. "What does 'auto-end recordings' do if the meeting runs long, and can I undo it?" What happens when something goes wrong.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and "trying it tonight" | Present on all six comparables, strongest on Product Hunt | Yes |
| Local and private; data never leaves | Ghost Pepper's whole case ("data never leaves your computer"); Littlebird's HN users asking for exactly this: "Until there's a credible local-first path, the TAM is going to stay small." ([HN](https://news.ycombinator.com/item?id=47499478)) | Yes |
| Free and open source, no subscription | Fathom thread: "It does what Fathom, Otter, and Fireflies charge $15–$30/seat/month for." ([Reddit](https://www.reddit.com/comments/1tfr8s0/)) | Yes (MIT, no paid tier) |
| No conda or Python fiddling; models set themselves up | Voicebox: "finally something that doesn't require me to mess around with conda environments for 3 hours just to clone my voice lmao" ([Reddit](https://www.reddit.com/comments/1qq401x/_/o2ds0ex/)) | Yes (auto model setup, no keys or account) |
| Bot-free capture | Fathom 3.0's headline hook; "Capture system or meeting audio without needing a visible bot to join" asked for on r/vibecoding ([Reddit](https://www.reddit.com/comments/1vi6u25/)) | Yes |
| Notes usable in Claude/ChatGPT | Fathom PH: "The fact that I can now pull every meeting I've ever had into Claude or ChatGPT and instantly execute on whatever I discussed in that meeting" ([Product Hunt](https://www.producthunt.com/products/fathom/launches/fathom-3-0)) | Yes (local MCP, read-only) |
| Staying present in the conversation | Fathom PH: "Taking notes on client calls was always a struggle." ([Product Hunt](https://www.producthunt.com/products/fathom/launches/fathom-3-0)) | Yes |
| Ships on Windows and Linux, not just Mac | Inferred from your product: the most-asked question on all six comparables, and you already answer it | Yes |
| Polish and snappy UI | Inferred from your product (the maker's stated focus); it only lands if the demo video shows it | Partly |
| Defenders' answer to objection 1: "it's the one that just works, with no account" | Inferred from your product; the counterpart to "support group" comments | Partly |

## Launch route
- **How the closest comparables spread:**
  - Ghost Pepper: Show HN → caught fire on HN the same day, maker-ignited. "Show HN: Ghost Pepper – Local hold-to-talk speech-to-text for macOS", 467 points, 200 comments ([HN](https://news.ycombinator.com/item?id=47666024)); 3,241 GitHub stars.
  - Moonshine: Show HN → HN, same day, maker-ignited ("Show HN: Moonshine Open-Weights STT models – higher accuracy than WhisperLargev3").
  - Littlebird: Show HN (47 points) → Product Hunt three days later via a top hunter, #1 of the day.
  - Fathom 3.0: Product Hunt, #1 of the day, featured by the platform.
  - Voicebox: X → r/LocalLLaMA (111 points) → influencer reposts.
- **Recommended order:**
  1. Show HN first, as you planned. It matches your closest comparable and the privacy-minded audience.
  2. Within a week, answer the r/LocalLLaMA demand directly with your own post (one post, with disclosure). That community has already asked for this.
  3. Product Hunt only if you can get a known hunter or already have an audience there. On PH you will be compared with Granola and Fathom by buyers who want templates and sharing.
  4. If you already have an audience on X, a 30-second demo clip (record → notes → ask) can go out the same day.
- **First post:** model it on Ghost Pepper's plain, concrete title. Options:
  - "Show HN: Quillet – Private meeting notes that run entirely on your computer (Mac/Win/Linux)"
  - "Show HN: Quillet – Open-source, bot-free Granola alternative with local models"
- **First comment** (write it yourself, not with an LLM):
  - who you are and how Quillet relates to Northpane Labs;
  - why you built it rather than using Meetily or Granola;
  - the exact models and their sizes;
  - what leaves the machine (only Hugging Face, Apple assets and GitHub update checks);
  - the side-by-side summary link;
  - the known limits (Intel Mac, unsigned Windows build).

Follow-ups I can do: draft the Show HN post and first comment, or go deeper on any objection.

## Pre-launch checklist
- ★ Publish a side-by-side summary comparison (Quillet on small and large hardware vs Granola or Claude) on one public recording, and name the models (objection 3).
- ★ Confirm silence/VAD filtering so Whisper does not invent lines. Decide on Parakeet and write the one-line reason (objection 2).
- ★ Test who-said-what on a no-headset call on Windows and Linux, and document how speaker attribution works off Mac (objection 5).
- Sign the Windows installer, or explain clearly why it is unsigned. Add a requirements and download-size table at the top of the README.
- Test the demo, links, DMG/EXE/AppImage and first-run model download end to end on clean machines on all three OSes. Include a slow connection, and make sure interrupted downloads resume.
- Add a comparison table against Meetily, Anarlog and Granola, with verified facts only (objection 1).
- Disclose who is behind it and how it stays free, in the README and the first comment (objection 7).
- Give users one concrete first task in the README and onboarding, for example "record your next 1:1, then ask what you promised".
- State the supported languages `[fill in]`.
- Credit the projects it builds on (whisper.cpp, llama.cpp, the model authors) prominently in the README `[check: already there?]`.
- Check that "Quillet" is not already a well-known product, package or trademark `[check: name search]`.
- Write the Show HN text and your replies yourself, and post once per community.
