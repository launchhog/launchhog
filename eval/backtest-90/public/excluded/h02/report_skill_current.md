# Launch review
Product: Hullbox (hullworks), a throwaway Linux VM per repo for coding agents. Planned launch: a title-only Show HN.

## In one paragraph
Hullbox gives Claude Code, Codex, OpenCode or a shell its own disposable Linux VM on an Apple-silicon Mac. The repo is mounted in, the agent runs as root with its permission prompts turned off, outbound traffic is denied unless allow-listed, and your SSH keys stay on the host. The need is real and HN cares about it: the closest comparable, Agent Safehouse, got 823 points even though a reader posted it, not the maker. Expect the usual HN mood for sandbox launches: interested, technical and sceptical. The skeptics will lead with "why not just use Lima / Apple `container` / Docker Sandboxes / Claude's built-in `/sandbox`?". Then they will take apart your own security claim: you forward the ssh-agent, pre-allow github.com and mount a writable worktree, so "your keys never enter the VM" is true, but it also isn't the protection people care about. Most of that criticism is correct, and your PRODUCT.md already admits it. Your job before launch is to lead with those limits, publish proof that the boundary holds, and narrow the default blast radius. Don't wait to defend them in the thread. What will land: network plus credential isolation (the thing commenters said file sandboxes lack), copy-on-write throwaway VMs, a real Linux kernel, and free, local, Apache-2.0.

## What I read
- **Your project:** `PRODUCT.md` (the only file there; no code, README or site to check, so every statement about the code is taken from the doc).
- **Comparable breakouts:**
  - Agent Safehouse: closest match. Solo, Apache-2.0, a macOS sandbox for local agents, ignited on HN.
  - NanoClaw: agents run in per-chat Apple containers, later Docker. Its HN threads are full of container-vs-VM and "sandboxes don't stop data flow" arguments.
  - zerostack and context-mode: solo, open-source tools for Claude Code users that broke out on HN. They show how this audience treats infra launches and headline numbers.
  - gstack and t3-code: Claude Code / Codex tooling, used only for launch-post and premise patterns. They are weaker matches.
- **Volume:** the checklist scanned 1,841 replies. I read about 180 in full: about 60 most-engaged Agent Safehouse HN comments, about 50 NanoClaw sandbox/container comments, and a cross-corpus pass for Lima, firecracker, microVM, devcontainer, `--dangerously-skip-permissions`, exfiltration and VM overhead.
- **Data limits:**
  - Only one comparable is a pure agent sandbox, and it is a sandbox-exec wrapper, not a VM.
  - Every product in the data succeeded.
  - NanoClaw had funding and a famous-adjacent boost. Agent Safehouse (solo, unfunded) is the better guide for you.
  - Comments run through 2026. Docker Sandboxes, Apple `container` and Claude's `/sandbox` were already being cited as alternatives then.

## The product itself
- **Who it is for, and what they do today:** developers running Claude Code or Codex locally on Apple-silicon Macs who want full-autonomy mode. Today they do one of these:
  - Click through permission prompts.
  - Run `--dangerously-skip-permissions` on the host and hope.
  - Use Claude/Codex built-in sandboxing.
  - Wrap the agent in sandbox-exec (Agent Safehouse, sandvault).
  - Run it in Docker, Apple `container` or a Lima VM by hand.
  - Use a separate Unix user.
  - Use a remote box.
- **Is the need real? Strong.** In the roughly 60 most-replied Agent Safehouse comments, about 8 say they need this or already run something like it. About 6 say an existing tool or habit covers it.
  - Need: "I honestly think that sandboxing is currently THE major challenge that needs to be solved for the tech to fully realise its potential." ([HN](https://news.ycombinator.com/item?id=47302296)) and "for now, this tool has been exactly what I needed — many thanks!" ([HN](https://news.ycombinator.com/item?id=47302718)).
  - Doubt: "With proper guardrails in claude.md and built-in safety measures, I haven't had a major incident in about 3 months." ([HN](https://news.ycombinator.com/item?id=47301969)).
  - The fight is over *which* sandbox, not whether to have one.
- **Already out there:**
  - **Agent Safehouse / sandbox-exec wrappers / sandvault** (from data). You are ahead on a real Linux kernel, root, background services, a network allow-list and copy-on-write state. You are behind on weight (no VM), macOS-native toolchains (Xcode, Swift) and simplicity ("I like that it's just a shell script").
  - **Claude Code `/sandbox` and Anthropic sandbox-runtime** (from data). You are ahead on boundary strength and on Codex/OpenCode coverage. You are behind on zero install, and it is already on users' machines.
  - **Lima** (from data). You are ahead on the per-repo workflow, auth, egress filter, ticket mode and conversation persistence. You are behind on maturity, Intel support and familiarity. Both use Virtualization.framework, as your doc says.
  - **Apple `container`** (from data). It is first-party and a per-container lightweight VM. You are ahead on workflow and the egress filter, behind on vendor backing.
  - **Docker Sandboxes (microVMs)** (from data). You are ahead on needing no Docker engine. They are ahead on Docker's distribution and brand.
  - **Plain devcontainer/Docker, a separate Unix user, or a remote VM** (from data). These are the do-nothing alternatives: cheaper, and good enough for many people.
  - **OrbStack, Colima, Tart, e2b/Daytona cloud sandboxes, Dagger container-use** (from general knowledge, not in the data). Expect some of these names too.
- **What got comparables picked up:**
  - A sharp, shared fear of `rm -rf ~` under `--yolo` (Safehouse): you **have** it.
  - A list of supported agents that kills "will my agent work?" (Safehouse): you **partly** have it (4 runners; Pi, Cursor CLI, Gemini CLI, Aider not mentioned).
  - Maker candour about what it really is (Safehouse: "just a policy generator for sandbox-exec"; zerostack admitting most of its code was LLM-written): you **have** it (Known limitations, SECURITY.md).
  - Hard numbers posted in replies (zerostack's memory figures, context-mode's "315 KB becomes 5.4 KB"): you're **missing** these. Your claims are "seconds" and "about 1 GiB" with no method.
  - A memorable, funny first screen (Safehouse's site): **missing**. You have no website, but the demo GIF partly covers it.
- **What would stop a willing user:**
  - macOS 14+ on Apple silicon only; Linux is experimental; no Intel or Windows (PRODUCT.md, Requirements).
  - RAM for several VMs (about 1 GiB per idle VM by your own number).
  - The one-time rootfs build.
  - The Claude token step (`claude setup-token` then `hullbox auth set-token`).
  - Trusting a pre-1.0 security tool from an org with no named people.
  - Docker-in-sandbox needs specific hardware.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No public proof that the boundary holds | PRODUCT.md lists "CI" but no escape or egress tests. Simon Willison on Safehouse: "What I really need is help figuring out which ones are trustworthy." (obj. 3) | Hurts adoption by careful users | Ship a readable test suite and `[fill in: a command name, e.g. hullbox selftest]` that tries the blocked `curl`, a raw-IP connect, QUIC/UDP, DNS-over-HTTPS, reading `~/.ssh`, and reconfiguring the network from guest root. Link it in the README (days) |
| ★ Default blast radius: ssh-agent forwarded, github.com pre-allowed, worktree writable, agent prompts off | PRODUCT.md features 3, 7, 9 and Known limitations. NanoClaw thread: "sandboxes isolate execution from the host, but don't control data flow inside the sandbox" (obj. 2) | Hurts. This is the first security attack | A per-sandbox switch to not forward the ssh-agent, or limit it to the repo's remote (`[check: does this exist?]`). A README table of "what the agent can reach by default". Consider github.com off by default for the agent's own HTTP (days to a week) |
| ★ No clear answer to "why not Lima / Apple container / Docker Sandboxes / /sandbox" | PRODUCT.md has a positioning list but not as a table with those names. Safehouse thread: Lima, Apple container and the built-in sandbox were all raised (obj. 1) | Blocks adoption for people who already run one of them | A comparison table in the README: boundary, egress filter, keys, per-repo workflow, setup steps, macOS toolchain support (hours) |
| Linux guest only; Linux host experimental; no Intel or Windows | PRODUCT.md Requirements and Known limitations. Safehouse: platform questions were 22.5% of its comments (obj. 4) | Blocks Xcode/iOS developers and Windows/Intel users | Say it in the first README screen and the first comment. Roadmap line for macOS-native toolchains: `[fill in]` (months for real support) |
| VM disk rebuilt fresh every boot, so apt installs vanish | PRODUCT.md feature 6 | Hurts first-week retention | A worked example: a custom OCI image or an `on create` hook in `hullbox.mod` that installs the project's dependencies (hours, docs) |
| No measured resource numbers | "Boots after the first take 'seconds'" and "about 1 GiB" with no hardware stated (obj. 6) | Cosmetic to hurts | Publish boot time, idle and working RAM per sandbox, and disk per clone on a named Mac: `[fill in]` (hours) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest.

### 1. "Why not just use Lima / Apple `container` / Docker Sandboxes / Claude's own `/sandbox`?"
- **How likely:** Very likely. Raised on Agent Safehouse and NanoClaw (why-not-X was 6 to 10% of comments on all six comparables), and you are a new tool in an occupied space.
- **Seen on comparables:**
  - Agent Safehouse: "I regularly use a Lima VM as a VSCode remote workspace to run yolo agents in." ([HN](https://news.ycombinator.com/item?id=47301485)) and "But why use this over editing the CLI's settings file directly" ([HN](https://news.ycombinator.com/item?id=47304797)).
  - NanoClaw: "What’s the difference between this, and just running Claude Code in —dangerously-skip-permissions mode in a container and accessing remotely via ssh?" ([HN](https://news.ycombinator.com/item?id=46853995)).
- **Does it apply to you?** Yes. PRODUCT.md itself says you and Lima both use Virtualization.framework, and your positioning is "a workflow on top of a VM". That is the exact claim skeptics will test.
- **Do before launch:** put the comparison table (gap ★3) high in the README. Make the demo GIF show what takes five commands in Lima or `container` and one in Hullbox: boot, auth, egress denial, resume.
- **Prepared answer:** "Lima and Apple `container` give you a VM. Hullbox is the workflow on top: one VM per repo, the repo mounted, the agent already signed in, outbound traffic denied except an allow-list you can audit with `network denials`, conversations kept across `destroy`, and keys that stay on the host. If you already have a Lima setup you like, you may not need this. Claude's `/sandbox` is a process sandbox: one policy mistake exposes the host, and installs, services and nested VMs are awkward. Docker Sandboxes: `[fill in: an honest one-line difference you have verified]`."

### 2. "A VM doesn't save you: the agent still has your worktree, your ssh-agent and github.com"
- **How likely:** Very likely. It was the main split on both the NanoClaw and Safehouse threads (privacy/security was 51% of Safehouse comments and 23% of NanoClaw's), and your defaults are exposed.
- **Seen on comparables:**
  - NanoClaw: "sandboxes isolate execution from the host, but don't control data flow inside the sandbox." ([HN](https://news.ycombinator.com/item?id=47041789)).
  - Agent Safehouse: "File-level sandboxing is table stakes at this point — the harder problem is credentials and network." ([HN](https://news.ycombinator.com/item?id=47302760)).
- **Does it apply to you?** Partly. You *do* cover network and keys, which is your answer to the Safehouse critique. But by default:
  - The ssh-agent is forwarded, so "the agent can … push to any repo the forwarded ssh-agent can reach".
  - github.com is pre-allowed.
  - The Claude token sits in the VM.
  - The agent can send secrets to any allow-listed host.
  All of this comes from PRODUCT.md, Known limitations. Expect someone to write "your 'keys never enter the VM' claim is marketing: it can still sign a force-push to every repo I own".
- **Do before launch:**
  - Add (or document, if it exists: `[check]`) a way to start a sandbox without ssh-agent forwarding, or with it limited to the repo's remote.
  - Put "what the agent can reach by default" in the README above the fold.
  - Soften the claim. Write "your private keys never enter the VM; signing happens on the host, so the agent can still push wherever your agent can", not "your keys never enter the VM" on its own.
- **Prepared answer:** "Right: Hullbox protects your machine, not the things you hand the agent. It can't read `~/.ssh` or your keychain, and it can't reach unknown hosts. It *can* push to repos your forwarded agent reaches and send what it reads to allow-listed hosts like github.com. That's in the README's limitations. Treat its output like a stranger's PR. If you don't want pushes, `[fill in: the flag or setting]`."

### 3. "There are twenty of these now. Which one do I trust, and where's the proof?"
- **How likely:** Likely. Simon Willison made the point on Safehouse, NanoClaw threads drew "list of claws/sandboxes" comparisons, and you have no published boundary tests.
- **Seen on comparables:**
  - Agent Safehouse: "I've seen a whole lot of similar wrappers emerging over the past few months. What I really need is help figuring out which ones are trustworthy." ([HN](https://news.ycombinator.com/item?id=47303325)).
  - NanoClaw: "Personally I don't see why that's preferable to just running the whole thing in a container for single-user purposes" ([HN](https://news.ycombinator.com/item?id=47195950)).
- **Does it apply to you?** Yes. PRODUCT.md lists CI and SECURITY.md but no tests of the boundary itself. It also says "Hullbox adds no defenses beyond" Virtualization.framework/KVM, which is honest but invites "so what's yours is the network filter: show me it holds".
- **Do before launch:** gap ★1, the egress and escape test suite, linked from the first comment. The Safehouse maker's answer to Simon (auditable per-agent profiles, E2E tests under real agents) was one of the best-received replies in that thread.
- **Prepared answer:** "Fair. The boundary is the hypervisor: we rely on Virtualization.framework/KVM and add nothing on top. What's ours is the network path and the workflow. The tests in `[fill in: path]` try raw IPs, QUIC, DNS tricks and reconfiguring the network as guest root, and you can run them yourself with `[fill in]`. Boundary breaks go to the private route in SECURITY.md."

### 4. "Apple silicon only, Linux 'experimental', no Intel or Windows, and it's a Linux guest, so it's useless for Xcode/iOS work"
- **How likely:** Likely. Platform support was 22.5% of Safehouse comments and appeared on all six comparables, and your support matrix is narrow.
- **Seen on comparables:**
  - Agent Safehouse: "That is also Linux VM on MacOS. They're not MacOS containers.." and "So it's completely pointless / useless for MacOS or iOS development" ([HN](https://news.ycombinator.com/item?id=47301496)).
  - Agent Safehouse: "For those using pi, I've built something similar[1] that works on macOS+Linux, using sandbox-exec/bubblewrap." ([HN](https://news.ycombinator.com/item?id=47306126)).
- **Does it apply to you?** Yes. PRODUCT.md, Requirements: macOS 14+ on Apple silicon. Linux/firecracker is experimental and does not live-propagate worktrees. No Intel Macs or Windows. The guest is Linux.
- **Do before launch:** state the support matrix and "not for macOS/iOS builds" in the README's first screen. Don't let people discover it from an error.
- **Prepared answer:** "Correct. It's a Linux guest on Apple-silicon Macs today, so it's for work that runs on Linux, not Xcode builds. Linux hosts work through firecracker but are experimental (no live worktree sync yet). Intel and Windows aren't supported. `[fill in: roadmap, or 'no plans']`."

### 5. "Why do I need this at all? Agents are reliable now. I use a separate user, the prompts, or a remote box."
- **How likely:** Likely. Raised on Safehouse (several replies) and NanoClaw, and your pitch is built on fear of `rm -rf`.
- **Seen on comparables:**
  - Agent Safehouse: "With proper guardrails in claude.md and built-in safety measures, I haven't had a major incident in about 3 months." ([HN](https://news.ycombinator.com/item?id=47301969)) and "For most people, having agents operate remotely is more effective" ([HN](https://news.ycombinator.com/item?id=47303435)).
  - NanoClaw: "So I just made a separate linux agent "agent", and put myself in the agent group." ([HN](https://news.ycombinator.com/item?id=47048196)).
- **Does it apply to you?** Partly. Your doc's pitch ("approve every command … or hope no `rm -rf`") is exactly the framing this pushes back on. Your stronger argument is capability, not fear: root, services, native deps and Docker inside, with no prompts.
- **Do before launch:** lead the first comment with what the agent can *do* in Hullbox that it can't safely do on your host (install system packages, run Postgres, run untrusted tests at full speed). Mention the fear second.
- **Prepared answer:** "If prompts or a separate user work for you, keep them. Hullbox is for when you want the agent to actually be root: install packages, run databases and dev servers, build native deps. A separate user or a process sandbox makes that awkward, and on a remote box you lose the local loop. It's also why it's local: no hourly bill, and the repo stays on your disk."

### 6. "A whole VM per project on my 16 GB Mac? What's the RAM, disk and boot cost?"
- **How likely:** Possible. VM overhead came up on Safehouse and in a zerostack thread, and your numbers are vague ("seconds", about 1 GiB idle).
- **Seen on comparables:**
  - Agent Safehouse: "there’s also an overhead when running containers like docker on Mac (and windows). Only Linux has near-zero overhead." ([HN](https://news.ycombinator.com/item?id=47305754)).
  - zerostack: "I can't be certain it was getting OOM killed when I allowed the VM 4GB of RAM, but when I went to 16 it did seem to be more stable..." ([HN](https://news.ycombinator.com/item?id=48168463)).
- **Does it apply to you?** Yes. PRODUCT.md: idle VMs release memory "down to about 1 GiB", auto-stop after 30 idle minutes, boots take "seconds". The cap that suspends the least-recently-used VM is not shipped yet.
- **Do before launch:** publish measured numbers on a named machine: `[fill in: cold first boot, warm boot, RAM idle/working, disk per clone]`. zerostack won its thread by answering doubt with measurements.
- **Prepared answer:** "On `[fill in: machine]`: first boot `[fill in]` (one-time rootfs build), later boots `[fill in]`, idle `[fill in]` RAM after ballooning, and each sandbox only costs the disk the guest writes (APFS clonefile). Idle VMs stop after 30 minutes, and `hullbox snapshot` frees RAM entirely."

### 7. "The README reads AI-written. Why trust a vibe-coded security tool?"
- **How likely:** Possible. Seen on NanoClaw (one of its most-replied comments) and Safehouse's site. I could not see your README to judge exposure.
- **Seen on comparables:**
  - NanoClaw: "The smell of LLM from the docs of any project puts me off even when I like the idea of the project itself" ([HN](https://news.ycombinator.com/item?id=46850500)) and "Or is this just so hastily thrown together that the Quick Start is a hallucination?" ([HN](https://news.ycombinator.com/item?id=46850317)).
- **Does it apply to you?** Unknown. `[check: README, DESIGN.md and ARCHITECTURE.md wording; every command in the quickstart]`.
- **Do before launch:** write the first README screen and every thread reply yourself. Run the quickstart on a clean Mac.
- **Prepared answer:** only if true: "I write the docs and replies myself. `[fill in: how AI was used in the code, stated plainly]`." NanoClaw's maker defused this by saying it openly.

### 8. "Tried it: my installs vanished after `down`/`up`, `npm install` from a private registry was blocked, and the agent thrashed against the allow-list"
- **How likely:** Possible. Friction reports appeared on Safehouse (blocked tools, flaky headless browsers), and your design creates specific ones.
- **Seen on comparables:**
  - Agent Safehouse: "Process access is limited, so I can't ask Claude to run lldb or pkill or other commands" ([HN](https://news.ycombinator.com/item?id=47302262)) and "I've quite even seen them get blocked, assume something is wrong, and go _crazy_ trying to get around the block" ([HN](https://news.ycombinator.com/item?id=47306126)).
- **Does it apply to you?** Yes, in specific places:
  - The VM disk "is rebuilt fresh at every boot" (feature 6).
  - Unlisted registries and hosts are refused (feature 7).
  - The Linux provider bakes the repo in at create time.
  - Docker-in-sandbox is hardware-gated.
- **Do before launch:**
  - A README section, "my dependencies keep disappearing", pointing to a custom image or an `on create` hook.
  - Make the agent-facing block message say it is deliberate and how the human allows a host. `[check: what the guest sees on a refused connection]`.
  - State which Macs support Docker-in-sandbox: `[fill in]`.
- **Prepared answer:** "By design the VM disk is fresh every boot. Put your setup in the image or an `on create` hook in `hullbox.mod` (example: `[fill in: link]`). Blocked hosts show up in `hullbox network denials <name>`. Allow one with `hullbox network allow <name> <host>`."

## Also likely to come up
1. "How does the egress filter handle hard-coded IPs, DNS-over-HTTPS or QUIC? Show me the code path in gvproxy." (how it works. Your doc names a DNS-aware filter but not the mechanism for these cases.)
2. "Why gvproxy and a home-made go.mod-style `hullbox.mod` instead of vmnet/pf and devcontainer.json or TOML?" (why this component)
3. "How is this different from OrbStack, Colima or Tart?" (named alternatives. From general knowledge, not in the data.)
4. Wishes: "a macOS guest for Xcode work; Intel/Windows (WSL2) support; a read-only git mode or a per-sandbox deploy key instead of forwarding my whole ssh-agent."
5. "Can I use my Claude Pro/Max subscription token across five parallel sandboxes without breaking the terms?" (NanoClaw: "I was curious about being allowed to use a Claude Pro/Max subscription vs an API key" ([HN](https://news.ycombinator.com/item?id=46850751)))
6. "Sandboxing agents is unsolvable. Capability and safety pull against each other." (premise. Safehouse: "Have you considered that it's unsolvable?" ([HN](https://news.ycombinator.com/item?id=47302893)))
7. "Who is hullworks? There's no name and no company behind a tool that asks me to trust its boundary." (who is behind. Your launch material names no company and no people.)
8. "First run: `make install` failed with a Virtualization entitlement/codesign error" or "the first rootfs build took ages". (Day-one breakage. `[check: is the brew binary signed with the virtualization entitlement, and how long does the first build take?]`)
9. "Why does a sandbox open PRs and manage tickets? Scope creep." (inferred from ticket mode, `hullbox pr`. NanoClaw drew "now we need a new FemtoClaw to pick up the indie/boutique place" ([HN](https://news.ycombinator.com/item?id=47113933)))
10. "Docker inside only on some hardware: which Macs exactly?" (`[fill in]`)
11. "Pre-1.0 with breaking changes: will my sandboxes and `~/.hullbox` state survive upgrades?"
12. "Is 'Hullbox' already a product or package name?" (the name. `[check]`, not raised in the data.)

## What people will praise: from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| The idea: sandboxing agents is the problem to solve | Safehouse: "I honestly think that sandboxing is currently THE major challenge that needs to be solved for the tech to fully realise its potential." ([HN](https://news.ycombinator.com/item?id=47302296)) | Yes |
| Goodwill, "trying it tonight" | Safehouse: "Kudos to the project!" ([HN](https://news.ycombinator.com/item?id=47302276)) | Yes |
| A real VM boundary beats namespaces and process sandboxes | Safehouse: "using a virtualized kernel is a bit safer anyways" ([HN](https://news.ycombinator.com/item?id=47301485)); NanoClaw: "the only real option is to leverage the isolation of a VM" ([HN](https://news.ycombinator.com/item?id=47042181)) | Yes |
| Covers network and credentials, not only files (the defenders' answer to obj. 2) | Safehouse: "File-level sandboxing is table stakes at this point — the harder problem is credentials and network." ([HN](https://news.ycombinator.com/item?id=47302760)) | Yes: allow-list, ssh-agent proxy |
| Copy-on-write, throwaway state | Safehouse wish: "I do wish that there was a simple way to sandbox programs with an overlay or copy-on-write semantics" ([HN](https://news.ycombinator.com/item?id=47301342)) | Yes: clonefile/FICLONE, `destroy` |
| Free, local, no subscription | Safehouse: "Also personally I’d rather not pay monthly fees for stuff if it can be avoided." ([HN](https://news.ycombinator.com/item?id=47303453)) | Yes |
| A maker who is helpful and answers in the thread | Safehouse: "I also found the author to be helpful and responsive" ([HN](https://news.ycombinator.com/item?id=47305879)) | Partly: only if you show up all day |
| Real Docker inside the sandbox | NanoClaw: "A coding agent that generates a `Dockerfile` would surely benefit from starting a container with it." ([HN](https://news.ycombinator.com/item?id=47045947)) | Partly: hardware-gated |
| `network denials` as a log of what the agent tried to reach | inferred from your product | Yes |
| One command, already signed in, conversations kept across `destroy` | inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - Agent Safehouse: GitHub, then HN after 27 days, posted by a user. "Agent Safehouse – macOS-native sandboxing for local agents", 823 points, 178 comments ([HN](https://news.ycombinator.com/item?id=47301085)). The maker's first comment was the most-replied in the thread.
  - NanoClaw: HN on day 0, posted by the maker. "Show HN: NanoClaw – 'Clawdbot' in 500 lines of TS with Apple container isolation", 533 points ([HN](https://news.ycombinator.com/item?id=46850205)).
  - zerostack: GitHub, then HN after 4 days, posted by the maker. 575 points.
  - context-mode: a small Show HN (84 points) first, then a write-up with a number in the title (570 points).
  - All four ignited on HN, three of them posted by the maker.
- **Recommended order:**
  1. HN first, as you plan.
  2. If you already comment in HN sandbox and agent threads, do what Safehouse did beforehand: mention Hullbox where it is relevant (once per thread, disclosed).
  3. After HN, post a hands-on write-up to r/ClaudeCode. A Docker-based "run Claude Code in a container" post drew 57 points and 19 replies there ([Reddit](https://www.reddit.com/comments/1tw01pp/)).
  4. If the Show HN stalls, follow context-mode: a second HN post a few days later with a technical write-up, e.g. how the egress filter works when guest root cannot change it.
- **Title options** (title-only is fine; the specifics carry these titles):
  - "Show HN: Hullbox – Run Claude Code with --dangerously-skip-permissions in a throwaway VM"
  - "Show HN: Hullbox – A disposable Linux VM per repo for coding agents, egress denied by default"
  - "Show HN: Hullbox – Give your coding agent its own Linux VM on your Mac"
- **First comment:** "title only, no body" is risky. Post a maker comment within minutes, written by you. Say:
  - who you are;
  - why you built it;
  - what it can do (root, services, no prompts);
  - what it does *not* protect (ssh-agent pushes, allow-listed hosts, the hypervisor boundary is Apple's/KVM's);
  - the support matrix;
  - the comparison with Lima, Apple `container` and `/sandbox`;
  - where the boundary tests are.

## Pre-launch checklist
1. ★ Publish boundary and egress tests and a one-command self-check. Link them in the README and the first comment.
2. ★ Narrow the default blast radius: a way to run without ssh-agent forwarding or limited to the repo's remote. Put "what the agent can reach by default" at the top of the README. Reword "your keys never enter the VM" so it doesn't overclaim.
3. ★ README comparison table: Lima, Apple `container`, Docker Sandboxes, Claude `/sandbox`/sandbox-runtime, Agent Safehouse.
4. Support matrix and "Linux guest, not for Xcode/iOS builds" on the first README screen.
5. Measured numbers on a named Mac: first and warm boot, idle and working RAM, disk per clone.
6. Document persistent dependencies (custom image or `on create` hook) and how to allow a blocked host. Make the block message readable to the agent.
7. Credit gvisor-tap-vsock, the hcsshim ext4 writer, Virtualization.framework and firecracker prominently in the README, not only in NOTICE.
8. Test `brew install hullworks/tap/hullbox` and `make install` on a clean Apple-silicon Mac, including signing/entitlements `[check]`. Then run the demo GIF's exact steps.
9. Name the person behind hullworks in the README and the first comment.
10. Check that "Hullbox" is not taken as a product, package or trademark `[check]`.
11. Write the README's first screen and every thread reply yourself. Be in the thread for the first several hours.
