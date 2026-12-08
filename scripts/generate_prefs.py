#!/usr/bin/env python3
"""
generate_prefs.py — Generate 00-lacuna.js (Default-branch pref(...)) and
LacunaPrefsMigration.sys.mjs from all *prefs.json files, then sync runtime
artifacts (00-lacuna.js, LacunaPrefsMigration.sys.mjs, policies.json, extensions)
to firefox-esr-153.x obj-*/dist/bin/.

Usage:
    python3 scripts/generate_prefs.py            # generate + sync to builds
    python3 scripts/generate_prefs.py --dry      # generate only, no build sync
    python3 scripts/generate_prefs.py --strict   # fail on duplicate pref keys
"""

import argparse
from collections import OrderedDict
from dataclasses import dataclass
from datetime import datetime
import json
import logging
import os
from pathlib import Path
import shutil
import sys


# ---------------------------------------------------------------------------
# Logging & Exceptions
# ---------------------------------------------------------------------------

LOG = logging.getLogger("lacuna.generate_prefs")


class PrefGenerationError(RuntimeError):
    """Raised when a *prefs.json file is malformed or artifact sync fails."""


# ---------------------------------------------------------------------------
# Paths & Configuration
# ---------------------------------------------------------------------------

PATCH_DIR = Path(__file__).resolve().parent.parent
LACUNA_DIR = PATCH_DIR.parent
OUTPUT_FILE = PATCH_DIR / "100-custom" / "00-lacuna.js"
MIGRATION_MODULE_FILE = PATCH_DIR / "100-custom" / "LacunaPrefsMigration.sys.mjs"
FIREFOX_REPOS = [LACUNA_DIR / "firefox-esr-153.x"]
EXCLUDE_DIRS = {".cleanup", ".backup", ".trash", ".git", "__pycache__"}

# Option A: Keep upstream Mozilla FxA/Sync endpoints untouched on Default branch so
# 200-ui Opt-in & Reset All (clearUserPref) cleanly restore usable URLs without
# hardcoding Mozilla endpoints in UI code. Protection holds via identity.fxaccounts.enabled=false,
# identity.fxaccounts.pairing.enabled=false, and patch.services.fxaccounts.enabled=true guards.
DEFAULT_BRANCH_EXEMPT_KEYS = (
    "identity.fxaccounts.auth.uri",
    "identity.fxaccounts.remote.root",
    "identity.fxaccounts.remote.profile.uri",
    "identity.fxaccounts.remote.oauth.uri",
    "identity.fxaccounts.remote.pairing.uri",
    "identity.sync.tokenserver.uri",
    "identity.fxaccounts.autoconfig.uri",
)

EXTRA_RESET_KEYS = (
    "privacy.fingerprintingProtection.overrides",
    "extensions.blocklist.enabled",
    "identity.fxaccounts.enabled",
    "identity.fxaccounts.pairing.enabled",
)

LEGACY_REMOVED_EMPTY_PREFS = (
    "extensions.getAddons.langpacks.url",
)

LEGACY_REMOVED_VALUE_PREFS = {
    "services.settings.server": "https://%.invalid",
}


# ---------------------------------------------------------------------------
# Domain Objects
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class PrefSource:
    """Represents a validated *prefs.json source file with normalized pref values."""

    name: str
    description: str
    preferences: OrderedDict

    @staticmethod
    def normalize_value(value):
        if isinstance(value, dict) and "value" in value:
            return value["value"]
        return value

    @classmethod
    def from_file(cls, path: Path, base_dir: Path) -> "PrefSource":
        try:
            raw = path.read_text(encoding="utf-8")
            data = json.loads(raw)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise PrefGenerationError(f"Failed parsing {path}: {exc}") from exc

        if not isinstance(data, dict):
            raise PrefGenerationError(f"Invalid root JSON type in {path}: expected object")
        raw_prefs = data.get("preferences", {})
        if not isinstance(raw_prefs, dict):
            raise PrefGenerationError(f"Invalid 'preferences' in {path}: expected object")

        prefs = OrderedDict(
            (k, cls.normalize_value(v))
            for k, v in raw_prefs.items()
        )
        return cls(
            name=str(path.relative_to(base_dir)),
            description=str(data.get("description", "")),
            preferences=prefs,
        )


class PrefCatalog:
    """Loads *prefs.json files from pruned module directories and checks duplicates."""

    def __init__(self, sources: OrderedDict[str, PrefSource]):
        self.sources = sources

    @classmethod
    def load(cls, patch_dir: Path) -> "PrefCatalog":
        matched: list[Path] = []
        for root, dirs, files_in_dir in os.walk(patch_dir):
            dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
            for fname in files_in_dir:
                if fname.endswith("prefs.json"):
                    matched.append(Path(root) / fname)

        if not matched:
            raise PrefGenerationError(f"No *prefs.json files found under {patch_dir}")

        sources: OrderedDict[str, PrefSource] = OrderedDict()
        for path in sorted(matched):
            src = PrefSource.from_file(path, patch_dir)
            sources[src.name] = src
        return cls(sources)

    def find_duplicates(self, strict: bool = False) -> dict[str, list[str]]:
        seen: dict[str, list[str]] = {}
        for src in self.sources.values():
            for key in src.preferences:
                seen.setdefault(key, []).append(src.name)
        dups = {k: v for k, v in seen.items() if len(v) > 1}
        if dups:
            log_fn = LOG.error if strict else LOG.warning
            log_fn("Duplicate preferences detected (%d key(s)):", len(dups))
            for k, files in dups.items():
                log_fn("  '%s' in: %s", k, ", ".join(files))
            if strict:
                raise PrefGenerationError("Aborting due to duplicate preferences (--strict).")
        return dups

    @property
    def total_prefs(self) -> int:
        return sum(len(s.preferences) for s in self.sources.values())

    @property
    def patch_pref_count(self) -> int:
        return sum(
            sum(1 for k in s.preferences if k.startswith("patch."))
            for s in self.sources.values()
        )


class PrefTemplateRenderer:
    """Renders 00-lacuna.js (pref(...) Default branch) and LacunaPrefsMigration.sys.mjs."""

    @staticmethod
    def format_value(val) -> str:
        if isinstance(val, bool):
            return "true" if val else "false"
        if isinstance(val, int):
            return str(val)
        return json.dumps(val)

    @staticmethod
    def collect_default_keys(catalog: PrefCatalog) -> list[str]:
        exempt = set(DEFAULT_BRANCH_EXEMPT_KEYS)
        seen: list[str] = []
        seen_set: set[str] = set()
        for src in catalog.sources.values():
            for k in src.preferences:
                if k in exempt or k == "patch.lacuna.prefs.loaded" or k in seen_set:
                    continue
                seen_set.add(k)
                seen.append(k)
        return sorted(seen)

    def render(self, catalog: PrefCatalog) -> str:
        exempt = set(DEFAULT_BRANCH_EXEMPT_KEYS)
        lines = [
            "// " + "=" * 72,
            "// Lacuna Privacy & Hardening Default Preferences (browser/defaults/preferences/00-lacuna.js)",
            "// Auto-generated from *prefs.json by scripts/generate_prefs.py",
            "// Loaded last by Preferences.cpp (descending ASCII order) before profile prefs.js",
            f"// Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "// " + "=" * 72,
            "",
            'pref("patch.lacuna.prefs.loaded", true);',
            "",
        ]

        for src in catalog.sources.values():
            lines.append(f"// Source: {src.name}")
            if src.description:
                lines.append(f"// Description: {src.description}")
            if not src.preferences:
                lines.append("")
                continue

            patch = {k: v for k, v in src.preferences.items() if k.startswith("patch.")}
            other = {k: v for k, v in src.preferences.items() if not k.startswith("patch.")}

            if patch:
                for k, v in patch.items():
                    if k in exempt:
                        lines.append(f'// EXEMPT (Option A, preserves Default branch): "{k}"')
                    else:
                        lines.append(f'pref("{k}", {self.format_value(v)});')
                lines.append("")
            if other:
                if patch:
                    lines.append("// Configuration values")
                for k, v in other.items():
                    if k in exempt:
                        lines.append(f'// EXEMPT (Option A, preserves Default branch): "{k}"')
                    else:
                        lines.append(f'pref("{k}", {self.format_value(v)});')
                lines.append("")

        lines.extend([
            "// " + "=" * 72,
            "// === END OF LACUNA DEFAULT PREFS ===",
            "// " + "=" * 72,
        ])
        return "\n".join(lines) + "\n"

    def render_migration_module(self, catalog: PrefCatalog) -> str:
        default_keys = self.collect_default_keys(catalog)
        default_keys_js = json.dumps(default_keys, indent=2)
        extra_keys_js = json.dumps(list(EXTRA_RESET_KEYS), indent=2)
        fxa_keys_js = json.dumps(list(DEFAULT_BRANCH_EXEMPT_KEYS), indent=2)
        legacy_empty_js = json.dumps(list(LEGACY_REMOVED_EMPTY_PREFS), indent=2)
        legacy_values_js = json.dumps(LEGACY_REMOVED_VALUE_PREFS, indent=2)

        return f'''/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */
//
// Auto-generated by scripts/generate_prefs.py — DO NOT EDIT MANUALLY.
// Single source of truth for Lacuna legacy prefs.js migration (profile-do-change)
// and 200-ui Sync Baseline / Reset All maintenance actions.

const MIGRATION_VERSION = 2;
const MIGRATION_VERSION_PREF = "patch.lacuna.migration_version";
const LEGACY_TEMPLATE_MARKER_PREF = "patch.lacuna.prefs.loaded";

export const LACUNA_DEFAULT_PREF_KEYS = Object.freeze({default_keys_js});

export const LACUNA_EXTRA_RESET_KEYS = Object.freeze({extra_keys_js});

export const LACUNA_FXA_URL_PREFS = Object.freeze({fxa_keys_js});

export const LEGACY_REMOVED_EMPTY_PREFS = Object.freeze({legacy_empty_js});

export const LEGACY_REMOVED_VALUE_PREFS = Object.freeze({legacy_values_js});

function _getPrefValue(branch, key) {{
  switch (branch.getPrefType(key)) {{
    case Services.prefs.PREF_BOOL:
      return branch.getBoolPref(key);
    case Services.prefs.PREF_INT:
      return branch.getIntPref(key);
    case Services.prefs.PREF_STRING:
      return branch.getStringPref(key);
    default:
      return undefined;
  }}
}}

function _userEqualsDefault(key) {{
  if (!Services.prefs.prefHasUserValue(key)) {{
    return false;
  }}
  if (!Services.prefs.prefHasDefaultValue(key)) {{
    return false;
  }}
  let userVal = _getPrefValue(Services.prefs, key);
  let defaultVal = _getPrefValue(Services.prefs.getDefaultBranch(""), key);
  return userVal !== undefined && userVal === defaultVal;
}}

export const LacunaPrefsMigration = {{
  cleanRedundantAndLegacyPrefs({{ save = true }} = {{}}) {{
    let clearedRedundant = 0;
    let clearedLegacy = 0;
    let clearedFxaUrls = 0;

    for (let key of LACUNA_DEFAULT_PREF_KEYS) {{
      try {{
        if (_userEqualsDefault(key)) {{
          Services.prefs.clearUserPref(key);
          clearedRedundant++;
        }}
      }} catch (ex) {{
        console.error(`LacunaPrefsMigration: failed checking ${{key}}`, ex);
      }}
    }}

    if (Services.prefs.prefHasUserValue(LEGACY_TEMPLATE_MARKER_PREF)) {{
      try {{
        Services.prefs.clearUserPref(LEGACY_TEMPLATE_MARKER_PREF);
        clearedLegacy++;
      }} catch (ex) {{
        console.error(`LacunaPrefsMigration: failed clearing ${{LEGACY_TEMPLATE_MARKER_PREF}}`, ex);
      }}
    }}

    for (let key of LEGACY_REMOVED_EMPTY_PREFS) {{
      try {{
        if (
          Services.prefs.prefHasUserValue(key) &&
          Services.prefs.getStringPref(key, "") === ""
        ) {{
          Services.prefs.clearUserPref(key);
          clearedLegacy++;
        }}
      }} catch (ex) {{
        console.error(`LacunaPrefsMigration: failed clearing legacy ${{key}}`, ex);
      }}
    }}

    for (let [key, badVal] of Object.entries(LEGACY_REMOVED_VALUE_PREFS)) {{
      try {{
        if (
          Services.prefs.prefHasUserValue(key) &&
          Services.prefs.getStringPref(key, "") === badVal
        ) {{
          Services.prefs.clearUserPref(key);
          clearedLegacy++;
        }}
      }} catch (ex) {{
        console.error(`LacunaPrefsMigration: failed clearing legacy value ${{key}}`, ex);
      }}
    }}

    if (!Services.prefs.getBoolPref("identity.fxaccounts.enabled", false)) {{
      for (let uriPref of LACUNA_FXA_URL_PREFS) {{
        try {{
          if (
            Services.prefs.prefHasUserValue(uriPref) &&
            Services.prefs.getStringPref(uriPref, "") === ""
          ) {{
            Services.prefs.clearUserPref(uriPref);
            clearedFxaUrls++;
          }}
        }} catch (ex) {{
          console.error(`LacunaPrefsMigration: failed clearing FxA ${{uriPref}}`, ex);
        }}
      }}
    }}

    let totalCleared = clearedRedundant + clearedLegacy + clearedFxaUrls;
    if (save && totalCleared > 0) {{
      Services.prefs.savePrefFile(null);
    }}
    return {{
      clearedRedundant,
      clearedLegacy,
      clearedFxaUrls,
      totalCleared,
    }};
  }},

  migrateOnStartup() {{
    let hasLegacyMarker = Services.prefs.prefHasUserValue(LEGACY_TEMPLATE_MARKER_PREF);
    let hasLegacyEmpty = LEGACY_REMOVED_EMPTY_PREFS.some(
      k =>
        Services.prefs.prefHasUserValue(k) &&
        Services.prefs.getStringPref(k, "") === ""
    );
    let hasLegacyFxa =
      !Services.prefs.getBoolPref("identity.fxaccounts.enabled", false) &&
      LACUNA_FXA_URL_PREFS.some(
        k =>
          Services.prefs.prefHasUserValue(k) &&
          Services.prefs.getStringPref(k, "") === ""
      );
    let hasLegacyValues = Object.entries(LEGACY_REMOVED_VALUE_PREFS).some(
      ([k, badVal]) =>
        Services.prefs.prefHasUserValue(k) &&
        Services.prefs.getStringPref(k, "") === badVal
    );
    let needsUpgrade =
      Services.prefs.prefHasUserValue(MIGRATION_VERSION_PREF) &&
      Services.prefs.getIntPref(MIGRATION_VERSION_PREF, 0) < MIGRATION_VERSION;
    if (!hasLegacyMarker && !hasLegacyEmpty && !hasLegacyValues && !hasLegacyFxa && !needsUpgrade) {{
      return null;
    }}
    let result = this.cleanRedundantAndLegacyPrefs({{ save: false }});
    Services.prefs.setIntPref(MIGRATION_VERSION_PREF, MIGRATION_VERSION);
    Services.prefs.savePrefFile(null);
    return result;
  }},

  resetAllLacunaDefaults() {{
    let allKeys = new Set([
      ...LACUNA_DEFAULT_PREF_KEYS,
      ...LACUNA_EXTRA_RESET_KEYS,
      ...LACUNA_FXA_URL_PREFS,
      ...LEGACY_REMOVED_EMPTY_PREFS,
      ...Object.keys(LEGACY_REMOVED_VALUE_PREFS),
      LEGACY_TEMPLATE_MARKER_PREF,
      MIGRATION_VERSION_PREF,
    ]);
    let cleared = 0;
    for (let key of allKeys) {{
      try {{
        if (Services.prefs.prefHasUserValue(key)) {{
          Services.prefs.clearUserPref(key);
          cleared++;
        }}
      }} catch (ex) {{
        console.error(`LacunaPrefsMigration: failed resetting ${{key}}`, ex);
      }}
    }}
    if (cleared > 0) {{
      Services.prefs.savePrefFile(null);
    }}
    return cleared;
  }},
}};
'''

    def write(self, catalog: PrefCatalog, output_file: Path, migration_file: Path | None = None) -> str:
        content = self.render(catalog)
        try:
            output_file.parent.mkdir(parents=True, exist_ok=True)
            output_file.write_text(content, encoding="utf-8")
            if migration_file is not None:
                mig_content = self.render_migration_module(catalog)
                migration_file.parent.mkdir(parents=True, exist_ok=True)
                migration_file.write_text(mig_content, encoding="utf-8")
        except OSError as exc:
            raise PrefGenerationError(f"Failed writing generated pref files: {exc}") from exc
        return content


class BuildArtifactSyncer:
    """Syncs 00-lacuna.js, LacunaPrefsMigration.sys.mjs, policies.json, and extensions to obj-*/dist/bin/."""

    def __init__(self, patch_dir: Path, output_file: Path, repos: list[Path], migration_file: Path | None = None):
        self.patch_dir = patch_dir
        self.output_file = output_file
        self.migration_file = migration_file
        self.repos = repos
        self.policies_src = patch_dir / "200-ui" / "distribution" / "policies.json"
        self.ext_src = patch_dir / "200-ui" / "distribution" / "extensions"

    def _copy_artifact(self, src: Path, dst: Path, repo: Path) -> None:
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        except OSError as exc:
            raise PrefGenerationError(f"Failed copying {src} -> {dst}: {exc}") from exc
        LOG.info("  %s/%s", repo.name, dst.relative_to(repo))

    def _sync_bin_dir(self, repo: Path, bin_dir: Path) -> int:
        copied = 0
        self._copy_artifact(
            self.output_file,
            bin_dir / "browser" / "defaults" / "preferences" / "00-lacuna.js",
            repo,
        )
        copied += 1

        if self.migration_file and self.migration_file.is_file():
            self._copy_artifact(
                self.migration_file,
                bin_dir / "browser" / "modules" / "LacunaPrefsMigration.sys.mjs",
                repo,
            )
            copied += 1

        stale_template = bin_dir / "prefs-template.js"
        if stale_template.exists():
            try:
                stale_template.unlink()
                LOG.info("  DELETE stale %s/%s", repo.name, stale_template.relative_to(repo))
            except OSError as exc:
                raise PrefGenerationError(f"Failed removing stale {stale_template}: {exc}") from exc

        if self.policies_src.is_file():
            self._copy_artifact(self.policies_src, bin_dir / "distribution" / "policies.json", repo)
            copied += 1

        if self.ext_src.is_dir():
            ext_dst = bin_dir / "distribution" / "extensions"
            ext_dst.mkdir(parents=True, exist_ok=True)
            xpis = sorted(self.ext_src.glob("*.xpi"))
            xpi_names = {x.name for x in xpis}
            for stale in sorted(f for f in ext_dst.glob("*.xpi") if f.name not in xpi_names):
                try:
                    stale.unlink()
                except OSError as exc:
                    raise PrefGenerationError(f"Failed removing stale XPI {stale}: {exc}") from exc
                LOG.info("  DELETE %s/%s", repo.name, stale.relative_to(repo))
            for xpi in xpis:
                self._copy_artifact(xpi, ext_dst / xpi.name, repo)
                copied += 1
        return copied

    def sync(self) -> bool:
        if not self.output_file.is_file():
            raise PrefGenerationError(f"Generated template missing: {self.output_file}")

        copied = 0
        for repo in self.repos:
            if not repo.is_dir():
                LOG.debug("Repo path does not exist, skipping: %s", repo)
                continue
            for obj_dir in sorted(repo.glob("obj-*")):
                if obj_dir.is_dir():
                    copied += self._sync_bin_dir(repo, obj_dir / "dist" / "bin")

        if copied == 0:
            LOG.info("No obj-* build directory found (build Firefox first)")
        return copied > 0


# ---------------------------------------------------------------------------
# CLI & Main
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate 00-lacuna.js & LacunaPrefsMigration.sys.mjs from *prefs.json and sync build artifacts."
    )
    parser.add_argument(
        "--dry", "--dry-run",
        dest="dry",
        action="store_true",
        help="Generate 100-custom files only; skip copying into obj-*/dist/bin/.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat duplicate preference keys across *prefs.json files as an error.",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable debug logging.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)-7s %(message)s",
    )

    try:
        LOG.info("--- Generate 00-lacuna.js & LacunaPrefsMigration.sys.mjs ---")
        catalog = PrefCatalog.load(PATCH_DIR)
        catalog.find_duplicates(strict=args.strict)

        LOG.info("Loaded %d file(s), %d prefs (%d patch.*)", len(catalog.sources), catalog.total_prefs, catalog.patch_pref_count)
        content = PrefTemplateRenderer().write(catalog, OUTPUT_FILE, MIGRATION_MODULE_FILE)
        LOG.info("Wrote %s (%d lines) & %s", OUTPUT_FILE.relative_to(LACUNA_DIR), len(content.splitlines()), MIGRATION_MODULE_FILE.relative_to(LACUNA_DIR))

        if not args.dry:
            LOG.info("--- Copy to builds ---")
            BuildArtifactSyncer(PATCH_DIR, OUTPUT_FILE, FIREFOX_REPOS, MIGRATION_MODULE_FILE).sync()

        LOG.info("Done: %d prefs, %d patch.*", catalog.total_prefs, catalog.patch_pref_count)
        return 0
    except PrefGenerationError as exc:
        LOG.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
