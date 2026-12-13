# Launch review

**Product:** Hullbox, a throwaway Linux VM for your coding agent

## In one paragraph
Hullbox gives each repo its own disposable Linux VM on an Apple-silicon Mac. Claude Code, Codex or OpenCode run as root inside it with permissions off, behind a deny-by-default egress allow-list, with your repo mounted and your keys kept on the host. It is for developers who already use coding agents and are tired of choosing between approving every command and running `--dangerously-skip-permissions` on the laptop that holds their keychain. The honest verdict: the need is real and the timing is good, and the engineering details (no Docker daemon, rootfs written straight from OCI layers, userspace network stack the guest cannot touch, vsock instead of sshd, egress denial log) will earn respect from the people who read Show HN closely. What will be attacked first, and fairly, is the gap between the security language and the actual threat model. DNS resolves everything, so "every protocol is filtered" is not true. github.com is pre-allowed and the ssh-agent is forwarded, so the most useful exfiltration and damage routes stay open by default. The second attack will be "why not Docker / Lima / OrbStack / Apple's `container` / Claude Code's own sandbox?", and a title-only post gives you no place to answer it before the thread decides for you. Fix the DNS claim and the default-exposure story before launch and this is a strong Show HN. Leave them and the top comment will be a takedown of your security claims.

## What I read
- **Your project:** `PRODUCT.md` only (product doc, features, architecture, claims, limitations, launch assets). I read no code, README, docs or demo, so I cannot check that the doc matches what ships.
- **Comparable products I know of:** Lima, Colima, OrbStack, Tart, Apple's `container` tool (one lightweight VM per container on Apple silicon), Docker Desktop and devcontainers, Docker's agent-sandbox work, Anthropic's sandbox-runtime and Claude Code's built-in sandboxing, Codex's built-in sandbox, Dagger's container-use, cloud sandboxes (E2B, Daytona, Modal and similar), and a long tail of "run Claude in a container" scripts and repos. **Limits:** I have no web access in this review and my knowledge has a cutoff. The agent-sandbox space moves monthly, so check the current state of Docker's, Apple's and Anthropic's offerings before launch day. There may be a direct VM-per-agent competitor I don't know about. I have no dataset of real comments. Everything below about how people will react is reasoned expectation, not quotation.

## The product itself
- **Who it is for, and what they do today:** Developers on Apple-silicon Macs who run CLI coding agents and want unattended full autonomy. Today they approve prompts by hand, run skip-permissions on the host and hope, use Claude Code's or Codex's built-in OS sandbox, hand-roll a devcontainer or Docker setup (often with the host Docker socket mounted), run a Lima/OrbStack VM by hand, or pay for a cloud sandbox.
- **Is the need real?** **Strong.** Permission fatigue and "the agent deleted/pushed/leaked something" stories are a recurring theme wherever these agents are discussed. Vendors shipping their own sandboxes confirms the demand. The open question is not need but **whether a whole VM per project is the right weight** for most people, compared with lighter options that are now built in.
- **Already out there:**
  - **Claude Code / Codex built-in sandboxing (sandbox-runtime, Seatbelt/bubblewrap):** ahead on zero install, zero extra RAM and vendor trust. Behind on root, system packages, background services, a separate kernel, and failure mode (one policy mistake exposes the host).
  - **Devcontainers / Docker (incl. Docker's own agent sandbox efforts):** ahead on familiarity, Windows/Linux/Intel support and ecosystem. Behind on kernel isolation and the common habit of handing over the host Docker socket. You need no daemon.
  - **Lima / Colima / OrbStack / Tart:** ahead on maturity, users, cross-workload use and (OrbStack) polish and file-sharing speed. Behind on the agent workflow: per-project VM, attached and signed-in agent, egress allow-list with a denial log, persisted conversations, ticket mode.
  - **Apple `container`:** ahead on Apple's backing and the same VM-per-container model on the same framework. Behind on everything agent-specific. This is the comparison most likely to surface, because it is architecturally the nearest.
  - **Cloud sandboxes (E2B, Daytona, Modal…):** ahead on fleets, parallelism beyond one laptop, and no local RAM cost. Behind on local-first, no hourly billing, and code staying on your machine.
- **What gets products like this picked up:**
  - A concrete fear story plus a one-command fix — **have** (demo GIF shows a blocked exfil attempt).
  - Security claims that survive expert reading — **partly** (honest limitations section, but some headline claims overreach; see objections 1 and 2).
  - A clear answer to "why not X" — **missing from the launch** (it is in your doc, not in a title-only post).
  - Works on the reader's machine — **partly** (Apple silicon only; Linux experimental).
  - Credible maintenance — **partly** (CI, SECURITY.md, docs, but one developer, pre-1.0, no org behind it).
- **What would stop a willing user:** Intel Mac / Windows / serious Linux use (hard stop). Installing an unsigned-or-unknown-signer binary from a new third-party Homebrew tap that runs a hypervisor and handles their Claude token (trust). RAM on a 16 GB laptop with several VMs (cost). The first-boot rootfs build (time to first result). Losing apt installs on every reboot of the VM (friction).

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ "Every protocol is filtered" is false while DNS resolves everything; DNS is an open exfil channel | Feature 7: "DNS resolves everything"; Claims: "applies to every protocol that can leave the guest" | Blocks adoption (with the security-minded crowd you most need) — Obj. 1 | Resolve only allow-listed names (NXDOMAIN otherwise) and log refused lookups, or rate-limit/log non-allowed queries and drop the claim. Small–medium |
| ★ Default exposure: github.com pre-allowed + forwarded ssh-agent = agent can publish your code and push to any repo you can | Known limitations, features 7 and 9 | Hurts; undercuts the pitch — Obj. 2 | Make ssh-agent forwarding opt-in or per-key/confirm-on-sign; ship a "strict" preset with no GitHub; state the residual risk in the README's first screen. Medium |
| ★ No answer to "why not Docker / Lima / OrbStack / Apple `container` / built-in sandbox" at launch | Launch is title-only; positioning lives only in the doc | Hurts — Obj. 3 | First comment plus a README comparison table. Small |
| Platform reach: Apple silicon only; Linux provider lacks live mounts | Requirements; limitation on firecracker | Blocks adoption for a large slice of readers — Obj. 5 | Say it in the title or first line; give a Linux timeline. Large to fix, small to disclose |
| VM disk wiped every boot (except snapshot / firecracker), so installs vanish | Feature 6 | Hurts — Obj. 8 | Document `on create` hooks and custom images prominently, or keep disk until destroy on macOS too. Small–medium |
| Trust signals for a binary that runs VMs and holds your Claude token | New tap, one dev, pre-1.0, no signing stated | Hurts — Obj. 6 | Signed/notarized release, reproducible build notes, checksums. Small–medium |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "'Every protocol is filtered' — except DNS, which resolves everything. That's a textbook exfiltration channel."
- **How likely:** Very likely — the readers drawn to a sandbox launch are exactly the ones who check egress claims, and your own doc states both facts a few lines apart.
- **Why I expect it:** Data encoded in subdomain labels and resolved through the host's resolver leaves the machine without any TCP/UDP to an unlisted host. Security launches get judged by their strongest claim. One false absolute makes readers distrust the true ones.
- **Does it apply to you?** **Yes.** Feature 7 says DNS resolves everything. The Claims section says the filter covers every protocol that can leave the guest. Both can't stand.
- **Do before launch:** Ideally answer NXDOMAIN for names not on the allow-list (a DNS-aware filter makes this natural) and list refused lookups in `network denials`. If you can't ship that in time, change the claim to "TCP, UDP and ICMP to unlisted hosts are refused; DNS lookups still go out and are a known low-bandwidth channel", and put it in Known limitations. Do not launch with the current wording.

### 2. "So the agent can't read my SSH key, but it can push to every repo I have access to and paste my code into a gist. What exactly is this protecting?"
- **How likely:** Very likely — the most natural "gotcha" once someone reads the defaults.
- **Why I expect it:** For most developers the realistic harm from an agent is not "deletes my laptop", it is "pushes something bad", "leaks proprietary code" or "leaks a token". The prompt-injection crowd will point out that a poisoned README or issue can steer the agent, and that github.com is both allowed and writable.
- **Does it apply to you?** **Yes, and you already admit it.** Known limitations: writable worktrees, forwarded ssh-agent can push anywhere it can reach, github.com pre-allowed, pushed-in secrets and the Claude token are readable and sendable to allowed hosts.
- **Do before launch:** Ship tighter defaults or a clearly named strict mode: ssh-agent forwarding off unless enabled per sandbox (or limited to one key with confirm-on-use), GitHub allowed only when forwarding is on, `--safe` documented next to it. **Prepared answer:** "Right. Hullbox protects your machine — files, keychain, other projects, unknown hosts — not the things you deliberately hand the agent. Anything mounted or allow-listed is exposed, and we say so in the README. If you don't want pushes, run with `--no-ssh-agent` [or whatever the flag is] and drop GitHub from the allow-list. Treat its output like a stranger's PR."

### 3. "Why not just use Lima / OrbStack / a devcontainer / Apple's `container` / Claude Code's built-in sandbox?"
- **How likely:** Very likely — every local-sandbox launch draws this, and here there are five plausible "just use X" answers, two of them free and already installed for many readers.
- **Why I expect it:** The VM-per-project idea is easy to describe as "a shell script around Lima". Apple's `container` uses the same framework, and Claude Code ships its own sandbox. People will argue the agent vendor's sandbox is "good enough".
- **Does it apply to you?** **Partly.** Your doc has a sharp answer (workflow on top of a VM: repo mounted, agent signed in, egress allow-listed and logged, conversations persisted, ticket mode, no Docker socket). But a title-only Show HN shows none of it.
- **Do before launch:** Post a first comment within a minute of submitting, with a five-row comparison (built-in sandbox, devcontainer, Lima/OrbStack, Apple `container`, cloud). Put the same table in the README. Credit Lima and Apple `container` generously. Don't claim to beat them as VM managers.

### 4. "Defaulting to `--dangerously-skip-permissions` is irresponsible."
- **How likely:** Likely — the flag name does the arguing for them.
- **Why I expect it:** Some readers will see the default without reading why. Others will argue that the VM doesn't make bad code, bad commits or bad pushes safe (objection 2 again).
- **Does it apply to you?** **Partly.** The default is the point of the product, and `--safe` exists. But since pushes and GitHub egress are on by default, "contained" is overstated.
- **Prepared answer:** "That flag is the reason the product exists: the risk of skip-permissions is the host, and Hullbox takes the host out of reach. The agent is root in a VM it can wreck; `hullbox destroy && hullbox` gets you a new one. If you want prompts anyway, `--safe` turns the bypass off per session. What it can still do is limited to what you mounted and allowed — see the limitations section."

### 5. "Apple silicon only? Linux 'experimental' and it can't even live-mount the repo? Pass."
- **How likely:** Likely — a big share of readers are on Linux workstations or Windows, and a Linux-first audience finds it odd that a Linux VM tool treats Linux as second-class.
- **Why I expect it:** Platform-limited launches routinely lose part of the thread to "doesn't run on mine" comments.
- **Does it apply to you?** **Yes.** macOS 14+ Apple silicon only. The firecracker provider bakes the repo in at create time and has no live worktree propagation.
- **Do before launch:** Put "for Apple-silicon Macs" in the title or the first line of the comment so nobody feels baited. **Prepared answer:** "Mac first because that's where most people run these agents locally and where Virtualization.framework makes this cheap. Linux via firecracker works but doesn't live-mount yet; that's the next big item [link to issue]. No Intel or Windows plans right now."

### 6. "One dev, pre-1.0, 'releases will break things', a brand-new Homebrew tap, and it wants my Claude token. Hard pass for anything real."
- **How likely:** Likely — trust questions grow with how much access a tool needs, and this one runs a hypervisor, holds an auth token and forwards your ssh-agent.
- **Why I expect it:** Bus-factor and maintenance questions are standard for single-maintainer infra tools. Security-adjacent tools get an extra layer of "who are you?".
- **Does it apply to you?** **Partly.** Apache 2.0, CI, SECURITY.md with a private reporting route, ARCHITECTURE.md and honest limitations all help. The doc doesn't mention signed/notarized binaries, checksums or a release process.
- **Do before launch:** Sign and notarize the macOS binary (the Virtualization entitlement requires code signing anyway, so say how it's done). Publish checksums. Say in one line where the Claude token is stored on the host and that it is only injected into the guest. **Prepared answer:** "Fair. It's pre-1.0 and one main maintainer; the CLI is the stable surface and internals will move. Everything runs locally, the code is Apache 2.0, and SECURITY.md has a private route for boundary breaks."

### 7. "A VM per project means GBs of RAM. My 16 GB MacBook can't run three of these plus an IDE."
- **How likely:** Likely — VM tools always get a resource thread.
- **Why I expect it:** "VM" signals heavy, and the parallel-tickets pitch makes it worse.
- **Does it apply to you?** **Partly.** Ballooning, auto-stop after 30 idle minutes and snapshot-to-disk are real answers. But your own claim is "about 1 GiB" per idle VM. The LRU suspend-instead-of-refuse behaviour is not shipped.
- **Do before launch:** Publish measured numbers on a named machine: cold first boot, warm boot, idle RSS, RSS under a typical `npm install`, disk per sandbox. Replace "seconds" with a number.

### 8. "So every `apt install` vanishes on reboot? And virtio-fs makes `node_modules` crawl."
- **How likely:** Possible — comes from people who actually try it in the first hour.
- **Why I expect it:** Ephemeral disk is a sensible security default but surprises people. Shared-folder performance for many-small-file workloads is a known pain point of Mac VM and container setups.
- **Does it apply to you?** **Yes** for the disk (rebuilt every boot on macOS except snapshots). **Unknown** for performance; the doc gives no numbers.
- **Do before launch:** Show the `on create` hook and custom-image path in the quickstart as the answer to "where do my installs go". Benchmark a large `npm install` or test suite on the mount versus guest-local disk, and document the workaround if it's slow.

## Also likely to come up
- "Will you support Gemini CLI / Aider / Goose / Amp?" — `hullbox run shell` covers it; say how to add a runner.
- "Why invent a go.mod-style config format instead of TOML/YAML or reusing devcontainer.json?"
- "Can I reuse my existing devcontainer.json or Dockerfile as the image?" (OCI images yes; say so.)
- "Does nested Docker/Kind work on my chip?" — state exactly which Macs and macOS versions support it.
- "Ticket mode is scope creep for a sandbox tool" vs. "ticket mode is the actually interesting part" — expect both.
- "Is the egress filter HTTP-path aware? Can I allow only my GitHub org?" (No: it's host-level; say so.)
- "How is this different from gVisor/Firecracker-based cloud sandboxes, and why not just use E2B?"
- "Is any telemetry sent?" — say "none" explicitly if true.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| Real kernel boundary instead of a policy file | Failure mode is "the VM is wrecked", not "the host is exposed" | Yes |
| No Docker daemon, no sudo, no host iptables | Rare and appreciated; leaves the host clean | Yes |
| Egress denial log by resolved hostname | Shows what the agent tried to reach — great demo material | Yes (but see the DNS gap) |
| Honest limitations section | Security readers reward a tool that states its own threat model | Yes — lead with it |
| Clean uninstall, no launchd jobs | Signals respect for the user's machine | Yes |
| Engineering write-up (ext4 from OCI without root, CoW clones, vsock control path, gvproxy) | HN rewards depth | Partly — ARCHITECTURE.md exists; link it from the first comment |
| Conversations survive destroy | Removes the cost of throwing VMs away | Yes |

## Launch route
- **How products like this usually spread:** A Show HN or a developer forum post where the threat-model discussion itself becomes the publicity. Then word of mouth in agent-user communities (Claude Code / Codex users on X, Reddit, Discords), and "how I run my agents safely" blog posts that link to it. Security-minded early adopters vouch for it or sink it in the first thread.
- **Recommended order for this product:**
  1. Fix the DNS claim and the ssh-agent/GitHub defaults first (objections 1–2). These are the two that turn a launch thread hostile.
  2. Soft launch to a few heavy agent users and one or two security-minded people. Ask them to try to exfiltrate data, and fix what they find.
  3. Show HN on a weekday morning US time. You must be free for the next 6–8 hours to answer.
  4. Then agent-user communities (r/ClaudeAI and similar, Codex/OpenCode channels), with the demo GIF up front.
  5. A short technical post (how ext4-from-OCI without root works, or why egress filtering lives in userspace) as a second wave a week later.
- **First post — title options** (HN Show HN titles are plain; avoid superlatives):
  - "Show HN: Hullbox – Run Claude Code/Codex with full autonomy inside a throwaway VM (macOS)"
  - "Show HN: Hullbox – A disposable Linux VM per repo for coding agents, with egress allow-listing"
  - "Show HN: Hullbox – Let your coding agent be root, just not on your laptop"
- **What the first comment should say** (post it immediately; title-only is fine for the link, but don't leave the thread empty):
  1. The problem in two sentences (approve-everything vs. skip-permissions on your host).
  2. What it does in one command, and the platform limit (Apple silicon; Linux experimental).
  3. The threat model straight: what it protects (host, keychain, other projects, unknown hosts) and what it doesn't (what you mount or allow; pushes via the forwarded agent; DNS if not fixed).
  4. The "why not X" table, compressed to one line per alternative.
  5. Credit: gvisor-tap-vsock, hcsshim's ext4 writer, Virtualization.framework/firecracker, and the Lima/Apple `container` work it sits next to.
  6. Pre-1.0 status, and the feedback you want (break the boundary → SECURITY.md; everything else → issues).

## Pre-launch checklist
- [ ] Fix or rewrite the "every protocol" claim: block or log DNS for unlisted names, or state the DNS channel in Known limitations.
- [ ] Make ssh-agent forwarding opt-in (or per-key / confirm-on-use) and ship a strict preset without GitHub egress; document both in the quickstart.
- [ ] Put the threat model (protects / does not protect) on the first screen of the README, not just in a limitations section.
- [ ] Write the first comment in advance, including a "why not Lima / OrbStack / Apple `container` / devcontainer / built-in sandbox" comparison; put the same table in the README.
- [ ] Replace "seconds" with measured numbers on a named Mac: first-boot build time, warm boot, idle RAM, disk per sandbox.
- [ ] Name the platform limit (Apple silicon, macOS 14+) in the title or first line.
- [ ] State exactly which Macs and macOS versions support nested Docker/Kind.
- [ ] Sign and notarize the binary; publish checksums; say where the Claude token is stored on the host.
- [ ] Say plainly what data leaves the machine (only allow-listed traffic, and no telemetry if that is true).
- [ ] Show `on create` hooks / custom image in the quickstart so the wiped-disk behaviour doesn't surprise anyone.
- [ ] Credit gvisor-tap-vsock and hcsshim in the README (not just NOTICE), and acknowledge Lima and Apple `container`.
- [ ] Test the demo GIF steps, the Homebrew install, the quickstart and the uninstall end to end on a clean Apple-silicon Mac with no Docker and no Go installed.
- [ ] Clear your calendar for launch day and answer every security question in the thread.
