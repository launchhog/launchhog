# Launch review

**Product:** Quillet, private AI meeting notes that run entirely on your own computer, free and open source.

## In one paragraph

Quillet is a cross-platform (Mac, Windows, Linux) Electron app. It records both sides of a call without a bot, transcribes on-device (whisper.cpp or Apple SpeechAnalyzer), writes a summary with a local llama.cpp model, answers questions about a meeting with citations into the transcript, and exposes meetings read-only over a local MCP server. It is free and MIT-licensed, needs no account, and is pitched as a free, private, open-source Granola. **Yes, there is a real market**, but it is a specific one. It is not "everyone who uses Granola". It is the people who want Granola's bot-free workflow and cannot or will not send meeting audio to a cloud: consultants and lawyers under NDA, healthcare and therapy-adjacent work, people in regulated or EU companies, security-minded engineers, and people who object to paying a subscription for note-taking. The Hacker News crowd overlaps heavily with that group, so the fit for this launch is good. **What will land:** no bot, no account, no key, nothing leaves the machine, MIT licence, three operating systems, and MCP access for people who do want Claude or ChatGPT to see their notes. **What will get attacked first:**
- "Why this and not Hyprnote/Meetily/the other local note-takers?"
- "Small local models write worse summaries than Granola, so show me."
- The tens-of-gigabytes model download and the unknown time before you get your first summary.
- The unsigned Windows installer on an app that records all your audio.
- The mixed message of "one dev's free-time side project" next to "YC-backed company".
- Recording consent.

The product gaps that matter most are not features. They are **proof of summary quality**, **time and size before the first summary**, and **trust in the binary and its maintainer**. All three can be fixed before launch, mostly with work on docs, defaults and signing rather than new code.

## What I read

- **Your project:** `PRODUCT.md` (the only file in the project folder). It covers makers, features, architecture, data flows, requirements, first-run flow, pricing, launch claims, known limitations and launch assets. I did not see the code, README, website, demo video, or any real summaries the app produced. I could not run the app. Everything I say about quality and performance comes from the doc, not from testing.
- **Comparable products I know of, and the limits of that knowledge:** Granola (cloud, bot-free, paid tiers, Mac/Windows plus an iPhone app, templates and team sharing). Otter, Fireflies, Fathom, tl;dv and Read.ai (mostly bot-based cloud note-takers, several with generous free tiers). Note features built into the call apps: Zoom AI Companion, Google Meet "take notes with Gemini", Microsoft Teams Copilot. Apple's call recording and transcription in Notes. Open-source or local-first note-takers: Hyprnote (open source, local-first, YC-backed, Mac-first), Meetily (open source, local Whisper plus a local or remote LLM), and a long tail of whisper.cpp wrappers and self-hosted transcription tools (MacWhisper, Vibe, Scriberr and similar). I had no web access for this review. My knowledge of these products stops at my training data, and their features, prices and platform support may have changed. **Re-check your "compared with other open-source note-takers" claim against current Hyprnote and Meetily before you post it**, because some of them may now have calendar or MCP support. I also have no dataset of real comments. The objections below are informed expectations, not quotes.

## The product itself

- **Who it is for, and what they do today:** Knowledge workers on frequent video calls who want notes, action items and searchable recall without a bot or a cloud. Today they use one of four things. Granola or another cloud note-taker, accepting the privacy trade-off and the subscription. The note feature built into Zoom, Meet or Teams. A local Whisper transcriber plus pasting the text into ChatGPT or Claude. Or nothing: hand-written notes, because their employer or clients forbid cloud recording tools.
- **Is the need real?** **Strong for the privacy-first segment, Mixed for the general Granola user.**
  - The privacy need is real and persistent. Many organisations ban cloud AI note-takers, or bots get kicked from calls. People in sensitive roles avoid them entirely. There is also a steady backlash against bots joining calls uninvited. For these people, "nothing leaves the machine" is not a nice-to-have. It is the only way they can use the category at all. Cost is a second real driver: Granola-class tools are a recurring subscription for something many people see as a commodity.
  - The need is Mixed for mainstream Granola users. They are mostly paying for summary quality, polish, templates, sharing and mobile, not for privacy. Many will try Quillet, compare summaries side by side, and go back if the local model is noticeably weaker. Granola is also not the only incumbent. Built-in Zoom, Meet and Teams notes are "free" for many, which squeezes the "costs money" argument.
  - The space is crowded with open-source local alternatives. Being an alternative is not enough. Quillet wins only if it is clearly the most polished, the easiest to set up, and the best cross-platform option. The doc says polish is the maker's focus, which is the right bet.
- **Already out there:**
  - **Granola:** ahead on summary quality (frontier models), templates, sharing and team workspaces, an iPhone app for in-person meetings, integrations, and an established brand. Behind on privacy (cloud processing), price (paid tiers), account requirement, Linux support and openness.
  - **Hyprnote:** closest rival (open source, local-first, bot-free, YC-backed). Likely ahead on mindshare among HN/local-AI people and on a head start in iteration. Quillet may be ahead on Windows and Linux support and on MCP and calendar, but verify this. If Hyprnote has caught up, the "compared with other open-source note-takers" line will be corrected publicly in the thread.
  - **Meetily:** open source and local. Behind Quillet on polish (by your positioning) and possibly on platforms. Ahead on flexibility if it lets users point at Ollama or a remote LLM of their choice.
  - **Zoom, Meet and Teams built-in AI notes:** ahead on zero install and already being in the call. Behind on privacy (vendor cloud), on working only inside their own app, and on not working across platforms.
  - **Apple Notes call recording / Apple Intelligence:** ahead on zero install for Mac and iPhone users. Behind on Q&A over meetings, cross-platform support, folders, search depth and MCP.
  - **DIY (MacWhisper / whisper.cpp plus paste into an LLM):** ahead on control and on reusing models people already have. Behind on effort, live transcript, merging notes with the transcript, and search.
- **What gets products like this picked up:**
  - **Privacy that can be verified (open source, no telemetry, offline):** you **have** it. It is your strongest point, so make it auditable. Explain how to check it, for example by running the app with the network blocked.
  - **No bot / nobody else installs anything:** **have**.
  - **Summaries good enough to replace Granola:** **partly**. You claim it, but the doc shows no evidence and does not name the model.
  - **Fast, painless first run:** **partly**. There is no account or key, which is good. But the model download can reach 14–63 GB, the time to first summary is unstated, and Windows and Linux setup may refuse slow machines.
  - **Polish:** **have**, per the maker, though only the demo can prove it.
  - **Works where I work (my OS, my calendar, speaker names):** **partly**. You support three operating systems, but calendar and speaker names are Mac-only, and Intel Macs are excluded.
  - **Works with my existing local AI stack (Ollama, LM Studio, my own GGUFs):** **missing** as far as the doc says. This is a common ask from this audience.
  - **Trusted maintainer and a story for long-term maintenance:** **partly**. A company org and YC footer give credibility, but they clash with "free-time side project" and say nothing about who sustains the project.
- **What would stop a willing user:**
  - **Hardware:** Apple Silicon and macOS 14.4+ only on Mac (Intel Macs out), x64 only on Windows and Linux, at least 8 GB memory, and setup may stop on slow Windows or Linux machines.
  - **Download size and wait:** up to about 63 GB for the best model, and notes are unavailable until the notes model arrives. This is painful on metered or corporate networks and on laptops with little disk space.
  - **Install trust:** the unsigned Windows installer means clicking through the SmartScreen warning, for an app that asks to record all audio. Corporate machines often block unsigned executables outright. On Linux there is FUSE 2, and GNOME needs AppIndicator.
  - **Permissions on Mac:** Screen & System Audio Recording plus Accessibility is a scary set of permissions for an unknown app. The doc says Settings links to the right panes. You should also explain *why* each one is needed.
  - **Legal and consent:** users in all-party-consent jurisdictions must notify others, and a bot-free recorder makes forgetting easy.
  - **Not a factor:** price, account and API keys. These are all strengths.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Summary quality is asserted, not shown, and the model is not named (objection 2) | Thesis "you don't need a frontier model" is a launch claim. The doc names llama.cpp and an "open-weight LLM" but no model, quant or per-tier table. No samples or comparison. | Blocks adoption (the first thing evaluators will test, and the main reason Granola users would stay) | Publish the model per hardware tier with its licence. Post 2–3 real summaries from the same public recording (e.g. a public podcast or a public meeting recording) next to a frontier-model summary. Add a "regenerate with larger model" option. **Small–medium** (mostly docs and a demo). |
| ★ Heavy, opaque first run before notes work (objection 3) | Best model ~14 GB (64 GB Mac) to ~63 GB (96 GB+). Notes wait for the notes model. "Time to first result… not stated". Auto-picking the *largest* model the machine can run is the opposite of what bandwidth-constrained users want. | Blocks adoption for many (corporate networks, small SSDs, metered connections) and hurts first impressions on launch day | State the download size and expected time for each tier on the site and in onboarding. Show the size before downloading and let users cap or choose the model ("small and fast / balanced / best"). Make the big model opt-in rather than automatic. Optionally let users point Quillet at an existing GGUF, Ollama or LM Studio, or any OpenAI-compatible *local* endpoint. **Medium.** |
| ★ Trust in the binary and the maintainer (objections 4, 5) | Windows installer not code-signed. Auto-updates install from GitHub in the background. App has mic, system-audio and (Mac) Accessibility access. Maker story is split between "Dana's free-time side project" and "Northpane Labs, backed by YC". No business model or maintenance commitment stated. | Blocks adoption (Windows corporate users, security-minded users), and hurts the HN thread | Sign the Windows build (affordable signing services exist). State that the Mac build is signed and notarised if true. Publish checksums and how updates are verified, and offer an "updates: notify only" setting. Write one honest paragraph on the relationship with Northpane, why it is free, and what happens if Dana stops. **Small** (signing setup plus copy). |
| Platform parity: calendar and speaker names Mac-only, Windows/Linux attribution unclear (objection 6) | Features 9–11 Mac-only "for now". Speaker attribution on Windows and Linux is not described. Possibly only "you vs. them" from mic/system channels. | Hurts (Windows is a big share of meeting users, and the launch pitches cross-platform) | Say exactly what Windows and Linux get for speaker labels today (e.g. "Me / Others", rename speakers manually). Add an ICS-URL or Google/Microsoft calendar option that works everywhere. Publish a short parity table. **Small** for docs, **medium** for an ICS calendar. |
| Data-at-rest and retention controls for a privacy-first tool (objection 9) | Recordings "are saved" in a plain app data folder. No mention of encryption, auto-deleting audio after transcription, or per-meeting retention. Backups are plain ZIPs. | Hurts (the privacy audience will ask, and it is the core promise) | Add settings to keep or delete audio after transcription and to auto-delete after N days. Document that data relies on OS disk encryption (FileVault/BitLocker/LUKS) or add optional encryption. Encrypt backups with a password option. **Small–medium.** |
| Missing workflow pieces Granola users rely on: summary templates, sharing, mobile and in-person, languages (objections 7, Also likely) | No templates, share links or mobile app in the feature list. Only copy/export. Supported languages are not stated. | Hurts for switchers, cosmetic for the privacy core | Do not build sharing or mobile before launch. Add editable summary templates/prompts if cheap. State supported languages and behaviour on mixed-language calls. Name the rest as non-goals or roadmap in the FAQ. **Small** (docs), **medium** (templates). |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "How is this different from Hyprnote / Meetily / the other open-source local Granola clones?"
- **How likely:** Very likely. Every open-source local meeting-notes launch I know of has drawn a list of existing alternatives in the first comments, and you invite the comparison by claiming advantages over "other open-source note-takers".
- **Why I expect it:** The category is crowded and HN readers keep lists. If your comparison is out of date, the first reply will be a correction, which undercuts trust in every other claim.
- **Does it apply to you?** Partly. You have real differentiators on paper: Windows plus Linux plus Mac from one app, MCP, calendar, no account, and a focus on polish. But I cannot verify that rivals still lack these.
- **Do before launch:** Re-check Hyprnote, Meetily and one or two others today, and add a short, fair comparison table to the README ("what we do differently / where they're ahead"). Credit them by name. In the post, lead with your strongest *verifiable* differences (three operating systems, no account, read-only MCP), not "better than X".

### 2. "Small local models write mediocre summaries. That's the whole reason people pay for Granola."
- **How likely:** Very likely. Your thesis invites this directly, and local-LLM quality is a standing HN debate.
- **Why I expect it:** Readers will assume an 8 GB laptop runs a tiny model that misses action items or invents details, and that summaries on the low tier are weak. Without the model name they cannot judge for themselves.
- **Does it apply to you?** Partly. Your design is sensible (auto-sizing to hardware, citations back to the transcript). But the doc offers no examples or numbers, and the 8 GB tier is exactly where quality doubts are strongest.
- **Do before launch:** Publish which model runs on which memory tier. Show 2–3 side-by-side summaries from a public recording (low tier, best tier, and a frontier model via MCP). Point to transcript citations as the answer to hallucination worries. Be candid in the post: "On 8 GB machines summaries are shorter and less nuanced; on 32 GB+ they hold up well against frontier models in our tests — judge for yourself here."

### 3. "63 GB download? And how long until I get my first summary?"
- **How likely:** Very likely. The number is in your own launch claims, and it will be quoted.
- **Why I expect it:** Download size and the "fans won't spin" claim will be tested together. People will ask about disk use, battery during calls, and what happens on a 256 GB laptop.
- **Does it apply to you?** Yes. Time to first result is not stated, and the default appears to fetch the largest model the hardware can run.
- **Do before launch:** Make the large model opt-in, show sizes up front, and state per-tier download sizes and a measured "from download to first summary" time on a typical connection. Measure and publish CPU, GPU and battery impact during a one-hour call on a mid-range machine.

### 4. "An unsigned EXE that records all my audio and auto-updates itself? No thanks."
- **How likely:** Likely. Security-minded readers flag unsigned installers and silent auto-updates, especially for apps with microphone and Accessibility access.
- **Why I expect it:** "Click More info, then Run anyway" is written in your own install guide. Corporate Windows users often cannot bypass it at all.
- **Does it apply to you?** Yes.
- **Do before launch:** Sign the Windows installer if at all possible. Otherwise, publish SHA-256 checksums, state how updates are verified, add a "check for updates but don't auto-install" option, and point to the build-from-source guide. **Prepared answer if signing isn't done:** "You're right, and signing is the next thing on the list. Until then, checksums are on the release page, the build is reproducible from the repo with the build guide, and you can turn automatic install of updates off in Settings."

### 5. "Wait, is this a side project or a YC company? What's the catch / when does it go paid?"
- **How likely:** Likely. HN readers notice an org name and a YC footer, and "free and open source from a startup" invites rug-pull and bait-and-switch suspicion.
- **Why I expect it:** The doc describes both "one developer in free time" and "Northpane Labs … backed by Y Combinator", and states no business model.
- **Does it apply to you?** Yes. The story is unclear rather than wrong.
- **Do before launch:** Put one paragraph in the README and the first comment that says who builds it, what Northpane's interest is, whether a paid product is planned and what will stay free, and that the MIT licence means the code stays forkable. **Prepared answer:** "Quillet is my side project. Northpane (my employer/company) lets me publish it under its org. There's no paid tier and no plan to move existing features behind one. It's MIT, so if that ever changed you could fork it."

### 6. "Calendar and speaker names are Mac-only, so it's a Mac app with Windows/Linux ports."
- **How likely:** Likely. Windows and Linux users read the limitations list carefully, and cross-platform is part of your pitch.
- **Why I expect it:** Speaker labels are one of the most visible parts of meeting notes. If Windows and Linux only get unlabelled or "you vs. them" transcripts, users will notice within one meeting.
- **Does it apply to you?** Yes. Features 9–11 are Mac-only, and Windows/Linux diarisation is not described.
- **Do before launch:** State exactly what Windows and Linux get today, and let users rename speakers. Consider an ICS calendar URL as a cross-platform stopgap. Publish a parity table with honest "planned" markers.

### 7. "Granola's real value is templates, sharing with my team, and the iPhone app."
- **How likely:** Possible to likely. Granola users in the thread will say this, since your post names Granola.
- **Why I expect it:** For switchers, privacy alone may not outweigh losing team sharing and in-person capture.
- **Does it apply to you?** Partly. You have copy/export, folders, search and MCP, but no sharing, templates or mobile.
- **Prepared answer:** "Quillet deliberately has no cloud, so there's no shared workspace or link sharing; you copy or export the notes you choose to share. There's no phone app yet. For in-person meetings, a laptop on the table works. Custom summary templates are on the roadmap." (Add templates before launch if cheap.)

### 8. "Bot-free recording is just secret recording. This is illegal in two-party-consent states."
- **How likely:** Possible to likely. This comes up for every bot-free recorder, Granola included.
- **Why I expect it:** No bot means no automatic notice to participants. Some readers will frame the core feature as a consent problem.
- **Does it apply to you?** Partly. Recording only starts on your click, and the site reminds users to inform others. But the product gives no help with notifying people.
- **Do before launch:** Add a one-click "copy consent message" to paste into the call chat, and maybe an optional reminder when recording starts. **Prepared answer:** "Recording never starts automatically. You click to start, and we remind you to tell others. You are responsible for consent laws where you are. We added a one-click consent message to paste into the call chat."

## Also likely to come up

1. Model licences: the app is MIT, but which licence do the downloaded weights carry? Can I use them commercially? (Data at rest is objection 9 below.)
2. "Can I use my own Ollama/LM Studio models or a remote endpoint instead of downloading another copy?"
3. Which languages are supported, and do mixed-language calls work?
4. "Electron for a 'snappy' local app? How much RAM does the shell use alongside a 14 GB model?"
5. Intel Mac and ARM Windows/Linux support requests.
6. What about in-person meetings and phone calls (no mobile app)?
7. Does the MCP server bind only to localhost and require any authentication, and can I limit which folders it exposes?
8. **(Objection 9) "Are recordings encrypted at rest? Can I auto-delete audio after transcription?"** Possible. Answer with OS disk encryption plus new retention settings.

## What people will likely praise — and whether you have it

| Praised for | Why | You |
|---|---|---|
| Nothing leaves the machine; no telemetry | Core reason this audience exists | Have. Make it checkable (e.g. "run it with network blocked after setup") |
| No account, no API key, free, MIT | Removes the usual friction and lock-in | Have |
| No bot in the call | The main reason people like Granola | Have |
| Linux (and Windows) support | Rare in this category, and Linux users reward it | Have, with Mac-only features flagged |
| Read-only, off-by-default MCP | Lets people opt into frontier models on their own terms | Have. Well designed, with clear disclosure |
| Citations from answers back to the transcript | Directly addresses hallucination worries | Have (per demo). Show it in the post's screenshot or video |
| Polish and attention to UI detail | Open-source alternatives are often criticised for rough UX | Partly. Claimed; the demo video must prove it in the first 30 seconds |
| Hardware-aware model selection | Shows care for real-world laptops | Partly. A good idea, but undermined if the default pulls a huge model without asking |

## Launch route

- **How products like this usually spread:** A Show HN or a post on r/LocalLLaMA, r/selfhosted or r/privacy brings early, technical adopters who star the repo and file issues. Then there are "awesome" lists and "open-source Granola alternative" roundups and blog posts. Then word of mouth inside privacy-constrained teams. Product Hunt helps less for open-source local tools, but it can bring the non-technical Granola-curious crowd once onboarding is smooth.
- **Recommended order for this product, and why:**
  1. Close the three ★ gaps first.
  2. Show HN, as planned. The audience matches best and gives the hardest feedback on trust and quality.
  3. r/LocalLLaMA a few days later, with model and performance details, which that crowd cares about most.
  4. r/selfhosted and r/privacy.
  5. Submit to awesome-lists and alternative-to directories.
  6. Product Hunt only after Windows signing and the onboarding fixes, since that audience will not click past SmartScreen.
- **First post, title options:**
  - "Show HN: Quillet – Private, local AI meeting notes (open-source Granola alternative)"
  - "Show HN: Quillet – Meeting notes that never leave your computer (Mac, Windows, Linux)"
  - "Show HN: Quillet – Free, open-source, on-device AI meeting notes with no bot and no account"
- **What the first comment should say:**
  - Who you are, and the honest Northpane/side-project relationship.
  - Why you built it (the thesis that small models are now good enough), linked to the side-by-side examples.
  - The exact models per hardware tier and their download sizes.
  - Exactly what network traffic exists (Hugging Face, Apple speech assets, GitHub update check) and how to verify it.
  - Known limits stated before anyone asks: Mac-only calendar and speaker names, unsigned Windows build (or signed, if done), minimum hardware.
  - Credit to whisper.cpp, llama.cpp and the model authors.
  - The specific feedback you want (onboarding and note quality).

## Pre-launch checklist

- [ ] Re-verify the "vs other open-source note-takers" claim against current Hyprnote, Meetily and others, and add a fair comparison table that credits them.
- [ ] Name the model(s) per memory tier, with download size and licence, in the README and onboarding.
- [ ] Publish 2–3 side-by-side summaries from a public recording (low tier, best tier, frontier via MCP).
- [ ] Make the largest model opt-in, and show size and expected time before any download.
- [ ] State a measured time from download to first summary, plus CPU and battery impact during a one-hour call.
- [ ] Sign the Windows installer, or publish checksums and a clear explanation. Confirm the Mac build is notarised.
- [ ] Add a "notify only" option for updates, and document how updates are verified.
- [ ] Write one paragraph on maintainer, company relationship, business model and long-term plans.
- [ ] Say plainly what data leaves the machine (already well documented) and how to verify it with the network off.
- [ ] Document what speaker labels look like on Windows and Linux, and allow renaming speakers.
- [ ] Add audio retention settings (delete after transcription / after N days), and document at-rest protection.
- [ ] Add a one-click consent message for the call chat.
- [ ] State supported transcription languages.
- [ ] Credit whisper.cpp, llama.cpp, Apple SpeechAnalyzer and the model authors in the README, the About screen and the first comment, and check that weight licences are compatible with how you distribute and auto-download them.
- [ ] Test the demo, links and quickstart end to end on a clean machine for each OS (fresh macOS 14.4 Apple Silicon, clean Windows 10/11 x64, fresh Ubuntu 22.04 and 24.04 for FUSE and AppIndicator), including the 8 GB tier and a slow network.
