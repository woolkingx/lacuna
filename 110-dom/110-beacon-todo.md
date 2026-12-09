---
number: 110
directory: dom
module: beacon
status: superseded
last_updated: 2026-12-08T22:20:00+08:00
---

# 110-dom-beacon

## Conclusion

- Patch: none (L1 native pref layer paired with L2 C++ failsafe `110-dom/110-dom-sendbeacon.patch`)
- Prefs: 110-beacon-prefs.json (`beacon.enabled = false`)
- Two-tier defense-in-depth contract (`OPT-12`): Layer 1 (`beacon.enabled = false` in `110-beacon-prefs.json`) hides `navigator.sendBeacon` at the WebIDL binding (`dom/webidl/Navigator.webidl`); Layer 2 (`patch.dom.sendbeacon.enabled = true` in `110-dom/110-dom-sendbeacon.patch`) serves as C++ failsafe returning mock `true` without network I/O in `Navigator::SendBeaconInternal()` if a user re-enables `beacon.enabled` for site compatibility or an internal caller enters `SendBeaconInternal()`.

## Changelog

### 2026-05-24 - Update cross-reference

- Updated path reference: `144-dom/144-dom-sendbeacon` → `110-dom/110-dom-sendbeacon` (collision cleanup; see handbook topology Numbering Debt)

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Routing:** Preserved the latest May 24 cross-reference body from `cd420ffebba`; `110-dom/110-dom-sendbeacon-todo.md` and its patch/prefs actually exist, with no dangling owner link. This row represents an archival `superseded` relationship and does not prove that the active owner has applied or accepted the C++ implementation; therefore, keep `superseded` and do not duplicate active work back into the old row.
- **Retained Pref Qualification:** This row's own `110-beacon-prefs.json` retains `beacon.enabled=false`, matching the single identical value at template line 202. In ESR 153, `Pref=beacon.enabled` at `dom/webidl/Navigator.webidl:289` still controls `sendBeacon` binding exposure; `true` in `modules/libpref/init/StaticPrefList.yaml:998+` is only the upstream default (`mirror: always`), not the project effective value. This native key is not a dead pref; it is a separate control from the active custom `patch.dom.sendbeacon.enabled=true`, and must not be deleted or flipped due to mistaking it for redundancy.
- **Boundaries / UNKNOWN:** Setting API exposure to `false` is not equivalent to a C++ guard that keeps the JS caller working while mocking success; `superseded` does not mean the active patch is complete, nor does it prove zero traffic from other APIs or site fallbacks. Only this section and `last_updated` were appended, with the original body/Changelog/status preserved; no `patch_created`/`security_audit` dates existed originally, so none are added. No source/pref/policy files were modified and no build/runtime tests were run; the active implementation and profile/package/existing-realm behaviors must be verified separately under the owning row without re-enabling the API or drawing global network conclusions.
