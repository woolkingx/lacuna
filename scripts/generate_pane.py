#!/usr/bin/env python3
"""
generate_pane.py (also referenced in headers as generate-pref-pane.py)
Scans *prefs.json files, resolves hierarchical parent/child trees and
cross-module UI linkage, and generates:
  - 200-ui/lacuna.inc.xhtml
  - 200-ui/lacuna-l10n.ftl
  - 200-ui/lacuna.js
  - 200-ui/lacuna.css
"""

from collections import OrderedDict
from datetime import datetime
import html
import json
import os
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
OUTPUT_DIR = os.path.join(REPO_ROOT, "200-ui")
EXCLUDE_DIRS = {".cleanup", ".backup", ".trash", ".git", "__pycache__"}

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Section -> display mapping (most-specific prefix first)
# ---------------------------------------------------------------------------
SECTION_MAP = OrderedDict([
    ("patch.privacy.",          ("privacy",         "Privacy Protection")),
    ("patch.browser.",          ("browser",         "Browser")),
    ("patch.extensions.",       ("extensions",      "Extension Security")),
    ("patch.services.",         ("services",        "Services")),
    ("patch.telemetry.",        ("telemetry",       "Telemetry Protection")),
    ("patch.app.",              ("app",             "App Updates")),
    ("patch.search.",           ("search",          "Search")),
    ("patch.dom.",              ("dom",             "DOM")),
    ("patch.media.",            ("media",           "Media")),
    ("patch.network.",          ("network",         "Network")),
    ("patch.toolkit.ml.",       ("toolkit",         "AI / Machine Learning")),
    ("patch.toolkit.",          ("toolkit-runtime", "Toolkit")),
    ("patch.portable.",         ("portable",        "Portable Mode")),
    ("patch.ui.",               ("ui",              "UI Visibility")),
])

# Prefs to exclude from the UI (internal markers, not user-facing)
EXCLUDED_PREFS = {
    "patch.lacuna.prefs.loaded",
}

# Catch-all for prefixes not in SECTION_MAP
DEFAULT_SECTION = ("other", "Other")

# Extra non-patch.* prefs to expose in UI (pref_name -> (section_key, default_value))
EXTRA_PREFS = {
    "privacy.fingerprintingProtection.overrides": ("privacy", ""),
    "extensions.blocklist.enabled":              ("extensions", True),
    "identity.fxaccounts.enabled":               ("services", False),
}

# Explicit hierarchical parent relations (child_pref -> parent_pref)
# Note: Only children within the same UI section are indented under their parent.
PARENT_MAP = {
    "patch.browser.region.hardcoded":               "patch.browser.region.enabled",
    "patch.services.settings.attachments.enabled":  "patch.services.settings.enabled",
    "patch.services.settings.fallback.enabled":     "patch.services.settings.enabled",
    "identity.fxaccounts.enabled":                  "patch.services.fxaccounts.enabled",
    "extensions.blocklist.enabled":                 "patch.extensions.blocklist.enabled",
}

# ---------------------------------------------------------------------------
# Label generation helpers
# ---------------------------------------------------------------------------
LABEL_OVERRIDES = {
    "privacy.fingerprintingProtection.overrides":           "Fingerprinting Protection Overrides",
    "extensions.blocklist.enabled":                         "Extension Blocklist (Native Switch)",
    "identity.fxaccounts.enabled":                          "Firefox Accounts & Sync (Native Switch: false = disabled)",
    "patch.browser.profiles.enabled":                       "Selectable Profiles & Shared DB (Keep Off)",
    "patch.browser.region.hardcoded":                       "Hardcoded Region Code",
    "patch.ui.preferences.sync.hide":                       "Hide Account & Sync Settings (When Disabled)",
    "patch.ui.preferences.passwords.hide":                  "Hide Passwords & Autofill Settings (When Disabled)",
    "patch.ui.preferences.ai.hide":                         "Hide AI Controls Settings (When Blocked)",
    "patch.browser.window_title.generic":                   "Generic Window Titles (Hide Page Title)",
}

# Non-patch prefs that have no description in their *prefs.json wrapper
TOOLTIP_OVERRIDES = {
    "privacy.fingerprintingProtection.overrides":
        "Customize which FPP targets are enabled/disabled. Format: +AllTargets,-CSSPrefersColorScheme (string pref).",
    "extensions.blocklist.enabled":
        "Native Firefox blocklist switch. Disables the entire blocklist mechanism including remote MLBF updates.",
    "identity.fxaccounts.enabled":
        "Native Firefox Accounts master switch (false = disabled). Linked with patch.services.fxaccounts.enabled; enabling clears the 7 cleared endpoint overrides so defaults recover.",
}


def pref_to_slug(pref_name: str) -> str:
    """Convert pref name to a CSS/HTML slug."""
    return pref_name.replace(".", "-").replace("_", "-")


def pref_to_label(pref_name: str) -> str:
    if pref_name in LABEL_OVERRIDES:
        return LABEL_OVERRIDES[pref_name]
    name = pref_name
    if name.startswith("patch."):
        name = name[len("patch."):]
    if name.endswith(".enabled"):
        name = name[: -len(".enabled")]
    parts = name.replace(".", " ").replace("_", " ").split()
    return " ".join(w.capitalize() for w in parts)


def pref_to_tooltip(pref_name: str, default_val, description: str = "") -> str:
    if description:
        return f"{description} Default: {default_val}."
    if pref_name in TOOLTIP_OVERRIDES:
        return TOOLTIP_OVERRIDES[pref_name]
    return f"Controls {pref_name}. Default: {default_val}."


def get_section(pref_name: str):
    for prefix, section in SECTION_MAP.items():
        if pref_name.startswith(prefix):
            return section
    return DEFAULT_SECTION


def resolve_parent_map(entries):
    """Build {child_pref: parent_pref} restricted to same-section pairs."""
    by_name = {e["name"]: e for e in entries}
    parents = {}

    for child, parent in PARENT_MAP.items():
        if child in by_name and parent in by_name:
            if by_name[child]["section_key"] == by_name[parent]["section_key"]:
                parents[child] = parent

    # Auto-link <stem>.<subkey> parameters under <stem>.enabled if present in same section
    for name, entry in by_name.items():
        if name in parents or name.endswith(".enabled") or not name.startswith("patch."):
            continue
        stem = name.rsplit(".", 1)[0]
        candidate = f"{stem}.enabled"
        if candidate in by_name and candidate != name:
            if entry["section_key"] == by_name[candidate]["section_key"]:
                parents[name] = candidate

    return parents


# ---------------------------------------------------------------------------
# Parse *prefs.json
# ---------------------------------------------------------------------------
def parse_prefs():
    """
    Scan all *prefs.json files, extract patch.* prefs and EXTRA_PREFS.
    Returns list of dicts with hierarchy fields (parent, depth).
    """
    entries = []
    seen = set()
    repo = Path(REPO_ROOT)

    matched = []
    for root, dirs, files_in_dir in os.walk(repo):
        dirs[:] = sorted(
            d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith(".")
        )
        for fname in sorted(files_in_dir):
            if fname.endswith("prefs.json"):
                matched.append(Path(root) / fname)
    files = sorted(matched)

    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"  ERROR reading {path}: {e}")
            continue
        raw_prefs = data.get("preferences", {})
        for name, raw_val in raw_prefs.items():
            if not name.startswith("patch."):
                continue
            if name in seen or name in EXCLUDED_PREFS:
                continue
            seen.add(name)
            if isinstance(raw_val, dict) and "value" in raw_val:
                val = raw_val["value"]
                desc = raw_val.get("description", "")
            else:
                val = raw_val
                desc = ""
            section_key, section_label = get_section(name)
            entries.append({
                "name":          name,
                "default_value": val,
                "description":   desc,
                "section_key":   section_key,
                "section_label": section_label,
                "is_bool":       isinstance(val, bool),
                "parent":        None,
                "depth":         0,
            })

    for pref_name, (section_key, default_val) in EXTRA_PREFS.items():
        if pref_name in seen:
            continue
        seen.add(pref_name)
        section_label = next(
            (v[1] for v in SECTION_MAP.values() if v[0] == section_key),
            section_key.title(),
        )
        entries.append({
            "name":          pref_name,
            "default_value": default_val,
            "description":   "",
            "section_key":   section_key,
            "section_label": section_label,
            "is_bool":       isinstance(default_val, bool),
            "parent":        None,
            "depth":         0,
        })

    return entries


# ---------------------------------------------------------------------------
# Group by section and sort hierarchy trees (parent always precedes children)
# ---------------------------------------------------------------------------
def group_by_section(entries):
    parent_map = resolve_parent_map(entries)
    groups = OrderedDict()
    for e in entries:
        key = e["section_key"]
        if key not in groups:
            groups[key] = {"label": e["section_label"], "prefs": []}
        groups[key]["prefs"].append(e)

    for section_info in groups.values():
        items = section_info["prefs"]
        item_names = {e["name"] for e in items}
        children_of = OrderedDict()
        roots = []

        for e in items:
            parent = parent_map.get(e["name"])
            if parent and parent in item_names and parent != e["name"]:
                e["parent"] = parent
                children_of.setdefault(parent, []).append(e)
            else:
                roots.append(e)

        ordered = []
        visited = set()

        def visit(node, depth):
            if node["name"] in visited:
                return
            visited.add(node["name"])
            node["depth"] = depth
            ordered.append(node)
            for child in children_of.get(node["name"], []):
                visit(child, depth + 1)

        for root in roots:
            visit(root, 0)
        # Fallback in case of cycles
        for e in items:
            if e["name"] not in visited:
                visit(e, 0)

        section_info["prefs"] = ordered

    return groups


# ---------------------------------------------------------------------------
# Generate lacuna.inc.xhtml
# ---------------------------------------------------------------------------
XHTML_HEADER = """\
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#
# Auto-generated by scripts/generate_pane.py
# {timestamp}
# DO NOT EDIT MANUALLY — re-run the script to regenerate.

<script src="chrome://browser/content/preferences/lacuna.js"/>

<html:template id="template-paneLacuna">

<hbox class="subcategory" hidden="true" data-category="paneLacuna">
  <html:h1 data-l10n-id="lacuna-header">Lacuna Privacy</html:h1>
</hbox>

<groupbox id="lacuna-maintenance-group" data-category="paneLacuna"
          class="indent" hidden="true">
  <label class="search-header">
    <html:h2 data-l10n-id="lacuna-maintenance-heading">Baseline Maintenance</html:h2>
  </label>
  <description data-l10n-id="lacuna-maintenance-desc">
    Default protections come from Lacuna baseline preferences. You can clean legacy overrides or reset all Lacuna-managed settings back to defaults.
  </description>
  <hbox align="center" class="lacuna-maintenance-actions">
    <button id="lacuna-sync-baseline-btn"
            data-l10n-id="lacuna-sync-baseline-btn"
            label="Sync / Clean Legacy Overrides"/>
    <button id="lacuna-reset-all-btn"
            data-l10n-id="lacuna-reset-all-btn"
            label="Reset All Lacuna Settings"/>
  </hbox>
  <description id="lacuna-maintenance-status" class="lacuna-status" hidden="true"/>
</groupbox>

"""

XHTML_FOOTER = """\

</html:template>
"""


def _hbox_attrs(entry) -> str:
    attrs = []
    depth = entry.get("depth", 0)
    if depth == 1:
        attrs.append('class="lacuna-indent"')
    elif depth >= 2:
        attrs.append('class="lacuna-indent lacuna-indent-2"')
    if entry.get("parent"):
        escaped_parent = html.escape(entry["parent"], quote=True)
        attrs.append(f'data-lacuna-parent="{escaped_parent}"')
    return (" " + " ".join(attrs)) if attrs else ""


def render_bool_row(entry) -> str:
    pref = entry["name"]
    slug = pref_to_slug(pref)
    cb_id = f"lacuna-{slug}-checkbox"
    tooltip = html.escape(
        pref_to_tooltip(pref, entry["default_value"], entry.get("description", "")),
        quote=True,
    )
    l10n_id = f"lacuna-{slug}-checkbox"
    hbox_extra = _hbox_attrs(entry)

    lines = [
        f'  <hbox{hbox_extra}>',
        f'    <checkbox id="{cb_id}"',
        f'              data-l10n-id="{l10n_id}"',
        f'              preference="{pref}"',
        f'              flex="1"',
        f'              tooltiptext="{tooltip}"/>',
        f'  </hbox>',
    ]
    return "\n".join(lines)


def render_string_row(entry) -> str:
    pref = entry["name"]
    slug = pref_to_slug(pref)
    input_id = f"lacuna-{slug}-input"
    label = html.escape(pref_to_label(pref), quote=True)
    tooltip = html.escape(
        pref_to_tooltip(pref, entry["default_value"], entry.get("description", "")),
        quote=True,
    )
    l10n_id = f"lacuna-{slug}-input"
    hbox_extra = _hbox_attrs(entry)
    align_attr = f' align="center"{hbox_extra}'

    lines = [
        f'  <hbox{align_attr}>',
        f'    <label data-l10n-id="{l10n_id}-label">{label}</label>',
        f'    <html:input type="text"',
        f'                id="{input_id}"',
        f'                preference="{pref}"',
        f'                tooltiptext="{tooltip}"',
        f'                flex="1"/>',
        f'  </hbox>',
    ]
    return "\n".join(lines)


def render_section(section_key, section_info) -> str:
    group_id = f"lacuna-{section_key}-group"
    heading_l10n = f"lacuna-{section_key}-heading"
    heading_text = html.escape(section_info["label"], quote=True)

    rows = []
    for entry in section_info["prefs"]:
        if entry["is_bool"]:
            rows.append(render_bool_row(entry))
        else:
            rows.append(render_string_row(entry))

    rows_str = "\n\n".join(rows)

    return (
        f'<groupbox id="{group_id}" data-category="paneLacuna"\n'
        f'          class="indent" hidden="true">\n'
        f'  <label class="search-header">\n'
        f'    <html:h2 data-l10n-id="{heading_l10n}">{heading_text}</html:h2>\n'
        f'  </label>\n'
        f'  <vbox class="indent">\n\n'
        f'{rows_str}\n\n'
        f'  </vbox>\n'
        f'</groupbox>'
    )


def generate_xhtml(groups, timestamp) -> str:
    parts = [XHTML_HEADER.format(timestamp=timestamp)]
    for section_key, section_info in groups.items():
        parts.append(render_section(section_key, section_info))
        parts.append("")
    parts.append(XHTML_FOOTER)
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Generate lacuna-l10n.ftl
# ---------------------------------------------------------------------------
def generate_ftl(groups, timestamp) -> str:
    lines = [
        f"# Auto-generated by scripts/generate_pane.py — {timestamp}",
        "# DO NOT EDIT MANUALLY.",
        "",
        "pane-lacuna-title = Lacuna Setting",
        "lacuna-header = Lacuna Setting",
        "",
        "category-lacuna =",
        "    .tooltiptext = Lacuna Privacy & Security Settings",
        "",
        "lacuna-maintenance-heading = Baseline Maintenance",
        "lacuna-maintenance-desc = Default protections update automatically via Lacuna baseline preferences while preserving your custom switches.",
        "lacuna-sync-baseline-btn =",
        "    .label = Sync / Clean Legacy Overrides",
        "    .tooltiptext = Clear redundant user overrides matching Lacuna defaults and legacy removed prefs while keeping explicit customizations.",
        "lacuna-reset-all-btn =",
        "    .label = Reset All Lacuna Settings",
        "    .tooltiptext = Reset all Lacuna-managed settings back to factory defaults.",
        "lacuna-sync-baseline-done = Cleared { $count } redundant/legacy preference override(s) while keeping your custom settings.",
        "lacuna-reset-all-done = Reset { $count } Lacuna-managed preference override(s) back to defaults.",
        "lacuna-reset-confirm-title = Reset All Lacuna Settings",
        "lacuna-reset-confirm-msg = Reset all Lacuna-managed privacy, telemetry, AI, and Firefox Accounts settings back to Lacuna defaults? Any custom Lacuna toggles will be cleared.",
        "",
    ]

    for section_key, section_info in groups.items():
        heading_l10n = f"lacuna-{section_key}-heading"
        lines.append(f"{heading_l10n} = {section_info['label']}")
        lines.append("")

        for entry in section_info["prefs"]:
            pref = entry["name"]
            slug = pref_to_slug(pref)
            label = pref_to_label(pref)
            tooltip = pref_to_tooltip(pref, entry["default_value"], entry.get("description", ""))

            if entry["is_bool"]:
                l10n_id = f"lacuna-{slug}-checkbox"
                lines.append(f"{l10n_id} =")
                lines.append(f"    .label = {label}")
                lines.append(f"    .tooltiptext = {tooltip}")
            else:
                l10n_id = f"lacuna-{slug}-input"
                lines.append(f"{l10n_id}-label = {label}")
                lines.append(f"{l10n_id} =")
                lines.append(f"    .placeholder = {pref}")
                lines.append(f"    .tooltiptext = {tooltip}")
            lines.append("")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Generate lacuna.js (prefs + hierarchy indicators + cross-module UI linkage)
# ---------------------------------------------------------------------------
def generate_js(groups, timestamp) -> str:
    all_bool_prefs = []
    all_string_prefs = []
    parent_children = OrderedDict()

    for section_info in groups.values():
        for entry in section_info["prefs"]:
            if entry["is_bool"]:
                all_bool_prefs.append(entry["name"])
            else:
                all_string_prefs.append(entry["name"])
            if entry.get("parent"):
                parent_children.setdefault(entry["parent"], []).append(entry["name"])

    pref_declarations = []
    for p in all_bool_prefs:
        pref_declarations.append(f'  {{ id: "{p}", type: "bool" }},')
    for p in all_string_prefs:
        pref_declarations.append(f'  {{ id: "{p}", type: "string" }},')

    pref_decl_str = "\n".join(pref_declarations)
    parent_children_json = json.dumps(parent_children, indent=2)

    return f"""\
/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this file,
 * You can obtain one at http://mozilla.org/MPL/2.0/. */
//
// Auto-generated by scripts/generate_pane.py — {timestamp}

/* import-globals-from preferences.js */

const lacunaLazy = {{}};
ChromeUtils.defineESModuleGetters(lacunaLazy, {{
  LacunaPrefsMigration: "resource:///modules/LacunaPrefsMigration.sys.mjs",
}});

Preferences.addAll([
{pref_decl_str}
]);

const LACUNA_PARENT_CHILDREN = {parent_children_json};

// All 7 FxAccounts / Sync URL overrides cleared in 134-identity-prefs.json
const LACUNA_FXA_URL_PREFS = [
  "identity.fxaccounts.auth.uri",
  "identity.fxaccounts.remote.root",
  "identity.fxaccounts.remote.profile.uri",
  "identity.fxaccounts.remote.oauth.uri",
  "identity.fxaccounts.remote.pairing.uri",
  "identity.sync.tokenserver.uri",
  "identity.fxaccounts.autoconfig.uri",
];

var gLacunaPane = {{
  _pane: null,
  _syncing: false,
  _confirmingReset: false,
  _cleanups: [],

  _setPref(prefId, value) {{
    let pref = Preferences.get(prefId);
    if (pref) {{
      if (pref.value !== value) {{
        pref.value = value;
      }}
    }} else if (typeof value === "boolean") {{
      Services.prefs.setBoolPref(prefId, value);
    }} else if (typeof value === "string") {{
      Services.prefs.setStringPref(prefId, value);
    }}
  }},

  _applyFxAccountsEndpoints(protectedOn) {{
    if (protectedOn) {{
      Services.prefs.setBoolPref("identity.fxaccounts.pairing.enabled", false);
    }} else {{
      Services.prefs.clearUserPref("identity.fxaccounts.pairing.enabled");
    }}
    for (let prefName of LACUNA_FXA_URL_PREFS) {{
      Services.prefs.clearUserPref(prefName);
    }}
  }},

  _refreshCategoryVisibility() {{
    let fxaEnabled = Services.prefs.getBoolPref(
      "identity.fxaccounts.enabled",
      false
    );
    let hideSync =
      Services.prefs.getBoolPref("patch.ui.preferences.sync.hide", true) &&
      !fxaEnabled;
    let categorySync = document.getElementById("category-sync");
    if (categorySync) {{
      let redesignEnabled = Services.prefs.getBoolPref(
        "browser.settings-redesign.enabled",
        false
      );
      if (hideSync) {{
        categorySync.hidden = true;
      }} else if (redesignEnabled) {{
        categorySync.setAttribute("data-l10n-id", "pane-account-sync-title2");
        categorySync.iconSrc = "chrome://browser/skin/fxa/avatar-empty.svg";
        categorySync.hidden = false;
      }} else {{
        categorySync.hidden = false;
        if (
          fxaEnabled &&
          typeof gCategoryInits !== "undefined" &&
          !gCategoryInits.has("paneSync") &&
          typeof gSyncPane !== "undefined" &&
          typeof register_module === "function"
        ) {{
          register_module("paneSync", gSyncPane);
        }}
      }}
    }}

    let hideAi =
      Services.prefs.getBoolPref("patch.ui.preferences.ai.hide", true) &&
      Services.prefs.getStringPref("browser.ai.control.default", "") ===
        "blocked";
    let categoryAi = document.getElementById("category-ai-features");
    if (categoryAi) {{
      categoryAi.hidden = hideAi;
    }}

    let hidePasswords =
      Services.prefs.getBoolPref("patch.ui.preferences.passwords.hide", true) &&
      !Services.prefs.getBoolPref("signon.rememberSignons", true) &&
      !Services.prefs.getBoolPref("signon.autofillForms", true) &&
      !Services.prefs.getBoolPref(
        "extensions.formautofill.creditCards.enabled",
        true
      ) &&
      !Services.prefs.getBoolPref(
        "extensions.formautofill.addresses.enabled",
        true
      );
    let categoryPasswords = document.getElementById(
      "category-passwords-autofill"
    );
    if (categoryPasswords) {{
      categoryPasswords.hidden = hidePasswords;
    }}
  }},

  _refreshParentIndicators() {{
    for (let parentPref of Object.keys(LACUNA_PARENT_CHILDREN)) {{
      let parentObj = Preferences.get(parentPref);
      let parentBlocking = parentObj ? Boolean(parentObj.value) : false;
      let rows = document.querySelectorAll(
        `[data-lacuna-parent="${{parentPref}}"]`
      );
      for (let row of rows) {{
        if (parentBlocking) {{
          row.setAttribute("data-lacuna-locked-by-parent", "true");
        }} else {{
          row.removeAttribute("data-lacuna-locked-by-parent");
        }}
      }}
    }}
  }},

  _onPrefChange(prefId, handler) {{
    let pref = Preferences.get(prefId);
    if (!pref) {{
      return;
    }}
    pref.on("change", handler);
    this._cleanups.push(() => pref.off("change", handler));
  }},

  _bindLinkage() {{
    this._onPrefChange("patch.services.fxaccounts.enabled", () => {{
      if (this._syncing) {{
        return;
      }}
      this._syncing = true;
      try {{
        let protectedOn = Boolean(
          Preferences.get("patch.services.fxaccounts.enabled")?.value
        );
        this._setPref("identity.fxaccounts.enabled", !protectedOn);
        this._applyFxAccountsEndpoints(protectedOn);
        // One-way sync: feature state updates category visibility, never reverse.
        this._setPref("patch.ui.preferences.sync.hide", protectedOn);
        this._refreshCategoryVisibility();
        this._refreshParentIndicators();
      }} finally {{
        this._syncing = false;
      }}
    }});

    this._onPrefChange("identity.fxaccounts.enabled", () => {{
      if (this._syncing) {{
        return;
      }}
      this._syncing = true;
      try {{
        let fxaEnabled = Boolean(
          Preferences.get("identity.fxaccounts.enabled")?.value
        );
        let protectedOn = !fxaEnabled;
        this._setPref("patch.services.fxaccounts.enabled", protectedOn);
        this._applyFxAccountsEndpoints(protectedOn);
        this._setPref("patch.ui.preferences.sync.hide", protectedOn);
        this._refreshCategoryVisibility();
        this._refreshParentIndicators();
      }} finally {{
        this._syncing = false;
      }}
    }});

    this._onPrefChange("patch.browser.genai-hardening.enabled", () => {{
      if (this._syncing) {{
        return;
      }}
      this._syncing = true;
      try {{
        let protectedOn = Boolean(
          Preferences.get("patch.browser.genai-hardening.enabled")?.value
        );
        // One-way sync: toggling browser AI hardening updates visibility only.
        this._setPref("patch.ui.preferences.ai.hide", protectedOn);
        this._refreshCategoryVisibility();
      }} finally {{
        this._syncing = false;
      }}
    }});

    for (let visPref of [
      "patch.ui.preferences.sync.hide",
      "patch.ui.preferences.ai.hide",
      "patch.ui.preferences.passwords.hide",
    ]) {{
      this._onPrefChange(visPref, () => {{
        this._refreshCategoryVisibility();
      }});
    }}

    for (let parentPref of Object.keys(LACUNA_PARENT_CHILDREN)) {{
      this._onPrefChange(parentPref, () => {{
        this._refreshParentIndicators();
      }});
    }}

    window.addEventListener(
      "unload",
      () => {{
        for (let cleanup of this._cleanups) {{
          cleanup();
        }}
        this._cleanups = [];
      }},
      {{ once: true }}
    );
  }},

  _setMaintenanceStatus(l10nId, l10nArgs, fallbackText) {{
    let statusEl = document.getElementById("lacuna-maintenance-status");
    if (!statusEl) {{
      return;
    }}
    statusEl.hidden = false;
    if (document.l10n && typeof document.l10n.setAttributes === "function") {{
      document.l10n.setAttributes(statusEl, l10nId, l10nArgs);
    }} else {{
      statusEl.textContent = fallbackText;
    }}
  }},

  async _onSyncBaseline() {{
    if (this._syncing) {{
      return;
    }}
    this._syncing = true;
    let totalCleared = 0;
    try {{
      let res = lacunaLazy.LacunaPrefsMigration.cleanRedundantAndLegacyPrefs();
      totalCleared = res ? res.totalCleared : 0;
      Preferences.queueUpdateOfAllElements();
      this._refreshCategoryVisibility();
      this._refreshParentIndicators();
    }} finally {{
      this._syncing = false;
    }}
    this._setMaintenanceStatus(
      "lacuna-sync-baseline-done",
      {{ count: totalCleared }},
      `Cleared ${{totalCleared}} redundant/legacy preference override(s).`
    );
  }},

  async _onResetAllDefaults() {{
    if (this._syncing || this._confirmingReset) {{
      return;
    }}
    this._confirmingReset = true;
    try {{
      let title = "Reset All Lacuna Settings";
      let msg =
        "Reset all Lacuna-managed privacy, telemetry, AI, and Firefox Accounts settings back to Lacuna defaults?";
      if (document.l10n && typeof document.l10n.formatValues === "function") {{
        try {{
          let [t, m] = await document.l10n.formatValues([
            "lacuna-reset-confirm-title",
            "lacuna-reset-confirm-msg",
          ]);
          if (t) title = t;
          if (m) msg = m;
        }} catch (ex) {{}}
      }}
      if (!Services.prompt.confirm(window, title, msg)) {{
        return;
      }}

      this._syncing = true;
      let cleared = 0;
      try {{
        cleared = lacunaLazy.LacunaPrefsMigration.resetAllLacunaDefaults();
        Preferences.queueUpdateOfAllElements();
        this._refreshCategoryVisibility();
        this._refreshParentIndicators();
      }} finally {{
        this._syncing = false;
      }}
      this._setMaintenanceStatus(
        "lacuna-reset-all-done",
        {{ count: cleared }},
        `Reset ${{cleared}} Lacuna-managed preference override(s) back to defaults.`
      );
    }} finally {{
      this._confirmingReset = false;
    }}
  }},

  _bindMaintenanceButtons() {{
    let syncBtn = document.getElementById("lacuna-sync-baseline-btn");
    if (syncBtn) {{
      let onSync = () => this._onSyncBaseline();
      syncBtn.addEventListener("command", onSync);
      this._cleanups.push(() => syncBtn.removeEventListener("command", onSync));
    }}
    let resetBtn = document.getElementById("lacuna-reset-all-btn");
    if (resetBtn) {{
      let onReset = () => this._onResetAllDefaults();
      resetBtn.addEventListener("command", onReset);
      this._cleanups.push(() => resetBtn.removeEventListener("command", onReset));
    }}
  }},

  init() {{
    // Hydrate <html:template id="template-paneLacuna"> even when ESR 153
    // Settings Redesign (srdSectionPrefs.all) skips template hydration in preferences.js.
    let template = document.getElementById("template-paneLacuna");
    if (template) {{
      template.replaceWith(template.content);
      Preferences.queueUpdateOfAllElements();
    }}
    this._bindLinkage();
    this._bindMaintenanceButtons();
    this._refreshParentIndicators();
  }},
}};
"""


# ---------------------------------------------------------------------------
# Generate lacuna.css
# ---------------------------------------------------------------------------
def generate_css(timestamp) -> str:
    return f"""\
/* Auto-generated by scripts/generate_pane.py — {timestamp} */
/* DO NOT EDIT MANUALLY. */

/* Lacuna pref-pane styles */

.lacuna-section-heading {{
  font-weight: bold;
  margin-block-start: 8px;
}}

.lacuna-maintenance-actions {{
  gap: 8px;
  margin-block: 6px;
}}

.lacuna-status {{
  margin-block-start: 4px;
  color: var(--text-color-deemphasized, GrayText);
}}

/* Indent hierarchical child controls */
.lacuna-indent {{
  margin-inline-start: 24px;
}}

.lacuna-indent-2 {{
  margin-inline-start: 48px;
}}

/* Subtle visual hint when an upper parent switch still keeps protection active */
[data-lacuna-locked-by-parent="true"] {{
  opacity: 0.72;
}}

/* Warning/info labels */
.lacuna-warning {{
  display: inline;
  font-size: 0.8em;
  color: var(--text-color-deemphasized, GrayText);
}}

/* Icon for sidebar category */
#category-lacuna > .category-icon {{
  list-style-image: url("chrome://browser/skin/preferences/category-lacuna.svg");
}}
"""


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[generate_pane] Scanning *prefs.json in {REPO_ROOT}")

    entries = parse_prefs()
    groups = group_by_section(entries)

    print(f"[generate_pane] Found {len(entries)} UI controls across {len(groups)} sections:")
    for key, info in groups.items():
        print(f"  [{key}] {info['label']} — {len(info['prefs'])} controls")

    outputs = {
        "lacuna.inc.xhtml":  generate_xhtml(groups, timestamp),
        "lacuna-l10n.ftl":   generate_ftl(groups, timestamp),
        "lacuna.js":         generate_js(groups, timestamp),
        "lacuna.css":        generate_css(timestamp),
    }

    for filename, content in outputs.items():
        out_path = os.path.join(OUTPUT_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(content)
        print(f"[generate_pane] Wrote  {out_path}")


if __name__ == "__main__":
    main()
