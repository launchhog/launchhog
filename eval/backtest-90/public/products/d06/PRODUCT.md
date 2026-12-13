# Plateworks — an open-source, local-first alternative to Claude Design that uses the coding agent you already have

## Makers
Kestrel Foundry, a small startup team that already maintains another open-source project. The company sits in a venture fund's portfolio; the round and the amount are not public. Based in China. The project credits four existing open-source projects as its foundations. Three are small community projects: a Chinese designer's design-philosophy skill, a magazine-style slide-deck skill, and an agent-daemon runtime. The fourth is an earlier open-source Claude Design alternative.

## What it is
Plateworks is an open-source design-artifact generator. We built it in response to Anthropic's Claude Design, released 2026-04-17 on Opus 4.7. Our view is that Claude Design is closed-source, paid-only, cloud-only, and tied to Anthropic's model and skills. Plateworks keeps the same artifact-first loop: you describe something, an AI produces a finished visual artifact, and you preview and export it. It is local-first, can be deployed to Vercel, and is BYOK (bring your own key) at every layer.

We do not ship our own agent. Plateworks is a web app plus a local daemon. The daemon finds the coding-agent CLI already installed on your machine (Claude Code, Codex CLI, Cursor Agent, Gemini CLI, OpenCode or Qwen Code) and uses it as the design engine. File-based skills and Markdown design systems drive it. At launch we ship 19 skills, 71 design systems, 5 visual directions and 5 device frames. Outputs include web pages, landing pages, dashboards, slide decks, mobile app prototypes and business documents.

## Who it is for
- People who want Claude Design-style output without a Claude Pro/Max/Team subscription or Anthropic lock-in.
- Developers and designers who already use a coding-agent CLI and want to point it at design work.
- People making pitch decks, landing pages, mobile prototypes, dashboards and internal documents (PM specs, weekly updates, OKRs, runbooks, invoices).
- Contributors who want to add skills, design systems or agent adapters as plain files.

## Features
1. **Entry view.** Pick a skill and a design system, then type a brief. The same surface covers prototypes, decks, mobile apps, dashboards and editorial pages.
2. **Turn-1 discovery form (hard rule).** Every new brief starts with an interactive question form, not code. It covers surface, audience, tone, brand context, scale and constraints. Users answer with radio buttons in about 30 seconds. Our claim is that this prevents roughly 80% of redirects, because a wrong direction costs one chat round instead of a finished deck.
3. **Direction picker.** If the user has no brand, the agent shows a second form with 5 curated visual directions: Editorial (print-magazine, ink/cream/rust), Modern Minimal, Tech Utility (dense, monospace), Brutalist, and Soft Warm. Each one is a deterministic spec: an OKLch palette, a font stack, layout posture cues and references. One click binds the spec into the seed template's `:root`, so the model does not freestyle the palette.
4. **Brand-spec extraction.** When the user attaches a screenshot or URL, the agent follows a five-step protocol before writing any CSS. It locates the assets, downloads them, greps hex values, writes a `brand-spec.md`, and states what it found. It never guesses brand colours from memory.
5. **Live todo progress.** The agent's plan streams into the UI as a live card, with items moving from in_progress to completed in real time. A live agent panel shows todos and tool calls. Users can interrupt generation and redirect it mid-flight.
6. **Sandboxed preview.** Each `<artifact>` renders in a clean `srcdoc` iframe. Users can edit it in place through the file workspace.
7. **Exports.** HTML (inline assets), PDF (browser print), PPTX (skill-defined), ZIP (project archive) and Markdown. "Save to disk" writes timestamped renders. Files the agent generates (.pptx/.zip/.pdf) appear as download chips when the turn ends.
8. **19 built-in skills**, each a folder following Claude Code's `SKILL.md` convention, with extended frontmatter (mode, platform, scenario, preview, design_system):
   - Design surfaces: web-prototype, saas-landing, dashboard, pricing-page, docs-page, blog-post, mobile-app (iPhone 15 Pro / Pixel framed), simple-deck (horizontal swipe), and a magazine-style web-PPT deck skill that is the default for decks. The deck skill is bundled verbatim from a third-party open-source project, keeps its original MIT licence, and provides magazine layouts, WebGL hero backgrounds, single-file HTML output and PDF export.
   - Document/work-product templates: PM spec, weekly update, meeting notes, engineering runbook, finance report, HR onboarding, invoice, kanban board, team OKRs.
   - Showcase skills with a ready `example.html` you can open with no setup: dating/matchmaking dashboard, two-spread digital e-guide, product-launch HTML email, gamified mobile app (3 frames), mobile onboarding (3 frames), motion-design hero with looping CSS animations (ready to hand off to HyperFrames), 1080×1080 three-card social carousel, and a pixel/8-bit animated explainer slide.
   - To add a skill, drop a folder into `skills/` and restart the daemon. Any Claude Code skill is picked up.
9. **71 design systems** as portable `DESIGN.md` files using a 9-section schema: colour, typography, spacing, layout, components, motion, voice, brand, anti-patterns. There are 2 hand-authored starters (Neutral Modern, Warm Editorial). The other 69 product-inspired systems are imported from a community DESIGN.md collection. They cover Linear, Stripe, Vercel, Airbnb, Tesla, Notion, Apple, Anthropic/Claude, Cursor, Supabase, Figma, Resend, Raycast, Lovable, Cohere, Mistral, ElevenLabs, xAI, Spotify, Webflow, Sanity, PostHog, Sentry, MongoDB, ClickHouse, Cal, Replicate, Clay, Composio, plus fintech, e-commerce, media and automotive brands (Coinbase, Shopify, Nike, BMW, Ferrari, SpaceX, Nvidia…). The library shows each system's 4-colour signature; clicking opens the full DESIGN.md, a swatch grid and a live showcase. Switching systems means the next render uses the new tokens. A sync script re-imports from the upstream collection.
10. **5 device frames.** Pixel-accurate iPhone 15 Pro (Dynamic Island, status bar, home indicator), Android Pixel, iPad Pro, MacBook and browser chrome. Screens share these frames, so the agent never redraws a phone.
11. **Anti-AI-slop machinery.**
    - Five-dimensional self-critique before emitting: philosophy, hierarchy, execution, specificity and restraint, each scored 1–5. Anything under 3 is fixed and rescored; two passes is normal.
    - A per-skill P0/P1/P2 checklist, where P0 must pass. A daemon-side linter also runs P0/P1 checks on output.
    - A slop blacklist: purple gradients, generic emoji icons, rounded cards with left-border accents, hand-drawn SVG humans, Inter as a display face, invented metrics.
    - Honest placeholders: "—" or labelled grey blocks instead of fake stats.
12. **Persistence.** Sessions, conversations, messages, tabs and templates are stored in a local SQLite DB. Reopening a project the next day restores the agent's todo card.

## How it works
- **Frontend:** a Vite 5 + React 18 + TypeScript single-page app with chat, file workspace and iframe preview.
- **Daemon:** Node 18+, Express, SSE streaming, `better-sqlite3`. It is the only server and the only privileged process. On boot it scans `PATH` for `claude`, `codex`, `cursor-agent`, `gemini`, `opencode` and `qwen`, then loads skills and design systems.
- **Agent transport:** `child_process.spawn` with the CLI's cwd set to the project folder (`.<dir>/projects/<id>/`). Claude Code uses `--output-format stream-json` (typed events) and is the "first-class, best fidelity" adapter. The others use line-buffered plain stdout (`codex exec`, `cursor-agent -p`, `gemini -p`, `opencode run`, `qwen -p`). The agent gets real `Read`, `Write`, `Bash` and `WebFetch` tools against the on-disk folder. Adding a CLI takes one entry in the adapter file.
- **Fallback without a CLI:** the browser calls the Anthropic API directly through the Anthropic SDK, using the user's own key (BYOK). The pipeline is the same, minus the spawn.
- **Prompt stack, composed at send time:**
  - discovery directives (turn-1 form, turn-2 brand branch, TodoWrite, 5-dim critique)
  - identity charter (designer persona, anti-slop, junior-designer pass)
  - the active DESIGN.md and the active SKILL.md
  - project metadata (kind, fidelity, speaker notes, animations, inspiration IDs)
  - auto-injected skill side files (the template and references must be read first)
  - for decks without a skill seed, a deck framework directive (nav, counter, print)

  Every layer is an editable file.
- **Storage and where data goes:** plain files under a hidden runtime folder at the repo root, plus a SQLite file. Both are gitignored, machine-local and created automatically on boot. Model calls go to whichever provider your CLI or your API key uses. The web layer can be deployed to Vercel. Beyond that, the material makes no privacy statement.
- **Deploy targets:** local dev, Vercel, or single-process production (`npm start`).

## Getting started
Requirements: Node 18+, pnpm (or npm), git. You also need either one of the supported agent CLIs, installed and authenticated on `PATH`, or an Anthropic API key for the browser fallback. OS support: not stated in launch material, beyond running locally on your laptop.

1. Clone the repo, then run `pnpm install`.
2. Run `pnpm dev:all`. This starts the daemon on :7456 and Vite on :5173.
3. Open `http://localhost:5173`.
4. On first load, the app detects the CLIs on PATH and picks one automatically. It loads 19 skills and 71 systems, then shows a welcome dialog where you can paste an Anthropic key (needed only for the BYOK fallback). It also creates the runtime folder; there is no init step.
5. Type a prompt and press Send. The question form arrives; fill it in. Watch the todo card stream and the artifact render. Click "Save to disk" or download a project ZIP.

Marketing line: "three commands to start". Time to first artifact: not stated precisely. The material says the artifact renders "seconds" after the agent emits it, and the discovery form takes about 30 seconds. To reset, stop the daemon, delete the runtime folder and rerun.

## Pricing and licence
- Licence: Apache-2.0. The bundled deck skill keeps its original MIT licence and attribution.
- The software is free. The README's minimum billing is BYOK: you pay only for the model or CLI subscription you already use.
- The pricing summary for the product states: "Desktop app free and open source (Apache 2.0); cloud model quota by paid subscription." The launch README itself describes only the web app plus local daemon with BYOK. It gives no cloud quota prices.

## Claims and numbers we will make at launch
- "The open-source alternative to Claude Design": the same loop with no lock-in.
- 19 skills, 71 design systems, 5 visual directions, 5 device frames, 6 supported agent CLIs plus an Anthropic API fallback.
- The question form "prevents 80% of redirects"; "30 seconds of radios beats 30 minutes of redirects."
- Agent output behaves "like a senior designer with a working filesystem", meeting the bar Claude Design set.
- Our comparison table against Claude Design and the earlier open-source Electron alternative:
  - Only we are deployable on Vercel.
  - Only we have a turn-1 question form, a direction picker and a 5-dim critique gate.
  - We have a real-cwd filesystem workspace.
  - We support the same five export formats as the Electron alternative.
  - Provider flexibility is "whatever your agent supports".
- "Three commands to start."

## Known limitations
- The README calls this an early implementation. The closed loop (detect → pick skill and system → chat → parse artifact → preview → save) works end-to-end. The prompt stack and skill library are described as stable, but the component-level UI changes daily.
- The runtime folder location is hard-coded relative to the repo; it cannot be moved yet.
- Not yet built (roadmap): comment-mode surgical edits (click an element → give an instruction → patch), an AI-emitted tweaks panel, a Vercel + tunnel deployment recipe, a one-command `npx … init` scaffold, and a skill marketplace (install from a GitHub repo).
- Only Claude Code gets typed streaming events. The other CLIs stream plain text.

## What we have ready for launch
- A public GitHub repo with an English README and a Simplified Chinese README, plus QUICKSTART, CONTRIBUTING (English and Chinese) and docs: spec, architecture, skills protocol, agent adapters, modes, references/provenance, roadmap, schemas and examples.
- A README demo gallery with 8 screenshots: entry view, question form, direction picker, todo progress, sandboxed preview, design-system library, magazine deck, mobile prototype.
- Screenshots for the 8 showcase skills, each with an `example.html` that opens straight from the repo.
- A banner image and a design-systems library image.
- A marketing website in an editorial "magazine issue" style with download and GitHub links, offered in EN, DE, 中文 and 日本語.
- No demo video is mentioned in the launch material.
