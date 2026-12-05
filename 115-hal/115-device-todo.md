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

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / actual 3-key artifact:** The JSON contains only three boolean `false` prefs (`device.sensors.enabled`, `device.sensors.motion.enabled`, `device.sensors.orientation.enabled`), matching template lines 321–323 in single identical value/type. All three native defaults in `modules/libpref/init/StaticPrefList.yaml:2572,2583,2588` are actually `true` with `mirror: always`; the project `false` values are overrides, not already matching native defaults or providing protection before deployment.
- **Readers / registration:** `dom/webidl/DeviceMotionEvent.webidl:24` and `DeviceOrientationEvent.webidl:6` have sub-pref and master `Func` gates, with `dom/base/nsGlobalWindowInner.cpp:3630` reading the master pref; `dom/system/nsDeviceSensors.cpp:148–155` checks `IsSensorAllowedByPref` before `RegisterSensorObserver`, and lines ~495–524 reject new registrations when master is `false` or motion/orientation is `false`. `fixed140` had the same reader shape with no removal of these 3 keys or new ungated registrations observed. This supports native sufficiency when the requested overrides are loaded prior to startup/new exposure, without treating current profile values as already observed.
- **Original examples / scope:** Existing controls for battery/gamepad are `dom.battery.enabled`/`dom.gamepad.enabled` in `110-dom`; vibration is separately gated by `dom.vibrator.enabled` in `Navigator.webidl:145–148`, whose native YAML default (`5583–5586`) is already `false` and is not in this 3-key JSON. Preserved the original Goal/body, only clarifying existing owners and the three values without adding/removing keys or claiming all device APIs or OS hardware/permissions are disabled by this native gate.
- **Activation / conclusion:** `Notify` dispatch around lines 296–343 does not re-check prefs, so hot-toggling is not guaranteed to revoke pre-existing listeners; this unverified boundary is retained without inventing dynamic-policy requirements or modifying source. Preserved `prefs_only` and original `f78d` body, appending only notes and `last_updated` with no `patch_created`/`security_audit` added. No source/prefs/policy edits, builds, or runtime tests were performed; actual profile deployment, pre-existing listeners, and hardware events remain unknown, and global template integration continues to be tracked by its original todo rather than claiming a product runtime PASS here.
