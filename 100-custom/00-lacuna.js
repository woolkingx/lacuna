// ========================================================================
// Lacuna Privacy & Hardening Default Preferences (browser/defaults/preferences/00-lacuna.js)
// Auto-generated from *prefs.json by scripts/generate_prefs.py
// Loaded last by Preferences.cpp (descending ASCII order) before profile prefs.js
// Generated: 2026-12-09 15:18:32
// ========================================================================

pref("patch.lacuna.prefs.loaded", true);

// Source: 100-custom/100-app-prefs.json
// Description: Privacy preferences for app
pref("app.shield.optoutstudies.enabled", false);
pref("app.update.staging.enabled", false);
pref("app.update.BITS.enabled", false);
pref("app.update.interval", 86400);
pref("app.update.timerFirstInterval", 86400000);
pref("app.update.timerMinimumDelay", 86400);
pref("app.support.baseURL", "https://support.mozilla.org/");

// Source: 100-custom/100-general-prefs.json
// Description: Privacy preferences for general
pref("general.autoScroll", false);

// Source: 100-custom/100-privacy-etp-prefs.json
// Description: ETP Standard enabled - pairs with containTAB defaultContainer to avoid clean-container fingerprint
pref("privacy.trackingprotection.enabled", true);
pref("privacy.trackingprotection.pbmode.enabled", true);
pref("privacy.trackingprotection.fingerprinting.enabled", false);
pref("privacy.trackingprotection.cryptomining.enabled", false);
pref("privacy.trackingprotection.socialtracking.enabled", false);
pref("privacy.trackingprotection.emailtracking.enabled", false);
pref("privacy.trackingprotection.emailtracking.pbmode.enabled", false);
pref("privacy.trackingprotection.annotate_channels", false);
pref("privacy.trackingprotection.lower_network_priority", false);
pref("privacy.firstparty.isolate", false);
pref("privacy.userContext.ui.enabled", true);
pref("privacy.globalprivacycontrol.enabled", true);
pref("privacy.antitracking.isolateContentScriptResources", true);
pref("privacy.query_stripping.enabled", true);
pref("privacy.query_stripping.enabled.pbmode", true);
pref("privacy.trackingprotection.antifraud.annotate_channels", false);
pref("privacy.trackingprotection.antifraud.skip.enabled", false);
pref("privacy.trackingprotection.antifraud.skip.pbmode.enabled", false);
pref("privacy.trackingprotection.harmfuladdon.enabled", false);
pref("services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled", false);
pref("privacy.reducePageProtection.infobar.enabled.pbmode", false);

// Source: 100-custom/100-ui-prefs.json
// Description: Privacy preferences for ui
pref("ui.osk.enabled", false);

// Source: 102-browser/102-actors-prefs.json
// Description: LinkHandlerParent Places favicon storage scheme guard
pref("patch.browser.actors.favicon_scheme_guard.enabled", true);

// Source: 102-browser/102-browser-jumplist-prefs.json
// Description: Windows JumpList privacy preferences
pref("browser.taskbar.lists.frequent.enabled", false);
pref("browser.taskbar.lists.recent.enabled", false);
pref("browser.taskbar.lists.tasks.enabled", true);

// Source: 102-browser/102-browser-prefs.json
// Description: Privacy preferences for browser
pref("patch.browser.asrouter.enabled", true);
pref("patch.browser.newtab.enabled", true);
pref("patch.browser.region.enabled", true);
pref("patch.browser.region.hardcoded", "US");
pref("patch.browser.topsites.enabled", true);
pref("patch.browser.genai-hardening.enabled", true);
pref("patch.browser.backup.measurements.enabled", true);
pref("patch.browser.backup.regeneration.enabled", true);
pref("patch.browser.backup.init-diagnostics.enabled", true);

// Configuration values
// EXEMPT (Option A, preserves Default branch): "browser.region.network.url"
pref("browser.region.update.enabled", false);
// EXEMPT (Option A, preserves Default branch): "geo.provider.network.url"
pref("browser.topsites.useRemoteSetting", false);
// EXEMPT (Option A, preserves Default branch): "browser.topsites.contile.endpoint"
pref("browser.urlbar.merino.endpointURL", "");
pref("browser.places.speculativeConnect.enabled", false);
pref("browser.topsites.contile.enabled", false);
pref("browser.urlbar.speculativeConnect.enabled", false);
pref("browser.urlbar.showSearchTerms.enabled", false);
pref("browser.urlbar.suggest.searches", false);
pref("browser.urlbar.showSearchSuggestionsFirst", false);
pref("browser.tabs.crashReporting.sendReport", false);
pref("browser.crashReports.unsubmittedCheck.autoSubmit2", false);
pref("browser.safebrowsing.malware.enabled", false);
pref("browser.safebrowsing.phishing.enabled", false);
pref("browser.safebrowsing.downloads.enabled", false);
pref("browser.safebrowsing.downloads.remote.enabled", false);
pref("browser.safebrowsing.provider.google4.gethashURL", "");
pref("browser.safebrowsing.provider.google4.updateURL", "");
pref("browser.safebrowsing.provider.google4.dataSharingURL", "");
pref("browser.safebrowsing.provider.google4.advisoryURL", "");
pref("browser.safebrowsing.provider.google4.reportURL", "");
pref("browser.safebrowsing.provider.mozilla.gethashURL", "");
pref("browser.safebrowsing.provider.mozilla.updateURL", "");
pref("browser.urlbar.suggest.trending", false);
pref("browser.urlbar.recentsearches.featureGate", false);
pref("browser.urlbar.suggest.recentsearches", false);
pref("browser.newtabpage.activity-stream.asrouter.userprefs.cfr.addons", false);
pref("browser.newtabpage.activity-stream.asrouter.userprefs.cfr.features", false);
pref("browser.discovery.enabled", false);
pref("browser.uitour.enabled", false);
pref("browser.shell.checkDefaultBrowser", false);
pref("browser.tabs.hoverPreview.enabled", false);
pref("browser.tabs.hoverPreview.showThumbnails", false);
pref("browser.tabs.groups.smart.enabled", false);
pref("browser.tabs.groups.smart.userEnabled", false);
pref("browser.ml.enable", false);
pref("browser.ml.chat.enabled", false);
pref("browser.ml.linkPreview.enabled", false);
pref("browser.ml.linkPreview.longPress", false);
pref("browser.ml.linkPreview.optin", false);
pref("browser.ml.pageAssist.enabled", false);
pref("browser.smartwindow.enabled", false);
pref("browser.smartwindow.worldcup.enabled", false);
pref("browser.smartwindow.memories.generateFromHistory", false);
pref("browser.smartwindow.memories.generateFromConversation", false);
pref("browser.tabs.groups.smart.optin", false);
pref("browser.urlbar.quicksuggest.mlEnabled", false);
pref("extensions.ml.enabled", false);
pref("extensions.formautofill.useml", false);
pref("extensions.htmlaboutaddons.local_model_management", false);
pref("places.semanticHistory.featureGate", false);
pref("places.semanticHistory.smartwindow.featureGate", false);
pref("browser.eme.ui.enabled", false);
pref("browser.urlbar.quicksuggest.enabled", false);
pref("browser.urlbar.quicksuggest.online.available", false);
pref("browser.urlbar.suggest.quicksuggest.all", false);
pref("browser.urlbar.suggest.quicksuggest.nonsponsored", false);
pref("browser.urlbar.suggest.quicksuggest.sponsored", false);
pref("browser.translations.automaticallyPopup", false);
pref("browser.safebrowsing.update.enabled", false);
pref("browser.search.update", false);
pref("browser.search.suggest.enabled", false);
pref("browser.search.suggest.enabled.private", false);
pref("browser.urlbar.maxHistoricalSearchSuggestions", 0);
pref("browser.contentblocking.report.monitor.enabled", false);
pref("browser.contentblocking.report.monitor.url", "");
pref("browser.contentblocking.report.monitor.sign_in_url", "");
pref("browser.contentblocking.report.monitor.preferences_url", "");
pref("browser.contentblocking.report.monitor.home_page_url", "");
pref("browser.contentblocking.report.endpoint_url", "");
pref("browser.backup.enabled", false);
pref("browser.backup.scheduled.enabled", false);
pref("browser.backup.template.fallback-download.release", "");
pref("browser.backup.template.fallback-download.beta", "");
pref("browser.backup.template.fallback-download.aurora", "");
pref("browser.backup.template.fallback-download.nightly", "");
pref("browser.backup.template.fallback-download.esr", "");
pref("browser.sessionstore.privacy_level", 2);
pref("browser.preonboarding.enabled", false);
pref("browser.promo.pin.enabled", false);
pref("browser.vpn_promo.enabled", false);
pref("browser.preferences.moreFromMozilla", false);
pref("browser.uitour.url", "");
pref("browser.send_pings", false);
pref("browser.safebrowsing.provider.google5.enabled", false);
pref("browser.safebrowsing.provider.google5.gethashURL", "");
pref("browser.safebrowsing.provider.google5.updateURL", "");
pref("browser.safebrowsing.provider.google5.reportURL", "");
pref("browser.safebrowsing.provider.google5.reportPhishMistakeURL", "");
pref("browser.safebrowsing.provider.google5.reportMalwareMistakeURL", "");
pref("browser.safebrowsing.provider.google5.advisoryURL", "");
pref("browser.ai.control.default", "blocked");
pref("browser.ai.control.linkPreviewKeyPoints", "blocked");
pref("browser.ai.control.pdfjsAltText", "blocked");
pref("browser.ai.control.sidebarChatbot", "blocked");
pref("browser.ai.control.smartTabGroups", "blocked");
pref("browser.ai.control.smartWindow", "blocked");
pref("browser.ai.control.translations", "blocked");
pref("browser.ml.chat.menu", false);
pref("browser.ml.chat.page", false);
pref("browser.ml.chat.page.footerBadge", false);
pref("browser.ml.chat.page.menuBadge", false);
pref("browser.ml.chat.shortcuts.smartwindow", false);
pref("browser.tabs.groups.smart.searchTopicEnabled", false);
pref("browser.search.visualSearch.featureGate", false);
pref("browser.crashReports.onDemand", false);
pref("browser.crashReports.cleanupCheck.enabled", false);
pref("browser.contextual-services.contextId.rust-component.enabled", false);
pref("browser.contextual-services.contextId.rotation-in-days", 0);

// Source: 102-browser/102-canvas-prompt-prefs.json
// Description: Canvas permission prompt bundle guard for non-tabbrowser windows
pref("patch.browser.canvas_prompt.guard.enabled", true);

// Source: 102-browser/102-ext-browser-prefs.json
// Description: WebExtension ext-browser non-tabbrowser window gBrowserInit guard
pref("patch.browser.ext_browser.window_guard.enabled", true);

// Source: 102-browser/102-fxaccounts-callers-prefs.json
// Description: Browser UI/caller null-URI and disabled-state safety guard for FxAccountsConfig
pref("patch.browser.fxaccounts.guard.enabled", true);

// Source: 102-browser/102-ipprotection-prefs.json
// Description: Disable Firefox IP Protection (Mozilla VPN) integration, callouts, and guardian endpoint
pref("browser.ipProtection.enabled", false);
pref("browser.ipProtection.optedOut", true);
pref("browser.ipProtection.blockIPProtectionCallouts", true);
pref("browser.ipProtection.upgradeNotAvailable", true);
pref("browser.ipProtection.guardian.endpoint", "");
pref("browser.contentblocking.report.hide_vpn_banner", true);

// Source: 102-browser/102-languages-prefs.json
// Description: Manual remote language pack loading control in about:preferences#paneLanguages and about:welcome mismatch check suppression
pref("patch.browser.languages.manual_remote.enabled", true);

// Configuration values
pref("intl.multilingual.downloadEnabled", true);
pref("intl.multilingual.aboutWelcome.languageMismatchEnabled", false);

// Source: 102-browser/102-newtab-prefs.json
// Description: Cut all New Tab remote feeds, telemetry, ads, and personalization while keeping local UI
pref("browser.newtabpage.activity-stream.feeds.telemetry", false);
pref("browser.newtabpage.activity-stream.telemetry", false);
pref("browser.newtabpage.activity-stream.telemetry.ut.events", false);
pref("browser.newtabpage.activity-stream.telemetry.privatePing.enabled", false);
pref("browser.newtabpage.activity-stream.telemetry.structuredIngestion.endpoint", "");
pref("browser.newtabpage.activity-stream.feeds.favicon", false);
pref("browser.newtabpage.activity-stream.feeds.discoverystreamfeed", false);
pref("browser.newtabpage.activity-stream.feeds.sectionslayoutfeed", false);
pref("browser.newtabpage.activity-stream.feeds.wallpaperfeed", false);
pref("browser.newtabpage.activity-stream.feeds.weatherfeed", false);
pref("browser.newtabpage.activity-stream.feeds.adsfeed", false);
pref("browser.newtabpage.activity-stream.feeds.inferredpersonalizationfeed", false);
pref("browser.newtabpage.activity-stream.feeds.smartshortcutsfeed", false);
pref("browser.newtabpage.activity-stream.feeds.newtabattributionfeed", false);
pref("browser.newtabpage.activity-stream.feeds.newtabmessaging", false);
pref("browser.newtabpage.activity-stream.feeds.sportsfeed", false);
pref("browser.newtabpage.activity-stream.feeds.section.topstories", false);
pref("browser.newtabpage.activity-stream.feeds.system.topstories", false);
pref("browser.newtabpage.activity-stream.discoverystream.enabled", false);
pref("browser.newtabpage.activity-stream.discoverystream.merino-provider.ohttp.enabled", false);
pref("browser.newtabpage.activity-stream.unifiedAds.adsFeed.enabled", false);
pref("browser.newtabpage.activity-stream.unifiedAds.tiles.enabled", false);
pref("browser.newtabpage.activity-stream.unifiedAds.spocs.enabled", false);
pref("browser.newtabpage.activity-stream.unifiedAds.ohttp.enabled", false);
// EXEMPT (Option A, preserves Default branch): "browser.newtabpage.activity-stream.unifiedAds.endpoint"
pref("browser.newtabpage.activity-stream.showSponsored", false);
pref("browser.newtabpage.activity-stream.system.showSponsored", false);
pref("browser.newtabpage.activity-stream.showSponsoredTopSites", false);
pref("browser.newtabpage.activity-stream.showWeather", false);
pref("browser.newtabpage.activity-stream.widgets.weather.enabled", false);
pref("browser.newtabpage.activity-stream.widgets.weatherForecast.enabled", false);
pref("browser.newtabpage.activity-stream.widgets.sportsWidget.enabled", false);
pref("browser.newtabpage.activity-stream.newtabWallpapers.enabled", false);
pref("browser.newtabpage.activity-stream.nova.enabled", false);
pref("browser.newtabpage.activity-stream.default.sites", "");
pref("browser.newtabpage.activity-stream.discoverystream.attribution.enabled", false);
pref("browser.newtabpage.activity-stream.showSponsoredCheckboxes", false);
pref("browser.newtab.preload", false);
pref("browser.newtabpage.ping.enabled", false);
pref("browser.urlbar.addons.featureGate", false);
pref("browser.urlbar.trending.featureGate", false);
pref("browser.urlbar.weather.featureGate", false);
// EXEMPT (Option A, preserves Default branch): "browser.newtabpage.trainhopAddon.xpiBaseURL"
pref("browser.partnerlink.attributionURL", "");

// Source: 102-browser/102-normandy-tou-prefs.json
// Description: Disable Normandy remote experiments, Terms of Use startup notification, and What's New Page override
pref("app.normandy.enabled", false);
pref("app.normandy.api_url", "");
pref("termsofuse.bypassNotification", true);
pref("startup.homepage_override_nimbus_disable_wnp", true);

// Source: 102-browser/102-profiles-prefs.json
// Description: Disable upstream Selectable Profiles UI and shared-datastore SQLite DB in portable mode
pref("patch.browser.profiles.enabled", true);

// Configuration values
pref("browser.profiles.enabled", false);
pref("nimbus.profilesdatastoreservice.read.enabled", false);
pref("nimbus.profilesdatastoreservice.sync.enabled", false);
pref("services.sync.prefs.sync.nimbus.rollouts.enabled", false);

// Source: 102-browser/102-qrcode-prefs.json
// Description: Disable desktop QR code URL sharing and share menu/toolbar entrypoints
pref("browser.shareqrcode.enabled", false);
pref("browser.toolbars.share-button.enabled", false);
pref("browser.menu.share_url.allow", false);

// Source: 102-browser/102-smartwindow-prefs.json
// Description: Clear Smart Window MLPA AI proxy and World Cup Merino endpoints
// EXEMPT (Option A, preserves Default branch): "browser.smartwindow.endpoint"
// EXEMPT (Option A, preserves Default branch): "browser.smartwindow.worldcup.endpointURL"

// Source: 102-browser/102-sourcemap-prefs.json
// Description: Privacy preferences for DevTools source map
pref("devtools.source-map.client-service.enabled", false);

// Source: 102-browser/102-translations-prefs.json
// Description: Disable Firefox Translations to prevent automatic network requests
pref("browser.translations.enable", false);

// Source: 102-browser/102-urlbar-merino-prefs.json
// Description: Disable Urlbar Merino OHTTP/Weather endpoints, SERP event categorization telemetry, online QuickSuggest, and remote suggestion featureGates
pref("browser.urlbar.merino.ohttpConfigURL", "");
pref("browser.urlbar.merino.ohttpRelayURL", "");
pref("browser.urlbar.merino.weather.reportEndpointURL", "");
pref("browser.urlbar.merino.weather.hourlyEndpointURL", "");
pref("browser.search.serpEventTelemetryCategorization.enabled", false);
pref("browser.urlbar.quicksuggest.online.enabled", false);
pref("browser.urlbar.quicksuggest.rustEnabled", false);
pref("browser.urlbar.mdn.featureGate", false);
pref("browser.urlbar.yelp.featureGate", false);
pref("browser.urlbar.yelpRealtime.featureGate", false);
pref("browser.urlbar.fakespot.featureGate", false);
pref("browser.urlbar.importantDates.featureGate", false);
pref("browser.urlbar.market.featureGate", false);
pref("browser.urlbar.clipboard.featureGate", false);
pref("browser.urlbar.trustPanel.featureGate", false);
pref("browser.urlbar.suggest.amp", false);
pref("browser.urlbar.suggest.yelp", false);
pref("browser.urlbar.suggest.sports", false);
pref("browser.urlbar.suggest.realtimeOptIn", false);
pref("browser.urlbar.suggest.addons", false);
pref("browser.urlbar.suggest.weather", false);
pref("browser.urlbar.suggest.topsites", false);
pref("browser.urlbar.suggest.importantDates", false);
pref("browser.urlbar.suggest.wikipedia", false);
pref("browser.urlbar.suggest.yelpRealtime", false);
pref("browser.urlbar.allowSearchSuggestionsForSimpleOrigins", false);

// Source: 102-browser/102-window-title-prefs.json
// Description: Use generic browser window titles to prevent local OS and screen-sharing snooping of active page titles
pref("patch.browser.window_title.generic", true);

// Source: 104-caps/104-permissions-prefs.json
// Description: Privacy preferences for permissions
pref("permissions.manager.defaultsUrl", "");

// Source: 110-dom/110-beacon-prefs.json
// Description: Privacy preferences for beacon
pref("beacon.enabled", false);

// Source: 110-dom/110-dom-prefs.json
// Description: Privacy preferences for dom
pref("patch.dom.mediasession.enabled", true);

// Configuration values
pref("dom.push.enabled", false);
pref("dom.push.connection.enabled", false);
pref("dom.battery.enabled", false);
pref("dom.gamepad.enabled", false);
pref("dom.serviceWorkers.enabled", false);
pref("dom.webnotifications.enabled", false);
pref("dom.webserial.enabled", false);
pref("dom.disable_window_move_resize", true);
pref("dom.security.https_only_mode_send_http_background_request", false);
pref("dom.webnotifications.block_if_on_safebrowsing", false);
pref("security.webauthn.related_origin_requests_mode", 2);

// Source: 110-dom/110-dom-sendbeacon-prefs.json
// Description: Privacy preferences for sendbeacon
pref("patch.dom.sendbeacon.enabled", true);

// Source: 110-dom/110-geo-prefs.json
// Description: Privacy preferences for geo - disable geolocation and all OS location providers
pref("geo.enabled", false);
pref("geo.provider.ms-windows-location", false);
pref("geo.provider.use_winrt", false);
pref("geo.provider.use_corelocation", false);
pref("geo.provider.use_geoclue", false);

// Source: 112-extensions/112-aboutaddons-prefs.json
// Description: Privacy preferences for about:addons recommendations
pref("patch.extensions.htmlaboutaddons.recommendations.enabled", true);

// Configuration values
pref("extensions.getAddons.showPane", false);

// Source: 112-extensions/112-distro-addon-upgrade-prefs.json
// Description: Refresh bundled distribution extensions when appBuildID changes within the same ESR version
pref("patch.extensions.distro_upgrade.enabled", true);

// Source: 112-extensions/112-extension-error-guards-prefs.json
// Description: Toolkit extension runtime error guards returning expected values
pref("patch.extensions.closed_conduit_guard.enabled", true);
pref("patch.extensions.top_non_pb_window_guard.enabled", true);

// Source: 112-extensions/112-extensions-blocklist-prefs.json
// Description: Extension blocklist master switch - disables remote MLBF updates and entire blocklist mechanism
pref("patch.extensions.blocklist.enabled", true);

// Source: 112-extensions/112-extensions-prefs.json
// Description: Privacy preferences for extensions - disable auto-update, keep manual update
pref("extensions.formautofill.creditCards.enabled", false);
pref("extensions.formautofill.addresses.enabled", false);
pref("extensions.update.enabled", false);
pref("extensions.update.autoUpdateDefault", false);
pref("extensions.getAddons.cache.enabled", false);
pref("extensions.abuseReport.enabled", false);
pref("extensions.systemAddon.update.enabled", false);
pref("extensions.htmlaboutaddons.recommendations.enabled", false);
pref("xpinstall.signatures.required", false);
pref("extensions.langpacks.signatures.required", false);
pref("privacy.resistFingerprinting.block_mozAddonManager", false);
pref("extensions.webextensions.restrictedDomains", "");
pref("extensions.quarantinedDomains.enabled", false);
pref("extensions.postDownloadThirdPartyPrompt", false);
pref("extensions.webcompat-reporter.enabled", false);
// EXEMPT (Option A, preserves Default branch): "extensions.systemAddon.update.url"

// Source: 112-extensions/112-file-access-prefs.json
// Description: Require explicit user opt-in for extension file: access and enforce strict file URI origin policy
pref("extensions.webextensions.fileSchemeAccess.requireOptIn", true);
pref("security.fileuri.strict_origin_policy", true);

// Source: 112-extensions/112-locale-trigger-prefs.json
// Description: Privacy preferences for locale-triggered extension update guard
pref("patch.extensions.locale_trigger.enabled", true);

// Source: 112-extensions/112-systemaddon-prefs.json
// Description: Privacy preferences for SystemAddon update guard (112-systemaddon.patch)
pref("patch.extensions.systemaddon.enabled", true);

// Source: 113-gfx/113-gfx-font-echo-prefs.json
// Description: Font fingerprinting echo defense
pref("patch.privacy.font.echo.enabled", true);

// Configuration values
pref("font.system.whitelist", "Arial Times New Roman Courier New Georgia Verdana Trebuchet MS Liberation Sans Liberation Serif Liberation Mono DejaVu Sans DejaVu Serif DejaVu Sans Mono");

// Source: 113-gfx/113-webgl-prefs.json
// Description: Privacy preferences for webgl and webgpu
pref("webgl.enable-debug-renderer-info", false);
pref("webgl.enable-renderer-query", false);
pref("dom.webgpu.enabled", false);
pref("dom.webgpu.service-workers.enabled", false);

// Source: 115-hal/115-device-prefs.json
// Description: Privacy preferences for device
pref("device.sensors.enabled", false);
pref("device.sensors.motion.enabled", false);
pref("device.sensors.orientation.enabled", false);

// Source: 120-layout/120-layout-prefs.json
// Description: Privacy preferences for layout
pref("layout.spellcheckDefault", 0);

// Source: 121-media/121-media-prefs.json
// Description: Privacy preferences for media
pref("patch.media.gmp.enabled", true);

// Configuration values
pref("media.eme.enabled", false);
pref("media.videocontrols.picture-in-picture.enabled", false);
pref("media.hardwaremediakeys.enabled", false);
pref("media.gmp-gmpopenh264.enabled", false);
pref("media.gmp-gmpopenh264.visible", false);
pref("media.gmp-widevinecdm.enabled", false);
pref("media.gmp-widevinecdm.visible", false);
pref("media.gmp-manager.updateEnabled", false);
pref("media.navigator.enabled", false);
pref("media.peerconnection.ice.default_address_only", true);
pref("media.peerconnection.ice.no_host", true);
pref("media.peerconnection.ice.proxy_only_if_behind_proxy", true);

// Source: 127-netwerk/127-captivedetect-prefs.json
// Description: Privacy preferences for captivedetect
pref("captivedetect.canonicalURL", "");

// Source: 127-netwerk/127-lna-prefs.json
// Description: Strict Local Network Access (LNA) - block websites from reaching LAN/localhost while allowing direct browser navigation
pref("network.lna.enabled", true);
pref("network.lna.blocking", true);
pref("network.lna.block_trackers", true);
pref("network.lna.websocket.enabled", true);
pref("network.lna.local-network-to-localhost.skip-checks", false);
pref("network.lna.defer_https_check", false);
pref("network.lna.allow_top_level_navigation", false);
pref("permissions.default.local-network", 0);
pref("permissions.default.loopback-network", 0);

// Source: 127-netwerk/127-network-prefs.json
// Description: Privacy preferences for network
pref("network.captive-portal-service.enabled", false);
pref("network.connectivity-service.enabled", false);
pref("network.prefetch-next", false);
pref("network.http.network_error_logging.enabled", false);
pref("network.http.idempotencyKey.enabled", false);
pref("network.http.dictionaries.enable", false);
pref("network.trr.use_ohttp", false);
pref("network.proxy.allow_bypass", false);
pref("network.proxy.failover_direct", false);
pref("network.preconnect", false);
pref("network.early-hints.enabled", false);
pref("network.early-hints.preconnect.enabled", false);
pref("network.http.speculative-parallel-limit", 0);
pref("network.trr.mode", 5);
pref("network.dns.disablePrefetch", true);
pref("network.dns.disablePrefetchFromHTTPS", true);
pref("network.IDN_show_punycode", true);
pref("network.http.microsoft-entra-sso.enabled", false);
pref("network.http.windows-sso.enabled", false);
pref("network.file.disable_unc_paths", true);
pref("network.early-hints.preconnect.max_connections", 0);
pref("network.http.referer.XOriginTrimmingPolicy", 2);
pref("network.http.http3.enable_0rtt", false);

// Source: 133-security/133-security-prefs.json
// Description: Privacy preferences for security
pref("security.remote_settings.intermediates.enabled", true);
pref("security.remote_settings.crlite_filters.enabled", false);
pref("security.OCSP.enabled", 0);
pref("security.OCSP.require", false);
pref("security.ssl.enable_ocsp_must_staple", false);
pref("security.enterprise_roots.enabled", true);
pref("security.certerrors.mitm.priming.enabled", false);
pref("security.tls.enable_0rtt_data", false);
pref("security.ssl.treat_unsafe_negotiation_as_broken", true);
pref("security.csp.reporting.enabled", false);
pref("dom.reporting.enabled", false);
pref("dom.reporting.header.enabled", false);
pref("dom.reporting.crash.enabled", false);
pref("dom.reporting.featurePolicy.enabled", false);
pref("security.ssl.require_safe_negotiation", true);
pref("security.tls.version.enable-deprecated", false);
pref("security.qwacs.enabled", false);
pref("security.cert_pinning.enforcement_level", 2);
pref("browser.safebrowsing.downloads.remote.url", "");

// Source: 134-services/134-fxaccounts-prefs.json
// Description: FxAccounts service config & pairing URI runtime switch and null-endpoint safety guard
pref("patch.services.fxaccounts.enabled", true);

// Source: 134-services/134-identity-prefs.json
// Description: Disable FxAccounts/Sync and clear FxA/pairing/tokenserver endpoints for defense-in-depth
pref("identity.fxaccounts.enabled", false);
pref("identity.fxaccounts.pairing.enabled", false);
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.auth.uri"
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.remote.root"
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.remote.profile.uri"
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.remote.oauth.uri"
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.remote.pairing.uri"
// EXEMPT (Option A, preserves Default branch): "identity.sync.tokenserver.uri"
// EXEMPT (Option A, preserves Default branch): "identity.fxaccounts.autoconfig.uri"

// Source: 134-services/134-services-fallback-prefs.json
// Description: Force RS local fallback (fallbackToCache + fallbackToDump + LOAD_DUMPS)
pref("patch.services.settings.fallback.enabled", true);

// Source: 134-services/134-services-prefs.json
// Description: Privacy preferences for services
pref("patch.services.settings.enabled", true);
pref("patch.services.settings.attachments.enabled", true);

// Source: 142-toolkit/142-breakpad-prefs.json
// Description: Privacy preferences for breakpad
pref("breakpad.reportURL", "");

// Source: 142-toolkit/142-datareporting-prefs.json
// Description: Privacy preferences for datareporting
pref("datareporting.policy.dataSubmissionEnabled", false);
pref("datareporting.healthreport.uploadEnabled", false);
pref("datareporting.usage.uploadEnabled", false);

// Source: 142-toolkit/142-pdfjs-prefs.json
// Description: Disable PDF.js AI alt-text, model downloads, and embedded JavaScript while keeping local viewing and editing
pref("pdfjs.enableGuessAltText", false);
pref("pdfjs.enableAltTextModelDownload", false);
pref("pdfjs.enableScripting", false);
pref("pdfjs.enableWebGPU", false);

// Source: 142-toolkit/142-signon-prefs.json
// Description: Privacy preferences for signon
pref("signon.rememberSignons", false);
pref("signon.autofillForms", false);
pref("signon.generation.enabled", false);
pref("signon.management.page.breach-alerts.enabled", false);
pref("signon.firefoxRelay.feature", "");

// Source: 142-toolkit/142-toolkit-dap-prefs.json
// Description: Disable DAP report generation/upload (including non-Telemetry callers), User Characteristics Ping, and first-session shutdown ping sender
pref("patch.telemetry.dap.enabled", true);

// Configuration values
pref("toolkit.telemetry.user_characteristics_ping.opt-out", true);
pref("toolkit.telemetry.user_characteristics_ping.send-once", false);
pref("toolkit.telemetry.dap.leader.url", "");
pref("toolkit.telemetry.dap.helper.url", "");
pref("toolkit.telemetry.dap.leader.hpke", "");
pref("toolkit.telemetry.dap.helper.hpke", "");
pref("dap.ohttp.relayURL", "");
pref("toolkit.telemetry.shutdownPingSender.enabledFirstSession", false);

// Source: 142-toolkit/142-toolkit-fxa-callers-prefs.json
// Description: Toolkit FxAccounts callers null-URI and disabled-state safety guard
pref("patch.toolkit.fxa_callers.guard.enabled", true);

// Source: 142-toolkit/142-toolkit-ml-prefs.json
// Description: Privacy and anti-download preferences for Toolkit ModelHub (toolkit/components/ml)
pref("patch.toolkit.ml.enabled", true);

// Source: 142-toolkit/142-toolkit-pingsender-prefs.json
// Description: Privacy preferences for pingsender
pref("patch.telemetry.pingsender.enabled", true);

// Source: 142-toolkit/142-toolkit-prefs.json
// Description: Privacy preferences for toolkit
pref("toolkit.telemetry.unified", false);
pref("toolkit.telemetry.archive.enabled", false);
pref("toolkit.telemetry.newProfilePing.enabled", false);
pref("toolkit.telemetry.updatePing.enabled", false);
pref("toolkit.telemetry.bhrPing.enabled", false);
pref("toolkit.telemetry.firstShutdownPing.enabled", false);
pref("toolkit.telemetry.shutdownPingSender.enabled", false);
pref("toolkit.coverage.enabled", false);
pref("toolkit.coverage.endpoint.base", "");
// EXEMPT (Option A, preserves Default branch): "browser.ml.modelHubRootUrl"
pref("toolkit.shopping.ohttpConfigURL", "");
pref("toolkit.shopping.ohttpRelayURL", "");
pref("toolkit.telemetry.server", "");
pref("default-browser-agent.enabled", false);
pref("nimbus.rollouts.enabled", false);
pref("privacy.fingerprintingProtection.remoteOverrides.enabled", false);
pref("privacy.trackingprotection.allow_list.baseline.enabled", false);
pref("privacy.trackingprotection.allow_list.convenience.enabled", false);

// Source: 142-toolkit/142-toolkit-rfp-loadcontext-guard-prefs.json
// Description: Toolkit RFPHelper nsILoadContext expected-value safety guard
pref("patch.toolkit.rfp_loadcontext_guard.enabled", true);

// Source: 142-toolkit/142-toolkit-search-prefs.json
// Description: Search engine filtering - DDG only as default
pref("patch.search.engines.enabled", true);

// Source: 142-toolkit/142-toolkit-telemetry-default-prefs.json
// Description: Forces toolkit.telemetry.enabled default OFF and locked regardless of build channel or officiality
pref("patch.telemetry.default.enabled", true);

// Source: 142-toolkit/142-toolkit-urlformatter-prefs.json
// Description: URL template variable fingerprinting reduction
pref("patch.privacy.urlformatter.enabled", true);

// Source: 142-toolkit/142-update-prefs.json
// Description: Runtime defense-in-depth for updater (primary disable is --disable-updater in mozconfig)
pref("app.update.auto", false);
pref("app.update.service.enabled", false);

// Source: 154-netwerk/154-netwerk-addon-origin-prefs.json
// Description: Control extension Origin header UUID leakage
pref("network.http.addonOriginBehavior", 0);

// Source: 190-container/190-container-fingerprint-prefs.json
// Description: Container + Fingerprint Integration (Pure Prefs, No Patch Required)
pref("privacy.userContext.enabled", true);
pref("permissions.isolateBy.userContext", true);
pref("privacy.fingerprintingProtection", true);
pref("privacy.fingerprintingProtection.overrides", "+AllTargets,-CSSPrefersColorScheme,-SiteSpecificZoom");
pref("privacy.resistFingerprinting.randomization.daily_reset.enabled", false);
pref("privacy.resistFingerprinting.randomization.daily_reset.private.enabled", false);
pref("network.cookie.cookieBehavior", 4);

// Source: 200-ui/200-ui-extensions-prefs.json
// Description: Force-install privacy extensions from AMO on first launch
pref("extensions.autoDisableScopes", 0);
pref("extensions.enabledScopes", 15);
pref("extensions.webextensions.keepStorageOnUninstall", true);
pref("extensions.webextensions.keepUuidOnUninstall", true);

// Source: 200-ui/200-ui-preferences-visibility-prefs.json
// Description: Hide disabled Settings categories when their underlying feature prefs are off
pref("patch.ui.preferences.sync.hide", true);
pref("patch.ui.preferences.passwords.hide", true);
pref("patch.ui.preferences.ai.hide", true);

// Source: 200-ui/200-ui-welcome-prefs.json
// Description: Disable Firefox onboarding/about:welcome, use pref-pane instead
pref("browser.aboutwelcome.enabled", false);
pref("startup.homepage_welcome_url", "");
pref("startup.homepage_welcome_url.additional", "");

// Source: 201-portable/201-portable-prefs.json
// Description: Privacy and path-portability preferences for portable mode
pref("patch.portable.cache_tilde.enabled", true);

// ========================================================================
// === END OF LACUNA DEFAULT PREFS ===
// ========================================================================
