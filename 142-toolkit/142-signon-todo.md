---
number: 142
directory: toolkit
module: signon
status: prefs_only
last_updated: 2026-10-15T17:49:58+08:00
security_audit: 2026-01-03
---

# 142-toolkit-signon

## Conclusion

- Patch: none
- Prefs: 142-signon-prefs.json
- Password manager (signon) has no autonomous network activity. Audit confirmed no patch needed. Prefs disable autofill and import prompts.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / all five values:** JSON / template match: rememberSignons=false, autofillForms=false, generation.enabled=false, management.page.breach-alerts.enabled=false, firefoxRelay.feature="", all under signon.*. all.js:2980–2992 and firefox.js:2790–2791 have corresponding native true / Relay available defaults, not to be conflated as natively disabled; live readers like LoginHelper.sys.mjs:434+ and LoginManagerChild autofill / Parent generation gates remain, related sources read directly match HEAD, and all values are retained rather than verifying only one key.
- **Original import-prompts Goal has an indirect mechanism:** Native showAutoCompleteImport="import" / suggestImportCount=3 and LoginManagerParent fetching import state do not mean prompts will appear. LoginAutoComplete.sys.mjs:271–278 isFooterEnabled returns false early because LoginHelper.enabled=false (rememberSignons false); lines 332–371 wrap all footer / import rows inside that gate. Therefore, the original import prompt suppression goal has a counterpart, without downgrading or adding a new pref for lacking a standalone import key, and without narrowing the Goal to autofill control alone; explicit manual import itself is not newly blocked here.
- **Breach / Relay / network boundary:** BrowserGlue.sys.mjs:1391–1404 and AboutLoginsParent.sys.mjs:28/603/824 restrict breach RS hookup / data paths on false. LoginHelper.sys.mjs:1850–1935 OptInFeature selects the disabled implementation for empty/default; actual toolkit/components/satchel/integrations/FirefoxRelay.sys.mjs:1138+ profile path additionally requires enabled and session. Other UI site-change-password / manual usage or Sync belong to different entries/owners, so full absence of network across all helpers/SDKs is not claimed; local vault / OS API / Glean recording are not evidence of transmission, and no global password/endpoint policy is added.
- **Dynamic and historical limits:** fixed140 same-named controls remain; LoginHelper's FxA logout clearing Relay user pref behavior also already existed, so it is not a new 153 leak, nor can these default defense values be described as permanently locked. No autonomous startup request bypass was proven for this entry under the five configured values, so it is not downgraded wholesale due to other pending owners or manual capabilities; warm logout / OS network / actual profile and UI were not comprehensively tested, so unknown is not treated as a full-context PASS.
- **Status / preservation:** Bounded check by fixed trio and parent retains prefs_only; original Goal / full f78d body / security_audit:2026-01-03 remain unchanged, only updating last_updated and appending this section. Did not modify source / JSON / template / patch / sibling, and ran no build or runtime tests; this static inspection round must not be misrepresented as a new security audit or system-wide no-network acceptance.
