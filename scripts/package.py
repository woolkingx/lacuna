#!/usr/bin/env python3
"""
package.py — Package Lacuna builds for release.

Usage:
    python3 scripts/package.py              # package all available platforms
    python3 scripts/package.py --windows    # Windows only
    python3 scripts/package.py --linux      # Linux only
    python3 scripts/package.py --dry        # show what would be packaged

Output: ../releases/lacuna-vX.Y.Z-{platform}.zip
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

PATCH_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR  = PATCH_DIR.parent
OUT_DIR   = ROOT_DIR / "releases"

PLATFORMS = {
    "windows": {
        "obj": "obj-x86_64-pc-windows-msvc",
        "suffix": "windows-x64",
    },
    "linux": {
        "obj": "obj-x86_64-pc-linux-gnu",
        "suffix": "linux-x64",
    },
}

EXCLUDE = {"data", "*.log"}

ESR_DIRS = [
    ROOT_DIR / "firefox-esr-153.x",
    ROOT_DIR / "firefox-esr",
]


def get_version():
    changelog = PATCH_DIR / "CHANGELOG.md"
    for line in changelog.read_text().splitlines():
        m = re.match(r"^## \[(\d+\.\d+\.\d+(?:-[A-Za-z0-9.]+)?)\]", line)
        if m:
            return m.group(1)
    return "0.0.0"


def find_esr():
    for d in ESR_DIRS:
        if d.exists():
            return d
    return None


def should_exclude(rel: Path) -> bool:
    parts = rel.parts
    if parts and parts[0] == "data":
        return True
    if rel.suffix == ".log":
        return True
    return False


def package(platform: str, bin_dir: Path, out_path: Path, dry: bool):
    files = [f for f in bin_dir.rglob("*") if f.is_file()]
    files = [f for f in files if not should_exclude(f.relative_to(bin_dir))]
    print(f"  {len(files)} files → {out_path.name}")
    if dry:
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(files):
            zf.write(f, f.relative_to(bin_dir))
    size = out_path.stat().st_size // (1024 * 1024)
    print(f"  OK  {out_path}  ({size} MB)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--windows", action="store_true")
    parser.add_argument("--linux",   action="store_true")
    parser.add_argument("--dry",     action="store_true")
    args = parser.parse_args()

    version = get_version()
    esr = find_esr()
    if not esr:
        print("ERROR: no ESR build directory found"); sys.exit(1)

    mode = "DRY RUN" if args.dry else "PACKAGE"
    print(f"=== Lacuna Package ({mode}) ===")
    print(f"  Version : {version}")
    print(f"  ESR dir : {esr.name}")
    print(f"  Output  : {OUT_DIR}\n")

    targets = []
    if args.windows or args.linux:
        if args.windows: targets.append("windows")
        if args.linux:   targets.append("linux")
    else:
        targets = list(PLATFORMS.keys())

    ok = 0
    for plat in targets:
        cfg     = PLATFORMS[plat]
        bin_dir = esr / cfg["obj"] / "dist" / "bin"
        if not bin_dir.exists():
            print(f"  SKIP {plat}: {bin_dir} not found")
            continue
        out = OUT_DIR / f"lacuna-v{version}-{cfg['suffix']}.zip"
        print(f"--- {plat} ---")
        package(plat, bin_dir, out, args.dry)
        ok += 1

    print(f"\n=== {ok}/{len(targets)} platforms packaged ===")


if __name__ == "__main__":
    main()
