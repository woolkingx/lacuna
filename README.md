# Lacuna Browser

A privacy-focused Firefox ESR 153 fork for Windows x64 and Linux x64. The browser connects to the internet when you tell it to, not on its own.

Lacuna patches Firefox at the source so every outbound request must trace back to an explicit user action. Background telemetry, DAP/Glean pings, Remote Settings auto-sync, ASRouter/New Tab recommendation feeds, region detection, safe-browsing pings, AI/ML endpoints, and background updates are all disabled.

---

## Required Extensions (NOT optional)

> **Lacuna without these extensions is NOT protected.**
> Lacuna patches the *browser*. It does NOT patch the *web*.
> Without these, websites track you freely.

| Extension | Bundled Version | Status | Why |
|-----------|-----------------|--------|-----|
| **uBlock Origin** | `1.70.0` | **MUST INSTALL** | Blocks ads, trackers, and malicious scripts. Without this, every site runs whatever JavaScript it wants. |
| **containTAB** | `0.3.1` | **MUST INSTALL** | Isolates each tab into its own container. Without this, sites share cookies and storage across domains. |

Both are bundled offline in [`200-ui/distribution/extensions/`](200-ui/distribution/extensions/) via [`200-ui/distribution/policies.json`](200-ui/distribution/policies.json) (`"allowed"`, `"default_area": "navbar"` pinned to the toolbar by default, zero AMO background requests) and auto-installed on first launch.

---

## Quick Start

### Use a release build

Download the latest release (`v153.8.0-l4`) from [GitHub Releases](https://github.com/woolkingx/lacuna/releases) or [Codeberg Releases](https://codeberg.org/woolkingx/lacuna/releases). Unzip, then run `lacuna.exe` (Windows) or `lacuna` (Linux). Profile data lives in `data/` next to the binary (portable mode, no installer required).

### Build from source

```bash
# 1. Clone alongside a Firefox ESR 153.8.0 checkout (FIREFOX_153_8_0esr_RELEASE)
#    firefox-patch/     <- Lacuna patches, prefs, branding, and scripts
#    firefox-esr-153.x/ <- Firefox ESR 153.8.0 source

# 2. Apply patches (4 stages: patches + branding/UI resources + l10n + prefs/extensions)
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

After `./mach clobber`, always re-run `python3 scripts/apply_patches.py` (all 4 stages) so [`100-custom/00-lacuna.js`](100-custom/00-lacuna.js), [`100-custom/LacunaPrefsMigration.sys.mjs`](100-custom/LacunaPrefsMigration.sys.mjs), [`200-ui/distribution/policies.json`](200-ui/distribution/policies.json), and bundled extensions are re-copied into the tree and `dist/bin/`.

---

## What Lacuna is / is not

- **Is**: a Firefox ESR 153.8.0 fork with source-level patches that remove background network activity. Per-patch toggles and UI visibility switches live in `about:preferences#lacuna` (**Lacuna Setting** at the top of Settings).
- **Is not**: a Tor browser (no traffic routing, no anonymity network — use Tor Browser for that).
- **Is not**: just a hardened `user.js`. Lacuna patches *source code*, compile-time `mozconfig` options, and prefs together.

---

## Repository Structure

- `[0-9]*/*-todo.md` — per-module audit records and decision history (118 modules across 20 active directories)
- `[0-9]*/*.patch` — source patches applied to `firefox-esr-153.x/` (51 active `.patch` files)
- `[0-9]*/*-prefs.json` — domain pref definitions merged into [`100-custom/00-lacuna.js`](100-custom/00-lacuna.js) and [`100-custom/LacunaPrefsMigration.sys.mjs`](100-custom/LacunaPrefsMigration.sys.mjs)
- [`200-ui/`](200-ui/) — Lacuna branding, Settings pane (`about:preferences#lacuna`), offline `policies.json`, and bundled `.xpi` extensions
- [`201-portable/`](201-portable/) — always-on portable profile patch (`<exe_dir>/data/`)
- [`scripts/`](scripts/) — [`apply_patches.py`](scripts/apply_patches.py), [`generate_prefs.py`](scripts/generate_prefs.py), [`generate_pane.py`](scripts/generate_pane.py), [`package.py`](scripts/package.py), [`validate_todos.py`](scripts/validate_todos.py), [`audit_pref_drift.py`](scripts/audit_pref_drift.py)
- [`CHANGELOG.md`](CHANGELOG.md) — release history (`<esr-version>-l<N>`)
- [`LICENSE`](LICENSE) — MPL-2.0 (following Firefox upstream)

---

## Acknowledgements

Lacuna builds on the work of projects that mapped Firefox's privacy landscape:

- **[arkenfox user.js](https://github.com/arkenfox/user.js)** — thorough `user.js` reference that informed Lacuna's pref baseline.
- **[LibreWolf](https://librewolf.net/)** — hardened Firefox fork; demonstrated long-term forking viability and defense-in-depth patterns.
- **[Mullvad Browser](https://mullvad.net/en/browser)** + **[Tor Browser](https://www.torproject.org/)** — fingerprint resistance, AI/ML hardening, and generic window title protections selectively adopted without anonymity-network assumptions.
- **[Konform Browser](https://codeberg.org/konform-browser/source)** — several Lacuna patches and the `about:preferences` toggle pane design were informed by Konform.
- **[Camoufox](https://camoufox.com)** — referenced as the inverse perspective for enumerating fingerprint attack surfaces.

The fundamental difference: configuration-only projects configure Firefox; Lacuna patches it at the source.

---

## Status

Based on **Firefox ESR 153.8.0** (release: `v153.8.0-l4`). Windows x64 + Linux x64. **455** privacy prefs (**43** `patch.*` toggles in `*-prefs.json`), **51** active source patches across **118** audited modules (**20** active directories).
