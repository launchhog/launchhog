# Ledgerline — a second Excel-compatible runtime, for humans and AI agents

## Makers
Ledgerline, Inc. is a startup of four systems engineers. The founder (first name only in our posts, "Dana") started their career in banking, grew up on Excel and still holds it in deep regard. The website footer says the team works out of three cities across the US, the UK and Canada. Funding: not stated in launch material.

We launch with a "Show HN" post plus a first comment from the founder, and with a beta website that has a download button.

## What it is
Ledgerline is a second runtime for the Excel language. It is not a new spreadsheet paradigm. We say plainly that there are many good attempts to reinvent spreadsheets and that we are doing something else. We do not want people to learn a new language or move their work to a new format. We want to improve how Excel formulas and workbooks are *run*, and to let people choose where they run them.

It ships in two forms:
- a native Mac app (the spreadsheet editor). The website pitch is roughly "the best way to work with xlsx on Mac".
- a CLI for macOS and Linux.

We wrote the calculation engine from first principles in Rust. The website labels the product BETA. The site header has a "human / agent" toggle, which frames the product as serving both people and AI agents.

## Who it is for
- Excel power users on Mac, especially people from finance and banking who rely on Windows Excel keyboard shortcuts and muscle memory. The site's framing: "forged by and for the Excel community".
- People who want an easy way to open and edit .xlsx files on Mac.
- People who use AI agents (Claude, Codex, Gemini, including computer-use agents) and want those agents to work on real spreadsheets.
- Through the CLI, users and agents on macOS and Linux who want to run Excel workbooks outside Excel.

## Features
1. **Excel-compatible calculation engine.** A Rust engine that evaluates Excel formulas. The site claims "all Excel formulas" and that every formula and cell is calculated the same as in Excel. The founder's post says we are *not* at Excel parity yet and some features are missing (see Known limitations).
2. **Native Mac app.** A spreadsheet editor for .xlsx files. Download it and start working. No account needed.
3. **CLI for macOS and Linux.** A command-line way to run the same Excel-compatible runtime. Commands, flags and outputs are not stated in launch material.
4. **All Windows Excel keybindings.** Every Windows Excel shortcut is kept in the Mac app, so users who learned on Windows Excel keep their muscle memory.
5. **Pure .xlsx, full round-trip.** No proprietary format. Files stay standard .xlsx and open in Excel at any time. The site promises full round-trip fidelity: work in Ledgerline and open in Excel, or the reverse, and the numbers still tie.
6. **"Pixel-perfect" fidelity and styling.** Claims that every cell is calculated and rendered as in Excel, with "all Excel styling" supported.
7. **Tables.** Listed as supported.
8. **Charts and pivot tables.** Listed, marked "editing coming soon". This suggests they display now but cannot yet be edited; the site gives no more detail.
9. **Bring your own AI.** Works with Claude, Codex and Gemini, "the AI you already trust". The site describes it as AI-first. Your AI connects directly to your spreadsheet with "no middleman" and nothing in between. The site also says you can stay in flow "without leaving the context of your computer-use agent". The exact integration mechanism (plugin, protocol, CLI calls, etc.) is not stated in launch material.
10. **Performance.** Performance is described as the main focus, and the site says it "gets faster week after week" and claims "unmatched performance". No benchmarks are given.
11. **Coming soon (not available at launch):** VBA and macros; multiplayer (real-time collaboration); chart and pivot editing.

## How it works
- The calculation engine is written from scratch in Rust and is independent of Microsoft. A disclaimer says Microsoft and Excel are Microsoft trademarks and that the product is not affiliated with or endorsed by Microsoft.
- Front ends: a native Mac app, plus a CLI on macOS and Linux.
- File format: reads and writes standard .xlsx natively. No intermediate or proprietary format.
- Data handling: local-only. Per the site, "we don't collect, process, or transmit your data". Spreadsheets never leave the Mac, with "no servers, no uploads, no exceptions".
- AI: users bring their own Claude, Codex or Gemini. The site says the AI connects directly to the spreadsheet with nothing in between. Whatever data the user's chosen AI provider receives goes through that provider's own setup; the launch material does not discuss this.
- Model/API keys: not stated in launch material. The AI is the user's own existing tool.

## Getting started
1. Download the Mac app from the website (a beta download button).
2. Open it. No account and no sign-up. "Download and start working."
3. Open an existing .xlsx workbook. The founder asks testers to bring real workbooks, and especially complicated, ugly ones.
4. Optional: connect your own AI (Claude, Codex or Gemini). Setup steps are not stated in launch material.
5. CLI: available for macOS and Linux. Install steps are not stated in launch material.

Requirements: a Mac for the app. macOS or Linux for the CLI. Minimum OS versions and hardware are not stated in launch material. No Windows version is mentioned. Time to first result: not stated, but the flow implies opening a file right after download.

## Pricing and licence
- Free, and the founder says it always will be, for everything you can do in Excel. The site's wording: "free forever for everything you can do in Excel or Google Sheets."
- Nothing is said about paid tiers, or about what (if anything) will be charged beyond Excel-equivalent features.
- Closed source, proprietary. The site links to a "License Agreement" and a "Privacy Policy". Not open source.

## Claims and numbers we will make at launch
- "Excel-compatible runtime for agents and humans" — a *second* Excel-compatible runtime.
- Engine written from first principles in Rust.
- Every Windows Excel shortcut kept.
- "Pixel-perfect": every formula and every cell calculated the same as Excel; "fully Excel-compatible"; all Excel formulas; all Excel styling.
- Full round-trip fidelity with Excel: "your numbers always tie".
- Performance is the main focus; "unmatched performance"; gets faster every week. No numbers are given.
- Local-only, with no data collected, processed or transmitted.
- Works with Claude, Codex and Gemini, connecting directly with no middleman.
- No account needed.
- Free forever for Excel-equivalent functionality.
- Team: four systems engineers. For the next eight weeks, all our work goes into closing the parity gaps.

## Known limitations
- In the founder's words, the product "isn't done". We are not at Excel parity today, and some features are missing. (This differs from the site's "all Excel formulas / fully compatible" wording. Both are in our launch material.)
- Beta.
- Charts and pivots: editing is not available yet ("coming soon").
- VBA and macros: not available yet ("coming soon").
- Multiplayer/collaboration: not available yet ("coming soon").
- The app is Mac-only. The CLI covers macOS and Linux.

## What we have ready for launch
- Website (beta) with a download button for the Mac app, a feature overview, privacy messaging, a Privacy Policy and a License Agreement.
- Native Mac app (beta) and a CLI for macOS and Linux.
- Show HN post and the founder's first comment, inviting people to try real workbooks and report what breaks.
- No demo video, public repo or documentation is mentioned in the launch material.
