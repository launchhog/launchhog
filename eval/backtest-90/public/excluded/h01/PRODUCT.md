# Quillet — private AI meeting notes that run entirely on your own computer, free and open source

## Makers
- Built by one developer ("Dana") in their free time as a side project.
- Published under the GitHub organisation of a small software company, Northpane Labs, which the README and website credit as the maker. The company website footer says the company is backed by Y Combinator.
- Free, MIT licence. No funding for Quillet itself is stated in the launch material.
- Launching as a "Show HN" post on Hacker News, positioned explicitly as a free, private, open-source alternative to Granola.

## What it is
Quillet is a cross-platform desktop app (Mac, Windows, Linux) that records your meetings, transcribes them, writes a summary, and lets you chat with/ask questions about your meetings — all using on-device AI models. Like Granola, it runs in the background and does not add a bot to the call: it records your microphone plus the audio playing on your computer, so nobody else on the call needs to install anything. Unlike Granola, it is open source, free, and private: recordings, transcripts and summaries never leave your computer. There is no account to create.

The maker's thesis: small open-source models are now fast and capable enough that you do not need a frontier model to summarise meeting notes or answer questions about them. If you do want a frontier model to see your notes, you can expose them yourself to Claude, ChatGPT etc. through Quillet's local MCP server, with no paid cloud service in the middle.

Tagline on the site (paraphrased): "Write it down." / "Private AI meeting notes. Free and open source. Your business should stay your business."

## Who it is for
- People who have held off on AI note-takers for privacy or cost reasons.
- People currently using cloud meeting-note tools (e.g. Granola) who want something free and open source that still feels polished.
- People who tried existing open-source note-taking tools and found them missing calendar integration or an MCP server, requiring an account, or not polished enough for daily use.

## Features
1. **Bot-free call recording.** Records your microphone and system/call audio ("both sides of a meeting"). No bot joins the call. Recording always waits for your click (it never starts on its own). The site reminds users to tell others on the call they are recording.
2. **Local transcription.** Live transcript with speaker attribution in the UI (e.g. "Ray · 11:53"). Uses whisper.cpp, or Apple's on-device SpeechAnalyzer on Macs that support it.
3. **Your own notes alongside the transcript.** While the call runs you can jot your own notes ("add a note when something matters to you").
4. **Summary after the call.** Your notes and the conversation are merged into one set of notes: the plan, next steps grouped by person, and your own reminders (as shown in the README screenshot of a launch-planning meeting).
5. **Ask what you missed.** Chat/question answering over a meeting, with answers that cite back to the original transcript (footnote-style reference shown in the site demo).
6. **Search** at three levels: global, folder, and per-meeting. Meetings can be organised in folders.
7. **Echo detection/reduction** for the recorded audio.
8. **Auto-end recordings** (recording ends automatically).
9. **Calendar integration (Mac only).** Shows upcoming meetings and uses their titles and attendees.
10. **Call-start notifications (Mac, optional).** Offers to take notes when a call starts.
11. **Speaker names from call apps (Mac only).** With Accessibility permission, reads speaker names from supported call apps.
12. **Local MCP server ("AI apps").** In Settings → AI apps, turn on access, copy a helper command, and add it as a local MCP server in your AI app (e.g. Claude, ChatGPT clients). The connected app can read meetings, notes and transcripts but cannot change them. Off by default; Quillet does not edit the other app's configuration; turning it off stops further reads. A connected AI app may send what it reads to its own online model.
13. **Backup and restore.** Settings → Backup exports meetings and audio to a single ZIP (meetings in Trash excluded; finish any recording first). Import adds missing meetings and leaves existing ones unchanged. Backups work across Mac, Windows and Linux.
14. **Copy/export** of content (does not upload anything).
15. **Trash** for deleted meetings.
16. **Tray/menu-bar icon** (on Linux GNOME needs the AppIndicator extension to show it).
17. **Background auto-updates** from GitHub; updates install when you quit.
18. **Polish focus.** The maker says much time went into fine-tuning every UI interaction/animation and optimising model calls to get the most out of the hardware and keep it snappy.

## How it works
- **App shell:** Electron, chosen to support Windows, Mac and Linux from one codebase.
- **Transcription:** whisper.cpp; on supported Macs, Apple's on-device SpeechAnalyzer (Apple's optional on-device speech assets are downloaded).
- **Summaries and Q&A:** a local open-weight LLM run via llama.cpp. The model is downloaded and set up automatically based on what your hardware can handle "without your cooling fans firing off". Setup downloads a smaller notes model first, then the best model your computer can run in the background. The best model can be large: about 14 GB on a Mac with 64 GB of memory, about 63 GB on machines with 96 GB or more.
- **Audio capture:** microphone plus system/call audio. On Mac this uses the Screen & System Audio Recording permission; on Linux requires PulseAudio or PipeWire.
- **Where data goes:** audio, transcripts, notes and questions are processed locally. No meeting upload, no telemetry. Network use is limited to: downloading models from Hugging Face, Apple's on-device speech assets (Mac), and checking GitHub for updates. Links open in your browser. The only way content leaves the machine is if the user connects an external AI app via MCP and that app sends it to its own model.
- **Local storage:** meetings, recordings, settings and models live in the app's data folder — Mac `~/Library/Application Support/Quillet`, Windows `%APPDATA%\Quillet`, Linux `~/.config/Quillet` (or `$XDG_CONFIG_HOME/Quillet`). Recordings are saved.
- **Offline:** after the one-time model download, transcription, summaries and questions work offline.

## Getting started
Requirements (all platforms need at least 8 GB memory):
- **Mac:** Apple Silicon (M1+), macOS 14.4 or later. Download DMG from GitHub Releases, drag to Applications, open.
- **Windows:** Windows 10 version 2004 or later, x64. Run the `.exe` installer. The installer is not code-signed yet, so Windows SmartScreen shows "Windows protected your PC" — click More info, then Run anyway.
- **Linux:** x64, Ubuntu 22.04 or compatible newer, PulseAudio or PipeWire. Make the AppImage executable and open it; if it doesn't open, install FUSE 2 (`libfuse2` on 22.04, `libfuse2t64` on 24.04+). GNOME needs the AppIndicator extension for the tray icon.

First run:
1. Onboarding/setup downloads the needed models (no account, no sign-up, no API keys).
2. On Windows and Linux, setup benchmarks transcription speed and stops if the computer cannot keep up ("if your computer is too slow, it tells you during setup").
3. On Mac, grant Microphone and call audio (Screen & System Audio Recording) permissions; optionally Calendar, Notifications and Accessibility. Settings has buttons that open the right system pane later.
4. Recording works as soon as setup finishes. The notes model keeps downloading in the background; notes and questions are available once it's in.

Time to first result: recording available right after the initial setup download; exact time not stated in launch material. Summaries depend on the notes model finishing its download.

Uninstall: quit, then trash the app / uninstall via Windows Settings / delete the AppImage. App data is kept unless you delete the data folder manually.

## Pricing and licence
- Free. MIT licence, full source on GitHub. No paid tier, no account.
- Build-and-run-locally instructions are included in the repo.

## Claims and numbers we will make at launch
- "Free, private, open-source alternative to Granola."
- Your meeting transcripts, recordings and summaries never leave your computer; no telemetry.
- No bot joins your calls; others on the call install nothing.
- You don't need a frontier model to summarise meetings or answer questions about them.
- Model auto-sized to your hardware so fans don't spin up; snappy, polished UI.
- Works offline after a one-time model download.
- Minimum 8 GB memory; best model sizes ~14 GB (64 GB Mac) and ~63 GB (96 GB+ machines).
- Compared with other open-source note-takers: has calendar integration and an MCP server, and needs no account.

## Known limitations
- Calendar access and speaker names from calls are Mac only "for now".
- Mac requires Apple Silicon and macOS 14.4+; Intel Macs not supported. Windows and Linux x64 only.
- Windows installer is not code-signed yet (SmartScreen warning).
- Windows/Linux setup stops if the computer is too slow for transcription.
- Best local model can be a very large download (up to ~63 GB); notes/questions wait for the notes model to download.
- Linux may need FUSE 2 installed; GNOME needs AppIndicator for the tray icon.
- A connected MCP AI app may send meeting content to its own online model.
- Backups exclude meetings in the Trash; finish recording before backing up.
- Users must inform other participants that they are recording.

## What we have ready for launch
- Downloadable builds for Mac (DMG), Windows (EXE) and Linux (AppImage) on GitHub Releases.
- Public GitHub repo (MIT) with README, help docs (install, permissions, privacy, data locations, backup, MCP connection, uninstall, issue reporting) and a build-locally guide.
- Product website with an animated "how it works" walkthrough, privacy section and FAQ.
- A demo video on YouTube.
- Show HN post with the maker's launch comment asking for feedback on onboarding and note-taking experience.
- Issue tracker on GitHub for bug reports.
