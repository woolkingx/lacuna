#!/usr/bin/env python3
"""
apply_patches.py — Apply all Lacuna patches and resources to a clean firefox-esr tree.

Usage:
    python3 scripts/apply_patches.py                # full apply
    python3 scripts/apply_patches.py --dry          # dry run (check only)
    python3 scripts/apply_patches.py --stage 1,2    # run specific stages
"""

import argparse
from dataclasses import dataclass
import logging
from pathlib import Path
import shutil
import subprocess
import sys


# ---------------------------------------------------------------------------
# Logging & Exceptions
# ---------------------------------------------------------------------------

LOG = logging.getLogger("lacuna.apply_patches")


class ApplyPipelineError(RuntimeError):
    """Raised when a precondition or stage fails with an actionable message."""


# ---------------------------------------------------------------------------
# Domain Configuration
# ---------------------------------------------------------------------------

EXCLUDE_DIRS = {".cleanup", ".backup", ".trash", ".git", "__pycache__"}

RESOURCE_COPIES = [
    ("mozconfig", ".mozconfig"),
    ("mozconfig.linux", "mozconfig.linux"),
    ("100-custom/00-lacuna.js", "browser/app/profile/00-lacuna.js"),
    ("100-custom/LacunaPrefsMigration.sys.mjs", "browser/components/LacunaPrefsMigration.sys.mjs"),
    ("200-ui/lacuna.inc.xhtml", "browser/components/preferences/lacuna.inc.xhtml"),
    ("200-ui/lacuna.js", "browser/components/preferences/lacuna.js"),
    ("200-ui/lacuna.css", "browser/themes/shared/preferences/lacuna.css"),
    ("200-ui/category-lacuna.svg", "browser/themes/shared/preferences/category-lacuna.svg"),
    ("200-ui/distribution/policies.json", "distribution/policies.json"),
]

EXTENSIONS_DIR = "200-ui/distribution/extensions"
EXTENSIONS_DEST = "distribution/extensions"
BRANDING_DIR = "200-ui/branding"
BRANDING_DEST = "browser/branding/official"
BRANDING_RENAME = {
    "lacuna.ico": "firefox.ico",
    "lacuna64.ico": "firefox64.ico",
}

FTL_SOURCE = "200-ui/lacuna-l10n.ftl"
FTL_TARGET = "browser/locales/en-US/browser/preferences/preferences.ftl"
FTL_MARKER = "# --- Lacuna l10n start ---"


@dataclass(frozen=True)
class PatchWorkspace:
    """Owns canonical paths, environment validation, and pruned module discovery."""

    patch_dir: Path
    esr_dir: Path

    @classmethod
    def default(cls) -> "PatchWorkspace":
        patch_dir = Path(__file__).resolve().parent.parent
        return cls(patch_dir=patch_dir, esr_dir=patch_dir.parent / "firefox-esr-153.x")

    def validate(self) -> None:
        if not self.patch_dir.is_dir():
            raise ApplyPipelineError(f"Patch directory does not exist: {self.patch_dir}")
        if not self.esr_dir.is_dir():
            raise ApplyPipelineError(f"Target ESR directory does not exist: {self.esr_dir}")
        if shutil.which("git") is None:
            raise ApplyPipelineError("Required 'git' executable was not found in PATH.")

        probe = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            cwd=self.esr_dir,
            capture_output=True,
            text=True,
        )
        if probe.returncode != 0 or probe.stdout.strip() != "true":
            detail = probe.stderr.strip() or probe.stdout.strip()
            raise ApplyPipelineError(
                f"Target ESR directory is not a valid git worktree: {self.esr_dir} ({detail})"
            )

    def iter_module_dirs(self) -> list[Path]:
        return sorted(
            d for d in self.patch_dir.iterdir()
            if d.is_dir() and d.name not in EXCLUDE_DIRS and not d.name.startswith(".")
        )


# ---------------------------------------------------------------------------
# Stage 1: PatchApplier
# ---------------------------------------------------------------------------

class PatchApplier:
    """Discovers and applies/checks module *.patch files against ESR_DIR."""

    def __init__(self, ws: PatchWorkspace):
        self.ws = ws

    def find_patches(self) -> list[Path]:
        patches: list[Path] = []
        for mod_dir in self.ws.iter_module_dirs():
            patches.extend(
                p for p in mod_dir.glob("*.patch")
                if not p.name.endswith(".disabled")
            )
        return sorted(patches)

    def run(self, dry: bool = False) -> bool:
        patches = self.find_patches()
        if not patches:
            LOG.warning("No *.patch files discovered under %s", self.ws.patch_dir)
            return True

        LOG.info("Found %d patch files", len(patches))
        failed: list[tuple[Path, str]] = []

        for patch in patches:
            rel = patch.relative_to(self.ws.patch_dir)
            cmd = ["git", "apply"] + (["--check"] if dry else []) + [str(patch)]
            try:
                result = subprocess.run(cmd, cwd=self.ws.esr_dir, capture_output=True, text=True)
            except OSError as exc:
                failed.append((rel, f"Failed to invoke git apply: {exc}"))
                LOG.error("FAIL %s: %s", rel, exc)
                continue

            if result.returncode != 0 and not dry:
                result_3way = subprocess.run(
                    ["git", "apply", "--3way", str(patch)],
                    cwd=self.ws.esr_dir,
                    capture_output=True,
                    text=True,
                )
                if result_3way.returncode == 0:
                    LOG.info("OK (3way) %s", rel)
                    continue
                err = result_3way.stderr.strip() or result.stderr.strip() or "unknown git apply failure"
                failed.append((rel, err))
                LOG.error("FAIL %s: %s", rel, err.splitlines()[0])
                continue

            if result.returncode != 0:
                err = result.stderr.strip() or "patch check failed"
                failed.append((rel, err))
                LOG.error("FAIL %s: %s", rel, err.splitlines()[0])
            else:
                LOG.info("OK   %s", rel)

        if failed:
            LOG.error("%d patch(es) failed to %s", len(failed), "check" if dry else "apply")
        return not failed


# ---------------------------------------------------------------------------
# Stage 2: ResourceDeployer
# ---------------------------------------------------------------------------

class ResourceDeployer:
    """Copies build configs, UI files, distribution extensions/policies, and branding."""

    def __init__(self, ws: PatchWorkspace):
        self.ws = ws

    def _copy_file(self, src: Path, dst: Path, label_src: str, label_dst: str, dry: bool) -> None:
        try:
            if not dry:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        except OSError as exc:
            raise ApplyPipelineError(f"Failed copying {src} -> {dst}: {exc}") from exc
        LOG.info("COPY %s -> %s", label_src, label_dst)

    def _sync_extensions(self, dry: bool) -> int:
        ext_src = self.ws.patch_dir / EXTENSIONS_DIR
        ext_dst = self.ws.esr_dir / EXTENSIONS_DEST
        if not ext_src.is_dir():
            LOG.warning("Extensions directory not found: %s", ext_src)
            return 0

        source_files = sorted(f for f in ext_src.iterdir() if f.is_file())
        source_names = {f.name for f in source_files}
        if ext_dst.is_dir():
            for stale in sorted(f for f in ext_dst.iterdir() if f.is_file() and f.name not in source_names):
                try:
                    if not dry:
                        stale.unlink()
                except OSError as exc:
                    raise ApplyPipelineError(f"Failed removing stale extension {stale}: {exc}") from exc
                LOG.info("DELETE %s", stale.relative_to(self.ws.esr_dir))

        for f in source_files:
            self._copy_file(
                f,
                ext_dst / f.name,
                f"{EXTENSIONS_DIR}/{f.name}",
                f"{EXTENSIONS_DEST}/{f.name}",
                dry,
            )
        return len(source_files)

    def _sync_branding(self, dry: bool) -> int:
        branding_src = self.ws.patch_dir / BRANDING_DIR
        if not branding_src.is_dir():
            LOG.debug("Branding directory not present: %s", branding_src)
            return 0

        copied = 0
        for f in sorted(branding_src.rglob("*")):
            if not f.is_file():
                continue
            rel = f.relative_to(branding_src)
            dst_name = BRANDING_RENAME.get(f.name, f.name)
            dst_rel = Path(BRANDING_DEST) / rel.parent / dst_name
            self._copy_file(f, self.ws.esr_dir / dst_rel, f"{BRANDING_DIR}/{rel}", str(dst_rel), dry)
            copied += 1
        return copied

    def run(self, dry: bool = False) -> bool:
        copied = 0
        for src_rel, dst_rel in RESOURCE_COPIES:
            src = self.ws.patch_dir / src_rel
            if not src.exists():
                LOG.warning("SKIP %s (source file not found)", src_rel)
                continue
            self._copy_file(src, self.ws.esr_dir / dst_rel, src_rel, dst_rel, dry)
            copied += 1

        copied += self._sync_extensions(dry)
        copied += self._sync_branding(dry)
        LOG.info("Resource deployment complete (%d file(s))", copied)
        return True


# ---------------------------------------------------------------------------
# Stage 3: L10nAppender
# ---------------------------------------------------------------------------

class L10nAppender:
    """Appends or replaces the Lacuna Fluent block in preferences.ftl."""

    def __init__(self, ws: PatchWorkspace):
        self.ws = ws

    def run(self, dry: bool = False) -> bool:
        src = self.ws.patch_dir / FTL_SOURCE
        dst = self.ws.esr_dir / FTL_TARGET
        if not src.exists():
            LOG.warning("SKIP %s (source file not found)", FTL_SOURCE)
            return True
        if not dst.exists():
            LOG.error("Target Fluent file not found: %s", dst)
            return False

        try:
            dst_content = dst.read_text(encoding="utf-8")
            src_content = src.read_text(encoding="utf-8")
        except OSError as exc:
            LOG.error("Failed reading l10n file: %s", exc)
            return False

        if FTL_MARKER in dst_content:
            dst_content = dst_content[:dst_content.index(FTL_MARKER)].rstrip() + "\n"

        block = f"\n{FTL_MARKER}\n{src_content}\n"
        try:
            if not dry:
                dst.write_text(dst_content + block, encoding="utf-8")
        except OSError as exc:
            LOG.error("Failed writing l10n target %s: %s", dst, exc)
            return False

        LOG.info("Appended %s -> %s", FTL_SOURCE, FTL_TARGET)
        return True


# ---------------------------------------------------------------------------
# Stage 4: PrefsGeneratorRunner
# ---------------------------------------------------------------------------

class PrefsGeneratorRunner:
    """Delegates 00-lacuna.js & LacunaPrefsMigration.sys.mjs generation (and build sync) to generate_prefs.py."""

    def __init__(self, ws: PatchWorkspace):
        self.ws = ws

    def run(self, dry: bool = False) -> bool:
        script = self.ws.patch_dir / "scripts" / "generate_prefs.py"
        if not script.is_file():
            LOG.error("Prefs generator script not found: %s", script)
            return False

        cmd = [sys.executable, str(script)] + (["--dry"] if dry else [])
        result = subprocess.run(cmd, cwd=self.ws.patch_dir, capture_output=True, text=True)
        if result.stdout.strip():
            for line in result.stdout.strip().splitlines():
                LOG.info("  %s", line)
        if result.stderr.strip():
            log_fn = LOG.error if result.returncode != 0 else LOG.info
            for line in result.stderr.strip().splitlines():
                log_fn("  [generate_prefs] %s", line)
        if result.returncode != 0:
            LOG.error("generate_prefs.py exited with status %d", result.returncode)
            return False
        return True


# ---------------------------------------------------------------------------
# CLI & Pipeline Entrypoint
# ---------------------------------------------------------------------------

def build_parser(valid_stages: set[int]) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Apply Lacuna patches, resources, l10n, and prefs to firefox-esr-153.x."
    )
    parser.add_argument(
        "--dry", "--dry-run",
        dest="dry",
        action="store_true",
        help="Check patches and report actions without modifying ESR_DIR.",
    )
    parser.add_argument(
        "--stage",
        type=str,
        default=None,
        help=f"Comma-separated stage IDs to run (valid: {sorted(valid_stages)}).",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable debug logging.",
    )
    return parser


def parse_stages(raw: str | None, valid_stages: set[int]) -> list[int] | None:
    if raw is None:
        return None
    selected: list[int] = []
    for token in raw.split(","):
        token = token.strip()
        if not token.isdigit():
            raise ApplyPipelineError(f"Invalid stage identifier '{token}'; expected integer in {sorted(valid_stages)}.")
        num = int(token)
        if num not in valid_stages:
            raise ApplyPipelineError(f"Unknown stage {num}; valid stages are {sorted(valid_stages)}.")
        selected.append(num)
    return selected


def configure_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(levelname)-7s %(message)s",
    )


def main(argv: list[str] | None = None) -> int:
    ws = PatchWorkspace.default()
    stages = {
        1: ("Apply patches",  PatchApplier(ws).run),
        4: ("Generate prefs", PrefsGeneratorRunner(ws).run),
        2: ("Copy resources", ResourceDeployer(ws).run),
        3: ("Append l10n",    L10nAppender(ws).run),
    }

    parser = build_parser(set(stages.keys()))
    args = parser.parse_args(argv)
    configure_logging(args.verbose)

    try:
        stage_filter = parse_stages(args.stage, set(stages.keys()))
        ws.validate()
    except ApplyPipelineError as exc:
        LOG.error("%s", exc)
        return 2

    mode = "DRY RUN" if args.dry else "APPLY"
    LOG.info("=== Lacuna Patch Apply (%s) ===", mode)
    LOG.info("Patch dir: %s", ws.patch_dir)
    LOG.info("ESR dir:   %s", ws.esr_dir)

    ok = True
    for num, (name, runner) in stages.items():
        if stage_filter is not None and num not in stage_filter:
            continue
        LOG.info("--- Stage %d: %s ---", num, name)
        try:
            if not runner(dry=args.dry):
                ok = False
                LOG.error("Stage %d (%s) failed", num, name)
        except ApplyPipelineError as exc:
            ok = False
            LOG.error("Stage %d (%s) aborted: %s", num, name, exc)

    if ok:
        LOG.info("=== All stages complete ===")
        return 0

    LOG.error("=== Completed with errors ===")
    return 1


if __name__ == "__main__":
    sys.exit(main())
