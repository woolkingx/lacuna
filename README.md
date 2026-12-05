# Lacuna Browser

A privacy-focused Firefox ESR build. Windows + Linux. The browser connects to the internet when you tell it to, not on its own.

Lacuna patches Firefox at the source so every outbound request must trace back to an explicit user action. Background telemetry, remote-settings auto-sync, recommendation feeds, region detection, safe-browsing pings, and background updates are all disabled.

---

## ⚠️ Required Extensions (NOT optional)

> **Lacuna without these extensions is NOT protected.**
> Lacuna patches the *browser*. It does NOT patch the *web*.
> Without these, websites track you freely.

| Extension | Status | Why |
|-----------|--------|-----|
| **uBlock Origin** | **MUST INSTALL** | Blocks ads, trackers, malicious scripts. Without this, every site runs whatever JavaScript it wants. |
| **containTAB** | **MUST INSTALL** | Isolates each tab into its own container. Without this, sites share cookies and storage across domains. |

Both are bundled in the portable release and auto-installed on first launch.

---

## Quick Start

### Use a release build

Download the latest release from the public repo. Unzip, run `lacuna.exe` (Windows) or `lacuna` (Linux). Profile lives in `data/` next to the binary (portable).

### Build from source

```bash
# 1. Clone alongside a Firefox ESR 153 checkout
#    firefox-patch/     <- this repo
#    firefox-esr-153.x/ <- Firefox ESR source

# 2. Apply patches (4 stages: patch + resources + l10n + prefs)
cd firefox-patch
python3 scripts/apply_patches.py

# 3. Build — Windows (cross-compile from Linux host)
cd ../firefox-esr-153.x
./mach build
# Output: obj-x86_64-pc-windows-msvc/dist/bin/lacuna.exe

# 3. Build — Linux (native)
env MOZCONFIG=mozconfig.linux ./mach build
# Output: obj-x86_64-pc-linux-gnu/dist/bin/lacuna
```

Full build: several hours. Incremental: 10–30 minutes.

After `./mach clobber`, always re-run `python3 scripts/apply_patches.py` (all 4 stages) — see the [build traps](.claude/skills/build-patch/references/proof.md).

---

## What Lacuna is / is not

- **Is**: a Firefox ESR fork with source patches that remove background network activity. Per-patch on/off switches in `about:preferences#lacuna`.
- **Is not**: a Tor browser (no traffic routing, no anonymity network — use Tor Browser for that).
- **Is not**: a hardened `user.js`. Lacuna patches *source code*, not just prefs.

---

## Documentation

The full architecture, topology, patch strategy, and per-module decisions live in the handbook:

- **[Handbook entry](docs/handbook/README.md)** — chapter map and reader contract
- **[Doctrine](docs/handbook/doctrine.md)** — four core principles behind every patch
- **[Topology](docs/handbook/topology.md)** — 55 directories, 5 git worktrees, publish flow
- **[Modules Index](docs/handbook/modules-index.md)** — all 104 module todo.md files
- **[Workflow](.claude/skills/build-patch/references/workflow.md)** — dev → build → release cycle
- **[Proof](.claude/skills/build-patch/references/proof.md)** — build traps and smoke checks

---

## Acknowledgements

Lacuna builds on the work of projects that mapped Firefox's privacy landscape. Per-project audits — what each one does, what Lacuna borrows, what Lacuna rejects — live in the handbook [References chapter](docs/handbook/references.md):

- **[arkenfox user.js](https://github.com/arkenfox/user.js)** — the most thorough `user.js` reference; Lacuna's pref selection was informed by it.
- **[LibreWolf](https://librewolf.net/)** — hardened Firefox fork; demonstrated long-term forking viability and the `lockPref` defense-in-depth pattern.
- **[Mullvad Browser](https://mullvad.net/en/browser)** + **[Tor Browser](https://www.torproject.org/)** — fingerprint resistance + isolation primitives that Lacuna selectively borrows (without the anonymity-network surface).
- **[Konform Browser](https://codeberg.org/konform-browser/source)** — several Lacuna patches were informed by Konform's approach.
- **[Camoufox](https://camoufox.com)** — referenced as the inverse perspective: it enumerates the fingerprint attack surface that Lacuna defends against.

The fundamental difference: those projects configure Firefox. Lacuna patches it.

---

## Status

Based on Firefox ESR 140.x. Windows x64 + Linux x64. ~235 privacy prefs, ~81 patch modules.
