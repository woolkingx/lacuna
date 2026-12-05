---
number: 142
directory: toolkit
module: datareporting
status: prefs_only
last_updated: 2026-10-15T17:35:34+08:00
---

# 142-toolkit-datareporting

## Conclusion

- Patch: none
- Prefs: 142-datareporting-prefs.json
- Data reporting prefs (health report, telemetry upload policy). Compile-time telemetry disable handled by 124-toolkit-telemetry-default and 124-toolkit-glean. These prefs provide runtime defense-in-depth.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／全部三個控制：**own JSON與template各一筆一致false：datareporting.policy.dataSubmissionEnabled、datareporting.healthreport.uploadEnabled、datareporting.usage.uploadEnabled。all.js:3724–3741在MOZ_DATA_REPORTING／desktop MOZ_SERVICES_HEALTHREPORT條件下為true；healthreport的StaticPrefList.yaml:2561原始宣告false是另一層，不能將conditional effective defaults混成所有build天生false或全為true。fixed140已有同名usage／healthreport角色，不是153新無效key。
- **JS requirement→reader：**toolkit/components/telemetry/app/TelemetryReportingPolicy.sys.mjs:424的getter及810的canUpload由policy false拒絕；TelemetrySend.sys.mjs:1586另查policy、1604–1628查official/unified/FHR等，864–878清除crash annotations是不同效果。healthreport=false不等於sendingEnabled的deletion special-case消失；UsageReporting.sys.mjs:39/53以usage false停usageReporting ping，49的usageDeletionRequest獨立enabled、154–163 falling-edge可submit。保留既有deletion行為，不在此新增例外政策或宣稱所有transport離線。
- **FOG／SDK範圍：**toolkit/components/glean/src/init/upload_pref.rs:81–96以healthreport upload與negative-port recording決定set_collection_enabled；negative telemetry.fog.test.localhost_port可保留recording，但viaduct_uploader.rs:46–51直接fake success，不能只因recording=true就誤報外網bypass。standalone crashreporter另讀profile/prefs.js且missing/readfail可true，依既有compile-off owner處理，不以這個template值假裝所有SDK／pre-profile context皆停；local records亦不等於transmission。
- **原Goal／compile分工：**runtime defense-in-depth確有以上三條有效reader，故保留有界prefs_only，不只因其他source owner pending就降級。原124 references與全文保留；現行對應142-toolkit-telemetry-default.patch（TelemetryPrefValue強制false）與142-toolkit-glean.patch（gkrust features加glean_disable_upload），不是將整SDK移除，也不在本列宣稱它們已applied／所有mode已驗收。三個runtime controls與原編譯層目標均不裁切，不更動值或代選新policy。
- **metadata／UNKNOWN：**保留f78d完整body／三個false，只更新last_updated並追加本段；原無patch_created／security_audit，不匯入旁列日期。未改source／prefs／patch／template／sibling，未build或runtime tests；實際profile／build／all SDK/network驗收UNKNOWN，不將有限source證據泛化成產品全停。
