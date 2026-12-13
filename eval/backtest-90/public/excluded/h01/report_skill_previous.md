# Launch review

**Product:** Quillet, private AI meeting notes that run entirely on your own computer (free, MIT)

## In one paragraph
Quillet is a bot-free desktop meeting recorder for Mac, Windows and Linux. It transcribes with whisper.cpp (or Apple SpeechAnalyzer), summarises and answers questions with a local llama.cpp model, needs no account, and has a read-only local MCP server so Claude or ChatGPT can read your notes. It is aimed at people who avoided Granola-style tools over privacy or cost. **Short answer to your question: yes, there is a real market, and your fit with the privacy-first, technical crowd you are launching to is good. But the shelf is crowded, and the product's weak spots sit exactly where that crowd will test it.** What will land: "local, free, no bot, no account" in one polished app, the Granola comparison, and MCP. What will get attacked first, on HN: (1) "how is this different from Meetily / the five other local note-takers in this thread?"; (2) whether it runs on *their* machine, since key features are Mac-only, Intel Macs are excluded, the Windows build is unsigned, and downloads run up to ~63 GB; (3) why Whisper and not Parakeet, and Whisper's habit of inventing text during silence; (4) whether a local model's summary is really good enough to replace Granola; (5) who-said-what on Windows and Linux. Expect HN's usual mood: sceptical and technical, with warm privacy praise underneath.

## Is there a market, and how good is the fit?
**Demand is real. This is data, not inference:**
- In r/LocalLLaMA, a user asked for exactly this product: *"Anyone using a local AI meeting notes setup instead of Fathom?"* ([Reddit](https://www.reddit.com/comments/1wwnpxj/), 20 replies). The post says meeting notes are "one of the last parts of my workflow that still depend heavily on cloud tools."
- A r/vibecoding post lists the wanted spec almost line for line as Quillet's feature list: capture without a visible bot, work across Zoom/Meet/Teams "or heck any app playing audio", local STT, searchable transcripts, clean pricing or self-hosted ([Reddit](https://www.reddit.com/comments/1vi6u25/)).
- On X, a post about Meetily, a local open-source note-taker, drew 1,032 likes: "Zero cloud. Zero API calls to a company you don't trust with your audio." ([X](https://x.com/itsharmanjot/status/2072948323380822152)). Another post opened with "Now paying Granola $18/mo to upload my meeting audio to their servers. So I built my own thing." (501 likes, [X](https://x.com/MatSilverstein/status/2035032792854409601)).
- The cloud category is large. Fathom, the closest dataset entry, reports over 400K monthly active users and was acquired by Superhuman. Its 3.0 relaunch hit #1 on Product Hunt with "bot-free" and "in ChatGPT & Claude" as the two hooks. Those are the same two hooks you have, plus local and free.
- The privacy buyer exists and says so plainly. On Ghost Pepper's PH page: "Every meeting-notes tool I've tried sends audio or transcripts to a cloud I don't control, and for anything under NDA that's a hard no." ([PH](https://www.producthunt.com/products/ghost-pepper/launches/ghost-pepper)). On Littlebird's Show HN, the top concern was wanting a local-first version ([HN](https://news.ycombinator.com/item?id=47494634)).

**Supply is crowded. Also data:** that same r/LocalLLaMA thread has, in about 17 replies, makers or users of Meetily (and a fork), Kimiko, minutist, A9 Voice, Anarlog (MIT, bot-free, local), AnythingLLM, OpenWhispr, Speakr, and three DIY "Whisper + Ollama" scripts. One commenter: "every on-device demo somehow ends up being a meeting notes app" ([Reddit](https://www.reddit.com/comments/1wbn7f4/_/p8sazi6/)). Ghost Pepper, the closest breakout, drew 467 HN points, yet its top reply was "This thread is a support group for people who have each independently built the same macOS speech-to-text app." ([HN](https://news.ycombinator.com/item?id=47667921)).

**Fit, by segment (inference):**
- *Strong*: privacy-minded people on Apple Silicon Macs with 16 GB+ of memory who live in calls and already use Claude or ChatGPT. That is roughly the HN / r/LocalLLaMA reader, and also the NDA-bound consultant from the PH quote. You give them everything on the vibecoding wishlist, in one app, with polish.
- *Partial*: Windows and Linux users. The app runs there, but calendar, call-start prompts and speaker names are Mac-only, and Windows shows a SmartScreen warning. These are the platforms where the DIY crowd is loudest ("always mac. when windows?").
- *Weak*: teams. Everything is single-user and local, while Fathom's praise came from sales and CS teams using shared, cross-meeting insight. People who want frontier-quality summaries without copy-paste are also a weak fit; your answer for them is MCP.

**Data limits that matter here:** the dataset holds only products that broke out. It has no dedicated local meeting-notes app as its own entry (Meetily, Anarlog and the others appear only in comments), so we see the demand and the objections, not how a launch like yours fared. Comments run to December 2026.

## Biggest product gaps, and how to close them before launch
In order of how much they will cost you on launch day. Details and evidence are in the objections below.
1. **No clear "why this one" against the other local note-takers.** Close it with a comparison table (Meetily, Anarlog, Granola, DIY Whisper+Ollama) on the site and in the README, plus one sentence in the Show HN post. Your honest differentiators, from your doc: cross-platform builds, no account, read-only MCP, answers that cite the transcript, polish, and hardware-sized model setup.
2. **Speaker separation outside the Mac is undefined.** Your doc names speaker labels in the UI and Mac-only names from call apps, but says nothing about how Windows and Linux split "me" from "them" from other speakers. Close it: if mic and system audio are kept as separate tracks, label them "You" / "Others" on every platform and say so. If they are not, that is the cheapest high-value change you can make.
3. **Whisper with no stated silence handling, and no Parakeet option.** Close it: run voice-activity detection to skip silent chunks before decoding, and say so. Consider offering Parakeet as a transcription model for English.
4. **No proof the local summaries are good enough.** The doc never names the notes model. Close it: name the models per hardware tier, publish one real (anonymised) transcript-to-summary example per tier, and offer an optional bring-your-own-endpoint for summaries, off by default.
5. **Hardware wall and first-run weight.** Apple Silicon only, 8 GB minimum, a 14–63 GB "best model", an unsigned Windows installer, and Electron. Close it: put the download size per tier on the download page *before* the user clicks, make the big model opt-in or clearly labelled, and sign the Windows installer if at all possible before launch.
6. **No cross-meeting "ask".** Q&A is per meeting, with search across all of them. Fathom users singled out cross-meeting questions as the feature they valued. Close it, or say "per-meeting for now; use MCP for cross-meeting questions."
7. **Ambiguous ownership.** "Side project by one developer" sits next to "a YC-backed company is the maker." Close it with one honest paragraph on who builds it, why it is free, and what stays free.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, README, site or demo to inspect, so every claim about the product below comes from that doc and the actual builds are unverified.
- **Comparable breakouts:**
  - Ghost Pepper: local, MIT, macOS speech-to-text with meeting transcription, launched as a Show HN by one person. The closest match.
  - Fathom: bot-free meeting notes with MCP into ChatGPT/Claude. The category incumbent in the data, and its comment file holds the r/LocalLLaMA "local alternative to Fathom" thread.
  - Littlebird: a work-memory app that records meetings. Its HN thread was about cloud vs local-first.
  - TextGen: an open, no-telemetry desktop alternative to a popular local app, launched on Reddit.
  - Whistle (Cactus): on-device speech-to-text. Its readers pushed on Whisper and accuracy.
- About 1,170 HN and Reddit replies scanned by the checklist, plus roughly 200 comments read directly. That includes cross-dataset searches for Granola, Meetily, meeting notes, diarization, Electron, Whisper hallucination and consent.
- **Data limits:** two of the five comparables are not meeting tools, and Ghost Pepper is mainly dictation. Consent and recording law barely came up in the data, so it is listed below as possible, not likely.

## Likely objections, most likely first

### 1. "How is this different from Meetily / Anarlog / Kimiko / my Whisper + Ollama script? This is the tenth one this month."
- **Seen on comparables:** why-not-X drew 3+ comments on 4 of 5 comparables. Ghost Pepper's head of thread was entirely this. Ghost Pepper — "This thread is a support group for people who have each independently built the same macOS speech-to-text app." ([HN](https://news.ycombinator.com/item?id=47667921)). Fathom thread — "Ive been using https://github.com/TylerBuza/Meetily-ActuallyFree" ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/peii7cc/)). Fathom thread — "On debian test: I use record-call.sh for audio record." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdn24es/)).
- **Does it apply to you?** Yes. You position against Granola, but HN will compare you with the open-source ones. Your doc says you beat "other open-source note-takers" on calendar, MCP and no account, but calendar is Mac-only, so on Windows and Linux that edge shrinks to MCP and no account.
- **Do before launch:** add a short comparison table to the README and site (Granola, Meetily, Anarlog, DIY). Use only facts you have checked on their current versions: `[fill in: what each rival lacks, verified]`. In the first comment, name one thing you do that nobody else does.
- **Prepared answer:** "Fair, there are a lot of these, and I've tried [fill in: which]. Quillet's bet is one polished app on all three OSes: no account, no bot, a model sized to your hardware, answers that cite the transcript, and a read-only MCP server so Claude/ChatGPT can read your notes only when you turn it on. If Meetily or your script already works for you, keep it. This is for people who want it to just work."

### 2. "Mac only for the good stuff? No Intel Macs? Unsigned .exe? 63 GB?"
- **Seen on comparables:** platform support was the biggest bucket, 13.7% of replies on average, 3+ comments on all 5 comparables. Ghost Pepper — "always mac. when windows? why can you just make things multios" ([HN](https://news.ycombinator.com/item?id=47667704)). Littlebird — "Good tool. Any plans for Windows ? It's my main workstation." ([HN](https://news.ycombinator.com/item?id=47493173)).
- **Does it apply to you?** Partly. Shipping Windows and Linux is a real advantage over Ghost Pepper-style Mac apps. But your doc lists calendar, call-start notifications and speaker names as Mac-only, Apple Silicon and macOS 14.4+ as required, an unsigned Windows installer (SmartScreen), 8 GB minimum memory, and best models of ~14 GB and ~63 GB.
- **Do before launch:** sign the Windows installer, or put the SmartScreen step with a screenshot in the first lines of the Windows install docs. Add a "which model will I get?" table (memory → model → download size) to the download page. State Intel Mac status in one line, `[fill in: planned or not]`.
- **Prepared answer:** "Windows and Linux get recording, transcription, summaries, Q&A, search, MCP and backup. Calendar and speaker names from call apps are Mac-only for now, because [fill in: reason]. The Windows build isn't signed yet [fill in: when it will be]. The 63 GB model is only picked on 96 GB+ machines; smaller machines get [fill in: size]."

### 3. "Why Whisper in 2026? Parakeet is faster and more accurate, and Whisper makes things up in silence."
- **Seen on comparables:** on Ghost Pepper, Whistle and the Fathom local thread. Ghost Pepper — "Parakeet is significantly more accurate and faster than Whisper  if it supports your language." ([HN](https://news.ycombinator.com/item?id=47666292)). Ghost Pepper — "it does hallucinate quite a bit if there's noise, or just sometimes when the audio is perfectly clear." ([HN](https://news.ycombinator.com/item?id=47672072)). Fathom thread — "the silence hallucinations were the weirdest part. dropping the silent chunks before decoding fixed most of it for us" ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pds46ko/)).
- **Does it apply to you?** Yes. Your doc names whisper.cpp (Apple SpeechAnalyzer on supported Macs) and does not mention silence filtering, voice-activity detection or model choice.
- **Do before launch:** skip silent stretches before decoding, if you don't already, and say so in the docs. Name the Whisper variant per hardware tier. Decide whether to offer Parakeet for English, `[fill in]`. Test a meeting with long silences and check for phantom lines.
- **Prepared answer:** "whisper.cpp because it covers many languages and runs on all three OSes; on Macs that support it we use Apple's on-device SpeechAnalyzer. We [fill in: how silence is handled] to avoid the classic invented lines. Parakeet is [fill in: planned / not planned, and why]."

### 4. "Local-model summaries are worse than Granola's. Show me the output."
- **Seen on comparables:** Littlebird's thread fought over this, and Ghost Pepper and Fathom users asked about it. Littlebird (maker) — "the local LLMs are dumb. So basically, you would still need to trust the LLM providers." ([HN](https://news.ycombinator.com/item?id=47494955)). Littlebird (reply) — "dismissing the tech as "the local LLMs are dumb" seems shortsighted." ([HN](https://news.ycombinator.com/item?id=47495877)). Ghost Pepper — "how's the performance compared to cloud models right now?" ([PH](https://www.producthunt.com/products/ghost-pepper/launches/ghost-pepper)).
- **Does it apply to you?** Yes, and it is your core thesis ("you don't need a frontier model"). The doc does not name the notes model, and its only output shown is a README screenshot.
- **Do before launch:** name the model per tier. Publish two or three real, anonymised before/after examples, including a messy one with cross-talk. Consider an optional "use my own endpoint" for summaries, off by default (Littlebird commenters asked for exactly that). If you won't do it, say why.
- **Prepared answer:** "Here is an unedited summary from [fill in: model] on a [fill in: machine]: [link]. For action items and decisions it holds up; for [fill in: where it is weaker] a frontier model is better, and you can point Claude or ChatGPT at your notes over MCP, knowing that app sends what it reads to its own model."

### 5. "Who said what? Diarization is the hard part. Does it split speakers on Windows and Linux?"
- **Seen on comparables:** in the Fathom local thread, plus Fathom's own praise for speaker labels. Fathom thread — "Honest caveat: diarization is the weak link. Fine for 2–4 distinct voices, but cross-talk and overlapping speech still trip it up." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pdm6g57/)). Fathom thread — "without a headset we got every remote sentence twice." ([Reddit](https://www.reddit.com/comments/1wwnpxj/_/pemi3r7/)).
- **Does it apply to you?** Partly. You have echo detection/reduction, which answers the duplicate problem, and speaker labels in the UI. But names from call apps are Mac-only with Accessibility permission, and the doc does not say how speakers are separated on Windows or Linux, or in a call where everyone is in one room.
- **Do before launch:** `[fill in: does Quillet keep mic and system audio as separate tracks?]`. If yes, label "You" vs "Others" on every OS and document it. If no, that change gives "me vs everyone else" attribution almost for free, which is the most common failure that commenter named. Document what happens with 5+ remote speakers.
- **Prepared answer:** "On Mac with Accessibility on, names come from the call app. Elsewhere, [fill in: how speakers are separated]. Overlapping speech is still hard; echo reduction stops the remote side from appearing twice when you're not on a headset."

### 6. "A YC company's 'side project', free forever? What's the catch?"
- **Seen on comparables:** who-is-behind drew comments on Fathom and Littlebird. Littlebird's founders opened the HN thread with "AMA!" ([HN](https://news.ycombinator.com/item?id=47492696)). On TextGen the most-upvoted reply was about the maker himself: "Are you really that oobabooga?" (157 pts, [Reddit](https://www.reddit.com/comments/1tbyyee/_/olk6vf0/)).
- **Does it apply to you?** Yes. Your doc says one developer built it in their free time, but the repo, README and site credit Northpane Labs, whose footer says it is YC-backed, and no funding for Quillet is stated. HN will connect those dots in minutes.
- **Do before launch:** put one paragraph on the site and in the README: who "Dana" is, the relationship to Northpane Labs, why it is free and MIT, and what happens if Northpane stops caring (it is MIT, so forks survive). Post the Show HN from Dana's own account.
- **Prepared answer:** "I built this on my own time; Northpane Labs [fill in: hosts it / employs me / owns it]. There's no paid tier and nothing to upsell: no account, no server. It's MIT, so if we ever stop, you can fork it."

### 7. "AI meeting notes are a wall of text nobody reads."
- **Seen on comparables:** the premise objection, on Fathom's threads. Fathom thread — "They generate a wall of text nobody reads. A human spending 90 seconds typing three bullet points after a call is worth more than a 2,000-word transcript" ([Reddit](https://www.reddit.com/comments/1tkailk/_/on774tv/)). The viral satire under Fathom — "Each produces slightly different meeting notes." ([X](https://x.com/anothercohen/status/2085078353371902389)).
- **Does it apply to you?** Partly. Your design answers it better than most: your own notes are merged with the transcript, next steps are grouped by person, and answers cite the transcript.
- **Do before launch:** make the hero screenshot a short merged note (the person's own bullets plus three action items by name), not a long transcript.
- **Prepared answer:** "Agreed that transcripts dumped into Slack are useless. Quillet starts from the notes you type during the call and adds only the plan and the next steps per person; the full transcript is there for when you need to check what was actually said."

### 8. "Electron, plus gigabytes of models, for meeting notes?"
- **Seen on comparables:** weight comes up wherever Electron does, and the DIY crowd brags about size. Granola-replacement post — "So I built my own thing. It's 7 MB. Everything runs locally." ([X](https://x.com/MatSilverstein/status/2035032792854409601)). OpenCode thread — "Claude Code is an... Electron app (for a TUI? WTH?)" ([HN](https://news.ycombinator.com/item?id=47465584)).
- **Does it apply to you?** Yes. Electron by design, and models of ~14 GB or ~63 GB on big machines.
- **Do before launch:** state idle RAM/CPU while recording, `[fill in: measured]`, and the download per tier.
- **Prepared answer:** "Electron so one codebase ships on Mac, Windows and Linux. While recording it uses [fill in]. The big download is the model, which is sized to your machine, and you can [fill in: choose a smaller one?]."

## Also likely to come up
1. "Why does this need an LLM at all? Whisper + grep over a folder of markdown is enough." Answer with citations and the merged notes. (Fathom thread: "Local full text search over that folder has quietly replaced every cloud notes tool for me.")
2. "Can I keep notes as plain markdown files in my Obsidian vault?" Wish. Your export is copy-based; data lives in the app folder, `[fill in: format]`.
3. "Cross-meeting questions, like 'what did Biff ask for across the last 12 calls'?" Wish. Fathom users valued this most; your Q&A is per meeting.
4. "Custom summary templates (sales, 1:1s, interviews)?" Wish. Fathom was praised for templates; none are mentioned in your doc.
5. "Does it handle non-English / mixed-language meetings?" Ghost Pepper drew a Chinese-output bug report; your doc names no languages.
6. "How does it pick the model for my hardware, and can I override it?" How it decides. Your doc says "what your hardware can handle" with no rule.
7. "What does 'auto-end recordings' key on? Will it cut me off mid-meeting?" How it decides.
8. "Is recording the other side legal where I live?" Your site reminds users to tell others; one calm line will do. Thin in the data, so this is possible, not likely.
9. "Does MCP leak my notes to OpenAI?" Answer from your doc: off by default, read-only, and the connected app may send content to its own model.
10. "In-person meetings / phone calls / mobile?" Wish. Your product records the computer's mic plus system audio only.
11. "Notes model still downloading, so I can't summarise my first meeting." Day-one disappointment; say plainly how long the notes model takes on an average connection, `[fill in]`.
12. "Linux: tray icon missing / AppImage won't open." Day-one breakage; your doc already lists FUSE 2 and AppIndicator, so put them first in the Linux docs.
13. "Who is Granola anyway? Granola is cloud and closed, so why are you comparing yourselves?" The post itself. Lead the title with what it is, not with the rival.
14. "Is the name searchable?" `[check: whether "Quillet" is already used by a known app, package or trademark]`.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Local and private, nothing leaves the machine | Ghost Pepper: "for anything under NDA that's a hard no" ([PH](https://www.producthunt.com/products/ghost-pepper/launches/ghost-pepper)) | Yes, no telemetry, no upload |
| A free, open alternative to a paid tool people resent | TextGen: "Finally, a private alternative to LM studio!! Thank you <3" (79 pts, [Reddit](https://www.reddit.com/comments/1tbyyee/_/olk8xsy/)); "Now paying Granola $18/mo…" ([X](https://x.com/MatSilverstein/status/2035032792854409601)) | Yes, free MIT vs Granola |
| No bot joins the call | Fathom 3.0 led with bot-free; a vibecoding post lists "without needing a visible bot to join" first ([Reddit](https://www.reddit.com/comments/1vi6u25/)) | Yes |
| Plain goodwill and people trying it tonight | HN/PH baseline; Ghost Pepper PH: "this is super refreshing" ([PH](https://www.producthunt.com/products/ghost-pepper/launches/ghost-pepper)) | Yes |
| Talks to Claude/ChatGPT via MCP | Fathom PH: "just being able to go direct into ChatGPT or Claude a lot easier via your MCP" ([PH](https://www.producthunt.com/products/fathom/launches/fathom-3-0)) | Yes, read-only, off by default |
| Runs on Windows and Linux too | The most repeated ask on Ghost Pepper and Littlebird ("Any plans for Windows ?") | Partly: core features yes, Mac-only extras |
| The defenders' answer to "local LLMs are dumb" | Littlebird: "I can run some pretty impressive models on my local Mac" ([HN](https://news.ycombinator.com/item?id=47495877)) | Yes, if your samples back it |
| Answers cite the transcript | Inferred from your product (Littlebird PH users asked for auditable sources) | Yes |
| No account, works offline | Inferred from your product | Yes |
| Polish: it feels like Granola, not a weekend script | Inferred from your product (Kimiko maker: "The hardest part was to get them together into a tool people can actually use") | Yes, if the demo shows it |

## Launch route
- **How the closest comparables spread:**
  - Ghost Pepper: Show HN → ignited on HN the same day, by the maker. "Show HN: Ghost Pepper – Local hold-to-talk speech-to-text for macOS", 467 points, 200 comments ([HN](https://news.ycombinator.com/item?id=47666024)), then Product Hunt a week later.
  - TextGen: ignited on r/LocalLLaMA with "Open-source alternative to LM Studio" in the title (655 pts, 223 replies, [Reddit](https://www.reddit.com/comments/1tbyyee/)). The maker was already known there.
  - Littlebird: Show HN (47 pts) → Product Hunt #1 three days later, hunted by Chris Messina, with privacy answered in the first comment.
  - Fathom: Product Hunt, featured by the platform, on a major-version relaunch.
- **Recommended order:**
  1. Show HN, as planned. This is where your buyer is; Ghost Pepper shows a solo, local, MIT app can catch fire there the same day.
  2. r/LocalLLaMA within a day or two. That community already ran a "local alternative to Fathom" thread, and it rewards "open alternative to X" titles. Post once there; disclose you are the maker.
  3. Product Hunt a week later, once the Windows/Linux rough edges from HN are fixed. If you can get a known hunter, Littlebird's route applies; otherwise expect a modest, warm PH day of questions and wishes.
  4. If Dana or Northpane already has an audience on X, post the demo video there on HN day. Otherwise skip X until someone else reposts it.
- **First post title options** (modelled on Ghost Pepper and TextGen):
  - "Show HN: Quillet – Local, bot-free meeting notes for Mac, Windows and Linux"
  - "Show HN: Quillet – Private meeting notes and transcripts that never leave your computer (MIT)"
  - Reddit: "Quillet: free, open-source, fully local alternative to Granola (Whisper + llama.cpp, no account, MCP)"
- **First comment:** who you are and the Northpane relationship; why you built it; the exact stack (whisper.cpp / SpeechAnalyzer, llama.cpp, which notes model per tier); what is Mac-only and why; download sizes; how silence and speakers are handled; what leaves the machine (model downloads, update checks, and MCP only if you turn it on); and the one thing you most want feedback on. Write it yourself; do not let it read AI-written.

## Pre-launch checklist
- [ ] Comparison table vs Meetily, Anarlog, Granola and DIY Whisper+Ollama, with verified facts only.
- [ ] Name the transcription and notes models per hardware tier; publish 2–3 unedited sample summaries, including a messy one.
- [ ] Silence/VAD handling before Whisper decoding; test a meeting with long pauses for invented lines.
- [ ] Decide on and document speaker separation on Windows/Linux ("You" vs "Others" at minimum).
- [ ] Download page: memory → model → GB table; make the 63 GB model clearly opt-in or labelled.
- [ ] Sign the Windows installer, or document the SmartScreen step with a screenshot at the top of the Windows docs.
- [ ] One paragraph on who builds Quillet, the Northpane/YC link, why it is free, and what stays free.
- [ ] Hero screenshot and demo: short merged notes with action items by person, not a wall of transcript.
- [ ] State whether cross-meeting Q&A exists; if not, say "use MCP" for now.
- [ ] Note export to plain markdown, or say where it is planned.
- [ ] State supported languages.
- [ ] One calm line on recording consent and the law, linked from the FAQ.
- [ ] Credit whisper.cpp, llama.cpp and the model authors prominently in the README.
- [ ] Test every build (DMG, EXE, AppImage on Ubuntu 22.04 and 24.04) on a clean machine; time the first-run downloads on an ordinary connection and publish the number.
- [ ] Check that the demo video, website links, GitHub Releases assets and the MCP helper command all work on launch day.
- [ ] Check whether the name "Quillet" is already taken by a known product.

Follow-ups I can do: draft the Show HN post and first comment, draft the r/LocalLLaMA post, or go deeper on any objection above.
