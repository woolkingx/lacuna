#!/usr/bin/env python3
"""
Shared constants and *prefs.json discovery helpers for Lacuna pref scripts.
"""

import os
from pathlib import Path

EXCLUDE_DIRS = frozenset({".cleanup", ".backup", ".trash", ".git", "__pycache__"})

# Option A: Keep upstream Mozilla endpoint prefs untouched on the Default branch so
# 200-ui Opt-in & Reset All (clearUserPref) restore usable URLs without hardcoding
# Mozilla endpoints in UI code. Protection holds at each module's entry-point guard.
FXA_BRANCH_EXEMPT_KEYS = (
    "identity.fxaccounts.auth.uri",
    "identity.fxaccounts.remote.root",
    "identity.fxaccounts.remote.profile.uri",
    "identity.fxaccounts.remote.oauth.uri",
    "identity.fxaccounts.remote.pairing.uri",
    "identity.sync.tokenserver.uri",
    "identity.fxaccounts.autoconfig.uri",
)

ENDPOINT_BRANCH_EXEMPT_KEYS = (
    "browser.region.network.url",
    "geo.provider.network.url",
    "browser.topsites.contile.endpoint",
    "extensions.systemAddon.update.url",
    "browser.ml.modelHubRootUrl",
    "browser.smartwindow.endpoint",
    "browser.smartwindow.worldcup.endpointURL",
    "browser.newtabpage.activity-stream.unifiedAds.endpoint",
    "browser.newtabpage.trainhopAddon.xpiBaseURL",
)

DEFAULT_BRANCH_EXEMPT_KEYS = FXA_BRANCH_EXEMPT_KEYS + ENDPOINT_BRANCH_EXEMPT_KEYS


def iter_prefs_json_files(root: Path) -> list[Path]:
    """Return sorted *prefs.json files under root, pruning excluded and hidden dirs."""
    matched: list[Path] = []
    for cur_root, dirs, files_in_dir in os.walk(root):
        dirs[:] = sorted(
            d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith(".")
        )
        for fname in sorted(files_in_dir):
            if fname.endswith("prefs.json"):
                matched.append(Path(cur_root) / fname)
    return sorted(matched)
