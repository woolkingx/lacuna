---
number: 100
directory: custom
module: privacy-etp
status: prefs_only
last_updated: 2026-12-03T20:22:00+08:00
patch_created: 2026-01-18
---

# 100-custom-privacy-etp

## Conclusion

- Patch: none
- Prefs: 100-privacy-etp-prefs.json
- Enhanced Tracking Protection and privacy prefs. Includes GPC header (`privacy.globalprivacycontrol.enabled`) and content script resource isolation. Sourced from Betterfox Securefox.js.

## Changelog

### 2026-12-02 - 決策確認 ETP Standard、恢復 GPC=true 並對齊 rationale（結案為 prefs_only）

- **Owner 決策：** 確認維持 ETP Standard（`privacy.trackingprotection.enabled = true`、`privacy.trackingprotection.pbmode.enabled = true`）以避免部分網站相容性問題並搭配 `containTAB`；修正 `7eb7dbf2ddf` 誤翻的 `privacy.globalprivacycontrol.enabled`，恢復為原決策 `true`；將 `100-privacy-etp-prefs.json` 的過時 `rationale` 對齊為 2026-04-16 的 ETP Standard + bundled blocklist + containTAB 設計（原檔備份於 `.trash/100-privacy-etp-esr153-20261202/`）。
- **狀態與待驗：** 結案轉為 `prefs_only`（`Patch: none`）；尚待批次生成 `prefs-template.js`、build 與實際網站／GPC header 驗證。

### 2026-04-16 - Enable ETP Standard to pair with containTAB defaultContainer

- `privacy.trackingprotection.enabled = true` (ETP Standard)
- `privacy.trackingprotection.pbmode.enabled = true`
- Rationale: containTAB defaultContainer opens a fresh container per tab with an empty cookie store. An empty store is itself a fingerprint ("too clean"). ETP Standard is the most natural mitigation — no patching or cookie simulation required.
- Note: Lacuna blocks Mozilla remote settings, so the ETP blocklist cannot update. However, the bundled blocklist remains effective and enabling ETP still provides value.

### 2026-03-08 - Port Betterfox Securefox.js privacy prefs

- `privacy.globalprivacycontrol.enabled = true` (GPC header)
- `privacy.antitracking.isolateContentScriptResources = true`

### 2026-05-24 - YAML schema convergence

- Rename non-canonical field `prefs_created` → `patch_created` (semantically identical; `patch_created` is the schema-defined name even when the artifact is a prefs file)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**本項最後 140 基準含 `36f4ca7fa54` 的 ETP 決策與 `9c9bc63a0c4` 的 schema 調整，不以較早三月版覆蓋。15 項 JSON 設定與 generated template 名稱／型別／值一致；固定三人及 parent 未發現這些 pref 在 153 消失，UI reader 搬移不等於新退化。
- **實際決策缺口：**原紀錄保留 `privacy.globalprivacycontrol.enabled=true`，但 JSON／template 是 false；`7eb7dbf2ddf` 在 patch.* 語義調整中改動此 native pref，沒有相應 GPC 決策記錄。JSON 的 blocklist 無用說法與 todo 的 bundled blocklist 有效說法也不一致，兩者均非本輪已驗證事實。
- **界限／UNKNOWN：**不自行選擇 GPC true／false；primary、pbmode 與 functionality 是獨立條件，不能從單一值宣稱實際 header。兩個 ETP flags 為 true 也不等於已驗收完整 Standard；package／profile delivery、blocklist 效果、runtime／network 仍 UNKNOWN，本輪未 build／runtime test。
- **狀態結論：**`prefs_only` → `audit_pending`，表示 GPC 決策及描述衝突尚未閉合；保留原 goal／rules／本文與當前 JSON 值，不擴大為其他功能 audit。待 owner 釐清此局部決策；整輪非 audit 檢查繼續，不以此待決策阻擋其他項。

### 2026-12-03 - ESR 153.8 ETP / Anti-Fraud / Cookie Partitioning 待辦

- **Observed 153.8 新增 prefs（待評估是否納管或保留原生預設）：**
  - `privacy.trackingprotection.antifraud.annotate_channels`（`true`）
  - `privacy.trackingprotection.antifraud.skip.pbmode.enabled`（`true`）
  - `privacy.reducePageProtection.infobar.enabled.pbmode`（`true`，FF152 隱私視窗單頁關閉追蹤保護）
  - `services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled`（`true`）
  - `extensions.webcompat.enable_interventions`、`extensions.webcompat.enable_shims`（`true`）
- **外部已知議題對照：**
  - **Compression Dictionaries（Bug 2050313 / CVE-2026-109769）：**`network.http.dictionaries.enable` 已為 `false`，已阻斷跨站分割繞過風險。
  - **Cookie 例外與 Partitioning 缺陷（Bugzilla 1767271）：**Arkenfox 記錄 FF153 及以下版本設定網站 Cookie 例外時會連帶停用該站點狀態分割（FF154 才修正）；屬 ESR 153 上游既有行為限制，後續需於使用說明註記。
- **Resolved：**依 owner 決策「反詐不能放掉隱私」於 `100-privacy-etp-prefs.json` 關閉 `privacy.trackingprotection.antifraud.{annotate_channels,skip.enabled,skip.pbmode.enabled}`、`privacy.trackingprotection.harmfuladdon.enabled`、`services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled` 與 `privacy.reducePageProtection.infobar.enabled.pbmode = false`；且確認 `privacy.globalprivacycontrol.enabled` 在 JSON／template 皆為 `true`，維持 `prefs_only`。
