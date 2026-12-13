# Partsmith — an open-source harness that lets your coding agent design 3D parts as code

## Makers
Partsmith is a personal open-source project by one indie developer, Nils Varga, a software engineer who is getting back into robotics. There is no company and no funding stated. Nils started it after finding traditional CAD tools such as Onshape hard to learn and slow to use. He began asking OpenAI Codex to generate 3D models, had only limited success at first, and after a few iterations arrived at a workflow that works. Partsmith packages that workflow. Contributions (pull requests) are welcome.

## What it is
Partsmith is an open-source "text to CAD" harness: a repository you clone and work in with a terminal coding agent such as Claude Code or Codex. You describe a part, assembly, fixture, robot or mechanism in plain language. The agent writes and edits a Python CAD script for each part, and the harness regenerates real CAD files from those scripts: STEP, STL, DXF, GLB, topology data, and URDF robot descriptions. A local web viewer lets you inspect the geometry and copy stable references to specific faces and edges, so you can ask the agent for precise follow-up edits.

Partsmith is not a hosted service and not a model. It is a set of bundled agent skills, Python tooling and a local viewer that sit around whichever coding agent and LLM you already use. It is aimed at people new to CAD: you prompt and edit complex models instead of drawing them by hand.

## Who it is for
- People new to CAD ("CAD newbies"), especially software engineers who are comfortable with coding agents but find traditional CAD tools hard.
- Hobbyists and engineers building robots, fixtures, mechanisms and physical parts who want source-controlled, reproducible models.
- Users who already pay for a coding agent (Claude Code, Codex, or another agent that can use skills) and want to use it for 3D design.

## Features
1. **Generate models with a coding agent.** You tell the agent what you want (a part, assembly, fixture, robot or mechanism). The agent creates or updates CAD source files under a `models/` folder. Every exported STEP file has a Python script behind it, so the agent edits the source script rather than the raw STEP file. Models are written in build123d (the makers recommend build123d over CadQuery).
2. **Export to standard formats.** Explicit targets are regenerated from source: STEP, STL, DXF, GLB, topology data, and URDF robot descriptions. You choose which targets to regenerate.
3. **Local viewer ("Part Browser").** A local web app (Node.js, React 18, Vite 7) for browsing and inspecting generated geometry. It loads and caches STEP boundary-representation (B-rep) data so you can look at faces and edges. Opened in your browser at a localhost address after `npm run dev`.
4. **Geometry references for precise edits.** In the viewer you can copy stable `@part[...]`-style handles that point at specific faces and edges. You paste these into your prompt so the agent knows exactly which geometry to change (for example, a particular face or edge), instead of relying on vague descriptions.
5. **Snapshots for review.** The harness renders quick snapshot images of a model for fast checks during the iteration loop. The agent can look at these images and check geometry to verify its own work; the makers note that models have weak spatial awareness but read images and verify constraints well.
6. **Plain-English project notes.** The recommended workflow keeps markdown files that explain important part features in plain English, so the agent can pick up project context quickly.
7. **Reproducible, source-controlled output.** Edit source first, then regenerate explicit targets. When a model is ready you commit the source scripts and the generated files together.
8. **Bundled skills.** Two file-targeted agent skills ship inside the repo:
   - **CAD skill**: STEP, STL, DXF, GLB/topology export, snapshots, and the geometry references.
   - **URDF skill**: generated URDF XML for robots, with links, joints, limits, validation and mesh references.
   Each skill is also published as its own standalone repository for people who want to install it outside the harness.
9. **Fully local.** The harness and the viewer run on your machine; there is no backend to host.

## How it works
- **Source of truth:** one Python script per part, written with build123d, which runs on the OpenCASCADE geometry kernel (via OCP). The script produces the solid; the harness exports it to STEP/STL/DXF/GLB and topology data.
- **Robots:** the URDF skill generates URDF XML describing links, joints and limits, validates it, and references meshes produced from the CAD parts.
- **Agent side:** your own coding agent (Claude Code, Codex, or similar) reads the bundled skill instructions and edits files in `models/`. The LLM work happens in whatever agent and model you use; Partsmith itself has no model and no server.
- **Viewer:** a Node.js/React/Vite app that runs locally and reads the generated geometry from your working folder.
- **Feedback loop:** the agent renders snapshots and checks geometry, then iterates on the script.
- **Where data goes:** the harness and viewer run locally with no hosted backend. Your prompts and files are seen by whichever coding agent/LLM provider you use. No privacy policy is stated in the launch material beyond this.
- **Requirements:** Python 3.11+, Node.js (for the viewer), git.

## Getting started
1. Clone the Partsmith repository from GitHub and `cd` into it.
2. Create a Python 3.11 virtual environment and install the CAD dependencies:
   ```
   python3.11 -m venv .venv
   ./.venv/bin/python -m pip install --upgrade pip
   ./.venv/bin/pip install -r requirements-cad.txt
   ```
3. Install the viewer:
   ```
   cd viewer
   npm install
   ```
4. Start the viewer with `npm run dev` and open the local address in your browser.
5. Open the repo in your coding agent (Claude Code, Codex, etc.) and describe the part you want. The agent writes the script, regenerates the targets, and you inspect the result in the viewer, copying face/edge references for follow-up edits.

Needed: a computer that runs Python 3.11+ and Node.js; a coding agent subscription or API access. The makers recommend the strongest models (they use GPT-5.4 at its highest reasoning setting, "xhigh", and Claude Opus 4.6 or newer) and warn that the workflow uses a lot of tokens, so they suggest the Pro/Max tier plans for serious work. No Partsmith account or key is needed. Supported operating systems: not stated in launch material. Time to first result: not stated in launch material.

## Pricing and licence
Free and open source under the MIT licence. There is no paid tier. The real cost is your coding agent / LLM usage, which the makers say is heavy.

## Claims and numbers we will make at launch
- "Prompt and edit complex 3D models" with your coding agent; built for CAD beginners.
- Exports STEP, STL, GLB, DXF and URDF (plus topology data).
- Runs fully locally, no backend to host.
- The core recipe that "actually works": a Python script per STEP file; face/edge references for precise edits; plain-English markdown notes for context; verification with screenshots and geometry checks.
- Best results with GPT-5.4 (xhigh) and Claude Opus 4.6+.
- No benchmarks or performance numbers are claimed.

## Known limitations
- Token-hungry: the makers warn it will burn through tokens and recommend Pro/Max plans for anything serious.
- Results depend on top-tier models; the makers' own early attempts had only limited success before they found the current workflow.
- LLMs have poor spatial awareness; the workflow relies on image snapshots and geometry checks to compensate.

## What we have ready for launch
- Public GitHub repository with a README, a demo GIF of the harness generating and previewing CAD geometry, quick-start install steps, and the two bundled skills (each also in its own standalone repo).
- Local viewer app.
- Launch post on Reddit and a launch post on X ("say hello to Partsmith… generating 3D models in Codex"), plus the maker's personal X account.
- Website, video and separate docs: not stated in launch material.
