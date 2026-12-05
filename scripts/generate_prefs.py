#!/usr/bin/env python3
"""
generate_prefs.py — Generate prefs-template.js from all *prefs.json files,
then sync runtime artifacts (prefs-template.js, policies.json, extensions)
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
OUTPUT_FILE = PATCH_DIR / "100-custom" / "prefs-template.js"
FIREFOX_REPOS = [LACUNA_DIR / "firefox-esr-153.x"]
EXCLUDE_DIRS = {".cleanup", ".backup", ".trash", ".git", "__pycache__"}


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
    """Renders prefs-template.js with patch.* switches first, then native prefs."""

    @staticmethod
    def format_value(val) -> str:
        if isinstance(val, bool):
            return "true" if val else "false"
        if isinstance(val, int):
            return str(val)
        return json.dumps(val)

    def render(self, catalog: PrefCatalog) -> str:
        lines = [
            "// " + "=" * 72,
            "// Lacuna Privacy & Hardening Preferences Template",
            "// Auto-generated from *prefs.json by scripts/generate_prefs.py",
            f"// Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "// " + "=" * 72,
            "",
            'user_pref("patch.lacuna.prefs.loaded", true);',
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
                    lines.append(f'user_pref("{k}", {self.format_value(v)});')
                lines.append("")
            if other:
                if patch:
                    lines.append("// Configuration values")
                for k, v in other.items():
                    lines.append(f'user_pref("{k}", {self.format_value(v)});')
                lines.append("")

        lines.extend([
            "// " + "=" * 72,
            "// === END OF LACUNA PREFS ===",
            "// " + "=" * 72,
        ])
        return "\n".join(lines)

    def write(self, catalog: PrefCatalog, output_file: Path) -> str:
        content = self.render(catalog)
        try:
            output_file.parent.mkdir(parents=True, exist_ok=True)
            output_file.write_text(content, encoding="utf-8")
        except OSError as exc:
            raise PrefGenerationError(f"Failed writing {output_file}: {exc}") from exc
        return content


class BuildArtifactSyncer:
    """Syncs prefs-template.js, distribution/policies.json, and extensions to obj-*/dist/bin/."""

    def __init__(self, patch_dir: Path, output_file: Path, repos: list[Path]):
        self.patch_dir = patch_dir
        self.output_file = output_file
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
        self._copy_artifact(self.output_file, bin_dir / "prefs-template.js", repo)
        copied += 1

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
        description="Generate prefs-template.js from *prefs.json and sync build artifacts."
    )
    parser.add_argument(
        "--dry", "--dry-run",
        dest="dry",
        action="store_true",
        help="Generate prefs-template.js only; skip copying into obj-*/dist/bin/.",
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
        LOG.info("--- Generate prefs-template.js ---")
        catalog = PrefCatalog.load(PATCH_DIR)
        catalog.find_duplicates(strict=args.strict)

        LOG.info("Loaded %d file(s), %d prefs (%d patch.*)", len(catalog.sources), catalog.total_prefs, catalog.patch_pref_count)
        content = PrefTemplateRenderer().write(catalog, OUTPUT_FILE)
        LOG.info("Wrote %s (%d lines)", OUTPUT_FILE.relative_to(LACUNA_DIR), len(content.splitlines()))

        if not args.dry:
            LOG.info("--- Copy to builds ---")
            BuildArtifactSyncer(PATCH_DIR, OUTPUT_FILE, FIREFOX_REPOS).sync()

        LOG.info("Done: %d prefs, %d patch.*", catalog.total_prefs, catalog.patch_pref_count)
        return 0
    except PrefGenerationError as exc:
        LOG.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
