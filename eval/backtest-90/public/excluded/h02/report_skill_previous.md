# Launch review: Hullbox

## In one paragraph
Hullbox runs Claude Code, Codex, OpenCode or a plain shell inside a throwaway Linux VM on an Apple-silicon Mac. The guest has a deny-by-default network allow-list, the ssh-agent is forwarded instead of keys being copied in, and agent state survives when the VM is rebuilt. It is free and open source (Apache 2.0), and the launch is a title-only Show HN. Expect HN's usual mood for agent sandboxes: about a fifth positive, and most of the thread spent on "why not X" and "this doesn't solve the real threat." The closest comparable, Agent Safehouse, reached 823 points with 178 comments, and its thread was mostly that argument. What will land: a real hypervisor boundary instead of a policy file, network egress filtering with a denial log, and one command to get started. What gets attacked first: (1) "this is Lima / Apple `container` / Docker Sandboxes with extra steps"; (2) "the VM isn't the threat, your credentials and network are". The second one is half-true of your own design: github.com is pre-allowed, the ssh-agent is forwarded and the Claude token sits in the guest. Your doc admits all three. Then (3) "Claude Code already has `/sandbox`", (4) "why should I trust this binary?" and (5) "it's a Linux VM, so it's useless for Xcode/iOS, and virtio-fs is slow". The harsh parts are mostly fair. The good news is that Hullbox already answers more of them than any comparable did, if you say so up front.

## What I read
- **Your project:** `PRODUCT.md` (the only file. There is no code, README, docs or landing page to check, so every claim below about Hullbox is from that doc. Anything I could not confirm there is marked `[check: …]` or `[fill in: …]`).
- **Comparable breakouts:**
  - **Agent Safehouse.** Closest match: a free, Apache-2.0 macOS sandbox for local coding agents, solo maker, Homebrew, ignited on HN. 171 comments read in full.
  - **NanoClaw.** Agent isolation via Apple containers, then Docker. Its HN threads "Show HN: NanoClaw … with Apple container isolation" (533 pts), "NanoClaw moved from Apple Containers to Docker" and "Running NanoClaw in a Docker Shell Sandbox" argued containers vs microVMs. I read about 45 sandbox-related HN comments.
  - **cmux** (macOS dev tool for coding agents, GitHub → Show HN), **zerostack** (solo coding-agent infra, Show HN 575 pts) and **Entire** (agent tooling, harsh HN thread). These three were used for launch-post, "doesn't work" and launch-route patterns.
  - About 1,400 replies were scanned by the checklist. A cross-dataset grep for sandbox/VM/Lima/devcontainer/microVM/`dangerously-skip` matched 444 comments; I read the top 120.
- **Data limits that matter here:**
  - Only one direct comparable (Agent Safehouse) has a full launch thread. Its mechanism is a process sandbox, not a VM, so some objections flip for you, often in your favour.
  - Nobody in the dataset launched a VM-per-project agent tool, so objections specific to VMs (boot time, RAM, nested virtualization) are partly inference.
  - All comparables succeeded, and the data is English-only, through December 2026.
  - No web access, so I could not check whether the name "Hullbox" is taken.

## Likely objections, most likely first

### 1. "Why not just use Lima / Apple's `container` / Docker Sandboxes? This is a wrapper around Virtualization.framework."
- **Seen on comparables:** Agent Safehouse and NanoClaw both had named alternatives as their most common reply type. On Agent Safehouse:
  - "I regularly use a Lima VM as a VSCode remote workspace to run yolo agents in." ([HN](https://news.ycombinator.com/item?id=47301485))
  - "I have been running headless VMs with Lima and VZ for a while now with absolutely zero problems. I just mount a directory I want Claude Code to be able to see and nothing more." ([HN](https://news.ycombinator.com/item?id=47301601))
  - Another commenter posted a six-line recipe for running Claude Code in Apple `container` ([HN](https://news.ycombinator.com/item?id=47302154)).
  - On NanoClaw: "Docker Sandboxes are microVMs." ([HN](https://news.ycombinator.com/item?id=47042181))
  - The "just a wrapper" framing was the top critique on Agent Safehouse: "This is just a wrapper around sandbox-exec." ([HN](https://news.ycombinator.com/item?id=47301342))
- **Does it apply to you?** Yes. `PRODUCT.md` → "Positioning" says outright "Lima is a general VM manager … Both use Virtualization.framework." A skeptic will read that as a confession. Your real difference is the workflow, and it is spread across 15 features.
- **Do before launch:**
  - Put a five-row comparison table at the top of the README: Lima, Apple `container`, Docker Sandboxes, devcontainer, Claude Code `/sandbox`. Columns: separate kernel, egress allow-list with a denial log, keys out of the guest, agent auto-attached and signed in, conversations survive a rebuild, one command with no config file.
  - Only fill cells you have checked yourself. Mark the rest `[check: …]`.
- **Prepared answer:** "Yes, under the hood it's Virtualization.framework, the same as Lima. Hullbox is the workflow on top: one command boots a VM for that repo and attaches Claude already signed in. Egress is deny-by-default and enforced outside the guest, with a log of what the agent tried to reach. Keys stay on the host, and conversations survive `destroy`. If you already have Lima plus a hand-built allow-list and token setup, you may not need this."

### 2. "The VM isn't the threat. Your credentials and network are. You forward the ssh-agent and pre-allow github.com, so the agent can push or exfiltrate anyway."
- **Seen on comparables:** This was the second big thread on Agent Safehouse, and NanoClaw's sandbox threads were built around it.
  - "File-level sandboxing is table stakes at this point — the harder problem is credentials and network." ([HN](https://news.ycombinator.com/item?id=47302760))
  - "The real threat is the agents access to your accounts and services. Why always the fixation on the hardware?" ([HN](https://news.ycombinator.com/item?id=47309767))
  - On NanoClaw: "sandboxes isolate execution from the host, but don't control data flow inside the sandbox." ([HN](https://news.ycombinator.com/item?id=47041789))
- **Does it apply to you?** Partly, and your own doc spells it out (`PRODUCT.md` → "Known limitations"):
  - github.com is pre-allowed, along with npm, PyPI and Anthropic.
  - The forwarded ssh-agent can push to any repo it can reach.
  - The Claude token and forwarded env vars are readable by the agent.
  - "The allow-list blocks unknown servers, not ones you have allowed."
  - A commenter will point out that a gist or a push to a public repo is an exfiltration channel through an allowed host.
- **Do before launch:**
  - Add a short "Threat model" section near the top of the README (not only in SECURITY.md) with two lists. What Hullbox stops: host files, keychain, unknown hosts, `rm -rf` on the host. What it does not stop: anything through allowed hosts, pushes via the forwarded agent, secrets you pass in.
  - Consider a per-sandbox switch to turn off ssh-agent forwarding, or to restrict it to read-only fetch, and say whether one exists `[fill in: can agent forwarding be disabled or scoped per sandbox?]`.
  - Consider shipping a "strict" named policy that does not pre-allow github.com.
- **Prepared answer:** "Agreed. A VM doesn't fix credential or egress risk, and we say so in Known limitations. What Hullbox changes: your files and keychain aren't in the guest, keys never enter it, and every connection to an unlisted host is refused and logged outside the guest, where root can't change it. What's still exposed is whatever you allow, including github.com and the forwarded agent's push access. That's why we tell people to review output like a stranger's PR. `[fill in: how to run with no agent forwarding / a stricter policy]`."

### 3. "Claude Code already has `/sandbox` (sandbox-runtime). Why add a whole VM and then turn on `--dangerously-skip-permissions`?"
- **Seen on comparables:** This was the most-replied question on Agent Safehouse after the creator's own comment.
  - "But why use this over editing the CLI's settings file directly (e.g. https://code.claude.com/docs/en/sandboxing#configure-sandboxing)?" ([HN](https://news.ycombinator.com/item?id=47304797))
  - "so this works the same as Claude Code /sandbox? The innovation being that it's harness-agnostic?" ([HN](https://news.ycombinator.com/item?id=47301363))
  - The do-nothing version appeared too: "now, as of March 2026, at least in my experience, agents have become more reliable … I haven't had a major incident in about 3 months." ([HN](https://news.ycombinator.com/item?id=47301969))
- **Does it apply to you?** Yes. Full autonomy is the default (`PRODUCT.md` → Feature 3: Claude with `--dangerously-skip-permissions`, Codex with `--dangerously-bypass-approvals-and-sandbox`). Readers who skim will see "turns off safety flags" before they see "inside a VM".
- **Do before launch:** Lead the README with the comparison in one sentence: built-in sandboxes are process policies on your real machine, while Hullbox is a separate kernel with nothing of yours mounted except the repo. Show `cat ~/.ssh/id_rsa` finding nothing in the demo GIF if it doesn't already.
- **Prepared answer:** "Built-in sandboxes are good for light rules, but they run on your machine and depend on the policy being exactly right. Installs, background services and Docker are awkward in them. Hullbox's boundary is the hypervisor, so a policy mistake can't expose your keychain. If you want both, `--safe` keeps the agent's own approval prompts on inside the VM."

### 4. "Why should I trust this? There are a dozen of these. Show me tests and a threat model, and I'm not running a Go binary from your own tap."
- **Seen on comparables:**
  - Simon Willison on Agent Safehouse: "I've seen a whole lot of similar wrappers emerging over the past few months. What I really need is help figuring out which ones are trustworthy." ([HN](https://news.ycombinator.com/item?id=47303325))
  - "Yet the first thing I find in your README is that to install your tool I need to trust some random server serve me an .sh file … Come on man, give me a tarball :)" ([HN](https://news.ycombinator.com/item?id=47303837))
  - The Agent Safehouse creator defended a shell script over a binary: "I picked Bash because I'm scared of all Go and Rust binaries out there!" ([HN](https://news.ycombinator.com/item?id=47301821))
  - The thread drew at least 15 links to rival sandboxes.
- **Does it apply to you?** Yes. It is a compiled Go binary from `hullworks/tap`, pre-1.0, with "releases will break things". The doc names no company and one main developer (`PRODUCT.md` → Makers). You also say "Hullbox adds no defenses beyond" Virtualization.framework/KVM. That is honest, and it will be quoted.
- **Do before launch:**
  - Publish boundary tests people can read and run. Examples: guest root trying to reach an unlisted host over TCP, UDP/QUIC and ICMP; trying to change the filter; reading host `~/.ssh`; finding the Claude token outside what you document.
  - Link them from the README's first screen.
  - Publish signed release binaries and checksums built in CI, with the source build (`make install`) as an equal option.
  - Say who you are in the first comment.
- **Prepared answer:** "Fair. Here are the tests that try to break the boundary from root in the guest: `[fill in: link]`. SECURITY.md has a private route for boundary breaks. Release binaries are built in CI `[fill in: how they're built and signed]`, and `make install` builds from source with Go. I'm `[fill in: who you are]`, the main developer."

### 5. "It's a Linux VM. Useless for Xcode/iOS work, and file I/O over virtio-fs will crawl on `npm install`."
- **Seen on comparables:**
  - "That is also Linux VM on MacOS. They're not MacOS containers.. So it's completely pointless / useless for MacOS or iOS development" ([HN](https://news.ycombinator.com/item?id=47301496))
  - "For me, it's file system latency on mac os when virtualizing that kills me. Cargo, npm, pip, etc create many small files" ([HN](https://news.ycombinator.com/item?id=47308414))
  - Other requests on the same thread: Xcode build agents, USB passthrough for iPhones, and Windows.
  - Platform questions were 22.5% of Agent Safehouse's comments, the second-largest bucket after security.
- **Does it apply to you?** Yes. The guest is Linux and the host must be macOS 14+ on Apple silicon. Linux/firecracker is experimental and does not live-propagate worktrees. There is no Intel Mac or Windows support. On macOS the repo is live-mounted over virtio-fs (`PRODUCT.md` → "How it works", "Requirements").
- **Do before launch:**
  - Add a "Not for" line to the README: macOS/iOS builds, Windows, Intel Macs.
  - Measure and publish one number for a dependency-heavy install on the virtio-fs mount compared with native `[fill in: e.g. npm install on a real repo, host vs guest]`.
  - If `node_modules` can live on the guest's own disk instead of the mount, document how.
- **Prepared answer:** "Correct, it's for Linux workloads. If your agent needs Xcode, this isn't the tool. On file I/O, `[fill in: measured numbers and any guidance, e.g. keeping dependency dirs on the guest disk]`. Windows and Intel Macs aren't supported, and Linux is experimental."

### 6. "Prompt injection doesn't care about your VM."
- **Seen on comparables:**
  - "cool project but prompt injection doesn't care about your filesystem permissions. the malicious instruction comes from a file the agent is allowed to read." ([HN](https://news.ycombinator.com/item?id=47318542))
  - "Prompt injection attacks are very much a thing. It doesn't matter how good the agent is, its vulnerable" ([HN](https://news.ycombinator.com/item?id=47302014))
  - On NanoClaw, a reply that "Putting these NanoClowns inside a container will not protect you from all kinds of safety hazards." ([HN](https://news.ycombinator.com/item?id=47113949))
- **Does it apply to you?** Partly. An injected agent still has the repo, allowed hosts and push access. What it doesn't have is your host or unknown endpoints.
- **Do before launch:** Nothing new beyond the threat-model section from objection 2. Make sure "limits the damage of an injected agent, doesn't prevent injection" is stated in plain words.
- **Prepared answer:** "Right, Hullbox doesn't stop injection. It limits the damage: an injected agent can't read your host or reach hosts you haven't allowed, and `network denials` shows what it tried. Whatever you've allowed, it can still use."

### 7. "Agents go crazy trying to get around a blocked connection."
- **Seen on comparables:**
  - "I've quite even seen them get blocked, assume something is wrong, and go _crazy_ trying to get around the block, never stopping to ask for user input." ([HN](https://news.ycombinator.com/item?id=47306126))
  - "at least twice the agent inside tried really hard to go around the firewall, so I ended up intercepting calls to `connect` to return a message that says 'Connection refused by the sandbox, don't try to bypass'." ([HN](https://news.ycombinator.com/item?id=47306497))
- **Does it apply to you?** Likely. Deny-by-default egress means agents will hit refusals on day one. The doc doesn't say what the agent sees when a connection is refused, or whether it is told it is sandboxed `[fill in: what the guest sees on a refused connection; does the agent get any instruction about the sandbox?]`. The `agent` block in `hullbox.mod` can carry instructions.
- **Do before launch:** Ship a default agent instruction that says "you are in a sandbox; refused connections are deliberate; tell the user to run `hullbox network allow …`". Make the refusal error message say the same.
- **Prepared answer:** "Default instructions tell the agent that refusals are deliberate and to ask, and `hullbox network denials` shows you exactly what it tried, so allowing a host is one command."

### 8. "The post and README read AI-written, it's vibe-coded, and it's pre-1.0 with breaking changes. Come back later."
- **Seen on comparables:**
  - On NanoClaw (9 replies): "The smell of LLM from the docs of any project puts me off even when I like the idea of the project itself" ([HN](https://news.ycombinator.com/item?id=46850500))
  - On Agent Safehouse: "wow it's interesting how noticeable sites built with claude maybe with the frotnend-design skill are now" ([HN](https://news.ycombinator.com/item?id=47303840))
  - Praise on that thread was framed against the same thing: "nicely minimalistic rather than the usual vibe coded ever expanding mess" ([HN](https://news.ycombinator.com/item?id=47305879))
  - Launch-post complaints were 3.5% of comments across the five comparables.
- **Does it apply to you?** Possibly. I can't see your README. A title-only Show HN means the first comment and the README carry the whole pitch. The doc's long feature list (ticket mode, PR opening, blocklist subscriptions, snapshots) can read as "ever-expanding" for a pre-1.0 tool.
- **Do before launch:** Write the first comment and the README's opening screen yourself, by hand. Keep the README's top section to: the problem, one command, the threat model and "not for". Move ticket mode and named policies below the fold.
- **Prepared answer:** Disclose how it was built if asked, plainly, the way NanoClaw's maker did. Don't argue about it.

## Also likely to come up
1. "Agents are reliable now; I haven't had an `rm -rf` in months. This is solving last year's problem." (The premise. Drawn on Agent Safehouse, [HN](https://news.ycombinator.com/item?id=47301969).)
2. "Why local at all? Run it on a $3 VPS or a remote box that stays up while my laptop sleeps." (Agent Safehouse: [HN](https://news.ycombinator.com/item?id=47303435), [HN](https://news.ycombinator.com/item?id=47307914). You say you're "for the machine on your desk"; agents stop when the Mac sleeps `[check: behaviour on host sleep]`.)
3. "Capability vs safety is unsolvable. People will just allow `*`." (Agent Safehouse, [HN](https://news.ycombinator.com/item?id=47302893).)
4. "How does the DNS-aware filter work when an allowed domain shares a CDN IP with an unlisted one?" (A mechanism the doc names without explaining. `[fill in: matching rule for shared IPs / SNI]`.)
5. "Why gvproxy's userspace TCP/IP stack and not vmnet/pf? What's the throughput hit on big downloads?" (Why this component. Inferred from `PRODUCT.md` → Networking.)
6. "How is this different from sandvault / yolobox / yoloai / Amika / container-use / trailofbits' claude-code-devcontainer / nono.sh / Lume / shuru?" (All of these were named on the Agent Safehouse thread. Have one line ready.)
7. Wish: "Let me review and apply the agent's changes instead of it writing straight into my worktree." (yoloai's "I choose which of their changes to apply outside as commits", [HN](https://news.ycombinator.com/item?id=47305247). Your worktree mount is writable.)
8. Wish: "Headless Chrome / Playwright inside the sandbox for testing." (Agent Safehouse's creator called browser support flaky and the hardest case, [HN](https://news.ycombinator.com/item?id=47301872). `[fill in: does a browser run in the guest, and which hosts need allowing?]`)
9. Wish: "A way for the agent to ping me when it's stuck instead of guessing." (Agent Safehouse, [HN](https://news.ycombinator.com/item?id=47301554).)
10. "Docker-in-the-sandbox didn't work on my M1/M2." (Day-one breakage. It needs nested virtualization on supported hardware. `[fill in: exact chips and macOS versions]`. Put them in the README, or people will post the failure.)
11. "First `hullbox` took ages and then failed on my image." (Day-one breakage. The first boot pulls, flattens and writes ext4 `[fill in: typical first-boot time for the default image]`. Show progress output.)
12. "Five VMs at 1 GiB idle each on a 16 GB Mac?" (Inferred from your "about 1 GiB" idle claim. The admission-control and auto-stop behaviour should be in the README.)
13. "Is putting my Claude subscription token in every VM allowed, or will Anthropic ban me?" (Subscription-token worries were a 71-reply Reddit thread around OpenCode/OpenClaw, [Reddit](https://www.reddit.com/comments/1qrghxk/), and came up on NanoClaw, [HN](https://news.ycombinator.com/item?id=46850751). You use `claude setup-token`, so say that plainly.)
14. "Who is behind hullworks? No company, no names." (Who's behind it. `[check: is "Hullbox" already taken by a product or package?]`)

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill: "this is the problem that matters" | "I honestly think that sandboxing is currently THE major challenge that needs to be solved for the tech to fully realise its potential." — Agent Safehouse ([HN](https://news.ycombinator.com/item?id=47302296)) | Yes |
| A real kernel boundary beats a container or process policy (the defenders' answer to objection 3) | "using a virtualized kernel is a bit safer anyways" ([HN](https://news.ycombinator.com/item?id=47301485)); "Docker containers are not security boundaries." ([HN](https://news.ycombinator.com/item?id=47301434)) | Yes |
| Keychain and keys out of reach | "running macOS in a VM … is the most secure solution … (Critical feature: no access to my keychain.)" ([HN](https://news.ycombinator.com/item?id=47305005)); on NanoClaw, keeping the real key out of the sandbox drew "this is wild!" ([HN](https://news.ycombinator.com/item?id=47045017)) | Partly: ssh keys stay out, but the Claude token is in the guest |
| Domain-level egress filtering | Agent Safehouse's creator: "I wish it offered more controls of outbound network requests (ie filtering by domain)" ([HN](https://news.ycombinator.com/item?id=47305884)) | Yes |
| Writes are thrown away; the host is untouched | "I do wish that there was a simple way to sandbox programs with an overlay or copy-on-write semantics" ([HN](https://news.ycombinator.com/item?id=47301342)) | Partly: the VM disk is rebuilt every boot, but the repo mount is live and writable |
| Works across agents, not tied to one harness | "this standardizes and centralizes it" ([HN](https://news.ycombinator.com/item?id=47308479)) | Yes: Claude, Codex, OpenCode, shell |
| Free, local, no subscription | "Also personally I'd rather not pay monthly fees for stuff if it can be avoided." ([HN](https://news.ycombinator.com/item?id=47303453)) | Yes |
| A maker who answers in the thread | "I also found the author to be helpful and responsive" ([HN](https://news.ycombinator.com/item?id=47305879)) | Only if you stay in the thread on launch day |
| `network denials` as a readable log of what the agent tried | Inferred from your product (demo GIF shows it) | Yes |
| Snapshot/resume with dev servers still running, and VM wreckage fixed by `destroy && hullbox` | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - **Agent Safehouse:** GitHub → HN after 27 days, ignited by a user rather than the maker. "Agent Safehouse – macOS-native sandboxing for local agents" got 823 pts and 178 comments ([HN](https://news.ycombinator.com/item?id=47301085)). The creator's first comment, "Creator here … Yes, it's just a policy-generator for sandbox-exec", became the head of the thread and disarmed the "just a wrapper" attack early.
  - **NanoClaw:** Show HN on day 0, ignited by the maker. "Show HN: NanoClaw – 'Clawdbot' in 500 lines of TS with Apple container isolation" got 533 pts and 224 comments ([HN](https://news.ycombinator.com/item?id=46850205)), then a second HN wave with "NanoClaw moved from Apple Containers to Docker" (169 pts, [HN](https://news.ycombinator.com/item?id=47113731)).
  - **cmux:** GitHub → Show HN after 22 days, ignited by the maker, 198 pts ([HN](https://news.ycombinator.com/item?id=47079718)).
  - **zerostack:** GitHub → HN after 4 days, 575 pts ([HN](https://news.ycombinator.com/item?id=48164287)).
  - All four that matter caught fire on HN, and none needed X or Product Hunt.
- **Recommended order:**
  - Show HN first, as planned. That is where every comparable ignited.
  - Title-only is fine for a Show HN linking the repo, but post your own first comment within minutes, as Agent Safehouse's creator did.
  - If it doesn't catch, the data supports a second, later HN post built around a concrete event, the way NanoClaw got a second wave from "moved from Apple Containers to Docker". For you, that could be Linux/firecracker parity or a published boundary test suite.
  - If you already have an audience on X, post the demo GIF there the same day. Otherwise skip it; nothing in these comparables came from X.
  - r/LocalLLaMA and r/ClaudeCode are a sensible follow-up once Linux is less experimental.
- **First post, title options** (modelled on what carried the comparables: plain mechanism plus target):
  - "Show HN: Hullbox – a throwaway Linux VM per repo for Claude Code and Codex"
  - "Show HN: Hullbox – run coding agents with skip-permissions inside a local VM"
  - "Show HN: Hullbox – local microVMs for coding agents, with deny-by-default egress"
- **What the first comment should say:**
  - Who you are.
  - Why you built it, as one real incident if you have one.
  - "Yes, it's Virtualization.framework like Lima. Here's what it adds."
  - The threat model in three lines, including github.com, ssh-agent and the token.
  - "Not for macOS/iOS builds, Windows or Intel Macs."
  - Links to the boundary tests.
  - An invitation to try to break it.
- I can draft the first comment and the README's opening screen next, or go deeper on any objection.

## Pre-launch checklist
- **Comparison table** in the README: Lima, Apple `container`, Docker Sandboxes, devcontainer, Claude Code `/sandbox`. Only verified cells.
- **Threat model on the README's first screen:** what is stopped, and what is not (allowed hosts incl. github.com, forwarded ssh-agent push access, Claude token and env in the guest).
- **A stricter option:** a way to disable or scope ssh-agent forwarding, and a "strict" policy without github.com pre-allowed, or say plainly that neither exists yet.
- **Boundary tests** anyone can read and run, linked from the README.
- **Releases:** binaries built in CI, with checksums or signatures. `make install` stays a first-class path.
- **Refusals the agent understands:** a default agent instruction and refusal message saying the block is deliberate and how the user allows a host.
- **"Not for" line:** macOS/iOS builds, Windows, Intel Macs. Linux is experimental.
- **Hardware list** for Docker/Kind inside the sandbox (chips, macOS version).
- **One measured number** for file-heavy installs over virtio-fs, and first-boot time for the default image.
- **Credit** the vendored gvisor-tap-vsock and hcsshim ext4 writer in the README, not only in NOTICE.
- **Clean-machine test:** `brew install hullworks/tap/hullbox`, `cd repo`, `hullbox` on a fresh Apple-silicon Mac. Also check that every docs link in the README resolves and that the demo GIF matches the current CLI.
- **Name check:** `[check: is "Hullbox" taken by an existing product, package or trademark?]`
- **Hand-written** first comment and README intro, and plan to be in the thread for the first several hours.
