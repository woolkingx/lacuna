---
number: 120
directory: layout
module: layout
status: prefs_only
last_updated: 2026-12-02T23:36:35+08:00
---

# 120-layout

## Conclusion

- Patch: none
- Prefs: 120-layout-prefs.json
- Layout engine prefs (`layout.spellcheckDefault = 0` disables automatic spellcheck while preserving manual spellcheck). Font/WebGL fingerprinting belong to `113-gfx`; container fingerprinting belongs to `190-container`.

## Changelog

### 2026-12-02 - 決策確認並釐清範圍邊界（結案為 prefs_only）

- **Owner 決策：** 確認 `120-layout` 僅負責 `120-layout/120-layout-prefs.json` 的 `layout.spellcheckDefault = 0`（ESR 153 `EditorBase.cpp` 仍正常生效，且保留手動開啟拼字）；原歷史摘要所列字型／圖形防指紋由 `113-gfx`（`font-echo`、`webgl`）與 `190-container` 各自負責，不於本模組重複加設定或 patch。原檔備份於 `.trash/120-layout-esr153-20261202/`。
- **狀態與待驗：** 結案轉為 `prefs_only`（`Patch: none`）；尚待批次生成 `prefs-template.js`、build 與 runtime 編輯器拼字行為驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／一個實際值：**120-layout-prefs.json只有layout.spellcheckDefault=int 0，與template332的單一0／type一致。`modules/libpref/init/StaticPrefList.yaml:11451–11454` native default=1、mirror always；`editor/libeditor/EditorBase.cpp:556–566` 先尊重user checkbox override，再在0時停automatic spellcheck。fixed140同reader邏輯，沒有因153而失去這個控制；不因scope缺口就改其既有值或新增CSS key。
- **DOM getter資格：**`dom/html/nsGenericHTMLElement.cpp:309–359` 故意不暴露raw pref0；explicit spellcheck attribute、editable／textarea等分支可回true，末尾level==2僅input-text default。不能把getter仍true當native0必然失效，也不能宣稱0使所有DOM getters false或使用者永不能manual spellcheck。
- **原Goal尚未閉合：**原f78d本文及handbook modules-index列的是CSS fingerprinting resistance／font rendering，不是只有拼字。資料內沒有對應CSS／RFP／font control，單一spellcheck reader／value parity不足以驗收原較廣Goal。113-font-echo／190-fingerprint等既有scope相關，但不能自行當作已完成替代或移交、retire本Goal；目前對應與驗收仍缺，不把Goal縮成spellcheck而keep completed-like verdict。故改audit_pending，保留所有原Goal／本文與值，後續需owner明確coverage／驗收依據，不在此決定新patch或font/CSS策略。
- **UNKNOWN／本次界線：**只改status／last_updated及追加本段，原無patch_created／security_audit不新增。未改source／JSON／template／policy、未build或runtime test；profile部署／manual override／CSS與font完整意圖均未驗收。本項不是宣稱新153 reader bug，也不因資料artifact正確而掩蓋Goal→evidence差距。
