---
number: 200
directory: ui
module: extensions
status: prefs_only
last_updated: 2026-12-03T20:41:00+08:00
---

# 200-ui-extensions

## Conclusion

- Patch: none
- Prefs: 200-ui-extensions-prefs.json
- Installs bundled containTAB under the canonical private ID `containtab@woolkingx.local` so Lacuna policy installs, local builds, and browser storage use the same extension identity.
- Force-installs privacy extensions via Enterprise Policy (`distribution/policies.json`). AMO-backed extensions still download from AMO on first launch when configured with `install_url`; bundled extensions live under `200-ui/distribution/extensions/`.
- Prefs set `extensions.autoDisableScopes = 0` and `extensions.enabledScopes = 15` to ensure policy extensions activate. Prefs also keep WebExtension storage and UUID on uninstall for same-ID reinstall recovery.

## Changelog

### 2026-12-03 - 對齊 ESR 153 部署腳本並結案為 prefs_only

- `scripts/apply_patches.py` 與 `scripts/generate_prefs.py` 已對齊 `firefox-esr-153.x`；`200-ui-extensions-prefs.json`（`extensions.autoDisableScopes: 0`、`enabledScopes: 15`、`keepStorageOnUninstall: true`、`keepUuidOnUninstall: true`）與 `200-ui/distribution/policies.json`（含 `containtab@woolkingx.local` 與 `AIControls`）已就位，結案為 `prefs_only`。
- 原檔備份於 `.trash/ui-pref-pane-esr153-20261203/`；實際套件安裝與 policy 生效留待統合與 build 後 live test 驗證。

### 2026-12-03 - 收斂 policies.json 為純離線預打包擴充（containTAB + uBlock0）

- 依 owner 決策，自 `200-ui/distribution/policies.json` 移除 `@testpilot-containers`（已由自製 `containtab@woolkingx.local` 取代）與 Bitwarden（`{446900e4-...}`）之 AMO `force_installed`／`install_url`。
- `uBlock0@raymondhill.net` 改為 `normal_installed`（與 `containtab@woolkingx.local` 一致，直接由 `distribution/extensions/*.xpi` 離線安裝，移除 AMO `install_url`）。

### 2026-03-13 - Initial creation

- Created distribution/policies.json with ExtensionSettings force_installed

### 2026-05-28 - Switch bundled containTAB to Lacuna dev identity

- Replaced the borrowed `containerise@kinte.sh` add-on identity with `containtab-dev@example.invalid`.
- `apply_patches.py` now copies bundled extension XPIs and prunes stale local XPIs from `distribution/extensions/`.

### 2026-06-13 - Pin containTAB bundled identity

- Replaced the Lacuna-only development ID `containtab-dev@example.invalid` with the canonical private ID `containtab@woolkingx.local`.
- Bundled containTAB XPI now matches the containTAB dev build identity, preventing rule storage namespace drift between local installs and Lacuna policy installs.
- Added browser-level `extensions.webextensions.keepStorageOnUninstall` and `extensions.webextensions.keepUuidOnUninstall` prefs so same-ID uninstall/reinstall keeps rule storage and extension UUID.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **已具備／完整新identity：**以最新7eace640149之June13 body為準，不回退f78舊ID。canonical containTAB policy key／XPI檔名／ZIP manifest gecko.id均為containtab@woolkingx.local；uBlock本地XPI亦匹配其ID。四pref 0／15／keepStorage=true／keepUuid=true皆與template有效最後值一致，有XPIDatabase／XPIProvider／Extension live readers。autoDisable native15、retention nativefalse；enabledScopes的SCOPE_ALL reader fallback不能冒稱native明文default。保留完整May28／Jun13歷史與same-ID recovery目標，不承諾cross-ID migration、所有DNR／permission資料都留存。
- **具體未完成／交付橋接：**apply_patches.py:98–105/135+將policy／bundle放source-root distribution；generate_prefs.py:167–186將XPI送既有bin/distribution/extensions，但不送policies.json；package.py只archive既有bin且repo routing仍140/140.9，非153。Native EnterprisePoliciesParent:694–696取XREAppDist/policies.json，nsXREDirProvider:476+是GRE dir/distribution；所查管線沒有source-root policy到runtime目錄的橋接。153精確staging resources亦未在場，但不是單憑未copy／未build而判失敗：完整force-install Goal缺實作交付鏈，不能縮成只ID／prefs parity，故改audit_pending。
- **Policy／network界線：**三個AMO force_installed install_url與containTAB normal_installed原樣保留；原明列AMO首啟下載，不改為新network ban。Policies:1658+對normal/noURL且無existingAddon會走Repository lookup，因此缺bundle時不能把URL-less當offline保證；這是條件能力，不是已觀察traffic，也不自行修改mode／URL／增policy。
- **簽署不是已證失敗：**Project xpinstall.signatures.required=false、兩configs明列空MOZ_REQUIRE_SIGNING及unsigned scopes app,system，不能拿native true當project現值。實際binary／signature acceptance／activation仍UNKNOWN，未用此單獨降級；pending主因是policy delivery／153 routing，不是宣稱unsigned不可用。
- **保全／狀態：**固定三人及parent依完整June13 Goal改audit_pending；原body全部保留，無新增patch_created／security_audit。只改status／last_updated並追加事實，未改XPI／policy／prefs／source／copy腳本，未下載、安裝、執行extension／build／runtime tests或清理任何stale XPI；後續仍需完整policy與bundle交付／授權驗收。
