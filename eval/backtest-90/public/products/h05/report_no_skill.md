# Launch review

**Product:** Ledgerline, a second Excel-compatible runtime (native Mac app + CLI for macOS/Linux) for humans and AI agents.
**Launch:** Show HN tomorrow morning, plus a first comment from the founder.

## In one paragraph

Ledgerline is a calculation engine for Excel, written from scratch in Rust. It ships as a native Mac editor for .xlsx files that keeps Windows Excel keybindings, and as a CLI for macOS and Linux. It is aimed at finance-trained Excel power users on Mac and at people whose AI agents need to work on real workbooks. It is free, needs no account, and runs locally. HN will probably like the ambition (a from-scratch Rust engine), the respect for .xlsx (no new format, no lock-in), the no-account local download, and the founder's honest "it isn't done" tone. The first thing people will attack is the gap between the site's absolute claims ("all Excel formulas", "pixel-perfect", "every cell calculated the same", "unmatched performance") and the founder's own words that you are not at parity. HN commenters reliably go after that kind of mismatch, and right now your own launch material contradicts itself. Next will come "closed source but free forever, so what's the catch?", "local-only, but you pitch AI", and "what does the CLI actually do?". Most of this can be fixed tonight by changing copy rather than code.

## What I read

- **Your project:** `PRODUCT.md` only (product description, features, claims, limitations, launch assets). There is no code, no website, no CLI docs and no build in the folder, so everything about behaviour comes from the doc's wording. I could not test the app, the round-trip, or performance.
- **Comparable products I know of** (from memory, up to mid-2026, no web access for this review):
  - Desktop editors: Microsoft Excel for Mac, Apple Numbers, LibreOffice Calc, OnlyOffice, WPS; Google Sheets in the browser.
  - Excel-formula engines and headless calculation: IronCalc (open-source Rust spreadsheet engine), HyperFormula (JS, Handsontable), Python's `formulas` and `pycel`, LibreOffice headless, and commercial SDKs such as Aspose.Cells, SpreadsheetGear and SpreadJS.
  - AI-with-spreadsheets: Microsoft Copilot in Excel, Claude for Excel and similar add-ins, agentic spreadsheet startups (e.g. Shortcut), and newer grid products such as Quadratic and Rows.
  - Mac-for-bankers tooling: shortcut add-ins and keyboard remappers that people use to get Windows Excel behaviour on Mac.
  - I have no comment dataset. Wherever I describe how HN reacts to products like these, that is my own read of recurring patterns. None of it is quoted.

## The product itself

- **Who it is for, and what they do today:** A finance-trained person on a Mac who wants Windows Excel muscle memory. Today they run Excel for Mac and fight its different shortcuts, or run Windows Excel in Parallels, or remap keys. Second group: a developer or agent that needs to calculate an .xlsx with no Excel present. Today they use LibreOffice headless, Python libraries (`openpyxl` cannot calculate; `formulas`/`pycel` cover only part of Excel), IronCalc, or a commercial SDK. Many just reimplement the logic in code.
- **Is the need real?** **Strong** for two jobs and **mixed** for the rest.
  - Strong: Windows keybindings on Mac. This is a long-standing pain for finance people.
  - Strong: headless, faithful calculation of real .xlsx files on Linux. Every team that has fought LibreOffice headless knows it.
  - Mixed: "the best way to work with xlsx on Mac" in general. Excel for Mac, Numbers and Sheets are good enough for most people.
  - Mixed: the agent angle. Demand is real, but the mechanism is unstated, and Microsoft and Anthropic already put AI inside Excel itself.
- **Already out there:**
  - **Excel for Mac:** ahead of you on everything functional (VBA, pivots, charts, Power Query, add-ins, collaboration, 100% "parity" by definition). Behind you on Windows keybindings, speed on Mac (often criticised), no account/subscription, and headless/agent use.
  - **LibreOffice Calc (+ headless):** ahead on maturity, macros, charts, open source, and Windows support. Behind on Excel fidelity in practice, UI feel, Windows Excel shortcuts, and as a clean, modern CLI.
  - **IronCalc:** the closest technical match (Rust, Excel-compatible engine, xlsx). Ahead of you on being open source and embeddable. Likely behind on a polished native editor and Windows shortcuts. HN will name it.
  - **HyperFormula / `formulas` / `pycel`:** ahead on being libraries with docs and install commands. Behind on fidelity to messy real workbooks.
  - **Numbers / Google Sheets:** ahead on familiarity and collaboration. Behind on Excel fidelity and finance workflows.
  - **Copilot in Excel / Claude for Excel:** ahead because the AI lives in the tool people already use. Behind on local-only use, cost, and agents running outside Excel.
- **What gets products like this picked up:**
  - A credible proof of compatibility, such as a public test suite or a pass rate on real-world workbooks. **You: missing.**
  - Numbers behind performance claims. **You: missing.**
  - Try it in one minute with no account. **You: have** (Mac). **Partly** for the CLI (no install steps).
  - No lock-in, open format. **You: have.**
  - Open source or an embeddable library for developers. **You: missing** (closed source). This is a deliberate choice, but HN will weigh it.
  - A sharp, narrow hero use case. **You: partly.** "Windows shortcuts on Mac" and "calculate xlsx on Linux" are sharp, but the "human/agent" and "AI-first" framing dilutes them.
- **What would stop a willing user:**
  - Trust that the numbers are right: a finance model with a silent calculation difference is worse than no tool.
  - Missing VBA, data tables and Solver, plus non-editable charts and pivots, for anyone with real banking models.
  - Corporate IT: unapproved closed-source software touching bank workbooks.
  - Mac-only app.
  - Unknown CLI install and interface.
  - Unknown AI setup.
  - Long-term trust in a closed-source, free product from an unnamed-funding startup.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Absolute compatibility claims contradict the founder's "not at parity" (obj. 1) | Site: "all Excel formulas", "pixel-perfect", "fully Excel-compatible", "numbers always tie". Founder: "isn't done", gaps for eight weeks | Hurts (credibility of the whole launch) | Rewrite hero copy tonight to "aiming for full parity". Publish a short "what works / what doesn't" list (hours) |
| ★ No evidence of correctness: no test suite, pass rate or compatibility matrix (obj. 1, 4) | Doc mentions none. Engine correctness is the entire value | Blocks adoption for finance users | Publish counts: functions implemented of ~500, test cases passed, known differences (1 day for a first version; can be a plain page tonight) |
| ★ CLI and agent integration undocumented (obj. 6) | "Commands, flags and outputs are not stated"; "integration mechanism… not stated" | Blocks adoption for the HN dev audience | One README page with install command, 3 example invocations with output, and how Claude/Codex/Gemini connect (hours) |
| "Unmatched performance" with no numbers (obj. 4) | "No benchmarks are given" | Hurts | Remove "unmatched", or post one reproducible benchmark with workbook, machine and method (hours to 1 day) |
| Privacy claim vs AI use and app networking not spelled out (obj. 5) | "No data transmitted" but AI pitch; "launch material does not discuss this"; update/crash behaviour unstated | Hurts | One paragraph: what the app sends (updates? crash reports?), and that your AI provider sees what you share with it (hours) |
| Business model unstated for a closed, "free forever" product (obj. 3) | "Nothing is said about paid tiers"; funding not stated | Hurts (trust, long-term adoption) | Say in the first comment what you plan to charge for and who funds you (minutes) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "Your site says 'all Excel formulas' and 'pixel-perfect', but your own post says you're not at parity. Which is it?"
- **How likely:** Very likely. Your two launch texts say opposite things on the same page. Commenters will quote one against the other within the first hour.
- **Why I expect it:** Every Excel-compatible project gets tested against hard cases: floating-point display, the 1900 leap-year bug, dynamic arrays and spill, LAMBDA/LET, volatile functions, iterative calculation, date systems, conditional formatting, and fonts (Calibri/Aptos rendering on Mac). HN readers know that LibreOffice still hasn't reached full fidelity after decades. "Pixel-perfect" and "every cell the same" invite someone to post a counterexample.
- **Does it apply to you?** Yes. `PRODUCT.md` itself flags the conflict ("This differs from the site's 'all Excel formulas / fully compatible' wording").
- **Do before launch:** Change the site copy tonight. Use "Excel-compatible, aiming for full parity", drop "pixel-perfect", "all" and "always tie", and link a plain compatibility page listing what is known to work and what is known missing. Put the same honesty in the first comment. Leading with the gaps defuses this objection. Letting a commenter find them turns it into the top thread.

### 2. "Why would I use this instead of Excel for Mac, or LibreOffice, or just Parallels with real Excel?"
- **How likely:** Very likely. This is the default first question for any spreadsheet product.
- **Why I expect it:** Most HN readers who need Excel already have a 365 licence. LibreOffice is free and open. Finance people who care about shortcuts often already run Windows Excel in a VM.
- **Does it apply to you?** Partly. You have real answers: Windows keybindings natively on Mac, no subscription or account, speed (if you can show it), and a headless CLI on Linux that Excel cannot provide. But the site leads with "best way to work with xlsx on Mac" and "AI-first", which is the weakest version of that answer.
- **Prepared answer:** "If Excel for Mac works for you, keep using it. Your files stay .xlsx, so you can switch back at any time. We built this for two groups: people who learned on Windows Excel and want those exact shortcuts on a Mac, and people who need to run real workbooks where Excel can't go, like Linux servers, CI jobs and agents. We're not at parity yet, so this isn't for VBA-heavy models today."

### 3. "Closed source and 'free forever'? What's the catch, and what happens when the money runs out?"
- **How likely:** Very likely. HN scrutinises any free closed-source product that doesn't say how it makes money, and funding isn't stated.
- **Why I expect it:** People will ask whether there's telemetry, whether the free tier will be cut back later, and whether the company is VC-backed. Some will add "if it were open source I'd contribute fixes" and name IronCalc as the open alternative.
- **Does it apply to you?** Yes. The doc says "free forever for everything you can do in Excel or Google Sheets", but nothing about paid tiers, funding or a licence rationale. The "or Google Sheets" wording also widens the promise (to collaboration?) beyond what you ship.
- **Prepared answer:** State the real plan in the first comment, e.g. "Everything Excel does stays free. We expect to charge for [X: team/multiplayer, enterprise deployment, hosted runtime for agents]. We're [funded by … / bootstrapped]. Because files are plain .xlsx, you lose nothing if we disappear." If there is no plan yet, say that honestly, and drop "or Google Sheets" from the promise unless you mean it.

### 4. "'Unmatched performance' — compared to what? Show benchmarks."
- **How likely:** Likely. Claiming speed without numbers is one of the most dependable ways to draw criticism on HN, and "written in Rust" raises expectations.
- **Why I expect it:** Readers will ask: faster than Excel's multithreaded recalc? Than LibreOffice? Than HyperFormula? On what workbook? With what cold start?
- **Does it apply to you?** Yes. "Performance is the main focus" and "unmatched performance", with "No benchmarks are given".
- **Do before launch:** Either remove "unmatched" tonight or post one honest, reproducible benchmark: a named large model (or a public test workbook), full recalc time and open time vs Excel for Mac and LibreOffice on a stated machine. A modest, reproducible number is far better than an untested superlative.

### 5. "'No data leaves your Mac', but the whole pitch is piping my spreadsheet into Claude/Codex/Gemini. Also, does the app phone home?"
- **How likely:** Likely. Privacy claims get read closely, and finance data is sensitive.
- **Why I expect it:** Readers will notice the tension between "no servers, no uploads, no exceptions" and "AI-first". They will also ask about update checks, crash reporting and analytics, and someone may run Little Snitch on the beta and post the results.
- **Does it apply to you?** Partly. The doc says the AI provider's data handling "goes through that provider's own setup; the launch material does not discuss this". Auto-update and crash reporting behaviour is not stated.
- **Do before launch:** Add one short paragraph to the site and first comment. "Ledgerline itself sends nothing [except: update check to X / opt-in crash reports]. If you connect an AI, whatever that AI reads from your workbook goes to that provider under your account's terms. Nothing passes through us." Make sure this matches what the binary actually does before someone checks.

### 6. "What does the CLI actually do? There are no docs. And how does the agent connect: MCP? An API? Screen scraping?"
- **How likely:** Likely. HN's core audience is developers, and the CLI on Linux is the part most of them can use (the app is Mac-only).
- **Why I expect it:** Developers will want an install command, a usage example (`ledgerline calc model.xlsx --set B2=… --get Summary!C10`-style), output formats (JSON/CSV), exit codes, Python/Node bindings, Docker, and a comparison with IronCalc, `formulas` and LibreOffice headless. "No middleman" and "computer-use agent" will prompt questions about whether there is a structured interface or just GUI automation.
- **Does it apply to you?** Yes. "Commands, flags and outputs are not stated", "Install steps are not stated", "integration mechanism … is not stated". There are no docs, demo or repo.
- **Do before launch:** Publish a single docs page tonight with the install line for macOS and Linux, three real commands with real output, and a 5-line "connect Claude/Codex/Gemini" section naming the mechanism. Run the install from a clean Linux box first.

### 7. "No VBA, no Data Tables/Solver, can't edit pivots or charts. My banking models are dead on arrival."
- **How likely:** Likely, especially from the finance people you are targeting.
- **Why I expect it:** Real models depend on macros, What-If data tables, Solver, external links, Power Query, and vendor add-in functions (market-data plugins). Commenters will list whichever they need.
- **Does it apply to you?** Partly. VBA, macros and pivot/chart editing are "coming soon". Data tables, Solver, external links and add-ins are not mentioned at all.
- **Prepared answer:** "Correct. Today this is for models that don't depend on VBA, and you can't edit pivots or charts yet (they display). For the next eight weeks all four of us are working only on parity gaps. Send us your ugliest workbook and we'll tell you what breaks." Also tonight: add data tables, Solver, external links and add-ins to the "known missing / unknown" list, so you are not caught out on them.

### 8. "Bankers use Windows at work and IT won't let them install a closed-source beta. Who is actually the user?"
- **How likely:** Possible. It will come from people who have worked in finance.
- **Why I expect it:** The "Windows shortcuts on Mac" pitch sounds like it serves people whose employer controls their machine. The real users are probably ex-bankers, founders, VCs, students and freelancers on personal Macs.
- **Does it apply to you?** Partly. The doc targets "Excel power users on Mac, especially people from finance and banking". No Windows app is mentioned, and there is no enterprise story.
- **Prepared answer:** Name the realistic user: people who learned Excel in finance and now work on a Mac, e.g. at startups, in VC or as independents. Say plainly that bank-desk deployment is not the goal today.

## Also likely to come up

- Does Microsoft allow this? Trademark and legal risk of cloning Excel's behaviour. You have the disclaimer, so point to it and don't speculate.
- Floating-point edge cases: does `=0.1+0.2-0.3` display what Excel displays, and is the 1900 leap-year bug reproduced?
- Dynamic arrays, LAMBDA, LET, XLOOKUP, structured references: supported?
- Requests for a Windows, web, iPad or Linux GUI version, and the minimum macOS version / Intel support.
- Will the engine be available as an embeddable library (Rust crate, Python package, WASM)?
- Who is behind this? (First name only, funding unstated.) Some readers will want full names and background.
- Is round-trip really lossless: comments, data validation, named ranges, themes, sparklines, and things you don't support yet? What happens to unknown parts on save?
- Multiplayer/collaboration timeline, and whether it will need a server (which would conflict with "no servers").

## What people will likely praise — and whether you have it

| Praised for | Why | You |
|---|---|---|
| Writing an Excel engine from scratch in Rust | HN respects hard systems work; a small team taking it on draws goodwill | Have |
| Plain .xlsx, no new format or lock-in | Many earlier spreadsheet startups asked people to migrate; you explicitly don't | Have |
| Windows Excel keybindings on Mac | A known, specific pain for finance people | Have (claimed "every" shortcut; be ready for someone to test an obscure one) |
| No account, download and go, local-only | HN strongly prefers this | Have (Mac). CLI install unclear |
| Honest founder tone and "bring your ugliest workbook" | Candour about limits reliably earns goodwill on Show HN | Have in the post. The site undercuts it until the copy is fixed |
| Headless Excel calculation on Linux | A real pain that LibreOffice headless serves poorly | Partly: exists, but undocumented |
| Native, fast Mac app | Electron fatigue; Excel for Mac speed complaints | Partly: claimed, no numbers or demo |

## Launch route

- **How products like this usually spread:** Developer tools with an engine at the core usually spread on HN and GitHub through docs and benchmarks. Finance tools spread by word of mouth in finance communities (r/excel, r/FinancialCareers, Wall Street Oasis, finance X/Twitter, Excel YouTube creators). Agent tooling spreads through MCP/agent directories and demos on X.
- **Recommended order for this product:**
  1. Fix the copy and publish the compatibility and CLI pages tonight.
  2. Show HN tomorrow, leading with the engine and CLI. HN cares about the engine, the honest compatibility story and the Linux CLI, and is less moved by "AI-first".
  3. Within days, a separate finance-community post with a short screen recording of Windows shortcuts on Mac. That audience doesn't read HN and has the sharpest pain.
  4. Then the agent audience, once the integration mechanism is documented with a working demo.

  The reason for this order: each audience needs a different proof, and HN is where vague claims cost the most.
- **First post, title options** (HN style: plain and specific, no superlatives):
  - "Show HN: Ledgerline – An Excel-compatible calculation engine in Rust, with a Mac app and CLI"
  - "Show HN: Ledgerline – Run .xlsx workbooks outside Excel (Mac app, macOS/Linux CLI)"
  - "Show HN: Ledgerline – A Mac spreadsheet app with Windows Excel keybindings, built on a new Rust engine"
- **What the first comment should say:**
  - Who you are: Dana, ex-banking, four systems engineers.
  - Why a second runtime rather than a new spreadsheet.
  - Exactly what works today and what doesn't. Link the compatibility page and name VBA, pivots/charts editing and other gaps up front.
  - How you test correctness against Excel.
  - One concrete benchmark, or none.
  - What the CLI does, with one example.
  - How AI agents connect, and what data goes where.
  - The business model and why it's closed source.
  - The ask: bring your ugliest workbook, and here's how to report a mismatch.

## Pre-launch checklist

- [ ] Rewrite site claims to match the founder's post: drop "all Excel formulas", "pixel-perfect", "fully compatible", "numbers always tie" and "unmatched performance", or back each one with evidence.
- [ ] Publish a compatibility page: functions supported (count and list), known differences, known-missing features (VBA, data tables, Solver, external links, add-ins, pivot/chart editing).
- [ ] Publish CLI docs: install for macOS and Linux, 3 example commands with real output, output formats.
- [ ] Document the AI integration mechanism and setup steps for Claude, Codex and Gemini.
- [ ] Say plainly what data leaves the machine: app network calls (updates, crash reports), and what the user's AI provider receives.
- [ ] State the business model and funding in the first comment, and reconsider the "or Google Sheets" part of "free forever".
- [ ] Either post one reproducible benchmark or remove performance superlatives.
- [ ] Add a clear way to report a calculation mismatch (email or issue tracker), since you are asking for ugly workbooks.
- [ ] Credit any open-source projects the engine or app builds on (xlsx parsers, Rust crates, fonts), and make sure the License Agreement and third-party notices are reachable.
- [ ] Test the download, Gatekeeper/notarisation, first launch, opening a complex .xlsx, saving, and reopening in Excel end to end on a clean Mac. Test the CLI install on a clean Linux machine. Check every link on the site and in the post.
- [ ] Have someone other than the team open five ugly real workbooks tonight. Fix or list whatever breaks before HN finds it.
