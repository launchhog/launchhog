# Launch review
**Product:** Partsmith, an open-source harness that lets your coding agent design 3D parts as code

## In one paragraph
Partsmith is a free, MIT-licensed repo you clone and drive with Claude Code or Codex: the agent writes one build123d Python script per part, the harness regenerates STEP/STL/DXF/GLB/topology/URDF from it, and a local viewer lets you copy `@part[...]` face and edge handles back into the prompt. It is for software people who find CAD hard. **Short answer to "is it ready to share?": the repo is shareable, but the launch material is not.** The idea, the face/edge-reference trick and the "script per part, regenerate the files" recipe will land. What gets attacked first on Reddit and HN is predictable from comparables: (1) "why not just learn CAD or OpenSCAD / ask Claude directly?", (2) "the parts look fine in a GIF, but are the dimensions right?", (3) "this needs a Max plan and burns tokens", (4) "will I get OCP/build123d installed on my machine?", and (5) "I'm not running a stranger's skills without reading them". Today PRODUCT.md has only a demo GIF, no gallery of finished parts, no token or time cost per part, and no supported OS stated, so most of the first five land on real gaps. Spend a few days on a showcase and a measured cost/time table before posting. With no audience, start on Reddit, where an almost identical solo project (Clarvis, 3D printing with an agent) caught fire, then do a Show HN with a write-up. Expect a sceptical mood on both: HN and Reddit lead with "why not X" and doubt, and X without followers will be quiet.

## What I read
- **Your project:** `PRODUCT.md` (the only file in the project folder: no code, README or repo to check, so every claim about the product below comes from that doc).
- **Comparable breakouts** (all solo makers, no funding listed):
  - **Clarvis**: the closest match. An open-source agent skill that turns a sketch or sentence into a printed 3D part. Reddit-first. It has 0 collected comments, so I used only its case file.
  - **ECC (Everything Claude Code)**: a skill/harness bundle for coding agents. 411 comments; it has the best Reddit thread on "should I trust and run a stranger's skills?".
  - **Humanizer** and **/last30days**: single-purpose agent skills that spread from X.
  - **Trails** ("I used Claude Code to … 100 books"): a Show HN where Claude Code did domain work, and output quality was the fight.
  - **isometric.nyc**: a Show HN of a creative domain project "built with coding agents", where readers inspected the output up close.
  - **Jupid** ("File your taxes with Claude Code"): checked, but it has no HN/Reddit replies.
  - **Supporting greps:** context-mode and RTK (token-cost threads), Kitten TTS (Python install failures).
  - I scanned about 450 checklist replies, the case files above, and targeted greps across all 67 products that have comments.
- **Data limits that matter here:**
  - None of the 354 products is a CAD tool with a comment thread. A grep for CAD/build123d/CadQuery/OpenSCAD/Onshape/FreeCAD/URDF across every comment found nothing relevant. So CAD-specific objections are inferred from adjacent launches plus general knowledge, and labelled as such.
  - Every product in the data succeeded, so this shows what breakouts were criticised for, not why launches fail.
  - The local data snapshot says it covers comments up to 2026-04-22.

## The product itself
- **Who it is for, and what they do today:** software engineers and hobby robot/fixture builders who need real CAD files but find Onshape/Fusion-style tools slow to learn. Today they either learn a GUI CAD tool, use code-CAD by hand (OpenSCAD, CadQuery, build123d), or paste prompts into ChatGPT/Claude and copy the script out (general knowledge, not in the data).
- **Is the need real? Mixed, leaning strong for the niche (evidence is indirect).**
  - For: Clarvis's maker-posted "My most useful OpenClaw workflow so far" got 794 points on r/LocalLLaMA (case file). On isometric.nyc, people asked for the method for their own use: "I've been looking for a way to create a similar map for the island I'm living at" ([HN](https://news.ycombinator.com/item?id=46730344)).
  - Against: harness/skill launches draw a "build your own" camp: "Just don’t use it. Learning how to create shit like this is going to be a peak hiring skill in a year or two." (ECC, 79 pts, [Reddit](https://www.reddit.com/comments/1ry4fss/_/obbwso4/)). Agent-produced domain output draws "it's an outsourcing of thinking" pushback: "perhaps you are outsourcing too much critical thought to a statistical model" (Trails, [HN](https://news.ycombinator.com/item?id=46571393)).
  - No CAD thread exists in the data to count either side directly.
- **Already out there** (all from general knowledge, not in the data):
  - **Hand-written code-CAD** (OpenSCAD, CadQuery, build123d itself): free, deterministic, no tokens. You are ahead on "describe it, don't write it", and behind on cost and predictability.
  - **Hosted text-to-CAD services** (e.g. Zoo's Text-to-CAD): no install, no agent subscription. You are ahead on editable source scripts, local files, URDF and face-level edits; behind on zero set-up.
  - **AI features inside commercial CAD** (Onshape, Fusion): you are behind on GUI, constraints and sketching; ahead on version-controlled text source.
  - **The do-nothing option:** ask Claude Code or Codex to "write a build123d script" in an empty folder. What you add over that is the export targets, viewer, face/edge references, snapshots and notes. Say that in one line, because it is the first question.
- **What got comparables picked up:**
  - **A direct, sharp demo.** Clarvis: "send a sketch… without touching the printer". isometric.nyc: a finished, explorable piece. You: partly (one demo GIF, no gallery).
  - **A candid write-up of method and cost.** isometric.nyc published its cost and pipeline, and the case file calls that the key tactic. Trails shared what it learned about the pipeline. You: the recipe is written, but cost and time are missing.
  - **Riding a hot ecosystem.** Clarvis rode OpenClaw. 54 of 79 agent-extension products are tagged "riding a hot ecosystem". You: yes, Claude Code/Codex skills.
  - **Splitting out reusable sub-repos.** Clarvis did this. You: yes, both skills are also standalone repos.
  - **A conversational, first-person title.** Clarvis's second title did 24x better than the first. You: not written yet.
- **What would stop a willing user:**
  - A paid coding-agent plan, and the doc's own warning to use Pro/Max tiers and top models (`PRODUCT.md`, "Getting started" and "Known limitations").
  - Python 3.11 + CAD dependencies + Node for the viewer.
  - Unknown OS support ("not stated in launch material").
  - Unknown time to first result.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No proof the parts are right: one demo GIF, no gallery of finished parts with their prompt, script and dimensions | `PRODUCT.md` "What we have ready"; isometric.nyc and Trails were both taken apart on close inspection of output | Hurts (drives objection 2) | 4–6 example parts in `models/` with prompt, script, STEP and a measured-dimension check; 1–2 days |
| ★ First run unproven: OS support not stated, OCP/build123d wheels + Node + Python 3.11 | `PRODUCT.md` "Requirements" and "Supported operating systems: not stated"; Kitten TTS install failures | Blocks adoption for some | Test the quickstart on clean macOS, Linux and Windows; state results; consider `uv`; 1 day |
| ★ No cost or time per part, only "token-hungry, use Pro/Max" | `PRODUCT.md` "Known limitations"; token threads on context-mode/RTK/ECC | Hurts (objection 3) | Log tokens and minutes for each example part and publish the table; half a day |
| No way for a user to check dimensional accuracy without opening CAD | `PRODUCT.md` describes snapshots and geometry checks done by the agent, nothing user-facing | Hurts | Show measured bounding boxes and key dimensions in the viewer or a check report; size `[fill in]` |
| Positioning vs plain code-CAD and hosted text-to-CAD not stated | No comparison in `PRODUCT.md` | Hurts (objection 1) | A three-line "why not just…" section in the README; 1 hour |
| Skill contents not presented as auditable | Two bundled skills; ECC's top Reddit replies were about prompt injection | Cosmetic to hurts (objection 5) | State what the skills instruct and what commands the agent runs; 1 hour |

This is how people are likely to see the need and the product, read from products that all succeeded; it is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "Why not just learn OpenSCAD/FreeCAD, or ask Claude to write a build123d script myself?"
- **How likely:** Very likely. "Why not X" plus "learn it yourself" came up on 3 of 6 comparables (ECC, isometric.nyc, Trails), and CAD has well-known free code-first alternatives.
- **Seen on comparables:**
  - ECC: "Just don’t use it. Learning how to create shit like this is going to be a peak hiring skill in a year or two." ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obbwso4/), 79 pts)
  - ECC: "I would need extensive convincing just that a markdown file describing your TDD workflow is of any value." ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obdyz83/))
- **Does it apply to you?** Yes. Partsmith is skills + tooling around an agent the user already has (`PRODUCT.md`, "How it works"). The obvious alternatives are OpenSCAD, CadQuery, hand-written build123d, hosted text-to-CAD and GUI CAD (from general knowledge, not in the data).
- **Do before launch:** Add a "Why not just…" section with one line each: what the harness adds over a bare agent prompt (export targets, viewer, `@part[...]` references, snapshots, notes), and when plain OpenSCAD/GUI CAD is the better choice. Credit build123d and OpenCASCADE prominently.
- **Prepared answer:** "If you already know CAD or OpenSCAD, you may not need this. It's for people who don't. You can ask Claude for a build123d script without Partsmith. What the harness adds is the loop: regenerated STEP/STL/URDF, a viewer where you click a face and paste its reference back, and snapshots the agent checks itself. My first attempts without that loop had limited success. [fill in: one concrete before/after example]."

### 2. "Looks great in the GIF. Are the dimensions actually right? LLMs can't do spatial reasoning."
- **How likely:** Very likely. Close inspection of the output hit isometric.nyc, Trails and Humanizer (3 of 6). Your own doc concedes weak spatial awareness.
- **Seen on comparables:**
  - isometric.nyc: "I was extremely excited until I looked closer and realized how many of these look like ... well AI." ([HN](https://news.ycombinator.com/item?id=46724000))
  - Trails: "The actual data or outputs seem to be more or less...trash?" ([HN](https://news.ycombinator.com/item?id=46571393))
- **Does it apply to you?** Yes. `PRODUCT.md` says "LLMs have poor spatial awareness" and that early attempts had "only limited success". The only showcase is a demo GIF, and no benchmarks are claimed.
- **Do before launch:** Ship 4–6 example parts (including one assembly and one URDF robot) with prompt, script, exported files and a table of intended vs measured key dimensions. Include one failure and how a face reference fixed it. Readers trust a shown failure more than a perfect GIF.
- **Prepared answer:** "Fair worry. The model doesn't 'see' well, which is why the loop renders snapshots and runs geometry checks, and why you point at exact faces instead of describing them. Here are [fill in: N] parts with their prompts and measured dimensions, including one it got wrong first. Always check critical dimensions before you print or machine anything."

### 3. "So I need a $200 Max plan and it burns tokens to make a bracket?"
- **How likely:** Very likely. Token cost is a running sore point in agent-tool threads (ECC, context-mode, RTK), and you say it yourself.
- **Seen on comparables:**
  - ECC: "What a disgusting waste of tokens." ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obeahtb/))
  - RTK: "I’ve definitely watched Claude burn tokens on progress bars and 200 passing tests." ([Reddit](https://www.reddit.com/comments/1rjkf9r/_/o8drqxg/))
- **Does it apply to you?** Yes. `PRODUCT.md` says the workflow "will burn through tokens", recommends Pro/Max plans, and recommends GPT-5.4 xhigh / Claude Opus 4.6+.
- **Do before launch:** Measure and publish tokens, minutes and (on API pricing) rough cost for each example part, on the recommended model and on one cheaper model. Say plainly which parts work on a cheaper tier.
- **Prepared answer:** "Yes, it's token-heavy. Here are real numbers: [fill in: tokens/time per example part, per model]. Simple parts [fill in: whether they work on cheaper models]. Partsmith itself is free and MIT; the cost is your agent usage."

### 4. "Will this even install on my machine? Which OS? OCP wheels are a pain."
- **How likely:** Likely. Install and platform pushback hit Kitten TTS (a Python install) and ECC. Your OS support is unstated, and the stack is Python 3.11 + CAD dependencies + Node.
- **Seen on comparables:**
  - Kitten TTS: "on latest debian stable it bails out with dep issues when installing" ([Reddit](https://www.reddit.com/comments/1r8pztp/_/o67c72x/))
  - Kitten TTS: "I literally run out of disk trying to install this on Linux." ([HN](https://news.ycombinator.com/item?id=47447632))
- **Does it apply to you?** Partly, and unverified. The quickstart uses `python3.11 -m venv` + `pip install -r requirements-cad.txt` + `npm install` (`PRODUCT.md`, "Getting started"). Supported OS and time to first result are "not stated". [check: whether the OCP/build123d wheels install cleanly on Windows, Apple Silicon and Python versions other than 3.11]
- **Do before launch:** Run the quickstart end to end on clean macOS, Linux and Windows machines. List the tested OSes and the install size and time in the README. Fix or document any failure.
- **Prepared answer:** "Tested on [fill in: OS list]. Needs Python 3.11+ and Node for the viewer. If the CAD install fails, please paste the error in an issue; [fill in: known workaround]."

### 5. "Read these skills before you run them: how do I know there's no prompt injection, and what does the agent execute?"
- **How likely:** Likely. This was the top replies on ECC (101 and 49 pts), plus a security-scanner finding on /last30days. Your exposure is moderate: two bundled skills, and the agent runs Python scripts locally.
- **Seen on comparables:**
  - ECC: "Make sure to read the skills and agents (in plain text) before you use them. You never know what prompt injection could be lurking" ([Reddit](https://www.reddit.com/comments/1ry4fss/_/obbtjpz/), 101 pts)
  - ECC: "How do you verify that these repos are safe from prompt injections, supply side attacks, etc?" ([Reddit](https://www.reddit.com/comments/1sapnyb/_/oe01ggw/), 49 pts)
- **Does it apply to you?** Partly. There is no backend, but the agent writes and runs Python, and prompts go to whatever LLM provider you use. No privacy statement beyond that (`PRODUCT.md`, "Where data goes").
- **Do before launch:** Add a short "What runs on your machine" note: what the skills tell the agent to do, which commands it runs, and that nothing goes anywhere except to your agent's provider. Keep the skill files short and readable.
- **Prepared answer:** "Good habit. Both skills are plain files in the repo, [fill in: length], and they tell the agent to [fill in: the commands it runs]. No server, no telemetry [check: confirm no telemetry]. Your prompts go only to whichever agent you already use."

### 6. "This post/README reads AI-written."
- **How likely:** Likely. Drawn on ECC (28 pts), Trails and others. Exposure is unknown until the post is written.
- **Seen on comparables:**
  - ECC: "It’s written by AI so it’s going to give more info than necessary and be out of date a little bit." ([Reddit](https://www.reddit.com/comments/1sj6ke6/_/ofpp2ee/))
  - Trails: "It’s interesting how many of the descriptions have a distinct LLM-style voice." ([HN](https://news.ycombinator.com/item?id=46569769))
- **Does it apply to you?** Unknown. Note that your X post ("say hello to Partsmith…") is in launch-announcement register.
- **Do before launch:** Write the Reddit/HN post and every reply yourself, first person: the Onshape frustration, the Codex attempts that failed, what finally worked. Put links in the post, not "in the comments".
- **Prepared answer:** None needed if the post is yours. If accused, say plainly how you wrote it.

### 7. "Does it work with Cursor / Gemini CLI / a local model, or only Claude Code and Codex?"
- **How likely:** Possible. Platform/client coverage came up on ECC and /last30days. You name Claude Code and Codex "or another agent that can use skills".
- **Seen on comparables:**
  - ECC: "it’s setup in a way to support a broad set of AI tools (Claude Code, Codex, OpenCode, Gemini CLI) but it is lacking any of the optimizations for Claude Code" ([Reddit](https://www.reddit.com/comments/1sapnyb/_/oe18ic7/))
  - Clarvis's case file notes its maker promised "a fully local version" when it caught fire on r/LocalLLaMA.
- **Does it apply to you?** Partly. Agents other than Claude Code/Codex are untested in the doc, and the doc recommends top hosted models.
- **Do before launch:** List the agents you have actually tested, and say what happens on smaller or local models [fill in].
- **Prepared answer:** "Tested with [fill in]. Local models: [fill in: tried or not, result]."

## Also likely to come up
1. "Doesn't this de-skill people? Learn CAD properly." (premise; Trails and isometric.nyc threads turned on outsourcing thinking and craft)
2. "Why build123d and not OpenSCAD or CadQuery?" (component choice; the doc says you recommend build123d over CadQuery but doesn't say why)
3. "How do the `@part[...]` references stay stable when the script changes?" (the mechanism is named in `PRODUCT.md` without being explained)
4. "Zoo's Text-to-CAD / Fusion's AI already does this." (named alternatives, from general knowledge, not in the data)
5. Wishes: "Make it work from a sketch/photo" (Clarvis took sketches), "add slicing/send-to-printer", "export to Onshape/Fusion-native formats" (inferred)
6. "I asked for a 20 mm hole and got 2 cm of nonsense; here's the screenshot." (day-one wrong result someone posts)
7. "What do I do with URDF? Is this for ROS?" (plain question; URDF is unexplained for CAD newbies)
8. "Is the viewer's B-rep loading slow on big assemblies?" (performance question)
9. "Another 'I built a Claude Code skill' post." (hype fatigue; "because of how many "I build XXXX" posts in here" on ECC, [Reddit](https://www.reddit.com/comments/1sapnyb/_/oe6elhv/))
10. "Who's behind this? Any real parts printed or machined with it?" (the maker; show a photo of a real printed part [fill in])
11. "Is 'Partsmith' taken?" [check: search the name for existing products, packages and trademarks before launch]
12. "Will this stay free / MIT?" (it is, per `PRODUCT.md`; say so in the post)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | "This is awesome, thanks for sharing this!" (isometric.nyc, [HN](https://news.ycombinator.com/item?id=46723866)) | Yes |
| The idea: "I have wanted this" | "I've been looking for a way to create a similar map for the island I'm living at" (isometric.nyc, [HN](https://news.ycombinator.com/item?id=46730344)) | Yes |
| It lets one person do what they couldn't before (the defenders' answer to objection 1) | "there's no possible way I could have done this in the before times!" (isometric.nyc, [HN](https://news.ycombinator.com/item?id=46723323)) | Yes |
| A candid, detailed write-up of the method | "Appreciate that writeup. Very detailed insights into the process." (isometric.nyc, [HN](https://news.ycombinator.com/item?id=46722034)) | Partly: write the post as a method story |
| Free, open, local | Clarvis and 41 agent-extension breakouts tagged "Free and open source" (case/category files) | Yes, MIT, no backend |
| Works when tried, with personal results | "I am a happy user of this and have recommended my team also install it." (context-mode, [HN](https://news.ycombinator.com/item?id=47197578)) | Partly: only after the install is verified |
| The "built without writing code" contrast | "I am especially impressed with the “i didn’t write a single line of code” part" (isometric.nyc, [HN](https://news.ycombinator.com/item?id=46723866)) | Yes ("design without drawing") |
| Face/edge references for precise edits | Inferred from your product | Yes |
| Source-controlled, reproducible parts (script per STEP) | Inferred from your product | Yes |
| URDF output for robot builders | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - **Clarvis (closest; solo, no stated audience):** first posted "3D Printing Made Easy (open-source)" on r/ClaudeAI (33 pts) and r/SideProject (1 pt). The next day it reposted with the conversational title "My most useful OpenClaw workflow so far" on r/LocalLLaMA ([794 pts](https://www.reddit.com/comments/1rsk88f)), ignited by the maker within 1 day, and split out sub-repos.
  - **Trails and isometric.nyc:** Show HN by the maker, ignited the same day. "Show HN: I used Claude Code to discover connections between 100 books" got [524 pts](https://news.ycombinator.com/item?id=46567400). "Show HN: isometric.nyc – giant isometric pixel art map of NYC" got [1,325 pts](https://news.ycombinator.com/item?id=46721802), paired with a long cost-and-process write-up.
  - **ECC, Humanizer, /last30days:** X-first. They were carried by launch posts that reached roughly 0.9–1M views (case files). That route needs an existing audience or a big repost.
  - **Agent-extension category:** Reddit is the most common ignition platform (33 of 79), then X (18) and HN (10).
- **Recommended order for you (no audience):**
  1. **Reddit first, one community per day:** r/ClaudeAI or r/codex-style agent subs (where Clarvis started), plus hardware/robotics/3D-printing subs (subreddit choice is general knowledge, not in the data). Post once per community and follow each sub's self-promotion rules.
  2. **Show HN 2–5 days later,** once the install fixes from Reddit feedback are in. Lead with the method story and the example parts, and be in the thread for hours, answering yourself (isometric.nyc's candid replies were a named tactic).
  3. **X last:** your personal account and the prepared post, mainly to share the Reddit/HN links and a short video. Without followers, X alone is unlikely to carry it. If someone with an audience reposts, that is how the X-first comparables spread.
- **First post, title options (first person, modelled on the posts that carried Trails and Clarvis):**
  - "I'm bad at CAD, so I got Codex to design my robot parts as Python scripts (open source)"
  - "Show HN: Partsmith – my coding agent designs 3D parts as build123d scripts, exports STEP/STL/URDF"
  - "My most useful Claude Code workflow so far: text to real CAD files"
- **First comment** should say: who you are, and that you're a solo dev getting back into robotics; what failed before (Onshape, early Codex attempts); the recipe in four lines; real cost and time per part; tested OSes; credit to build123d/OpenCASCADE; and one known failure mode.

## Pre-launch checklist
1. ★ Add 4–6 example parts (one assembly, one URDF robot) with prompts, scripts, exports and intended vs measured dimensions, including one failure and its fix.
2. ★ Test the quickstart end to end on clean macOS, Linux and Windows, and state supported OSes, install size and time to first part. [fill in]
3. ★ Publish tokens, minutes and rough cost per example part, on the recommended model and one cheaper model. [fill in]
4. Credit build123d and OpenCASCADE/OCP prominently in the README.
5. Add a "Why not just OpenSCAD / a bare agent prompt / hosted text-to-CAD?" section.
6. Add a "What runs on your machine" note covering the skill contents, the commands the agent executes, and that data only goes to your agent's provider.
7. Explain `@part[...]` references and URDF in one paragraph each.
8. List the agents you have actually tested (Claude Code, Codex, others). [fill in]
9. Check that the name "Partsmith" isn't already a well-known product, package or trademark. [check]
10. Make sure the demo GIF, repo links and both standalone skill repos resolve on launch day.
11. Write the post and all replies yourself, put links in the post, and post once per community.
12. Have a photo of a real printed or built part ready, if you have one. [fill in]

Follow-ups I can do: draft the Reddit post and the Show HN text, or go deeper on any objection above.
