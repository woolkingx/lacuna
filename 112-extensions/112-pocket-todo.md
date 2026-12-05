---
number: 112
directory: extensions
module: pocket
status: prefs_only
last_updated: 2026-10-15T15:49:25+08:00
---

# 112-extensions-pocket

## Conclusion

- Patch: none
- Prefs: 112-pocket-prefs.json
- Pocket integration disabled via `extensions.pocket.enabled = false`. No source patch needed; native pref fully disables the feature.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / three values:** JSON's `extensions.pocket.enabled=false`, `extensions.pocket.api=""`, and `extensions.pocket.site=""` match template lines 279–281 in single identical value/type with no edits. `fixed140` had the `browser/components/pocket` production tree, `moz.build` entry, and readers (`Pocket.sys.mjs:13` reads `site`, `pktApi.sys.mjs:91` reads `site` / `286` reads `api`, plus an `enabled` reader); it is not the case that both versions lacked the component.
- **ESR 153 source status:** HEAD lacks that component tree, and `browser/components/moz.build` does not list Pocket; searching `browser`/`toolkit`/`modules` finds none of the legacy full keys, `MOZ_POCKET`, or old module registrations. Both build owner and CustomizableUI source match HEAD, and `browser/components/customizableui/CustomizableUI.sys.mjs:835–842` clears the old `save-to-pocket-button` placement. The original native-pref mechanism is a historical description and cannot be said to still have live readers for the three values in 153; however, the disabled legacy integration itself is no longer in this source rather than remaining active and uncontrolled, so dead keys alone do not mean the disablement goal is incomplete.
- **Independent boundary:** NewTab's `TopStoriesFeed`/`DiscoveryStreamFeed` still contain Pocket/Stories/SPoCS references and endpoints, so component removal must not be documented as blocking all Pocket-branded network traffic. The handbook `modules-index` already has the `102-newtab` owner listing remote TopSites/Pocket/snippets, whereas these three keys correspond to the `112` legacy integration; this does not replace/merge that goal, alter the NewTab owner status, or perform acceptance on its behalf.
- **Conclusion / UNKNOWN:** Preserved `prefs_only` as the record of the existing three-value configuration; absence of the legacy integration at the source layer requires no new patch, and no unilateral retire/deletion/reclassification was made. Kept the original `f78d` body, appending only notes and `last_updated`; no `patch_created` or `security_audit` existed originally so none were added. No source/pref/policy edits, builds, or runtime tests were performed; actual packaging/profile behavior and network outcomes of any independent recommendation paths remain unverified.
