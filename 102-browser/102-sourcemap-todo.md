---
number: 102
directory: browser
module: sourcemap
status: prefs_only
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-07
---

# 102-browser-sourcemap

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-sourcemap-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sourcemap-research-report.md)

- Patch: none
- Prefs: 102-sourcemap-prefs.json
- DevTools source map service auto-connects to remote servers to fetch source maps. Audit identified need for patch, but prefs disable automatic connection. Patch deferred.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews into [`2026-10-29-esr-153-102-browser-sourcemap-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sourcemap-research-report.md).
- Retained `prefs_only` and the existing `devtools.source-map.client-service.enabled=false` preference; no source patch is indicated.
- Bounded the result to automatic source-map service, debugger, and Style Editor paths.
- Preserved the direct `network-request.js` HTTP(S) capability as a separate leaf and UNKNOWN rather than claiming a global source-map/network prohibition.
- Retained UNKNOWNs for direct/manual consumers, ESR-140 source-path retrieval, effective pref delivery, runtime/build/package behavior, and actual HTTP activity.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** The sole boolean pref in JSON `devtools.source-map.client-service.enabled=false` matches the single identical value in the generated template. In 153, `devtools/client/framework/source-map-url-service.js` gates source population/watch/subscription dispatch with this pref; `loadSourceMap` in debugger `src/actions/sources/newSources.js` returns early when false (including Wasm at that entrypoint), and `StyleEditorUI` also checks the same pref before `getOriginalURLs`. 140 has corresponding gates, and no 153-only dead reader/automatic path bypass was found.
- **Status conclusion:** Fixed team and parent retained `prefs_only`; the original note deferring a patch in favor of the native pref is preserved, with no evidence that migration for this item is incomplete. Original f78d goal/rules/body and `security_audit` date are unchanged, with only today's notes appended and `last_updated` updated; no patches/prefs were added and no source was modified.
- **UNKNOWN / limitations:** `devtools/client/shared/source-map-loader/utils/network-request.js` itself can still perform HTTP(S) fetches when called directly—not all loaders are globally prohibited; fetch capability at a leaf does not prove an automatic bypass. Manual/other consumers and actual profile/delivery/runtime network behavior were not verified, no build/runtime tests were run, and no Wasm or manual-loading policy is added.
