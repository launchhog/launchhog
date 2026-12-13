# Launch review: Partsmith

## In one paragraph
Partsmith is a free, MIT-licensed harness that turns a terminal coding agent (Claude Code, Codex) into a CAD tool. The agent writes one build123d Python script per part. The harness exports STEP, STL, DXF, GLB, topology data and URDF, and a local viewer lets you copy face and edge references for precise follow-up edits. It is aimed at software engineers who find Onshape-style CAD hard. **Short answer to "is it ready?": almost, but not yet.** The idea and the honest, solo-maker story will land. The first thing people will attack is the output. Every comparable that put LLM output in front of Hacker News had readers zoom in and pick it apart, and right now your launch material has no gallery of finished parts and no numbers. Second, cost: your own doc says it "burns through tokens" and needs Pro/Max plans. Third: "why not just ask Codex to write build123d directly?" Expect the sceptical mood of HN and Reddit, not the warm mood of Product Hunt. Every one of the six comparables was ignited by its own maker with no prior audience, so having no followers does not stop you. Post on Reddit first, then Show HN with a write-up, and treat X as an echo, not a launchpad.

## What I read
- **Your project:** `PRODUCT.md` (the only file; there is no code, README or repo to inspect, so anything about the repo itself is marked `[check: …]`).
- **Comparable breakouts.** None of the 354 products is a CAD or 3D-modelling tool with a comment thread. A search for CAD, build123d, CadQuery, OpenSCAD, Onshape, STEP, STL and URDF across every product's comments (about 55k) returned no relevant hit. So I matched on shape instead:
  - **Clarvis** (solo, open-source agent skill for 3D printing; launched on Reddit; the closest topic, but the data holds only its launch route and no comments)
  - **isometric.nyc** (solo maker used coding agents to make something in a non-software medium; Show HN, 1,325 points)
  - **Trails** (solo, "I used Claude Code to…" applied to a non-code domain; Show HN, 524 points)
  - **SentrySearch** (solo, open-source Python CLI for a new domain; GitHub → Show HN, 438 points)
  - **context-mode** (solo, a coding-agent add-on aimed at Claude Code users; Show HN, 84 → 570 points)
  - **codebase-memory-mcp** (solo, free coding-agent add-on; Reddit, 62 → 307 points)
  - Also used: Nightingale (solo, Python install friction on HN) and StackChan (hobby-robot audience).
  - In total, `yb.py checklist` scanned 736 HN and Reddit replies across the six main comparables. I read roughly 150 of them closely.
- **Data limits that matter here:**
  - No direct CAD comparable has comments, so every objection below is transferred from neighbouring launches and weighted by your exposure.
  - All comparables succeeded, so the data shows what breakouts were criticised for, not why other launches died.
  - The tool reports its data as of 2026-04-22. Since then, expectations of what frontier models can do with geometry have moved.

## Likely objections, most likely first

### 1. "Looks neat, but the parts are junk once you look closely. Show me something that actually fits and prints."
- **Seen on comparables:** 4 of 6. On Trails and isometric.nyc this was the head of the thread.
  - Trails: "The actual data or outputs seem to be more or less...trash?" ([HN](https://news.ycombinator.com/item?id=46571393))
  - isometric.nyc: "I was extremely excited until I looked closer and realized how many of these look like ... well AI." ([HN](https://news.ycombinator.com/item?id=46724000))
  - Trails again: "Feeding a dataset into an LLM and getting it to output something is rather trivial." ([HN](https://news.ycombinator.com/item?id=46570547))
- **Does it apply to you?** Yes, strongly. `PRODUCT.md` says that no benchmarks or numbers are claimed. It also says the maker's early attempts had "only limited success" and that LLMs "have poor spatial awareness". The only showcase is a demo GIF. CAD readers will open your STEP files and check wall thickness, hole sizes, fillets and whether parts mate.
- **Do before launch:**
  - Add an `examples/` gallery of 4–6 real parts of rising difficulty (a bracket, an enclosure with screw bosses, an assembly, a small robot with URDF). For each, include the prompt history, the generated script, the STEP file, the number of iterations, and a photo of the printed or assembled part.
  - Include one failure and what fixed it.
  - Link the gallery in the first line of the post.
- **Prepared answer:** "Fair. Models are weak at spatial reasoning, which is why the loop renders snapshots and runs geometry checks before you see anything. The examples folder has the full prompt history and the STEP files, so you can open them in your own CAD tool. Here is what still goes wrong: [fill in: the failure modes you hit most]."

### 2. "This burns tokens. So it's a free tool that needs a $200/month plan?"
- **Seen on comparables:** 3 of 6, and it runs through the whole coding-agent crowd.
  - A context-mode Reddit thread opens: "I'm on the $200 Max plan and ran out of usage last week in 4 days" ([Reddit](https://www.reddit.com/comments/1rsd5lw/)).
  - codebase-memory-mcp: "Claude burn my tokens, so I found some tools in reddit" ([Reddit](https://www.reddit.com/comments/1rxp2xa/)).
  - Stating the cost up front worked for SentrySearch: "$2.50/hr makes this viable for personal or small-business use cases" ([HN](https://news.ycombinator.com/item?id=47524780)).
- **Does it apply to you?** Yes. `PRODUCT.md` says the workflow "uses a lot of tokens". It recommends GPT-5.4 at xhigh and Claude Opus 4.6+ on Pro/Max plans, but gives no number.
- **Do before launch:** For each gallery part, measure the tokens or plan usage and the wall-clock time, and put a "What it costs" table in the README. Say whether a $20 plan can finish a simple part.
- **Prepared answer:** "Yes, it is token-heavy. Geometry needs strong models and several render-and-check rounds. A simple bracket took [fill in: tokens / % of a plan / minutes] and the robot took [fill in]. Partsmith itself is free and has no server; the cost is your agent plan."

### 3. "Why not just ask Codex to write build123d/CadQuery myself? What does this add?"
- **Seen on comparables:** 4 of 6 drew "why not X" (6.2% of comments on average; 17.7% on codebase-memory-mcp). The do-nothing version came first.
  - context-mode: "I think telling it to run those in a subagent should accomplish the same thing" ([HN](https://news.ycombinator.com/item?id=47204125))
  - codebase-memory-mcp: "How does this compare to Serena mcp?" ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9ky9qu/))
  - context-mode: "This sounds a little bit like rkt?" ([HN](https://news.ycombinator.com/item?id=47198888))
- **Does it apply to you?** Yes. By your own description, Partsmith is a workflow ("a Python script per STEP file; face/edge references; markdown notes; verification with screenshots"). Readers who already use build123d or CadQuery will say they can prompt that themselves. Alternatives they will name (from general knowledge, not in the data):
  - OpenSCAD plus an LLM
  - CadQuery directly
  - Zoo's Text-to-CAD
  - FreeCAD's Python console
  - Onshape FeatureScript
  - "just learn Fusion 360 / Onshape" (the do-nothing option)
- **Do before launch:** Add a three-line "What you get over a bare agent" section near the top of the README: the viewer's stable face and edge handles, the snapshot-plus-geometry-check loop, the URDF skill, and export targets regenerated from source. If you can, show the same prompt with and without the harness.
- **Prepared answer:** "You can, and that is how this started. I asked Codex directly and got limited results. What made it work was the loop around it: you click a face in the viewer and paste its reference instead of describing it, the agent checks its own render, and the scripts stay the source of truth. If you already work fluently in build123d, you may not need it. It is for people who don't."

### 4. "How do the @part face/edge references stay stable after the model is regenerated?"
- **Seen on comparables:** how-it-works questions were the largest bucket overall (7.9% of comments on average; 4 of 6 comparables). They targeted the one mechanism each product named but did not explain.
  - context-mode: "does this mean there is LLM model calls happening in the sandbox?" ([HN](https://news.ycombinator.com/item?id=47148209))
  - isometric.nyc: "So, wait: this is just based on taking the 40 best/most consistent Nano Banana outputs for a prompt" ([HN](https://news.ycombinator.com/item?id=46722629))
- **Does it apply to you?** Yes. `PRODUCT.md` calls the handles "stable" but does not say how. Anyone who knows CAD knows the topological naming problem (faces renumber when an upstream feature changes; from general knowledge). "Geometry checks" is also unexplained.
- **Do before launch:** Add one README paragraph on how a reference is built and resolved, and what happens when the referenced face no longer exists. Add one more on what the geometry checks actually test.
- **Prepared answer:** "A reference is [fill in: how it is derived]. After a rebuild it resolves by [fill in]. If the face is gone, [fill in: error / nearest match / agent asks]. The checks cover [fill in: e.g. bounding box, volume, intersections]."

### 5. "Can I run this with a local model?"
- **Seen on comparables:** 3 of 6 (SentrySearch, codebase-memory-mcp, context-mode). On SentrySearch it became the top request.
  - "Does anyone know of an open weights models that can embed video? Would love to experiment locally with this." ([HN](https://news.ycombinator.com/item?id=47506066))
  - "Is there a local model that this would work with?" ([HN](https://news.ycombinator.com/item?id=47521001))
  - SentrySearch's maker later wrote "The #1 request was local model support." ([HN](https://news.ycombinator.com/item?id=47587873))
- **Does it apply to you?** Yes, and worse than for them. You say "fully local", but the results depend on frontier hosted models. Readers will call "fully local" misleading.
- **Do before launch:** Reword "fully local" to "no Partsmith server; the harness and viewer run locally; your agent's model does the thinking". Try one open model through an agent that supports skills and report the result honestly: [fill in: what happened].
- **Prepared answer:** "The harness and viewer are local and there is no Partsmith backend, but your prompts go to whatever model your agent uses. With [fill in: open model tried], results were [fill in]. Spatial work currently needs the strongest models."

### 6. "Tried it: the OCP/build123d install failed, or the viewer didn't start."
- **Seen on comparables:** 5 of 6 had "tried it and it failed" replies (6.5% average; 13.5% on codebase-memory-mcp, 11.7% on context-mode). Install steps drew attention even when they worked.
  - codebase-memory-mcp: "I was hesitant to install without reviewing it and wasn't sure if I wanted to go through building, installing." ([Reddit](https://www.reddit.com/comments/1rp6pkr/_/o9lt091/))
  - context-mode's HN thread centred on "tools triggering unreliably, hooks that are too aggressive" (case-file summary).
- **Does it apply to you?** Likely. Setup needs Python 3.11 with a venv, the CAD requirements (OpenCASCADE bindings), Node.js for the viewer, plus an agent subscription. `PRODUCT.md` says supported OS and time to first result are "not stated".
- **Do before launch:** Run the quickstart on clean macOS (Apple Silicon), Linux and Windows. State the OS support and the Python versions you tested [check: whether 3.12/3.13 work, or only 3.11]. Consider a one-command setup script. State "time to first part".
- **Prepared answer:** "Tested on [fill in: OS list] with Python [fill in]. If `pip install -r requirements-cad.txt` fails, it is usually [fill in: the OCP wheel issue you hit]. Please open an issue with your OS and I will fix it today."

### 7. "So you never learn CAD, and the world gets more AI slop parts."
- **Seen on comparables:** the premise fight carried the isometric.nyc and Trails threads.
  - "But perhaps you are outsourcing too much critical thought to a statistical model." ([Trails, HN](https://news.ycombinator.com/item?id=46571393))
  - "Upvote for the cool thing I haven’t seen before but cancelled out by this sentiment." ([isometric.nyc, HN](https://news.ycombinator.com/item?id=46723910))
- **Does it apply to you?** Partly. Your pitch ("for CAD newbies", "instead of drawing them by hand") invites it. Engineers on HN care about tolerances and design intent.
- **Do before launch:** Don't frame it as "you never need to learn CAD". Frame it as "you get editable, inspectable source and real STEP files you can take into any CAD tool".
- **Prepared answer:** "It doesn't replace knowing what a good part is. You still check dimensions in the viewer and the STEP file opens in any CAD tool. It removes the hours of learning a GUI before you can make your first bracket."

### 8. "This post/README reads AI-written."
- **Seen on comparables:** 4 of 6 drew launch-post comments (1.5% on average; 4.8% on isometric.nyc).
  - "It’s interesting how many of the descriptions have a distinct LLM-style voice." ([Trails, HN](https://news.ycombinator.com/item?id=46569769))
  - "The LLM that wrote the comment you are replying to has no idea what it is talking about..." ([context-mode, HN](https://news.ycombinator.com/item?id=47209380))
- **Does it apply to you?** Possible. A tool built around coding agents will be suspected of having an agent-written README. [check: README tone.]
- **Do before launch:** Write the post and every reply yourself, in first person. Your real story (getting back into robotics, Onshape felt slow, Codex failed at first) is the best part of the launch.

## Also likely to come up
1. "Why build123d and not OpenSCAD or CadQuery?" (How-it-works questions appeared on 4 of 6 comparables. Your doc says you recommend build123d over CadQuery but not why.)
2. "Is this a model, or the same as Zoo's Text-to-CAD?" (A component readers map to something familiar; Text-to-CAD from general knowledge, not in the data.)
3. "What does it actually do? Show me a use case, not a capability." (SentrySearch: "very cool, anybody have apparent use cases for this?" ([HN](https://news.ycombinator.com/item?id=47505320)))
4. "Which OS? Does OCP even install on Windows/ARM?" (Platform questions on 3 of 6 comparables; your OS support is "not stated".)
5. "Your agent runs generated Python on my machine. How do I sandbox it?" (Privacy and security replies on 3 of 6, 11% on context-mode. You have no stated policy.)
6. "Can it go straight to the slicer and printer?" (The next step in the job. Clarvis's whole pitch was sketch → model → slice → print.)
7. "FreeCAD / Onshape / Fusion plugin or import?" (A named integration. STEP covers the import, but expect the ask.)
8. "Let me use a cheap model for small tweaks and the frontier one only for new parts." (A cost knob; follows from objection 2.)
9. "Are the URDFs usable in ROS/MuJoCo, with inertias and collision meshes?" (`PRODUCT.md` lists links, joints, limits and mesh references, but not inertia. [check])
10. "It modelled an M3 hole at exactly 3.0 mm, and there are overhangs that won't print." (Wrong results people will post: tolerances and printability are where weak spatial reasoning shows.)
11. "What happens when the agent's edit breaks an upstream feature? Can I roll back?" (A what-happens-when question. The answer is git, so say so.)
12. "Assemblies with mates or constraints, or just positioned parts?" (Exactly what "assembly" means is unexplained.)
13. "Another 'X with Claude Code' wrapper this week." (Hype fatigue. The coding-agent add-on niche is crowded: 48 agent-extension products in the data.)
14. "Is the name taken?" ([check: search GitHub, PyPI, npm and trademarks for "Partsmith" before launch.])

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill, "will try it" | "wow, nice one. wanted to search through vids locally, will try it out" ([SentrySearch, Reddit](https://www.reddit.com/comments/1s7u4fr/_/odbye0g/)) | Yes |
| The idea: a real pain made easy | "Solving a "boring" pain point in a brilliant way using "multimodal" AI. Love it." (57 pts, [SentrySearch, Reddit](https://www.reddit.com/comments/1s7u4fr/_/odbyb05/)); on hobby hardware: "the daunting factor of sourcing parts and 3D printing everything from scratch is real" ([StackChan, Reddit](https://www.reddit.com/comments/1qr09hv/_/o43yu5b/)) | Yes |
| Free, open source, runs locally | "is this all done locally? That's incredible." ([SentrySearch, HN](https://news.ycombinator.com/item?id=47506364)) | Partly (MIT and no backend, but the model is hosted) |
| People post their own run | "I'm trying this out with opencode & vibe against Step 3.5 Flash running locally" ([codebase-memory-mcp, Reddit](https://www.reddit.com/comments/1rjt4hh/_/o8fladu/)) | Yes, if the quickstart works |
| "Built by agents, by someone who couldn't do it by hand" story | "I am especially impressed with the “i didn’t write a single line of code” part" ([isometric.nyc, HN](https://news.ycombinator.com/item?id=46723866)) | Yes (your Onshape → Codex story) |
| Defenders on the premise: lowering the barrier is the point | Quoting the maker's own line, "When hard parts become easy, the differentiator becomes love." A commenter added: "Love that." ([isometric.nyc, HN](https://news.ycombinator.com/item?id=46722470)) | Yes |
| The maker answering candidly in the thread | isometric.nyc's case file lists "Proactively admitted flaws in the comments" as a key tactic; context-mode answered every question and fixed bugs on the spot (case file) | Yes, if you stay in the thread |
| Clicking a face and pasting its reference | Inferred from your product: the most distinctive, demo-able feature | Yes |
| Real STEP/URDF output from version-controlled scripts | Inferred from your product: engineers like files they can open in their own tools | Yes |
| URDF for hobby robots | Inferred from your product: an unusual export for a text-to-CAD tool | Yes |

## Launch route
- **How the closest comparables spread.** All six were ignited by their own maker, with no famous founder and no influencer start:
  - **Clarvis** (3D printing): "3D Printing Made Easy (open-source)" got 33 points on r/ClaudeAI and 1 on r/SideProject. The next day the conversational re-title "My most useful OpenClaw workflow so far" got 794 points on r/LocalLLaMA ([Reddit](https://www.reddit.com/comments/1rsk88f)). It helped that it mentioned burning through Max plans and plans for a local version.
  - **codebase-memory-mcp**: 62 points on r/LocalLLaMA. A week later, reframed for Claude Code users, it got 307 points on r/ClaudeAI ([Reddit](https://www.reddit.com/comments/1rp6pkr/)) and ignited 8 days after launch.
  - **context-mode**: a Show HN of the repo got 84 points. Three days later the architecture write-up got 570 points ([HN](https://news.ycombinator.com/item?id=47193064)).
  - **Trails**: "Show HN: I used Claude Code to discover connections between 100 books", 524 points, same day ([HN](https://news.ycombinator.com/item?id=46567400)).
  - **isometric.nyc**: Show HN plus a long process write-up, 1,325 points, same day ([HN](https://news.ycombinator.com/item?id=46721802)).
  - **SentrySearch**: GitHub first, then Show HN a week later, 438 points ([HN](https://news.ycombinator.com/item?id=47503617)).
- **Recommended order for you** (inference from the routes above):
  1. **Reddit first.** Use r/ClaudeAI or r/ClaudeCode (and r/codex [check: that it exists and allows this]) for the agent crowd, then a hobbyist community where people make physical parts. From general knowledge, not in the data: r/functionalprint, r/robotics, r/3Dprinting; check each one's self-promotion rules. Post once per community and title it for that community, as codebase-memory-mcp did. Avoid r/LocalLLaMA unless you have a local-model result (objection 5).
  2. **Show HN 2–5 days later**, after fixing what Reddit found. Pair it with a write-up on what failed when you prompted Codex directly and what made it work. That write-up is what carried context-mode and isometric.nyc on HN.
  3. **X as an echo.** Your X post will only reach your followers. On X, "praise" is mostly promotional; none of these comparables ignited there without an existing audience. Post the demo GIF there after Reddit and HN, and tag build123d [check: their handle].
  4. **Skip Product Hunt for now.** None of the closest comparables used it, and its audience is not CAD-literate.
- **Title options**, modelled on what carried the comparables (first person, concrete, names the agent):
  - "Show HN: I couldn't learn Onshape, so I made Codex design my robot parts as code"
  - "Show HN: Partsmith – coding agents write build123d scripts, you get STEP/STL/URDF"
  - Reddit: "I'm a software engineer who kept bouncing off CAD — here's the Codex/Claude Code workflow that finally works (open source)"
- **First comment:**
  - who you are (solo, getting back into robotics)
  - what failed at first and the four parts of the recipe
  - the gallery link
  - honest costs (tokens/plan) and the limits (spatial reasoning, models needed)
  - what data goes to your agent's provider
  - what you want feedback on
- Happy to draft the Reddit and Show HN posts, or go deeper on any objection.

## Pre-launch checklist
- [ ] `examples/` gallery: 4–6 parts with prompts, scripts, STEP files, iteration counts, and at least one printed or assembled photo plus one honest failure.
- [ ] Token or plan usage and minutes per example part, in a README "What it costs" table.
- [ ] A "What you get over a bare agent" section (the viewer's references, check loop, URDF skill), plus a with/without comparison if possible.
- [ ] One paragraph each on how face/edge references stay stable and what the geometry checks test.
- [ ] Reword "fully local" so it is clear that prompts go to your agent's model provider; add one line on what data leaves the machine.
- [ ] Stated OS support and Python versions; the quickstart tested end to end on a clean machine for each OS you claim; state "time to first part".
- [ ] Credit build123d and OpenCASCADE/OCP prominently in the README [check: it is not in `PRODUCT.md`'s launch list].
- [ ] Demo GIF shows one full loop: prompt → part → click face → edit. Every link in the README and the post works on launch day.
- [ ] Name check for "Partsmith" (GitHub, PyPI, npm, trademarks).
- [ ] Launch post and replies written by you, in first person; be in the thread for the first few hours.
