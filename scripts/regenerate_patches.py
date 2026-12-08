#!/usr/bin/env python3
"""
regenerate_patches.py — Regenerate .patch files from the live firefox-esr diff.

Follows domain-object separation and a deterministic ownership gate so shared
upstream files (modified by multiple domain patches) never silently collapse
or corrupt another patch.

Usage:
    python3 scripts/regenerate_patches.py          # regenerate all patches
    python3 scripts/regenerate_patches.py --dry    # check ownership & show plan
    python3 scripts/regenerate_patches.py --strict # fail on unmapped modified files
"""

import argparse
from collections import defaultdict
from dataclasses import dataclass
import logging
from pathlib import Path
import re
import shutil
import subprocess
import sys

from apply_patches import (
    BRANDING_DEST,
    BRANDING_DIR,
    BRANDING_RENAME,
    EXCLUDE_DIRS,
    FTL_TARGET,
    RESOURCE_COPIES,
)


# ---------------------------------------------------------------------------
# Logging & Exceptions
# ---------------------------------------------------------------------------

LOG = logging.getLogger("lacuna.regenerate_patches")


class PatchRegenerationError(RuntimeError):
    """Raised when workspace validation or patch ownership gating fails."""


# ---------------------------------------------------------------------------
# Domain Configuration
# ---------------------------------------------------------------------------

# Non-patch ESR files (deployed by apply_patches stages 2-4 or branding copies)
BASE_SKIP_FILES = {
    FTL_TARGET,
    *(dest for _, dest in RESOURCE_COPIES),
}

# Explicit file->patch mappings only for unpatched tracked files when desired
EXTRA_MAPPINGS: dict[str, str] = {
    "browser/branding/official/configure.sh": "200-ui/200-ui-branding.patch",
    "config/create_rc.py": "200-ui/200-ui-branding.patch",
}

DIFF_HEADER_RE = re.compile(r"^diff --git a/(.+?) b/(.+)$")
HUNK_HEADER_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+\d+(?:,\d+)? @@.*$")


# ---------------------------------------------------------------------------
# Domain Objects
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class FileHunk:
    """Single unified-diff hunk with stripped offset header and body key."""

    header: str
    lines: tuple[str, ...]

    @property
    def body_signature(self) -> tuple[str, ...]:
        """Return body lines without '\\ No newline at end of file' noise shift."""
        return self.lines


@dataclass(frozen=True)
class FileDiffSection:
    """Unified diff section for one ESR file inside a patch."""

    esr_file: str
    preamble: tuple[str, ...]
    hunks: tuple[FileHunk, ...]

    def render(self) -> str:
        parts = list(self.preamble)
        for h in self.hunks:
            parts.append(h.header)
            parts.extend(h.lines)
        return "\n".join(parts) + "\n"


def parse_diff_sections(patch_text: str) -> dict[str, FileDiffSection]:
    """Parse a multi-file unified diff into per-file FileDiffSection objects."""
    sections: dict[str, FileDiffSection] = {}
    lines = patch_text.splitlines()
    idx = 0

    while idx < len(lines):
        m = DIFF_HEADER_RE.match(lines[idx])
        if not m:
            idx += 1
            continue

        esr_file = m.group(1)
        preamble: list[str] = [lines[idx]]
        idx += 1
        while idx < len(lines) and not HUNK_HEADER_RE.match(lines[idx]) and not DIFF_HEADER_RE.match(lines[idx]):
            preamble.append(lines[idx])
            idx += 1

        hunks: list[FileHunk] = []
        while idx < len(lines) and HUNK_HEADER_RE.match(lines[idx]):
            hunk_header = lines[idx]
            idx += 1
            body: list[str] = []
            while idx < len(lines) and not HUNK_HEADER_RE.match(lines[idx]) and not DIFF_HEADER_RE.match(lines[idx]):
                body.append(lines[idx])
                idx += 1
            hunks.append(FileHunk(header=hunk_header, lines=tuple(body)))

        sections[esr_file] = FileDiffSection(
            esr_file=esr_file,
            preamble=tuple(preamble),
            hunks=tuple(hunks),
        )

    return sections


@dataclass(frozen=True)
class PatchWorkspace:
    """Owns canonical paths, git worktree validation, and active patch discovery."""

    patch_dir: Path
    esr_dir: Path

    @classmethod
    def default(cls) -> "PatchWorkspace":
        patch_dir = Path(__file__).resolve().parent.parent
        return cls(patch_dir=patch_dir, esr_dir=patch_dir.parent / "firefox-esr-153.x")

    def validate(self) -> None:
        if not self.patch_dir.is_dir():
            raise PatchRegenerationError(f"Patch directory does not exist: {self.patch_dir}")
        if not self.esr_dir.is_dir():
            raise PatchRegenerationError(f"ESR directory does not exist: {self.esr_dir}")
        if shutil.which("git") is None:
            raise PatchRegenerationError("Required 'git' executable was not found in PATH.")

        probe = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            cwd=self.esr_dir,
            capture_output=True,
            text=True,
        )
        if probe.returncode != 0 or probe.stdout.strip() != "true":
            detail = probe.stderr.strip() or probe.stdout.strip()
            raise PatchRegenerationError(f"ESR directory is not a git worktree: {self.esr_dir} ({detail})")

    def iter_active_patches(self) -> list[Path]:
        patches: list[Path] = []
        for mod_dir in sorted(self.patch_dir.iterdir()):
            if not mod_dir.is_dir() or mod_dir.name in EXCLUDE_DIRS or mod_dir.name.startswith("."):
                continue
            for p in mod_dir.glob("*.patch"):
                if not p.name.endswith(".disabled"):
                    patches.append(p)
        return sorted(patches)

    def collect_skip_files(self) -> set[str]:
        skip = set(BASE_SKIP_FILES)
        branding_src = self.patch_dir / BRANDING_DIR
        if branding_src.is_dir():
            for src_file in branding_src.rglob("*"):
                if not src_file.is_file():
                    continue
                rel = src_file.relative_to(branding_src)
                dest_name = BRANDING_RENAME.get(rel.name, rel.name)
                skip.add(str(Path(BRANDING_DEST) / rel.parent / dest_name))
        return skip


class PatchOwnershipIndex:
    """Deterministic ownership registry tracking single- and multi-patch files."""

    def __init__(self, owners: dict[str, list[Path]], sections_by_patch: dict[Path, dict[str, FileDiffSection]]):
        self.owners = owners
        self.sections_by_patch = sections_by_patch

    @classmethod
    def scan(cls, ws: PatchWorkspace) -> "PatchOwnershipIndex":
        owners: dict[str, list[Path]] = defaultdict(list)
        sections_by_patch: dict[Path, dict[str, FileDiffSection]] = {}

        for patch_path in ws.iter_active_patches():
            text = patch_path.read_text(encoding="utf-8", errors="replace")
            sections = parse_diff_sections(text)
            sections_by_patch[patch_path] = sections
            for esr_file in sections:
                if patch_path not in owners[esr_file]:
                    owners[esr_file].append(patch_path)

        for esr_file, patch_rel in EXTRA_MAPPINGS.items():
            target = ws.patch_dir / patch_rel
            if not target.exists():
                raise PatchRegenerationError(f"EXTRA_MAPPINGS target missing: {patch_rel}")
            if target not in owners[esr_file]:
                owners[esr_file].append(target)

        return cls(owners=dict(owners), sections_by_patch=sections_by_patch)

    def shared_files(self) -> dict[str, list[Path]]:
        return {f: ps for f, ps in sorted(self.owners.items()) if len(ps) > 1}


class PatchRegenerator:
    """Rebuilds patch diffs cleanly while gating shared-file hunk attribution."""

    def __init__(self, ws: PatchWorkspace, index: PatchOwnershipIndex):
        self.ws = ws
        self.index = index
        self.skip_files = ws.collect_skip_files()

    def get_modified_files(self) -> list[str]:
        res = subprocess.run(
            ["git", "diff", "--name-only", "HEAD"],
            cwd=self.ws.esr_dir,
            capture_output=True,
            text=True,
            check=True,
        )
        return sorted(line.strip() for line in res.stdout.splitlines() if line.strip())

    def get_diffs_for_files(self, files: list[str]) -> dict[str, str]:
        """Fetch raw unified diffs for multiple ESR files in one git invocation."""
        if not files:
            return {}
        res = subprocess.run(
            ["git", "diff", "HEAD", "--", *files],
            cwd=self.ws.esr_dir,
            capture_output=True,
            text=True,
            check=True,
        )
        chunks: dict[str, list[str]] = {}
        current_file: str | None = None
        for line in res.stdout.splitlines(keepends=True):
            m = DIFF_HEADER_RE.match(line.rstrip("\r\n"))
            if m:
                current_file = m.group(1)
                chunks[current_file] = [line]
            elif current_file is not None:
                chunks[current_file].append(line)
        return {f: "".join(lines) for f, lines in chunks.items()}

    def _split_shared_diff(self, esr_file: str, live_diff: str, patch_paths: list[Path]) -> dict[Path, str]:
        """Attribute live hunks back to owning patches by exact hunk body signature."""
        live_sections = parse_diff_sections(live_diff)
        live_section = live_sections.get(esr_file)
        if not live_section:
            raise PatchRegenerationError(f"Shared file {esr_file} produced empty diff.")

        # Map each hunk signature -> queue of owning patches expecting that body
        signature_queues: dict[tuple[str, ...], list[Path]] = defaultdict(list)
        expected_counts: dict[Path, int] = {}
        for patch_path in patch_paths:
            sec = self.index.sections_by_patch.get(patch_path, {}).get(esr_file)
            if not sec:
                raise PatchRegenerationError(
                    f"Shared file {esr_file} has no baseline section in {patch_path.relative_to(self.ws.patch_dir)}"
                )
            expected_counts[patch_path] = len(sec.hunks)
            for hunk in sec.hunks:
                signature_queues[hunk.body_signature].append(patch_path)

        assigned: dict[Path, list[FileHunk]] = {p: [] for p in patch_paths}
        unmatched: list[str] = []
        for live_hunk in live_section.hunks:
            queue = signature_queues.get(live_hunk.body_signature)
            if not queue:
                unmatched.append(live_hunk.header)
                continue
            owner = queue.pop(0)
            assigned[owner].append(live_hunk)

        leftover = [str(p.relative_to(self.ws.patch_dir)) for p in patch_paths if len(assigned[p]) != expected_counts[p]]
        if unmatched or leftover:
            owner_rels = ", ".join(str(p.relative_to(self.ws.patch_dir)) for p in patch_paths)
            raise PatchRegenerationError(
                f"Shared file '{esr_file}' modified outside baseline hunks (owners: {owner_rels}; "
                f"unmatched={unmatched}, mismatched_owners={leftover}). Split manually before regenerating."
            )

        return {
            patch_path: FileDiffSection(
                esr_file=esr_file,
                preamble=live_section.preamble,
                hunks=tuple(hunks),
            ).render()
            for patch_path, hunks in assigned.items()
        }

    def run(self, dry: bool = False, strict: bool = False) -> int:
        self.ws.validate()
        modified = self.get_modified_files()
        shared = self.index.shared_files()

        LOG.info("=== Regenerate Patches (%s) ===", "DRY RUN" if dry else "APPLY")
        LOG.info("Patch dir:    %s", self.ws.patch_dir)
        LOG.info("ESR dir:      %s", self.ws.esr_dir)
        LOG.info("Active paths: %d owned (%d shared across multiple patches)", len(self.index.owners), len(shared))
        for f, ps in shared.items():
            LOG.info("  shared: %s -> [%s]", f, ", ".join(str(p.relative_to(self.ws.patch_dir)) for p in ps))

        patch_diffs: dict[Path, list[tuple[str, str]]] = defaultdict(list)
        unmapped: list[str] = []
        owned_modified: list[str] = []

        for esr_file in modified:
            if esr_file in self.skip_files:
                continue
            if esr_file not in self.index.owners:
                unmapped.append(esr_file)
            else:
                owned_modified.append(esr_file)

        raw_diffs = self.get_diffs_for_files(owned_modified)
        for esr_file in owned_modified:
            diff = raw_diffs.get(esr_file, "")
            if not diff.strip():
                continue
            owners = self.index.owners[esr_file]
            if len(owners) == 1:
                patch_diffs[owners[0]].append((esr_file, diff))
            else:
                split_map = self._split_shared_diff(esr_file, diff, owners)
                for patch_path, section_text in split_map.items():
                    patch_diffs[patch_path].append((esr_file, section_text))

        # Verify no active patch with baseline entries silently vanishes
        missing_patches = [
            str(p.relative_to(self.ws.patch_dir))
            for p in self.ws.iter_active_patches()
            if p not in patch_diffs and any(f not in self.skip_files for f in self.index.sections_by_patch.get(p, {}))
        ]
        if missing_patches:
            LOG.warning("Active patches with zero live ESR diff (untouched): %s", ", ".join(missing_patches))

        written = 0
        for patch_path in sorted(patch_diffs.keys()):
            rel = patch_path.relative_to(self.ws.patch_dir)
            sections = [text for _, text in sorted(patch_diffs[patch_path], key=lambda item: item[0])]
            combined = "".join(sections)
            if not dry:
                patch_path.write_text(combined, encoding="utf-8")
            LOG.info("  %s %s (%d files)", "WOULD WRITE" if dry else "WROTE", rel, len(sections))
            written += 1

        LOG.info("%d patch(es) %s", written, "checked" if dry else "regenerated")

        if unmapped:
            LOG.warning("%d modified file(s) not mapped to any active patch:", len(unmapped))
            for f in unmapped:
                LOG.warning("  %s", f)
            if strict:
                raise PatchRegenerationError(f"{len(unmapped)} unmapped modified files in strict mode.")

        return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Regenerate Lacuna .patch files from firefox-esr diff.")
    parser.add_argument("--dry", action="store_true", help="Check ownership and preview without writing patches.")
    parser.add_argument("--strict", action="store_true", help="Fail if any non-resource modified file is unmapped.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)-7s %(message)s",
    )

    ws = PatchWorkspace.default()
    try:
        ws.validate()
        index = PatchOwnershipIndex.scan(ws)
        return PatchRegenerator(ws, index).run(dry=args.dry, strict=args.strict)
    except (PatchRegenerationError, subprocess.CalledProcessError) as exc:
        LOG.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
