# Launch review: Ledgerline

## In one paragraph
Ledgerline is a closed-source, free, local-only second runtime for the Excel language. It ships as a native Mac app and a CLI for macOS and Linux. It is aimed at finance people who learned on Windows Excel and at people who want their AI agents (Claude, Codex, Gemini) working on real .xlsx files. Expect a Show HN thread that is sceptical but interested. Across 300 sampled Show HN comments, 22% were positive, 19% negative and 15% questions, and HN readers tend to test claims themselves. What will land: a from-scratch reimplementation of a huge, closed spec; no account; no data leaving the machine; .xlsx in and out with no lock-in; Windows shortcuts on Mac; and a founder who openly says "it isn't done". What will get attacked first is your own launch material. The site says "all Excel formulas", "pixel-perfect", "fully Excel-compatible", "your numbers always tie" and "unmatched performance". Your founder's post says you are not at parity, and there are no benchmarks. HN will quote one against the other in the first hour. Then come "why not Excel for Mac / LibreOffice / Numbers / an open-source engine", "closed-source and free forever: what's the catch", "who cares that it's Rust", and "a Mac-only app for Windows Excel people?". Most of tonight's work is rewording the site and getting a few concrete artefacts ready, not code.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, site source or README, so every statement about the product below comes from that doc.
- **Comparable breakouts.** The dataset has no spreadsheet or Excel product, so I matched on launch shape instead:
  - **Ghost Pepper.** Native macOS app, local-only, Show HN, crowded field with a well-known incumbent.
  - **cmux.** Native macOS app built for AI agents, Show HN; drew bug reports and keybinding conflicts.
  - **Littlebird.** Closed-source Mac app pitched at AI users, Show HN, founders answering in the thread.
  - **Zerostack.** "Written in pure Rust" headline, no benchmarks, HN #1.
  - **Context Mode.** Closed, free, local tool for agents, Show HN; big headline number that HN doubted.
  - **AgentMail.** Closed, "for agents" infrastructure, Launch HN.
  - **Lightpanda.** A startup reimplementing a giant incumbent runtime (a browser) from scratch for agents. It is the closest in spirit, but its HN threads were about its language choice, not a launch.
- **Volume:** the checklist scanned 1,517 HN and Reddit replies across the first six. I read about 300 comments in full: the head of each thread, plus corpus-wide searches for Excel/spreadsheet, closed source, free forever and business model, "written in Rust", benchmarks, Windows support, telemetry and privacy policy, parity and compatibility, and keybindings.
- **Data limits that matter here:**
  - No spreadsheet product is in the data, and a search for Excel, xlsx and spreadsheet across 32k HN and Reddit comments found almost nothing about spreadsheet engines. So the Excel-specific objections (precision, volatile functions, alternatives such as IronCalc) come from general knowledge and are marked that way.
  - Every comparable succeeded, so the data shows what breakouts were criticised for, not what sank other launches.

## Likely objections, most likely first

### 1. "Your site says 'all Excel formulas, pixel-perfect, numbers always tie'. Your own post says you're not at parity. Which is it? Show me the coverage list."
- **Seen on comparables:** doubts about the headline claim came up on 5 of 6 comparables. It was the main disagreement on Context Mode ("the marketing claim of over 90% savings vs. HN's doubts about the benchmark assumptions", per its case file). On Lightpanda, the reply HN pointed people to was the page saying exactly what it does and doesn't do:
  - Lightpanda: "This table is informative as to exactly what lightpanda is" ([HN](https://news.ycombinator.com/item?id=46586946))
  - Context Mode: "I tried the Hackernews example from the docs, but its tools don't seem to trigger reliably." ([HN](https://news.ycombinator.com/item?id=47150132))
- **Does it apply to you?** Yes, and strongly. `PRODUCT.md` says so itself under Known limitations: the site says "all Excel formulas / fully compatible / all Excel styling / pixel-perfect", while the founder says "isn't done… not at Excel parity". The site also lists charts and pivots as "editing coming soon" and VBA/macros as not available. That contradicts "everything you can do in Excel" on the same site.
- **Do before launch (tonight):**
  - Strip "all", "every", "pixel-perfect", "fully compatible" and "your numbers always tie" from the site, or qualify each one. Replace them with "aims for full parity; here is where we are".
  - Publish a short compatibility page:
    - functions supported: [fill in: N of ~500 Excel functions, or a list]
    - functions not yet supported: [fill in]
    - what happens when a workbook uses one: [fill in: error cell? warning? refuses to open?]
    - known differences
  - If you have a conformance test corpus (workbooks recalculated in Excel and compared), say how big it is and how you compare: [fill in].
- **Prepared answer:** "Fair catch: the site over-claims and the post is the accurate one. We are not at parity yet. Here is what's supported and what isn't today: [link]. When a workbook uses something we don't support, [fill in: what the user sees]. For the next eight weeks all four of us are only closing these gaps, so please send the workbooks that break."

### 2. "Why not just use Excel for Mac / LibreOffice / Numbers / Google Sheets? And for agents, why not openpyxl or an open-source engine?"
- **Seen on comparables:** "why not X" came up on 5 of 6 comparables, often from the reply with the most sub-replies:
  - Ghost Pepper: "https://handy.computer/ already exists?" ([HN](https://news.ycombinator.com/item?id=47669076))
  - cmux: "have you thought about trying to upstream any of this into Ghostty instead of making an entirely different app?" ([HN](https://news.ycombinator.com/item?id=47080058))
  - On Lightpanda, a browser builder called "yet another new browser in a new language" "a little ridiculous" ([HN](https://news.ycombinator.com/item?id=46166880)).
- **Does it apply to you?** Yes. You are entering the most crowded shelf in software. `PRODUCT.md` says plainly that you are not reinventing spreadsheets. That helps with the "yet another spreadsheet paradigm" crowd, but not with "Excel for Mac already exists".
- **Alternatives a commenter will name** (all from general knowledge, not in the data):
  - Microsoft Excel for Mac, the obvious one
  - Windows Excel in Parallels, the do-nothing option for a Windows-shortcut person on a Mac
  - LibreOffice Calc
  - Apple Numbers
  - Google Sheets
  - for agents: openpyxl or pandas, or LibreOffice headless for recalculation
  - other engines: IronCalc (an open-source spreadsheet engine in Rust) and HyperFormula
- **Do before launch:** add three sentences to the founder's first comment that answer this before anyone asks:
  1. What is wrong with Excel for Mac for your target user. `PRODUCT.md` implies the Windows-shortcut gap; state it concretely.
  2. What an agent gets from a real calculating runtime that openpyxl does not give it (openpyxl reads and writes files but does not recalculate formulas, from general knowledge).
  3. Why not build on an existing open-source engine.
- **Prepared answer:** "Excel for Mac is the incumbent and we respect it. Our users are people who learned on Windows Excel, and [fill in: the concrete Mac Excel pain you have seen]. For agents, a file library can write formulas but can't calculate them; the CLI runs the workbook and returns real values [fill in: confirm this is what the CLI does]. We wrote our own engine because [fill in: why not IronCalc, LibreOffice's engine, etc.]."

### 3. "Closed-source runtime, free forever, no stated funding: what's the catch, and what happens to my workflow when you change your mind?"
- **Seen on comparables:** price and licence came up on 5 of 6 comparables, and on HN closed-source core tooling is a known irritant:
  - "No judgement against trying to monetize valuable work, but in this day and nearly everyone expects free and OSS compilers/interpreters and core tooling." ([HN, Lightpanda thread](https://news.ycombinator.com/item?id=46174508))
  - "LMStudio's proprietary license makes getting permission hard." ([HN, Unsloth Studio thread](https://news.ycombinator.com/item?id=47419955))
  - AgentMail's most-replied comment (12 replies) argued there is no moat: "I am 99% certain I could build to parity in a weekend" ([HN](https://news.ycombinator.com/item?id=46815746)).
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - the product is closed source, with a proprietary "License Agreement"
  - "free forever for everything you can do in Excel or Google Sheets", but nothing about what will cost money
  - "Funding: not stated", and the company is Ledgerline, Inc.
  
  A runtime is exactly the "core tooling" category where HN expects open source. Finance users will also ask whether their employer can legally use it (the licence terms).
- **Do before launch:**
  - Write one paragraph on the business model: what you will charge for [fill in: e.g. team or enterprise features, agent or CLI at scale, support], and whether the free tier is written into the licence or is only a promise.
  - Say whether commercial use is allowed under the License Agreement [fill in].
  - If you are funded, say so; hiding it reads worse than having it.
  - If you plan to open any part (file reader, engine, CLI), say which; if not, say that plainly.
- **Prepared answer:** "The app is free for everything Excel or Sheets can do, and that's in [fill in: licence or just our word]. We make money from [fill in]. The engine is closed for now because [fill in]. Your files are plain .xlsx with no proprietary format, so if we disappear, you open them in Excel and lose nothing."

### 4. "'Unmatched performance', with no numbers? And who cares that it's written in Rust?"
- **Seen on comparables:** questions about performance came up on all 6 comparables. "It's Rust" drew "so what" every time the language was the headline:
  - Zerostack's most-replied comment (14 replies): "what's the point of seeking performance for a software that mostly calls LLMs and waits?" ([HN](https://news.ycombinator.com/item?id=48167434))
  - Zerostack: "Rewriting things in rust is 'cool'… Just for hype and fun." ([HN](https://news.ycombinator.com/item?id=48167548))
  - Lightpanda's most-replied comment (12 replies): "does it really matter to the end user what language it's in if it works well?" ([HN](https://news.ycombinator.com/item?id=46165691))
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - "Performance is described as the main focus… 'unmatched performance'. No benchmarks are given."
  - "Engine written from first principles in Rust" is one of the launch claims.
  
  Unlike Zerostack's critics' point about waiting on an LLM, recalculation speed on big workbooks does matter to finance users. That only lands if you show it.
- **Do before launch:**
  - Delete "unmatched", or put one honest benchmark beside it: [fill in: workbook size, recalc time in Ledgerline vs Excel for Mac vs LibreOffice, machine, method].
  - Lead with what the user gets (open time, recalc time, memory on a big model), not with the language.
  - Have the test workbook ready to share so people can reproduce the numbers.
- **Prepared answer:** "Rust isn't the point; recalculation speed on big models is. On [fill in: workbook] we measure [fill in] on [fill in: machine] against Excel for Mac at [fill in]. The method and workbook are here: [link]. Where we are slower today: [fill in]."

### 5. "A Mac-only app for people who grew up on Windows Excel? Windows version? Which macOS version, and Intel or Apple Silicon?"
- **Seen on comparables:** platform support was the single largest pushback category, raised on all 6 comparables. It was 21.7% of comments on Ghost Pepper and 20% on Littlebird, both Mac-only apps:
  - Littlebird: "Good tool. Any plans for Windows ? It's my main workstation." ([HN](https://news.ycombinator.com/item?id=47493173))
  - Ghost Pepper: "Handy has Windows support." ([HN](https://news.ycombinator.com/item?id=47668947))
- **Does it apply to you?** Yes. The app is Mac-only and no Windows version is mentioned. Minimum OS and hardware are "not stated in launch material" (`PRODUCT.md`, Requirements). The CLI covers Linux, but not Windows. Your stated audience is Windows-trained finance users, and many of them have a Windows workstation at work.
- **Do before launch:**
  - Put minimum macOS version and chip support on the download page [fill in].
  - Put one sentence on Windows in the first comment: plans, or "not planned, because Excel on Windows is already the reference".
  - Say whether the CLI runs on Windows via WSL [check].
- **Prepared answer:** "The app is Mac-only on purpose: Windows Excel users already have Windows Excel, and the gap we're filling is the Mac. The CLI runs on macOS and Linux [fill in: WSL?]. It needs macOS [fill in] on [fill in: Apple Silicon / Intel]."

### 6. "'No middleman', 'nothing leaves your Mac'. But my spreadsheet goes to Claude/OpenAI/Google the moment the AI touches it. How does the AI actually connect?"
- **Seen on comparables:** privacy and security came up on 5 of 6 comparables. It was 24% of comments on Littlebird, the closest closed Mac app for AI users. HN also checks "local" claims:
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a c[loud]…" ([HN](https://news.ycombinator.com/item?id=47494634))
  - A Show HN for a macOS automation tool: "My only criticism is enabling telemetry by default." ([HN](https://news.ycombinator.com/item?id=47936521))
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - claims "we don't collect, process, or transmit your data… no servers, no uploads, no exceptions"
  - also claims the AI "connects directly to your spreadsheet with no middleman"
  - says what the AI provider receives "is not discussed", and the integration mechanism is "not stated"
  
  For finance users, cell data going to an LLM provider is the compliance question. "How does it connect?" (MCP? CLI calls? a plugin? computer use?) will be the top question from agent users.
- **Do before launch:**
  - Write one paragraph and one diagram-level sentence on the AI connection [fill in: mechanism]. Say plainly: "Ledgerline itself sends nothing; when you ask your AI to work on a sheet, the cells it reads go to that AI's provider under your existing account."
  - Say whether the app makes any network calls at all (update checks, crash reports) [fill in]. HN will run Little Snitch on it (from general knowledge).
- **Prepared answer:** "Ledgerline has no servers and sends nothing [fill in: except update checks?]. Your AI connects via [fill in]. Whatever cells your AI reads go to your AI provider, exactly as when you paste them into Claude yourself. If that's not allowed for your data, use the app without the AI."

### 7. "I opened my real model and it broke." Wrong values, missing functions, macros, crashes
- **Seen on comparables:** "tried it and it failed" came up on 5 of 6 comparables, about 10% of comments on cmux, Context Mode and Zerostack:
  - cmux: "Looks like this could be really cool, but it's a buggy mess. Can't switch top tabs, can't close tabs." ([HN](https://news.ycombinator.com/item?id=47082157))
  - Context Mode: "its tools don't seem to trigger reliably" ([HN](https://news.ycombinator.com/item?id=47150132))
- **Does it apply to you?** Yes, by invitation. The founder's post asks for "complicated, ugly" workbooks, and the product is BETA with no VBA/macros and no chart or pivot editing. Real finance models often contain macros, external links, data tables and iterative calculation (from general knowledge). The first replies will be screenshots of a cell that differs from Excel.
- **Do before launch:**
  - Decide what the app does with an `.xlsm` or a macro-bearing file: open read-only, warn, or keep the macros intact on save [fill in]. Say whether round-tripping preserves macros you can't run [check]. Losing someone's VBA on save would be the worst post in the thread.
  - Give a single place to report breakage (an issue tracker or email). The app collects no data, so the thread is your only bug report.
  - Test the download, first launch (signing and notarization [check]) and opening a big workbook on a clean Mac tonight.
- **Prepared answer:** "Thank you, that's exactly what we asked for. Can you share [fill in: the function or feature, or a minimal file] at [link]? Known gaps today: [fill in]. We'd rather hear about it here than have you silently get a wrong number."

### 8. "Windows Excel keybindings on a Mac: what happens to Cmd-C, Cmd-Q and the system shortcuts? Can I remap?"
- **Seen on comparables:** keybinding conflicts were raised on cmux, the one comparable whose users had their own key setups. The maker quoted a user's report: "hotkey overrides - I have some things explicitly unmapped / remapped in my ghostty config that conflict with some cmux keybindings and weren't respected" ([HN](https://news.ycombinator.com/item?id=47083692)). This rests on one comparable plus a clear exposure, so it sits outside the top five.
- **Does it apply to you?** Yes. "Every Windows Excel shortcut is kept in the Mac app" (`PRODUCT.md`, Features 4). Windows Excel relies on Ctrl, Alt-key ribbon sequences and F-keys that macOS takes for itself (from general knowledge). How you resolve those clashes is not in the doc.
- **Do before launch:** add a shortcut page: the mapping (Ctrl to ? on Mac), how Alt ribbon sequences work, which macOS shortcuts win, and whether there is a Mac-native mode [fill in].
- **Prepared answer:** "Ctrl maps to [fill in]; Alt sequences [fill in]; where macOS reserves a key we [fill in]. Full list: [link]."

## Also likely to come up
1. "Spreadsheet errors come from bad models, not from the runtime. This solves a problem nobody in finance has." (the premise, "that is not the bottleneck")
2. "Is the AI writing my formulas? What does 'AI-first spreadsheet' mean, and what's the human/agent toggle actually for?" (is it the same as a familiar thing)
3. "How do you match Excel's floating-point and 15-digit display behaviour, the 1900 leap-year bug, volatile functions and dynamic arrays? Bit-for-bit, or 'close enough'?" (under the hood; the specifics are from general knowledge)
4. "Why write a new engine instead of contributing to IronCalc or LibreOffice's engine?" (why this component; IronCalc is from general knowledge)
5. "For agents, openpyxl plus LibreOffice headless already recalculates a workbook. What does your CLI do that this doesn't?" (named alternative, from general knowledge)
6. "VBA/macros when? Half my workbooks are .xlsm." (wish: the next step, already on your coming-soon list)
7. "Pivot table editing is the thing I actually do all day." (wish, named exactly; currently "coming soon")
8. "What does the CLI do exactly: recalc a workbook and dump values? Diff two workbooks? JSON output?" (wish/question; commands and outputs are "not stated" in `PRODUCT.md`)
9. "I opened a workbook with external links / Power Query and it [fill in: what happens]." (day-one breakage, a typical finance-file feature; from general knowledge)
10. "Here's a cell where Ledgerline says X and Excel says Y." (a wrong result someone will post; most likely on rounding or date maths)
11. "Who is Dana? First name only, no team page, no funding stated." (the makers; Littlebird's founders opened with full names and "AMA!" and got engagement: [HN](https://news.ycombinator.com/item?id=47492696))
12. "Is calling it an 'Excel runtime' going to get you a letter from Microsoft?" (trust/legal; you do have the trademark disclaimer)
13. A thread drifting into Rust vs Zig vs C++. Lightpanda's HN threads were almost entirely a language argument ([HN](https://news.ycombinator.com/item?id=46165691)), so keep one neutral line ready and steer back to workbooks.
14. "Is Ledgerline already taken?" [check: search app stores, trademarks and package registries for the name tonight]

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill, "trying it tonight" | cmux: "Hey, this looks seriously awesome. Love the ideas here" ([HN](https://news.ycombinator.com/item?id=47083596)) | Yes |
| Another real implementation of a huge spec | Lightpanda: "Always impressed to see another implementation of the WHATWG specs." ([HN](https://news.ycombinator.com/item?id=46586589)) | Yes; a second Excel runtime is exactly this |
| The idea, "I was about to build this" | Ghost Pepper: "I was literally getting ready to build, essentially, this. Now it looks like I don't have to!" ([HN](https://news.ycombinator.com/item?id=47666577)) | Yes; agent-runnable Excel is a common wish |
| Light and fast against a bloated incumbent | Zerostack: "RAM footprint: ~8MB… I like this, Claude Code is using multiple gigabytes" ([HN](https://news.ycombinator.com/item?id=48164613)) | Partly; only if you publish numbers |
| Works when tried, a real result | Littlebird: "tried this last week… Good tool." ([HN](https://news.ycombinator.com/item?id=47493173)) | Partly; depends on the workbooks people bring |
| Solid enough for daily use | Lightpanda: "It's solid. Definitely worth a check" ([HN](https://news.ycombinator.com/item?id=46587528)) | Partly |
| Local, no data leaving the machine | Littlebird users asked exactly for this ("any chance you might support a local-first version", [HN](https://news.ycombinator.com/item?id=47494634)) | Yes; no account, no servers |
| Windows shortcuts on a Mac for finance people | inferred from your product | Yes |
| Plain .xlsx, no lock-in. This is also the defenders' answer to "closed source, what if you vanish?" | inferred from your product | Yes |
| A candid founder ("it isn't done", "bring ugly workbooks") who answers in the thread | inferred from your product; Littlebird's founders and engineers posting "AMA!" drew engagement ([HN](https://news.ycombinator.com/item?id=47492886)) | Yes, if Dana stays in the thread all day |

## Launch route
- **How the closest comparables spread:**
  - **Ghost Pepper:** Show HN → caught fire on HN the same day (467 points, 200 comments, "Show HN: Ghost Pepper – Local hold-to-talk speech-to-text for macOS", [HN](https://news.ycombinator.com/item?id=47666024)); ignited by the maker.
  - **Zerostack:** GitHub → HN after 4 days ("Zerostack – A Unix-inspired coding agent written in pure Rust", 575 points, 308 comments, [HN](https://news.ycombinator.com/item?id=48164287)).
  - **Context Mode:** the first Show HN did 84 points ([HN](https://news.ycombinator.com/item?id=47148025)). The follow-up architecture write-up three days later did 570 points and 107 comments ([HN](https://news.ycombinator.com/item?id=47193064)).
  - **cmux:** GitHub → HN after 22 days (198 points, 77 comments).
  - **Littlebird:** Show HN did only 47 points; it caught fire on Product Hunt (#1, 711 votes) with influencer help and an $11M seed behind it.
  - **AgentMail:** Launch HN (169 points), then took off on X through influencer demos.
- **Recommended order:**
  - Show HN tomorrow is right: 4 of 6 comparables caught fire on HN, three of them from the maker's own post.
  - If it stalls, do what Context Mode did: a week later, post a technical write-up. "How we test a second Excel engine against Excel", or a parity or benchmark report, gives HN something to read rather than something to doubt.
  - If you want the Mac and finance crowd rather than engineers, Product Hunt is the second stop (Littlebird's route). It works better with a short demo video, which you don't have (`PRODUCT.md`: no demo video mentioned).
  - X only helps if someone with an audience posts an agent-driving-a-spreadsheet demo (AgentMail's route).
- **Title options, modelled on what carried the comparables** (plain description, platform, one concrete fact; no superlatives):
  - "Show HN: Ledgerline – A second Excel runtime, written from scratch (Mac app + CLI)"
  - "Show HN: Ledgerline – Run Excel workbooks on Mac and Linux, for you or your AI agent"
  - If you have an honest number: "Show HN: Ledgerline – An Excel-compatible engine in Rust, [fill in: N] functions so far"
- **What the first comment should say:** who Dana is (full name or background in one line) and the team; "not at parity, here's the list" with a link; the three-sentence answer to "why not Excel for Mac or LibreOffice"; how the AI connects and what leaves the machine; the business model in one line; what happens with macros; where to report breakage. Write it yourself, in plain words.

## Pre-launch checklist
- [ ] Rewrite the site's absolute claims ("all Excel formulas", "pixel-perfect", "fully compatible", "your numbers always tie", "unmatched performance") so they match the founder's "not at parity". This is the top fix tonight.
- [ ] Publish a compatibility page: supported and unsupported functions and features, and what the user sees on an unsupported one [fill in].
- [ ] One reproducible benchmark with workbook, machine and method, or remove the performance superlatives.
- [ ] One paragraph on how the AI connects [fill in: mechanism] and what data reaches the AI provider; state any network calls the app makes [fill in].
- [ ] One paragraph on the business model and the licence: what will cost money, whether commercial use is allowed, and who funds you.
- [ ] Minimum macOS version and Intel/Apple Silicon support on the download page; one line on Windows.
- [ ] Decide and state how `.xlsm`/macro files are handled on open and on save. Never silently drop VBA.
- [ ] Shortcut mapping page for Windows keybindings on macOS.
- [ ] Download → first launch (signed and notarized? [check]) → open a large real workbook, tested end to end on a clean Mac and a clean Linux box for the CLI. Have CLI install steps and docs ready, because `PRODUCT.md` says none exist.
- [ ] A public place to report breakage (issue tracker or email), linked in the first comment.
- [ ] Name check: search "Ledgerline" across app stores, trademarks and package registries [check].
- [ ] Founder identified beyond a first name, with a team or about page; plan to stay in the thread for the whole first day.
- [ ] Credit: if any part of the engine, file parser or test corpus builds on another project, credit it on the site [check]. Nothing in `PRODUCT.md` says either way.
