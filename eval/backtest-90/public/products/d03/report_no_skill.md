# Launch review

# Launch review: Partsmith

## In one paragraph
Partsmith is a free, MIT-licensed repo you clone and drive with your own coding agent (Claude Code, Codex). The agent writes one build123d Python script per part, and the harness exports STEP/STL/DXF/GLB/URDF. A local viewer lets you click a face or edge and paste a stable reference back into the prompt. It is for software engineers and hobby roboticists who find Onshape-style CAD painful but are comfortable in a terminal with an agent. **Verdict: yes, it is shareable now, as long as you post it as a workflow you found and are sharing, not as a "text to CAD" product.** Three things will land: the face/edge reference picker, "every STEP file has a script behind it", and URDF output for robots. Three things will get attacked first. People will ask "why not just ask Claude to write build123d directly?" Mechanical engineers will say "LLMs can't do real CAD" and want to see a part harder than a bracket. And people will push back on "burns tokens, get the Pro/Max plan". You can blunt all three before posting with an examples folder of real parts, one honest cost number, and a sentence on what the harness adds over a bare prompt. With no audience, where you post matters more than how polished it is. Start in the build123d and robotics/ROS communities, where the people already care. Go to Hacker News second, and stay away from 3D-printing subs until you have proof parts.

## What I read
- **Your project:** only `PRODUCT.md`, the product/launch doc. There is no code, README, demo GIF or repo for me to check, so anything about install reliability or demo quality is an inference, not a test.
- **Comparable products I know of** (from general knowledge up to mid-2026, no web access for this review, so details may be stale):
  - Code-CAD libraries people already prompt LLMs with: build123d, CadQuery, OpenSCAD.
  - Hosted text-to-CAD tools: Zoo (formerly KittyCAD) Text-to-CAD, and several AI-CAD startups and browser tools that generate OpenSCAD or parametric parts.
  - Agent bridges into existing CAD: various FreeCAD/Blender/Fusion MCP servers.
  - Traditional CAD: Onshape, Fusion 360, FreeCAD.
  - I don't have reliable figures on how any of these were received, so where I say how a comparable launch went, read it as a pattern I expect, not a measured fact.

## The product itself
- **Who it is for, and what they do today:** software engineers and robotics hobbyists who need a printable or machinable part, or a URDF for a robot. Today they either struggle through Onshape/Fusion/FreeCAD tutorials, write OpenSCAD/CadQuery by hand, or paste "write me a build123d script for…" into ChatGPT/Claude and fix the output manually, with no viewer feedback loop.
- **Is the need real?** **Mixed, leaning strong for the narrow audience.** CAD's learning curve is a well-known complaint, and "I'm a programmer, let me write my parts as code" is an established niche (that is why OpenSCAD and CadQuery exist). Coding-agent users who are also makers are a real, growing, vocal group. The weak side: experienced mechanical designers don't feel this pain and are sceptical of AI geometry. And the people who do feel it may decide a plain chat prompt is "good enough" for simple parts. I have no comment data, so this is reasoning, not evidence.
- **Already out there:**
  - **Asking your agent to write build123d/OpenSCAD directly.** This is the main substitute. It is ahead on zero setup. It is behind on viewer feedback, stable face/edge handles, snapshot self-checks, export targets and URDF.
  - **Zoo Text-to-CAD and other hosted AI-CAD tools.** Ahead on one-box UX, no local install, and probably on demos. Behind on openness, local files, source-controlled scripts, bring-your-own-model, and URDF.
  - **FreeCAD/Fusion MCP bridges.** Ahead on landing inside a real CAD app with sketches, constraints and drawings. Behind on reproducible plain-text source and on agent-friendliness.
  - **OpenSCAD + LLM.** Ahead on simplicity and a huge existing community. Behind on real B-rep/STEP output (OpenSCAD is mesh-centric), fillets/chamfers, and face selection.
  - **Onshape/Fusion/FreeCAD by hand.** Ahead on precision, constraints, drawings and trust. Behind on learning curve for your target user.
- **What gets products like this picked up:**
  - **A visual demo of a non-trivial part going from prompt to correct STEP:** partly. A demo GIF exists, but I can't tell how complex the part is.
  - **A clear "this is the bit you can't get from a bare prompt":** partly. The face/edge references and snapshot loop are exactly that, but the doc lists them as features 4 and 5 rather than leading with them.
  - **Open source, local, no account:** have.
  - **Real-world proof, like printed or assembled parts and a working robot from the URDF:** missing.
  - **Honest costs and limits:** partly. You admit it is token-hungry but give no number.
  - **Credit to and alignment with the build123d community:** not stated.
- **What would stop a willing user:**
  - **Cost and dependency:** a paid coding-agent plan, with top-tier models "recommended" and Pro/Max suggested.
  - **Install:** Python 3.11 + OCP/OpenCASCADE wheels + Node viewer. OS support is unstated, and OCP installs are a classic pain point on some platforms.
  - **Trust:** whether the geometry is dimensionally right.
  - **Time to first result:** unknown.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No visible proof on parts harder than a demo (gallery of real parts, printed/assembled photos, a URDF robot loading in a simulator) | Launch assets are one demo GIF; "complex 3D models" is claimed, no examples listed (obj. 2) | Blocks adoption | `examples/` with 5–8 parts at rising difficulty, each with prompt, script, STEP, snapshot and token cost; 1–2 photos of printed parts (2–4 days) |
| ★ Value over "just prompt the agent" is not stated up front | Doc leads with "text to CAD harness"; the differentiators sit mid-list (obj. 1) | Blocks adoption | README opening: a 3-line "without Partsmith / with Partsmith" contrast plus a GIF of copying a face handle and getting a precise edit (half a day) |
| ★ Token cost unquantified, "get Pro/Max" with no numbers | Known limitations: "burn through tokens"; no figures (obj. 3) | Hurts | Log tokens/cost for each example part; publish a small table; say what works on a mid-tier plan (1 day, alongside examples) |
| OS support and time-to-first-result unstated; OCP install risk | "Supported operating systems: not stated"; "Time to first result: not stated" (obj. 6) | Hurts | Test a clean install on macOS, Linux and Windows/WSL; state what works; add a single `make setup` or script; give "first part in ~N min" (1–2 days) |
| Limits of the geometry not spelled out (tolerances, no constraints/drawings, assemblies) | Only "poor spatial awareness" is listed (obj. 7) | Hurts | "What it's good at / not good at" section in the README (an hour) |
| No credit to build123d/OCP/OpenCASCADE in launch material | Not mentioned beyond tech stack | Cosmetic, but it matters to the community you need | Acknowledgements section plus a mention in the first post (15 min) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "Isn't this just a prompt? I can already ask Claude to write a build123d script."
- **How likely:** Very likely. It is the standard first comment on any "harness/skills around an agent" project.
- **Why I expect it:** the product is explicitly "skills + tooling around the agent you already use", which invites a "thin wrapper" read. Developers on HN and Reddit test that claim first.
- **Does it apply to you?** Partly. A bare prompt gives you a script. It does not give you the viewer, stable `@part[...]` face/edge handles, snapshot self-verification, multi-format export or URDF validation.
- **Do before launch:** lead the README and the post with a side-by-side: the same edit request ("make this hole 0.2 mm bigger and fillet *this* edge") with and without the face reference.
- **Prepared answer:** "You can, and that's where I started. Codex got me partway, and I kept losing the thread on which face or edge I meant and whether the result was actually right. Partsmith is the loop I ended up with: click a face in the viewer and paste a stable reference, let the agent render snapshots and check its own geometry, and regenerate STEP/STL/URDF from source. If a bare prompt works for your parts, great; this is for when it stops working."

### 2. "LLMs can't do spatial reasoning. Show me something harder than a box with holes."
- **How likely:** Very likely, especially from mechanical engineers and on r/cad, r/MechanicalEngineering, r/3Dprinting.
- **Why I expect it:** AI-CAD demos are usually simple primitives, and practitioners have learned to discount them. Your own doc says models have "weak spatial awareness".
- **Does it apply to you?** Partly. You say so honestly, and the snapshot and geometry-check loop is your answer to it. But you haven't shown evidence of a complex part.
- **Do before launch:** publish the examples gallery (gap ★1). Include at least one multi-part assembly with mating features and one URDF robot shown loading in RViz or a simulator. Show a failure case and how the loop fixed it.
- **Prepared answer:** "Agreed, the models are bad at spatial reasoning on their own, which is why the workflow leans on rendered snapshots and geometry checks the agent reads back. The examples folder has the most complex things I've built, with prompts and costs. I'd love to see what breaks it."

### 3. "So I need a $200/month plan and it eats tokens? Hard pass."
- **How likely:** Very likely. Your own launch material invites it ("burn through tokens", "Pro/Max").
- **Why I expect it:** cost is the default complaint about agent workflows, and a vague warning reads worse than a number.
- **Does it apply to you?** Yes. Heavy usage and top-tier models are both stated.
- **Do before launch:** measure tokens and cost for each example part. Say whether a simple part works on a standard plan or a cheaper model, and where quality drops off.
- **Prepared answer:** "Fair. A simple bracket took about X tokens (~$Y); the robot arm took about Z over a long session. Simple parts work on [standard plan/model]; complex assemblies really benefit from the top models. The harness itself is free and local, so you can try it on a small part and see what it costs you."

### 4. "Just learn Onshape/FreeCAD. It takes a weekend, and you get constraints and real design intent."
- **How likely:** Likely, from CAD practitioners.
- **Why I expect it:** "learn the tool properly" is the reflex reply to any CAD shortcut, and your origin story literally says Onshape was too hard.
- **Does it apply to you?** Partly. Your users are coders who prefer text, version control and reproducibility, which is a legitimate preference. But there's no parametric constraint system, no drawings, and no feature tree a CAD user would recognise.
- **Prepared answer:** "If you're fluent in Onshape, keep using it. This is for people like me who think in code: every part is a Python script in git, diffable and reproducible, and the output is a real STEP you can open in Onshape or FreeCAD to finish or check."

### 5. "How is this different from Zoo Text-to-CAD (or the other AI-CAD tools)?"
- **How likely:** Likely on HN and AI subs.
- **Why I expect it:** "text to CAD" is the exact phrase hosted tools use, so people will compare.
- **Does it apply to you?** Partly. You overlap on the promise but differ on everything structural.
- **Do before launch:** consider dropping "text to CAD" as the headline phrase. "Your coding agent writes your CAD as Python" puts you in a different box.
- **Prepared answer:** "Different shape of tool. Those are hosted services with their own models. Partsmith is a local repo: your agent, your model, plain build123d scripts you own and can edit by hand, plus URDF export for robots. No account, MIT-licensed."

### 6. "Does this work on Windows? The OCP/OpenCASCADE install broke for me."
- **How likely:** Likely once people actually try it.
- **Why I expect it:** native geometry-kernel wheels and a pinned Python version are a common source of install issues, and the doc says OS support is "not stated".
- **Does it apply to you?** Unknown, which is itself the problem.
- **Do before launch:** do clean-machine installs on macOS (Apple Silicon), Ubuntu and Windows (native or WSL). List what is supported, and add a troubleshooting section.

### 7. "Are these parts actually manufacturable? Tolerances, fits, wall thickness…"
- **How likely:** Possible to likely, in maker and ME communities.
- **Why I expect it:** generated geometry that looks right but prints wrong is the core fear.
- **Does it apply to you?** Partly. The geometry checks help, but nothing in the doc covers tolerances or fit verification.
- **Do before launch:** show printed parts. Write a short "good at / not good at" section (gap 5).
- **Prepared answer:** "Treat the output like code from a junior engineer: check it. The agent verifies dimensions it was told about, and the STEP opens in any CAD tool for inspection. I've printed [examples]; tolerances for fits still need you to specify them in the prompt or notes."

### 8. "Another AI self-promo post."
- **How likely:** Possible, and very likely in subs that dislike AI (3D printing, some CAD subs).
- **Why I expect it:** brand-new accounts posting AI tools get flagged or removed by moderators.
- **Does it apply to you?** Yes. You have no audience, and the doc says the launch is a Reddit post plus X.
- **Do before launch:** read each sub's self-promotion rules. Post as a maker sharing a workflow and what you learned (the "core recipe" is genuinely interesting on its own), and answer every comment.

## Also likely to come up
- "Can it use CadQuery or OpenSCAD instead?" (You chose build123d; say why in one line.)
- "Does it work with local or open models (Ollama, Qwen etc.)?"
- "Can it import an existing STEP and modify it?"
- "Can it produce 2D drawings with dimensions for a machine shop?"
- "Does it support Cursor, Gemini CLI or other agents?" (Say which you've tested.)
- "Can the viewer show the diff between two versions of a part?"
- "Is there a hosted demo so I can see it without installing anything?"
- "What happens to my designs, and which provider sees them?" (Answer: only your agent's provider; say it plainly.)

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Click a face, paste a handle, get a precise edit | Solves the "which edge do you mean?" problem everyone hits prompting CAD | Have, but it needs its own GIF |
| Every STEP backed by a script in git | Reproducible, diffable, reviewable hardware | Have |
| URDF generation and validation | Rare in AI-CAD; robotics people hand-write URDF and hate it | Have, but needs a robot demo |
| Fully local, MIT, no account | Easy to trust and try | Have |
| Honest about limits and model needs | Earns goodwill on HN and Reddit | Have the honesty; add numbers |
| Snapshot self-check loop | Plausible answer to "LLMs can't see" | Have; show a before/after fix |
| Real printed or assembled results | The strongest proof there is | Missing |

## Launch route
- **How products like this usually spread:** open-source dev tools from unknown makers mostly spread through one good Show HN or a well-received post in a niche community. The library's own community (maintainers retweeting or linking) then gives a second wind. GitHub stars come from those spikes, not from X posts by a new account. For you, X matters mainly when someone with an audience reposts you: build123d maintainers, robotics people, people building with Claude Code/Codex.
- **Recommended order for this product, and why:**
  1. **build123d community first.** Use its GitHub Discussions/Discord or whatever channel it actively uses, and check the current venue. These are the friendliest experts you'll find, they'll catch real issues before the wider launch, and a maintainer endorsement carries a lot of weight. Lead with credit to them.
  2. **Fix what they find, then do a Show HN** on a weekday morning US time. HN likes "an engineer's workflow, open source, honest limits". Be in the thread for the first several hours.
  3. **The same week, post in agent communities** (r/ClaudeAI, r/ChatGPTCoding, r/codex or similar). Frame it as "a skill set that makes Claude Code/Codex do CAD", with the face-reference GIF.
  4. **Robotics:** r/robotics, the ROS Discourse/forum, r/ROS. Lead with URDF generation and a robot loading in RViz or Gazebo.
  5. **Later, with photos of printed parts:** r/functionalprint or similar maker subs. Avoid general 3D-printing and CAD subs until you have proof, because they are hostile to AI posts without it.
  6. **Ongoing:** post short clips on X (one capability per clip) and tag the agent and tool accounts. Consider sending a tip to Hackaday once you have a physical build.
- **First post (title options):**
  - Show HN: Partsmith – let your coding agent design 3D parts as build123d code
  - Show HN: I couldn't learn Onshape, so I built a harness for Codex/Claude Code to do CAD
  - Reddit: "Click a face, tell Claude Code what to change: an open-source workflow for CAD-as-code (STEP/STL/URDF)"
- **What the first comment should say:**
  1. Who you are and why you built it, in two lines (robotics, CAD frustration).
  2. What the harness adds over a bare prompt: face handles, snapshots and checks, exports, URDF.
  3. Honest limits, with numbers: needs strong models, roughly what an example part cost, which OSes you tested.
  4. Credit to build123d and OpenCASCADE/OCP.
  5. What feedback you want: parts that break it, other agents to support.

## Pre-launch checklist
- [ ] `examples/` folder with 5–8 parts at rising difficulty (prompt, script, STEP, snapshot, token cost), including one assembly and one URDF robot
- [ ] Photo of at least one printed or assembled part
- [ ] README opens with what the harness adds over just prompting, plus a GIF of the face-reference edit
- [ ] Token/cost table; say what works on a standard plan
- [ ] Supported OSes stated; clean installs tested on macOS, Linux and Windows/WSL; troubleshooting for OCP install
- [ ] "Time to first part" stated
- [ ] "Good at / not good at" section (tolerances, constraints, drawings, assemblies)
- [ ] One plain sentence on data: everything is local; only your agent's LLM provider sees prompts and files
- [ ] Say why build123d rather than CadQuery/OpenSCAD in one line
- [ ] Credit build123d, OCP/OpenCASCADE and any viewer libraries in the README and first post
- [ ] Demo, links, both standalone skill repos and the quickstart tested end to end on a clean machine
- [ ] Read the self-promotion rules for every subreddit before posting; plan to be present for the first few hours
