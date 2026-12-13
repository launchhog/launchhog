# Launch review: Ledgerline

## In one paragraph
Ledgerline is a second, from-scratch (Rust) runtime for the Excel language. It ships as a native Mac editor and a macOS/Linux CLI, is free, needs no account, runs locally and is closed source. It is meant for Mac-based Excel power users (especially ex-Windows finance people) and for people whose AI agents need to work on real .xlsx files. Expect a sceptical, technical Show HN thread, not a warm one. What will land: "native, local, free, no account, plain .xlsx, Windows keybindings on a Mac", and the founder's honest invitation to bring ugly workbooks. What gets attacked first is your own launch material. The site says "all Excel formulas", "pixel-perfect" and "unmatched performance". The founder's post says you are not at parity, and no numbers are given. HN will put those two sentences side by side within the first hour. Next will come the first workbook that renders or calculates differently from Excel, the "why not Excel for Mac / LibreOffice / Google Sheets" question, "Mac only?", and "closed source and free forever: what is the catch, and how does my AI connect with 'no middleman'?". Most of that you can fix tonight by editing the website copy and writing three short paragraphs.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project. There is no code, site or README, so every statement about the product below comes from that doc.
- **Comparable breakouts.** The dataset has no spreadsheet or Excel product, so I matched on the shape of the launch:
  - **Lightpanda**: a startup rewrote a huge, compatibility-bound runtime (a browser) from scratch, pitched at machines/agents, and claimed big speedups. It is the closest analogue to "second Excel runtime".
  - **AgentMail**: a startup, closed source, launched on HN. It is "the human tool, but for agents".
  - **Littlebird**: a startup, closed source, desktop app, Show HN. The thread was dominated by privacy and "Windows?".
  - **context-mode**: free, closed/source-available, Show HN, with headline numbers that HN asked it to prove.
  - **cmux**: a native macOS app replacing a tool people already use, Show HN.
  - **Apfel**: a free, local, Mac-only Show HN (743 points).
- **Reading:** the checklist scanned about 1,600 HN/Reddit replies across these six. I read about 150 top or targeted comments in full, plus a corpus-wide grep for Excel/spreadsheet threads.
- **Data limits that matter here:**
  - None of the 354 products is a spreadsheet, so there is no direct evidence on how finance or Excel users react. Anything about Excel users specifically is marked general knowledge.
  - Every comparable succeeded.
  - Only 2 of 6 comparables are closed source. Lightpanda is AGPL, so its thread is friendlier on trust than yours will be.

## The product itself
- **Who it is for, and what they do today:**
  - Mac users who live in Excel. Today they use Excel for Mac, a Windows VM running Windows Excel, Numbers, Google Sheets or LibreOffice (general knowledge, not in the data).
  - Agent users who need to read and recalculate .xlsx. Today they use Python libraries (openpyxl/pandas, which read stored values and do not recalculate formulas), headless LibreOffice for recalculation, or Excel itself driven by a computer-use agent (general knowledge).
- **Is the need real? Mixed.** No spreadsheet product is in the data, so I can only read how people reacted to "a new runtime that replaces the one you already use".
  - In the roughly 150 comparable comments I read, about 6 clearly say "I need this / this would replace X for me". Lightpanda: "This would be huge @ my company because we have upwards of 60 instances of Chrome in one test" ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalhul0/)). cmux: "I've been looking for something like this." ([HN](https://news.ycombinator.com/item?id=47091352)).
  - About 5 say "I'll stay with what I have" or "this is easy to replicate". cmux: "Good idea, but I don't want to move to another terminal now, will stick with Ghossty" ([HN](https://news.ycombinator.com/item?id=47080522)). AgentMail: "I am 99% certain I could build to parity in a weekend using Cloudflare without the the pricing limitations." ([HN](https://news.ycombinator.com/item?id=46815746)).
  - My inference: the Mac-Excel pain is real and long-standing (general knowledge). But switching away from the official runtime only happens once compatibility is proven, which is exactly where you are weakest today.
- **Already out there** (all general knowledge, not in the data):
  - **Excel for Mac:** you are ahead on Windows keybindings, a free price and a CLI; you are behind on parity, VBA, pivots, charts and collaboration.
  - **Windows Excel in a VM:** you are ahead on being native and free; you are behind on everything else.
  - **Google Sheets:** you are ahead on local, native and plain .xlsx; you are behind on collaboration.
  - **LibreOffice Calc:** it is open source and cross-platform. You are ahead on Excel keybindings and being native on Mac; you are behind on openness and Windows.
  - **Open-source Excel-formula engines** for the CLI/agent use, e.g. IronCalc (Rust), HyperFormula, Python `formulas`/`pycel`. They are open; you claim broader fidelity, but cannot show it yet.
- **What got comparables picked up:**
  - **A concrete, repeatable claim people could test.** Lightpanda's speed and memory numbers carried it; context-mode's "315 KB → 5.4 KB". You: **partly**. "Bring your ugly workbook" is testable, but you have no numbers.
  - **Zero-setup first run.** Apfel's "no model download, no API key". You: **have it** (download, no account).
  - **Makers answering in the thread** (Littlebird founders and engineers each posted "AMA!", context-mode fixed bugs in the thread). You: **planned**. Have all four engineers in the thread.
  - **An influencer or famous repost.** cmux got Mitchell Hashimoto, AgentMail got Matt Shumer. You: **missing** `[fill in: anyone in the Excel/finance or Mac community who would try it on launch day]`.
- **What would stop a willing user:**
  - Unknown fidelity on *their* workbook, and whether saving in Ledgerline damages anything it does not support (VBA, pivots, charts).
  - Mac only for the app.
  - No docs for the AI connection or the CLI install.
  - Trust in a closed-source app making "no data leaves" claims.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ The site's claims contradict the founder's post: "all Excel formulas", "pixel-perfect", "fully Excel-compatible" vs "not at Excel parity". There is no list of what is and isn't supported. | `PRODUCT.md` "Claims" vs "Known limitations"; Lightpanda had to answer "many websites and scripts already work, while others do not" | Hurts trust in everything else (obj. 1) | Rewrite site claims tonight; publish a supported/unsupported functions and features list `[fill in]` (a few hours) |
| ★ Unknown what happens to things Ledgerline can't edit (VBA/macros, pivots, charts, anything else unsupported) when a user saves | `PRODUCT.md` promises "full round-trip fidelity" but VBA is "coming soon"; `[check: does save preserve unsupported parts untouched?]` | Blocks adoption: silent data loss on a finance model kills it | Verify; warn on open/save when a file has unsupported parts; state the behaviour on the site (1–3 days if code changes) (obj. 2) |
| ★ The AI connection is undocumented: "no middleman", but no mechanism and no setup steps | `PRODUCT.md` "Bring your own AI": "exact integration mechanism … not stated" | Blocks the agent half of the pitch (obj. 6) | One doc page: how Claude/Codex/Gemini reach the workbook, the exact steps, and what the provider receives (half a day) |
| Mac-only app for an audience defined by Windows Excel habits; no minimum macOS stated | `PRODUCT.md` "Requirements"; platform requests on 6/6 comparables | Hurts (obj. 4) | State minimum macOS / chip `[fill in]` and an honest Windows answer |
| No numbers behind "unmatched performance" / "faster every week" | `PRODUCT.md` "No benchmarks are given"; context-mode asked to "confirm the token savings data" | Hurts (obj. 7) | One reproducible benchmark vs Excel on a named workbook, or drop the adjective (1 day) |
| No docs, no demo video, no CLI install steps | `PRODUCT.md` "What we have ready" | Hurts the CLI/agent audience most | CLI quickstart with one example command `[fill in]`; 60-second video of an ugly workbook opening (half a day) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five appeared in the real thread, and about one in three of the rest.

### 1. "Your site says 'all Excel formulas' and 'pixel-perfect', your post says you're not at parity. Which is it, and where's the list?"
- **How likely:** Very likely. The claims contradict each other in your own material; headline-claim doubt hit 4 of 6 comparables, and the from-scratch runtime comparable (Lightpanda) spent its thread on coverage.
- **Seen on comparables:**
  - Lightpanda: the maker had to concede "Web APIs and CDP specifications are huge, so this is still a work in progess. Many websites and scripts already work, while others do not, it really depends on the case." ([HN](https://news.ycombinator.com/item?id=46587100)).
  - context-mode: "can you confirm the token savings data?" ([HN](https://news.ycombinator.com/item?id=47148209)).
  - Apfel: "Extremely oversold landing page, very marketing heavy for what it is." ([HN](https://news.ycombinator.com/item?id=47627387)).
- **Does it apply to you?** Yes. `PRODUCT.md` itself notes that "all Excel formulas / fully compatible" "differs from" the founder's "isn't done".
- **Do before launch:**
  - Change the site tonight. Use "Excel-compatible, and closing the gaps weekly" instead of "all / pixel-perfect / fully".
  - Publish a coverage page: functions supported `[fill in: count of N]`, and features not yet supported (VBA, chart/pivot editing, multiplayer, `[fill in: others]`).
  - If you run a conformance suite, give the pass rate and how it is measured `[fill in]`.
- **Prepared answer:** "Fair catch. The site overstated it and we've fixed the wording. We're not at parity yet. Here is the list of what's supported and what isn't [link]. For the next eight weeks all four of us are working only on closing those gaps, so please send the workbook that breaks."

### 2. "I opened my real model and it broke: wrong number, missing formatting, or it ate my macros on save."
- **How likely:** Very likely. "Tried it and it failed" appeared on 5 of 6 comparables (avg 8.5% of replies), and you are explicitly asking people to bring complicated, ugly workbooks to a beta.
- **Seen on comparables:**
  - cmux: "Looks like this could be really cool, but it's a buggy mess." ([HN](https://news.ycombinator.com/item?id=47082157)).
  - Lightpanda's top Reddit replies were compatibility checks: "Interesting, have you tried using it for selenium for scraping dynamic websites?" (100 pts, [Reddit](https://www.reddit.com/comments/1rui22u/_/oaldxxt/)) and "Currently not compatible w/ selenium." ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalfj0g/)).
- **Does it apply to you?** Yes. The app is beta, VBA and pivot/chart editing are missing, and you promise "full round-trip … your numbers always tie". Whether saving preserves unsupported parts is not stated: `[check]`.
- **Do before launch:**
  - Tonight, open and re-save your own worst test workbooks (macros, pivots, charts, external links, conditional formatting) and diff them in Excel.
  - If anything is dropped, add a warning on open ("this file contains macros/pivots Ledgerline can't edit yet; saving will …") or block saving those files.
  - Put one bug-report link (with "attach the file if you can") in the app and the first comment.
- **Prepared answer:** "Thanks, this is exactly what we asked for. Can you share the file or the formula? [fill in: where to send it, and your privacy promise for uploaded files]. Known gaps today: [link to list]. On save, unsupported parts are [fill in: preserved / dropped with a warning]."

### 3. "Why not just use Excel for Mac, LibreOffice, Numbers or Google Sheets? And for agents, openpyxl or headless LibreOffice?"
- **How likely:** Likely. "Why not X" appeared on 5 of 6 comparables (avg 6.4%), and "I'll stay with my current tool" was a head-of-thread reply on cmux. The specific Excel names are general knowledge, because no comparable is a spreadsheet.
- **Seen on comparables:**
  - cmux: "have you thought about trying to upstream any of this into Ghostty instead of making an entirely different app?" ([HN](https://news.ycombinator.com/item?id=47080058)).
  - AgentMail: "Looks like SES + api access, isn’t Amazon offering that already?" ([HN](https://news.ycombinator.com/item?id=46814618)).
- **Does it apply to you?** Yes. The most obvious alternative is the original: Excel for Mac exists, and your target users already have it or a VM.
- **Do before launch:** Add three lines to the site or the first comment: what you do that Excel for Mac doesn't (Windows keybindings, free, CLI on Linux, `[fill in: speed numbers if you have them]`), and what it does that you don't yet (VBA, pivots, collaboration).
- **Prepared answer:** "If Excel for Mac works for you, keep using it; we read and write the same .xlsx so there's no lock-in. We built Ledgerline for people who learned on Windows Excel and hate the Mac keymap, and for running workbooks from a CLI or an agent on macOS/Linux, where Excel doesn't run."

### 4. "Mac only? The people with Windows Excel muscle memory are on Windows. And which macOS do I need?"
- **How likely:** Likely. Platform and format questions were the largest bucket, on 6 of 6 comparables (avg 10.1%); Littlebird drew 20% and Apfel 18%. The exposure is clear.
- **Seen on comparables:**
  - Littlebird: "Good tool. Any plans for Windows ? It's my main workstation." ([HN](https://news.ycombinator.com/item?id=47493173)).
  - Apfel: "Is this for Tahoe only? I’m still clutching onto Sequoia" ([HN](https://news.ycombinator.com/item?id=47626455)).
- **Does it apply to you?** Yes. The app is Mac-only; minimum OS and hardware are "not stated" (`PRODUCT.md`, Requirements).
- **Do before launch:** Put minimum macOS and Apple Silicon/Intel support on the download page `[fill in]`. Say whether a Linux GUI or Windows build is planned `[fill in]`.
- **Prepared answer:** "Windows users already have the real Excel; we started where the Excel experience is worst, on Mac. The engine itself isn't Mac-only: the CLI runs on Linux today. A Windows app is [fill in: planned / not planned]."

### 5. "Closed source, 'free forever', 'we don't collect anything'. What's the business model, and how do I verify that?"
- **How likely:** Likely. Privacy appeared on 5 of 6 comparables (avg 8.8%) and price/licence on 5 of 6 (5.8%). You are closed source with no stated revenue model. Your trust exposure is higher than most comparables, which were open source.
- **Seen on comparables:**
  - Littlebird: "I'm loathe to essentially send screenshots/summaries/etc of all my activity to a cloud solution, regardless of any claims you make about encryption." ([HN](https://news.ycombinator.com/item?id=47494634)).
  - AgentMail's top reply was the moat/pricing challenge quoted above ([HN](https://news.ycombinator.com/item?id=46815746)).
- **Does it apply to you?** Yes. `PRODUCT.md`: closed source, proprietary licence; "free forever for everything you can do in Excel or Google Sheets", but nothing said about what will be paid; funding "not stated".
- **Do before launch:**
  - Say in the first comment what you will charge for `[fill in]` and how the company is funded `[fill in]`.
  - Say whether the app makes any network calls at all (update checks, crash reports) `[fill in]`, so users can confirm with a firewall.
  - Read your own License Agreement for anything that contradicts "free forever".
- **Prepared answer:** "Everything you can do in Excel stays free; we plan to charge for [fill in]. The app makes [fill in: no / only update-check] network requests; watch it with Little Snitch or a firewall and tell us if you see anything else. We're closed source for now because [fill in]."

### 6. "How does my AI actually connect with 'no middleman'? MCP, CLI, a local port? And doesn't my workbook go to Anthropic/OpenAI anyway?"
- **How likely:** Possible to Likely. "How does it work" questions appeared on 5 of 6 comparables (avg 6.9%), and Apfel's top negative reply was about a local port. Your mechanism is entirely unstated.
- **Seen on comparables:**
  - Apfel: "The danger is when they expose that, even on a loop port, to every other application on your system, including the browser." ([HN](https://news.ycombinator.com/item?id=47625563)).
  - Apfel: "Anyone tried using this as a sub-agent for a more capable model like Claude/Codex?" ([HN](https://news.ycombinator.com/item?id=47625263)).
- **Does it apply to you?** Yes. "Local-only … no servers" sits next to "bring your own Claude, Codex or Gemini", and the integration mechanism and setup steps are "not stated" (`PRODUCT.md`).
- **Do before launch:** Write one paragraph on the mechanism and the steps `[fill in]`. State plainly: "Ledgerline sends nothing; whatever your AI reads from the sheet goes to your AI provider under your account's terms." If there is a local server or port, say what can reach it `[fill in]`.
- **Prepared answer:** "Your agent talks to Ledgerline via [fill in], on your machine; we run no servers. Cells your agent reads go to whichever model provider you use, the same as pasting them into the chat. That part isn't ours to promise."

### 7. "'Written in Rust' and 'unmatched performance'. Numbers? Does the language even matter to me?"
- **How likely:** Possible. The language debate swallowed Lightpanda's HN threads, and claim doubt appeared on 4 of 6. But you aren't leading with Rust in the title.
- **Seen on comparables:**
  - Lightpanda: "has there ever been a project that became popular and/or successful because of its programming language? does it really matter to the end user what language it's in if it works well?" (12 replies, [HN](https://news.ycombinator.com/item?id=46165691)).
  - context-mode: "A lot of the claimed saving assumes specific usage patterns." ([Reddit](https://www.reddit.com/comments/1t8461y/_/okto6py/)).
- **Does it apply to you?** Yes. Performance is "the main focus" and "unmatched", but "no benchmarks are given".
- **Do before launch:** Either publish one reproducible number (recalculation time of a named large workbook vs Excel for Mac on the same machine `[fill in]`) or drop "unmatched". Keep "Rust" out of the title.
- **Prepared answer:** "Rust matters to you only as speed and no crashes. Here's [fill in: workbook, rows, recalc time vs Excel, machine]. If you have a slow workbook, send it and we'll add it to the benchmark set."

### 8. "The landing page oversells: human/agent toggle, 'forged by and for the Excel community', 'pixel-perfect'."
- **How likely:** Possible. Site and launch-post complaints appeared on 3 to 4 of 6 comparables at low shares, and your copy contains several superlatives.
- **Seen on comparables:**
  - Apfel: "You can actually make nice looking landing pages that are about 10% the size of this and more straightforward" ([HN](https://news.ycombinator.com/item?id=47627387)).
  - AgentMail: "Dafuq does an email website need WebGL for?" ([HN](https://news.ycombinator.com/item?id=46812828)).
- **Does it apply to you?** Partly. These are the superlatives listed in `PRODUCT.md`; I could not see the site itself.
- **Do before launch:** Test the site with JS-heavy features off and on mobile `[check]`. Cut adjectives, and lead with a screenshot of a gnarly real workbook open in the app.
- **Prepared answer:** "Fair. We've toned the copy down. The coverage list [link] is the honest version."

## Also likely to come up
1. "Who is 'Dana'? A first name and 'three cities' isn't a team page. Who's funding this?" (who-is-behind on 2/6 comparables; `PRODUCT.md` gives first name only and no funding.) Post full names and backgrounds in the first comment.
2. "Why build yet another engine instead of contributing to IronCalc or LibreOffice?" This mirrors "I think it's a little ridiculous to build yet another new browser in a new language when so many amazing pieces are just sitting around ready for someone to use." ([HN](https://news.ycombinator.com/item?id=46166880)). The engine names are general knowledge.
3. "Agents can already edit xlsx with openpyxl, so why do they need a spreadsheet app?" (premise). Your answer is recalculation; say it in one line.
4. "Why make it for humans *and* agents? Pick one." This mirrors "Hold on, why can't humans have a 100x better browser?" ([HN](https://news.ycombinator.com/item?id=46168035)).
5. "How do you match Excel's quirks: floating-point display, the 1900 leap-year date bug, volatile functions, iterative calc, dynamic arrays/LAMBDA?" (under the hood; the specific quirks are general knowledge).
6. "Side-by-side screenshot: same file in Excel and Ledgerline, and the conditional formatting/fonts differ, so not 'pixel-perfect'." (Showcase scrutiny; demo_scrutiny appeared on 3/6.)
7. "Windows build, VBA, and pivot-table editing: when?" (the three asks, named exactly; two are on your own "coming soon" list.)
8. "Mac has no Insert key and Ctrl vs Cmd clashes with system shortcuts. How do the Windows keybindings actually map?" (`PRODUCT.md` says "every Windows Excel shortcut is kept", with no mapping given.)
9. "No collaboration means no use at my firm, where everything lives in SharePoint/OneDrive." (Multiplayer is "coming soon"; the SharePoint/OneDrive detail is general knowledge.)
10. "Is the app signed and notarized? Is the CLI on Homebrew, or a curl | sh?" This echoes "A serious project would do the work to be delivered via the native homebrew repository" ([HN](https://news.ycombinator.com/item?id=47626202)). CLI install steps are not stated.
11. "How big can a workbook get: 1M rows, 200 MB files?" (performance appeared on 6/6 comparables at low shares; no limits are stated.)
12. Thread drift: a long sub-thread about how bad Excel for Mac is, or about Microsoft. Prepare one neutral line ("we're not affiliated with Microsoft and we're fans of Excel") and don't join the pile-on.

The name "Ledgerline" could not be checked offline: `[check: existing products, apps or trademarks named Ledgerline/Ledger Line, and App Store search collisions]`.

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill, "trying it tonight" | cmux: "Hey, this looks seriously awesome." ([HN](https://news.ycombinator.com/item?id=47083596)) | Yes |
| Local, nothing leaves the machine | Apfel: "I like the approach of running everything locally." ([HN](https://news.ycombinator.com/item?id=47625979)) | Yes, once you say how to verify it |
| The idea, "been looking for this" | cmux: "I've been looking for something like this." ([HN](https://news.ycombinator.com/item?id=47091352)); Littlebird: "Feels obvious in hindsight - cool stuff" ([HN](https://news.ycombinator.com/item?id=47496392)) | Yes |
| Replaces something painful in my own work | Lightpanda: "This would be huge @ my company…" ([Reddit](https://www.reddit.com/comments/1rui22u/_/oalhul0/)) | Partly: depends on fidelity on their file |
| Native, not Electron | cmux case summary: on Product Hunt "being native rather than Electron is praised repeatedly" (case file, not a single quote) | Yes |
| Works when tried | Lightpanda: "It's solid. Definitely worth a check" ([HN](https://news.ycombinator.com/item?id=46587528)) | Partly: beta |
| Speed (the defenders' answer to "does the language matter") | "Developers use it because it’s fast." ([HN](https://news.ycombinator.com/item?id=46165769)) | Partly: only if you show numbers |
| Windows Excel keybindings on a Mac | Inferred from your product | Yes |
| Plain .xlsx, no new format, no account | Inferred from your product | Yes |
| Running Excel workbooks from a CLI on Linux / in agent pipelines | Inferred from your product | Yes, if the CLI quickstart exists on launch day |

## Launch route
- **How the closest comparables spread:**
  - **Apfel:** Show HN → HN the same day, carried by the maker. "Show HN: Apfel – The free AI already on your Mac", 743 points, 157 comments ([HN](https://news.ycombinator.com/item?id=47624645)).
  - **context-mode:** Show HN first, 84 points ([HN](https://news.ycombinator.com/item?id=47148025)). Three days later an architecture write-up with a number in the title, "MCP server that reduces Claude Code context consumption by 98%", got 570 points ([HN](https://news.ycombinator.com/item?id=47193064)).
  - **cmux:** GitHub → Show HN, 198 points ([HN](https://news.ycombinator.com/item?id=47079718)), then a repost by Ghostty's creator.
  - **Littlebird:** Show HN, 47 points, with the founders posting "AMA!" ([HN](https://news.ycombinator.com/item?id=47492649)). It caught fire three days later on Product Hunt through Chris Messina (#1, 711 votes).
  - **AgentMail:** Launch HN, 169 points ([HN](https://news.ycombinator.com/item?id=46812608)), then ignited on X via an influencer demo.
  - **Lightpanda:** went viral through an X post (753K views). Its HN threads were about Zig, not the product.
- **Recommended order:**
  - Show HN as planned. Four of six closest comparables started there, and HN is where a technical "second runtime" gets tested properly.
  - If the first post is only moderate, follow context-mode's pattern a few days later: a technical write-up with a concrete, measured title (how you test formula parity, or a recalc benchmark).
  - Don't write a "why we chose Rust" post. On Lightpanda that turned the thread into a language war.
  - If someone in the Excel/finance or Mac community has an audience, ask them to try it on launch day. Two comparables ignited only after such a repost.
  - Excel-specific communities (r/excel, finance forums) are general knowledge, not in the data. Go there after the site's claims are fixed.
- **First post title options** (modelled on Apfel's and cmux's plain, concrete titles; no superlatives):
  - "Show HN: Ledgerline – a second Excel-compatible runtime (native Mac app + CLI)"
  - "Show HN: Ledgerline – run and edit Excel workbooks on Mac with Windows Excel keybindings"
  - "Show HN: Ledgerline – an Excel formula engine from scratch, for people and their agents"
- **What the first comment should say:**
  - Who you are, with full names.
  - "We are not at parity", with a link to the coverage list.
  - What happens on save to features you don't support.
  - How the AI connects, and what leaves the machine (nothing from you; your AI provider sees what your agent reads).
  - What will cost money later.
  - "Send us the ugliest workbook you have", with where to send it.

## Pre-launch checklist
1. ★ Rewrite "all Excel formulas / pixel-perfect / fully compatible / unmatched" on the site to match the founder's "not at parity". Publish a supported/unsupported list `[fill in]`.
2. ★ Test opening and re-saving workbooks with macros, pivots, charts and external links. Make sure nothing is silently dropped; add a warning if it is. State the behaviour publicly.
3. ★ Publish the AI-connection page: mechanism, setup steps, what the AI provider receives, any local port and who can reach it `[fill in]`.
4. State minimum macOS and chip support, and your Windows answer.
5. State the business model, funding and the app's network behaviour (update checks, crash reports) `[fill in]`. Check the License Agreement doesn't contradict "free forever".
6. Ship a CLI quickstart with one real command and its output `[fill in]`, plus a 60-second video of a messy real workbook opening.
7. One benchmark with a named workbook and machine, or remove "unmatched performance".
8. Full names of the makers in the first comment; all four engineers in the thread on launch day.
9. Test the download, notarization/Gatekeeper prompt, and first launch on a clean Mac; test the website on mobile and under load.
10. Check the name "Ledgerline" for collisions `[check]`.
11. No project credit issue is apparent: the engine is described as written from scratch, and the Microsoft trademark disclaimer is present. Keep the disclaimer visible.
