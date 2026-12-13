# Hullbox — a throwaway Linux VM for your coding agent, so it never runs on your laptop

## Makers
- An open-source project that lives under its own GitHub organisation, "hullworks". A single main developer will post the launch on Hacker News as a "Show HN" with the title only and no body text.
- Licence: Apache 2.0. The launch material names no company and no funding.
- Status: pre-1.0 and changing quickly. We say plainly that releases will break things and that rough edges remain, and we ask for issues because that feedback is shaping 1.0.

## What it is
Coding agents only earn their keep when they can act: install packages, run the code they write, start servers, reach the network. On your own machine that leaves two bad options. Either you approve every command and answer a prompt every few seconds, or you run with `--dangerously-skip-permissions` and hope no `rm -rf` or leaked token does real damage.

Hullbox is a third option. You `cd` into a repo and type `hullbox`. Claude Code (or Codex, OpenCode, or a plain shell) then works inside a disposable Linux VM. Your code is mounted in, the agent is root in the guest, and nothing asks for permission. Your files, your keychain and the rest of your machine stay out of reach. The agent gets its own machine instead of yours.

The boundary is not a prompt rule the agent could be talked out of. It is a separate machine, and the only openings are the ones you mounted. Inside a sandbox, `curl` to an unknown host is refused. `cat ~/.ssh/id_rsa` finds nothing because your keys never entered the VM. `git push` still works because the ssh-agent is forwarded.

We pitch it as a general-purpose local environment for autonomous coding agents. Docker or Kubernetes running inside the sandbox is just the sharpest example of work that needs a real machine rather than a sandboxed process. It is not the product.

## Who it is for
- Developers who run Claude Code, Codex or OpenCode locally and want full-autonomy mode without risking the host.
- Users on Apple-silicon Macs. Linux is supported but experimental.
- People who work on several projects or tickets in parallel, including tickets that span several repositories.
- Workloads that process sandboxes struggle with: native dependencies, background services (databases, queues, dev servers), untrusted builds and tests at full speed, and system-level Linux tooling.

## Features
1. **One command to a working agent.** `hullbox` in a repo directory boots a sandbox for that directory and attaches Claude. You need no Dockerfile, devcontainer or config file. The first boot builds a rootfs from your image. After that, boots take seconds.
2. **Choice of runner.** `hullbox run shell`, `hullbox run codex`, `hullbox run opencode` or `hullbox run claude` all run in the same sandbox. Arguments pass through to the agent, for example `hullbox run claude -- --resume`.
3. **Full autonomy by default, with a `--safe` opt-out.** Claude launches with `--dangerously-skip-permissions` and Codex with `--dangerously-bypass-approvals-and-sandbox`. The VM boundary and the network allow-list do the containment instead. Adding `--safe` to any attach (`hullbox --safe`, `hullbox run claude --safe`) starts the runner without its bypass flags for that session.
4. **Root in a real Linux guest.** The guest runs its own Linux kernel with a standard userland. The agent can install system packages, edit `/etc`, load a module or bind a privileged port.
5. **Any OCI image as the rootfs.** Hullbox pulls the image itself, so you need no Docker daemon or Docker engine. It flattens the layers and writes an ext4 disk directly, with no root and no loop devices. Every sandbox from the same image is a copy-on-write clone (APFS `clonefile` on macOS, `FICLONE` on Linux), so each sandbox only costs the disk space the guest writes.
6. **Disposable VM, persistent state.**
   - `hullbox down` stops the VM. The repo and agent state persist.
   - `hullbox destroy` removes the VM. Conversation history is kept.
   - Your repo (a mounted worktree with commits and branches) and agent state (Claude/Codex conversations and memory) survive both commands.
   - The VM disk (apt installs, caches, `$HOME`) is rebuilt fresh at every boot. There are two exceptions: resuming a snapshot, and the Linux/firecracker provider, which keeps its disk until destroy.
   - Agent state lives on the host under `~/.hullbox/namespaces/default/state/<name>/`. It covers the guest's `~/.claude/projects/` and `~/.claude/memory/`, plus Codex's `~/.codex/`. A recreated sandbox picks up old conversations with `--resume`. If the agent wrecks the VM, `hullbox destroy && hullbox` gives you a fresh VM on the same repo.
7. **Network allow-list, deny by default.**
   - Each sandbox has its own allow-list. DNS resolves everything, but TCP, UDP (including QUIC) and ICMP echo to unlisted hosts are refused.
   - Common registries and services are pre-allowed: npm, PyPI, crates.io, GitHub, Anthropic and others.
   - The filter is DNS-aware, so an allowed domain keeps working as its IPs rotate.
   - Allow entries can be hostnames, wildcards or IPs, e.g. `hullbox network allow my-project api.stripe.com '*.internal.mycorp.com' 10.0.0.5`.
   - `hullbox network denials <name>` lists blocked attempts by the hostname the guest resolved, so it reads as a log of what the agent tried to reach.
   - Reusable named policies can be layered with a `use` chain, and they can subscribe to external blocklists such as oisd.
8. **Port forwarding.** `hullbox forward add my-project 3000` exposes a guest dev server on the host's localhost:3000.
9. **Secrets stay on the host.** The ssh-agent is forwarded through a host-side proxy on macOS, so signing stays on the host and `git push` works without keys entering the VM.
10. **Claude Code sign-in once.** Run `claude setup-token` and then `hullbox auth set-token` one time. Every sandbox then comes up already signed in, with no `/login` and no login conflicts between parallel sandboxes.
11. **Ticket mode for multi-repo work.** In a workspace whose config lists the repos, `hullbox work INFRA-123` creates one sandbox with a git worktree per repo on a fresh branch and attaches Claude. `hullbox pr INFRA-123` pushes the branches and opens one cross-linked PR per repo. The full lifecycle (status, follow-up branches after merges, rebases) is documented.
12. **Several sandboxes at once.** You can run one sandbox per project or per ticket. Idle VMs release memory through ballooning, admission control and auto-stop, so a forgotten sandbox costs almost nothing.
13. **Lifecycle commands.**
    - `hullbox list` shows all sandboxes.
    - `hullbox status [<name>]` shows state, forwards and blocked hosts. It takes `--json` for scripts.
    - `hullbox up` / `hullbox down` boot and stop a sandbox.
    - `hullbox pause` / `hullbox resume` suspend and resume the VM in memory.
    - `hullbox snapshot` saves the VM to disk. It frees RAM and keeps the guest intact, and resuming restores memory and disk exactly, so background processes and dev servers carry on.
    - `hullbox attach` reattaches the agent and boots the VM first if it is stopped.
14. **Optional per-project config: `hullbox.mod`.** The file uses a go.mod-style syntax. A `sandbox <name> ( … )` block covers:
    - `vm` settings: cpu, memory, image.
    - `network` allow entries.
    - `forwards`.
    - `env`: variable names only, with values taken from your shell.
    - `on create` and `on up` hooks.
    - An `agent` block, e.g. instructions such as "Ask before running destructive commands."
    - Further options in the documentation: shares, secret files, skills, seeding agent memory, and multi-repo workspace roots.

    The block works as a template. It is snapshotted when the sandbox is created, so a running sandbox never changes unexpectedly.
15. **Docker/Kind inside the sandbox (opt-in, hardware-gated).** This needs a KVM-enabled guest kernel on supported hardware, i.e. nested virtualization. Docker then runs inside the VM, rather than bind-mounting the host Docker socket the way many devcontainer setups do.

## How it works
- The CLI starts a detached daemon for each sandbox, and that daemon owns the VM.
- **Hypervisor:** Apple's Virtualization.framework on macOS, linked into the binary. On Linux, firecracker. Isolation relies on Virtualization.framework/KVM, and Hullbox adds no defenses beyond them.
- **Guest:** a custom `hullbox-init` runs as PID 1, with no systemd and no cloud-init. The kernel direct-boots, with no firmware and no installer. On macOS the repo is live-mounted over virtio-fs. The Linux provider currently bakes the repo in at create time. Claude, Codex or a shell runs on a PTY.
- **Control path:** a vsock bridge to an in-guest pty-agent, with no sshd. It is the only way into the guest. Each attach works like container exec: a fresh process that is torn down on disconnect.
- **Networking:** gvproxy, an in-process userspace TCP/IP stack, provides the VM's entire L3 (gateway, DHCP, DNS, NAT) inside the daemon. Every outbound connection and DNS answer is checked against the allow-list there, where even root in the guest cannot change it. There are no host iptables and no sudo.
- **Where data goes:** it is local-first. Code never leaves the machine except through allow-listed destinations, and nothing is billed by the hour. Agent state and repos stay on the host.
- **Third-party components:** gvisor-tap-vsock (Apache-2.0) and an ext4 writer from hcsshim (MIT) are vendored.
- **Positioning against alternatives:**
  - Containers and devcontainers share the host kernel and see the filesystem minus deny rules, and often hand over the host Docker socket.
  - OS-level agent sandboxes such as Anthropic's sandbox-runtime are good for lightweight rules, but one policy mistake exposes everything, keychain included. Installs, background services and nested hypervisors are awkward in them.
  - Lima is a general VM manager. Hullbox is a workflow on top of a VM: a VM per project, the repo mounted, the agent attached and authenticated, egress allow-listed and logged, conversations persisted, and ticket mode. Both use Virtualization.framework.
  - Cloud sandboxes fit fleets. Hullbox is for the machine on your desk.

## Getting started
- **Requirements:** macOS 14+ on Apple silicon. Linux works through firecracker but is experimental. Intel Macs and Windows are not supported. Building from source needs Go 1.26+.
- **Install with Homebrew** from our own tap: `brew install hullworks/tap/hullbox`.
- **Install from source:** clone the repo and run `make install`.
- You need no extra host tooling: no Docker, no qemu, no sudo. The first run checks for anything missing and offers to fix it.
- **Accounts:** you need whatever the agent you run requires, such as a Claude Code login or token, or Codex.
- **Steps:** `cd ~/code/my-project`, then `hullbox`. The VM boots and Claude attaches. Optionally run the one-time token setup from feature 10 first.
- **Time to first result:** the first boot from an image pays a one-time rootfs build (pull, flatten, ext4). Later boots take seconds.
- **Uninstall:** `hullbox destroy` each sandbox, `rm -rf ~/.hullbox`, then `brew uninstall` or delete the binary from `$GOBIN`. Nothing else is installed. There are no launchd jobs, and the per-sandbox daemons are ordinary processes that exit with their VMs.

## Pricing and licence
- Free and open source under Apache 2.0.
- It runs locally, so there is no hosted service and no usage billing.
- Costs of the agents themselves (Claude, Codex) are outside Hullbox.

## Claims and numbers we will make at launch
- Working agent in one command, with no setup file.
- Boots after the first take "seconds".
- Idle VMs release memory down to about 1 GiB and stop automatically after 30 idle minutes. They can be snapshotted to disk so they cost only storage.
- The disk cost of a sandbox is only what the guest writes, thanks to copy-on-write clones.
- The outbound filter applies to every protocol that can leave the guest, and root in the guest cannot reconfigure it.
- Your keys never enter the VM.
- The VM is a stronger separation than process sandboxes, because it rests on the hypervisor boundary rather than on getting a policy exactly right.

## Known limitations
- Whatever you mount or allow is exposed. Worktrees are writable, so the agent can commit bad code or push to any repo the forwarded ssh-agent can reach. github.com is pre-allowed, so treat anything the agent can read as something it could publish. We tell users to review sandbox output like a stranger's PR.
- Secrets you push in are readable by the agent: `files`/`shares` contents, forwarded env vars and the Claude token. The agent can also send them to any allow-listed destination.
- The allow-list blocks unknown servers, not ones you have allowed.
- Hypervisor escapes are not defended against beyond what Virtualization.framework/KVM provide.
- Pre-1.0, with breaking changes expected between releases. The CLI changes least and the internals most.
- Linux/firecracker is experimental. It does not yet propagate worktrees live or push host files.
- There is no support for Intel Macs or Windows.
- Docker/Kubernetes inside the sandbox needs specific hardware and a KVM-enabled kernel.
- Roadmap items that are not shipped yet:
  - Automatic idle stops that snapshot.
  - A cap on running VMs that suspends the least-recently-used sandbox instead of refusing a new one.
  - Firecracker parity.

## What we have ready for launch
- **Public repo** with a README and CI.
- **Demo GIF:** one command to a working agent, a blocked attempt to send data to an unknown server shown in `network denials`, and `attach` resuming later.
- **Docs:**
  - Commands and VM providers.
  - Ticket mode.
  - Claude auth.
  - Networking.
  - Configuration.
  - Images and guest kernels.
- **Project files:** ARCHITECTURE.md, DESIGN.md, SECURITY.md (with a private reporting route for boundary breaks), CONTRIBUTING.md and NOTICE.
- **Distribution:** a Homebrew tap.
- **Launch post:** a Show HN, title only.
- **Website:** none mentioned beyond the repo.
