---
number: 115
directory: hal
module: device
status: prefs_only
last_updated: 2026-10-15T15:57:59+08:00
---

# 115-hal-device

## Conclusion

- Patch: none
- Prefs: 115-device-prefs.json
- Device sensor/API prefs (battery, vibration, gamepad). No source patch needed; native prefs disable sensor access.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／實際3-key artifact：**JSON只有device.sensors.enabled、device.sensors.motion.enabled、device.sensors.orientation.enabled三個bool false，與template321–323單一同值／type一致。Native `modules/libpref/init/StaticPrefList.yaml:2572,2583,2588` 的三個defaults其實為true、mirror always；project false是覆寫，不是已與原生預設同值或未部署就有保護。
- **reader／registration：**`dom/webidl/DeviceMotionEvent.webidl:24`、`DeviceOrientationEvent.webidl:6` 有sub-pref及master Func gate，`dom/base/nsGlobalWindowInner.cpp:3630` 讀master；`dom/system/nsDeviceSensors.cpp:148–155` 在RegisterSensorObserver之前先檢查IsSensorAllowedByPref，約495–524的master false及motion／orientation false拒絕新registration。fixed140同reader形狀，未見此3-key移除或新ungated registration。這支持requested overrides在startup／新exposure前已載入時的native sufficiency，不當作當前profile值已觀測。
- **原examples／scope：**battery／gamepad原有控制在110-dom的dom.battery.enabled／dom.gamepad.enabled；vibration另由Navigator.webidl:145–148的dom.vibrator.enabled gate，Native YAML:5583–5586 default已false，不是本3-key JSON。保留原Goal／本文，僅澄清既有owner與三值，不加／刪key或把所有device API、OS硬體／權限都算本native gate關閉。
- **activation／結論：**Notify約296–343 dispatch不重查prefs，不保證hot-toggle撤銷已存在listeners；保留此未驗收界線，不另造dynamic policy要求或修source。保留prefs_only及f78d原本文，只追加註解／last_updated；原無patch_created／security_audit不新增。未改source／prefs／policy、未build或runtime test；實際profile部署、既有listeners與hardware events未知，global template整合仍由其原todo追蹤，不在此冒充product runtime PASS。
