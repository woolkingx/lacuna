// ========================================================================
// Lacuna Privacy & Hardening Preferences Template
// Auto-generated from *prefs.json by scripts/generate_prefs.py
// Generated: 2026-12-05 21:47:46
// ========================================================================

user_pref("patch.lacuna.prefs.loaded", true);

// Source: 100-custom/100-app-prefs.json
// Description: Privacy preferences for app
user_pref("app.shield.optoutstudies.enabled", false);
user_pref("app.update.staging.enabled", false);
user_pref("app.update.BITS.enabled", false);
user_pref("app.update.interval", 86400);
user_pref("app.update.timerFirstInterval", 86400000);
user_pref("app.update.timerMinimumDelay", 86400);
user_pref("app.support.baseURL", "https://support.mozilla.org/");

// Source: 100-custom/100-general-prefs.json
// Description: Privacy preferences for general
user_pref("general.autoScroll", false);

// Source: 100-custom/100-privacy-etp-prefs.json
// Description: ETP Standard enabled - pairs with containTAB defaultContainer to avoid clean-container fingerprint
user_pref("privacy.trackingprotection.enabled", true);
user_pref("privacy.trackingprotection.pbmode.enabled", true);
user_pref("privacy.trackingprotection.fingerprinting.enabled", false);
user_pref("privacy.trackingprotection.cryptomining.enabled", false);
user_pref("privacy.trackingprotection.socialtracking.enabled", false);
user_pref("privacy.trackingprotection.emailtracking.enabled", false);
user_pref("privacy.trackingprotection.emailtracking.pbmode.enabled", false);
user_pref("privacy.trackingprotection.annotate_channels", false);
user_pref("privacy.trackingprotection.lower_network_priority", false);
user_pref("privacy.firstparty.isolate", false);
user_pref("privacy.userContext.ui.enabled", true);
user_pref("privacy.globalprivacycontrol.enabled", true);
user_pref("privacy.antitracking.isolateContentScriptResources", true);
user_pref("privacy.query_stripping.enabled", true);
user_pref("privacy.query_stripping.enabled.pbmode", true);
user_pref("privacy.trackingprotection.antifraud.annotate_channels", false);
user_pref("privacy.trackingprotection.antifraud.skip.enabled", false);
user_pref("privacy.trackingprotection.antifraud.skip.pbmode.enabled", false);
user_pref("privacy.trackingprotection.harmfuladdon.enabled", false);
user_pref("services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled", false);
user_pref("privacy.reducePageProtection.infobar.enabled.pbmode", false);

// Source: 100-custom/100-ui-prefs.json
// Description: Privacy preferences for ui
user_pref("ui.osk.enabled", false);

// Source: 102-browser/102-browser-jumplist-prefs.json
// Description: Windows JumpList privacy preferences
user_pref("browser.taskbar.lists.frequent.enabled", false);
user_pref("browser.taskbar.lists.recent.enabled", false);
user_pref("browser.taskbar.lists.tasks.enabled", true);

// Source: 102-browser/102-browser-prefs.json
// Description: Privacy preferences for browser
user_pref("patch.browser.asrouter.enabled", true);
user_pref("patch.browser.newtab.enabled", true);
user_pref("patch.browser.region.enabled", true);
user_pref("patch.browser.region.hardcoded", "US");
user_pref("patch.browser.topsites.enabled", true);
user_pref("patch.browser.urlbar.enabled", true);
user_pref("patch.browser.genai-hardening.enabled", true);
user_pref("patch.toolkit.ml.enabled", true);
user_pref("patch.browser.backup.measurements.enabled", true);
user_pref("patch.browser.backup.regeneration.enabled", true);
user_pref("patch.browser.backup.init-diagnostics.enabled", true);

// Configuration values
user_pref("browser.newtabpage.activity-stream.discoverystream.enabled", false);
user_pref("browser.region.network.url", "");
user_pref("browser.region.update.enabled", false);
user_pref("geo.provider.network.url", "");
user_pref("browser.topsites.useRemoteSetting", false);
user_pref("browser.topsites.contile.endpoint", "");
user_pref("browser.urlbar.merino.endpointURL", "");
user_pref("browser.places.speculativeConnect.enabled", false);
user_pref("browser.topsites.contile.enabled", false);
user_pref("browser.urlbar.speculativeConnect.enabled", false);
user_pref("browser.urlbar.showSearchTerms.enabled", false);
user_pref("browser.urlbar.suggest.searches", false);
user_pref("browser.urlbar.showSearchSuggestionsFirst", false);
user_pref("browser.tabs.crashReporting.sendReport", false);
user_pref("browser.crashReports.unsubmittedCheck.autoSubmit2", false);
user_pref("browser.safebrowsing.malware.enabled", false);
user_pref("browser.safebrowsing.phishing.enabled", false);
user_pref("browser.safebrowsing.downloads.enabled", false);
user_pref("browser.safebrowsing.downloads.remote.enabled", false);
user_pref("browser.safebrowsing.provider.google4.gethashURL", "");
user_pref("browser.safebrowsing.provider.google4.updateURL", "");
user_pref("browser.safebrowsing.provider.google4.dataSharingURL", "");
user_pref("browser.safebrowsing.provider.google4.advisoryURL", "");
user_pref("browser.safebrowsing.provider.google4.reportURL", "");
user_pref("browser.safebrowsing.provider.mozilla.gethashURL", "");
user_pref("browser.safebrowsing.provider.mozilla.updateURL", "");
user_pref("browser.urlbar.suggest.trending", false);
user_pref("browser.urlbar.recentsearches.enabled", false);
user_pref("browser.newtabpage.activity-stream.asrouter.userprefs.cfr.addons", false);
user_pref("browser.newtabpage.activity-stream.asrouter.userprefs.cfr.features", false);
user_pref("browser.newtabpage.activity-stream.showSponsored", false);
user_pref("browser.newtabpage.activity-stream.showSponsoredTopSites", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.tiles.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.spocs.enabled", false);
user_pref("browser.newtabpage.activity-stream.showWeather", false);
user_pref("browser.newtabpage.activity-stream.feeds.section.topstories", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.endpoint", "");
user_pref("browser.discovery.enabled", false);
user_pref("browser.uitour.enabled", false);
user_pref("browser.shell.checkDefaultBrowser", false);
user_pref("browser.tabs.hoverPreview.enabled", false);
user_pref("browser.tabs.hoverPreview.showThumbnails", false);
user_pref("browser.tabs.groups.smart.enabled", false);
user_pref("browser.tabs.groups.smart.userEnabled", false);
user_pref("browser.ml.enable", false);
user_pref("browser.ml.linkPreview.enabled", false);
user_pref("browser.ml.linkPreview.longPress", false);
user_pref("browser.ml.linkPreview.optin", false);
user_pref("browser.ml.pageAssist.enabled", false);
user_pref("browser.smartwindow.enabled", false);
user_pref("browser.smartwindow.worldcup.enabled", false);
user_pref("browser.smartwindow.memories.generateFromHistory", false);
user_pref("browser.smartwindow.memories.generateFromConversation", false);
user_pref("browser.tabs.groups.smart.optin", false);
user_pref("browser.urlbar.quicksuggest.mlEnabled", false);
user_pref("extensions.ml.enabled", false);
user_pref("extensions.formautofill.useml", false);
user_pref("extensions.htmlaboutaddons.local_model_management", false);
user_pref("places.semanticHistory.featureGate", false);
user_pref("places.semanticHistory.smartwindow.featureGate", false);
user_pref("pdfjs.enableGuessAltText", false);
user_pref("pdfjs.enableAltTextModelDownload", false);
user_pref("browser.eme.ui.enabled", false);
user_pref("browser.search.suggest.ohttp.enabled", false);
user_pref("browser.urlbar.quicksuggest.enabled", false);
user_pref("browser.urlbar.quicksuggest.online.available", false);
user_pref("browser.urlbar.suggest.quicksuggest.all", false);
user_pref("browser.urlbar.suggest.quicksuggest.nonsponsored", false);
user_pref("browser.urlbar.suggest.quicksuggest.sponsored", false);
user_pref("browser.urlbar.quicksuggest.dataCollection.enabled", false);
user_pref("browser.newtabpage.activity-stream.discoverystream.merino-provider.ohttp.enabled", false);
user_pref("browser.translations.automaticallyPopup", false);
user_pref("browser.safebrowsing.update.enabled", false);
user_pref("browser.newtabpage.ping.enabled", false);
user_pref("browser.search.update", false);
user_pref("browser.search.suggest.enabled", false);
user_pref("browser.search.suggest.enabled.private", false);
user_pref("browser.urlbar.maxHistoricalSearchSuggestions", 0);
user_pref("browser.contentblocking.report.monitor.enabled", false);
user_pref("browser.contentblocking.report.monitor.url", "");
user_pref("browser.contentblocking.report.monitor.sign_in_url", "");
user_pref("browser.contentblocking.report.monitor.preferences_url", "");
user_pref("browser.contentblocking.report.monitor.home_page_url", "");
user_pref("browser.contentblocking.report.endpoint_url", "");
user_pref("browser.backup.enabled", false);
user_pref("browser.backup.scheduled.enabled", false);
user_pref("browser.backup.template.fallback-download.release", "");
user_pref("browser.backup.template.fallback-download.beta", "");
user_pref("browser.backup.template.fallback-download.aurora", "");
user_pref("browser.backup.template.fallback-download.nightly", "");
user_pref("browser.backup.template.fallback-download.esr", "");
user_pref("browser.tabs.cardPreview.enabled", false);
user_pref("browser.sessionstore.privacy_level", 2);
user_pref("browser.preonboarding.enabled", false);
user_pref("browser.promo.pin.enabled", false);
user_pref("browser.vpn_promo.enabled", false);
user_pref("browser.preferences.moreFromMozilla", false);
user_pref("browser.uitour.url", "");
user_pref("browser.send_pings", false);
user_pref("browser.safebrowsing.provider.google5.enabled", false);
user_pref("browser.safebrowsing.provider.google5.gethashURL", "");
user_pref("browser.safebrowsing.provider.google5.updateURL", "");
user_pref("browser.safebrowsing.provider.google5.reportURL", "");
user_pref("browser.safebrowsing.provider.google5.reportPhishMistakeURL", "");
user_pref("browser.safebrowsing.provider.google5.reportMalwareMistakeURL", "");
user_pref("browser.safebrowsing.provider.google5.advisoryURL", "");
user_pref("browser.ai.control.default", "blocked");
user_pref("browser.ai.control.linkPreviewKeyPoints", "blocked");
user_pref("browser.ai.control.pdfjsAltText", "blocked");
user_pref("browser.ai.control.sidebarChatbot", "blocked");
user_pref("browser.ai.control.smartTabGroups", "blocked");
user_pref("browser.ai.control.smartWindow", "blocked");
user_pref("browser.ai.control.translations", "blocked");
user_pref("browser.ml.chat.menu", false);
user_pref("browser.ml.chat.page", false);
user_pref("browser.ml.chat.page.footerBadge", false);
user_pref("browser.ml.chat.page.menuBadge", false);
user_pref("browser.ml.chat.shortcuts.smartwindow", false);
user_pref("browser.tabs.groups.smart.searchTopicEnabled", false);
user_pref("browser.search.visualSearch.featureGate", false);
user_pref("browser.crashReports.onDemand", false);
user_pref("browser.crashReports.cleanupCheck.enabled", false);

// Source: 102-browser/102-ipprotection-prefs.json
// Description: Disable Firefox IP Protection (Mozilla VPN) integration, callouts, and guardian endpoint
user_pref("browser.ipProtection.enabled", false);
user_pref("browser.ipProtection.optedOut", true);
user_pref("browser.ipProtection.blockIPProtectionCallouts", true);
user_pref("browser.ipProtection.upgradeNotAvailable", true);
user_pref("browser.ipProtection.guardian.endpoint", "");
user_pref("browser.contentblocking.report.vpn.enabled", false);
user_pref("browser.contentblocking.report.hide_vpn_banner", true);

// Source: 102-browser/102-newtab-prefs.json
// Description: Cut all New Tab remote feeds, telemetry, ads, and personalization while keeping local UI
user_pref("browser.newtabpage.activity-stream.feeds.telemetry", false);
user_pref("browser.newtabpage.activity-stream.telemetry", false);
user_pref("browser.newtabpage.activity-stream.telemetry.ut.events", false);
user_pref("browser.newtabpage.activity-stream.telemetry.privatePing.enabled", false);
user_pref("browser.newtabpage.activity-stream.telemetry.structuredIngestion.endpoint", "");
user_pref("browser.newtabpage.activity-stream.feeds.favicon", false);
user_pref("browser.newtabpage.activity-stream.feeds.discoverystreamfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.sectionslayoutfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.wallpaperfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.weatherfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.adsfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.inferredpersonalizationfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.smartshortcutsfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.newtabattributionfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.newtabmessaging", false);
user_pref("browser.newtabpage.activity-stream.feeds.sportsfeed", false);
user_pref("browser.newtabpage.activity-stream.feeds.section.topstories", false);
user_pref("browser.newtabpage.activity-stream.feeds.system.topstories", false);
user_pref("browser.newtabpage.activity-stream.discoverystream.enabled", false);
user_pref("browser.newtabpage.activity-stream.discoverystream.merino-provider.enabled", false);
user_pref("browser.newtabpage.activity-stream.discoverystream.merino-provider.ohttp.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.adsFeed.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.tiles.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.spocs.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.ohttp.enabled", false);
user_pref("browser.newtabpage.activity-stream.unifiedAds.endpoint", "");
user_pref("browser.newtabpage.activity-stream.showSponsored", false);
user_pref("browser.newtabpage.activity-stream.system.showSponsored", false);
user_pref("browser.newtabpage.activity-stream.showSponsoredTopSites", false);
user_pref("browser.newtabpage.activity-stream.showWeather", false);
user_pref("browser.newtabpage.activity-stream.widgets.weather.enabled", false);
user_pref("browser.newtabpage.activity-stream.widgets.weatherForecast.enabled", false);
user_pref("browser.newtabpage.activity-stream.widgets.sportsWidget.enabled", false);
user_pref("browser.newtabpage.activity-stream.newtabWallpapers.enabled", false);
user_pref("browser.newtabpage.activity-stream.nova.enabled", false);
user_pref("browser.newtabpage.activity-stream.default.sites", "");
user_pref("browser.newtabpage.activity-stream.discoverystream.attribution.enabled", false);
user_pref("browser.newtabpage.activity-stream.showSponsoredCheckboxes", false);
user_pref("browser.newtab.preload", false);
user_pref("browser.newtabpage.ping.enabled", false);
user_pref("browser.urlbar.addons.featureGate", false);
user_pref("browser.urlbar.trending.featureGate", false);
user_pref("browser.urlbar.weather.featureGate", false);
user_pref("browser.newtabpage.trainhopAddon.xpiBaseURL", "");
user_pref("browser.partnerlink.attributionURL", "");

// Source: 102-browser/102-normandy-tou-prefs.json
// Description: Disable Normandy remote experiments, Terms of Use startup notification, and What's New Page override
user_pref("app.normandy.enabled", false);
user_pref("app.normandy.api_url", "");
user_pref("termsofuse.bypassNotification", true);
user_pref("startup.homepage_override_nimbus_disable_wnp", true);

// Source: 102-browser/102-profiles-prefs.json
// Description: Disable upstream Selectable Profiles UI and shared-datastore SQLite DB in portable mode
user_pref("patch.browser.profiles.enabled", false);

// Configuration values
user_pref("browser.profiles.enabled", false);
user_pref("nimbus.profilesdatastoreservice.read.enabled", false);
user_pref("nimbus.profilesdatastoreservice.sync.enabled", false);
user_pref("services.sync.prefs.sync.nimbus.rollouts.enabled", false);

// Source: 102-browser/102-qrcode-prefs.json
// Description: Disable desktop QR code URL sharing and share menu/toolbar entrypoints
user_pref("browser.shareqrcode.enabled", false);
user_pref("browser.toolbars.share-button.enabled", false);
user_pref("browser.menu.share_url.allow", false);

// Source: 102-browser/102-smartwindow-prefs.json
// Description: Clear Smart Window MLPA AI proxy and World Cup Merino endpoints
user_pref("browser.smartwindow.endpoint", "");
user_pref("browser.smartwindow.worldcup.endpointURL", "");

// Source: 102-browser/102-sourcemap-prefs.json
// Description: Privacy preferences for DevTools source map
user_pref("devtools.source-map.client-service.enabled", false);

// Source: 102-browser/102-translations-prefs.json
// Description: Disable Firefox Translations to prevent automatic network requests
user_pref("browser.translations.enable", false);

// Source: 102-browser/102-urlbar-merino-prefs.json
// Description: Disable Urlbar Merino OHTTP/Weather endpoints, SERP event categorization telemetry, online QuickSuggest, and remote suggestion featureGates
user_pref("browser.urlbar.merino.ohttpConfigURL", "");
user_pref("browser.urlbar.merino.ohttpRelayURL", "");
user_pref("browser.urlbar.merino.weather.reportEndpointURL", "");
user_pref("browser.urlbar.merino.weather.hourlyEndpointURL", "");
user_pref("browser.search.serpEventTelemetryCategorization.enabled", false);
user_pref("browser.urlbar.quicksuggest.online.enabled", false);
user_pref("browser.urlbar.mdn.featureGate", false);
user_pref("browser.urlbar.yelp.featureGate", false);
user_pref("browser.urlbar.yelpRealtime.featureGate", false);
user_pref("browser.urlbar.fakespot.featureGate", false);
user_pref("browser.urlbar.importantDates.featureGate", false);
user_pref("browser.urlbar.market.featureGate", false);
user_pref("browser.urlbar.clipboard.featureGate", false);
user_pref("browser.urlbar.trustPanel.featureGate", false);
user_pref("browser.urlbar.suggest.amp", false);
user_pref("browser.urlbar.suggest.yelp", false);
user_pref("browser.urlbar.suggest.sports", false);
user_pref("browser.urlbar.suggest.realtimeOptIn", false);
user_pref("browser.urlbar.suggest.addons", false);
user_pref("browser.urlbar.suggest.weather", false);
user_pref("browser.urlbar.suggest.topsites", false);
user_pref("browser.urlbar.suggest.importantDates", false);
user_pref("browser.urlbar.suggest.wikipedia", false);
user_pref("browser.urlbar.suggest.yelpRealtime", false);
user_pref("browser.urlbar.allowSearchSuggestionsForSimpleOrigins", false);

// Source: 102-browser/102-window-title-prefs.json
// Description: Use generic browser window titles to prevent local OS and screen-sharing snooping of active page titles
user_pref("patch.browser.window_title.generic", true);

// Source: 104-caps/104-permissions-prefs.json
// Description: Privacy preferences for permissions
user_pref("permissions.manager.defaultsUrl", "");

// Source: 110-dom/110-beacon-prefs.json
// Description: Privacy preferences for beacon
user_pref("beacon.enabled", false);

// Source: 110-dom/110-dom-prefs.json
// Description: Privacy preferences for dom
user_pref("patch.dom.mediasession.enabled", true);

// Configuration values
user_pref("dom.push.enabled", false);
user_pref("dom.push.connection.enabled", false);
user_pref("dom.battery.enabled", false);
user_pref("dom.gamepad.enabled", false);
user_pref("dom.serviceWorkers.enabled", false);
user_pref("dom.webnotifications.enabled", false);
user_pref("dom.webserial.enabled", false);
user_pref("dom.disable_window_move_resize", true);
user_pref("dom.security.https_only_mode_send_http_background_request", false);
user_pref("dom.webnotifications.block_if_on_safebrowsing", false);
user_pref("security.webauthn.related_origin_requests_mode", 2);

// Source: 110-dom/110-dom-sendbeacon-prefs.json
// Description: Privacy preferences for sendbeacon
user_pref("patch.dom.sendbeacon.enabled", true);

// Source: 110-dom/110-geo-prefs.json
// Description: Privacy preferences for geo - disable geolocation and all OS location providers
user_pref("geo.enabled", false);
user_pref("geo.provider.ms-windows-location", false);
user_pref("geo.provider.use_winrt", false);
user_pref("geo.provider.use_corelocation", false);
user_pref("geo.provider.use_geoclue", false);

// Source: 112-extensions/112-aboutaddons-prefs.json
// Description: Privacy preferences for about:addons recommendations
user_pref("patch.extensions.htmlaboutaddons.recommendations.enabled", true);

// Configuration values
user_pref("extensions.getAddons.showPane", false);

// Source: 112-extensions/112-extensions-blocklist-prefs.json
// Description: Extension blocklist master switch - disables remote MLBF updates and entire blocklist mechanism
user_pref("patch.extensions.blocklist.enabled", true);

// Source: 112-extensions/112-extensions-prefs.json
// Description: Privacy preferences for extensions - disable auto-update, keep manual update
user_pref("extensions.formautofill.creditCards.enabled", false);
user_pref("extensions.formautofill.addresses.enabled", false);
user_pref("extensions.update.enabled", false);
user_pref("extensions.update.autoUpdateDefault", false);
user_pref("extensions.getAddons.cache.enabled", false);
user_pref("extensions.abuseReport.enabled", false);
user_pref("extensions.systemAddon.update.enabled", false);
user_pref("extensions.htmlaboutaddons.recommendations.enabled", false);
user_pref("xpinstall.signatures.required", false);
user_pref("extensions.langpacks.signatures.required", false);
user_pref("privacy.resistFingerprinting.block_mozAddonManager", false);
user_pref("extensions.webextensions.restrictedDomains", "");
user_pref("extensions.quarantinedDomains.enabled", false);
user_pref("extensions.postDownloadThirdPartyPrompt", false);
user_pref("extensions.webcompat-reporter.enabled", false);
user_pref("extensions.systemAddon.update.url", "");

// Source: 112-extensions/112-file-access-prefs.json
// Description: Require explicit user opt-in for extension file: access and enforce strict file URI origin policy
user_pref("extensions.webextensions.fileSchemeAccess.requireOptIn", true);
user_pref("security.fileuri.strict_origin_policy", true);

// Source: 112-extensions/112-locale-trigger-prefs.json
// Description: Privacy preferences for SystemAddon and locale-triggered updates
user_pref("patch.extensions.locale_trigger.enabled", true);
user_pref("patch.extensions.systemaddon.enabled", true);

// Source: 112-extensions/112-pocket-prefs.json
// Description: Privacy preferences for Pocket
user_pref("extensions.pocket.enabled", false);
user_pref("extensions.pocket.api", "");
user_pref("extensions.pocket.site", "");

// Source: 113-gfx/113-gfx-font-echo-prefs.json
// Description: Font fingerprinting echo defense
user_pref("patch.privacy.font.echo.enabled", true);

// Configuration values
user_pref("font.system.whitelist", "Arial Times New Roman Courier New Georgia Verdana Trebuchet MS Liberation Sans Liberation Serif Liberation Mono DejaVu Sans DejaVu Serif DejaVu Sans Mono");

// Source: 113-gfx/113-webgl-prefs.json
// Description: Privacy preferences for webgl and webgpu
user_pref("webgl.enable-debug-renderer-info", false);
user_pref("webgl.enable-renderer-query", false);
user_pref("dom.webgpu.enabled", false);
user_pref("dom.webgpu.service-workers.enabled", false);

// Source: 115-hal/115-device-prefs.json
// Description: Privacy preferences for device
user_pref("device.sensors.enabled", false);
user_pref("device.sensors.motion.enabled", false);
user_pref("device.sensors.orientation.enabled", false);

// Source: 120-layout/120-layout-prefs.json
// Description: Privacy preferences for layout
user_pref("layout.spellcheckDefault", 0);

// Source: 121-media/121-media-prefs.json
// Description: Privacy preferences for media
user_pref("patch.media.gmp.enabled", true);

// Configuration values
user_pref("media.eme.enabled", false);
user_pref("media.videocontrols.picture-in-picture.enabled", false);
user_pref("media.hardwaremediakeys.enabled", false);
user_pref("media.gmp-gmpopenh264.enabled", false);
user_pref("media.gmp-gmpopenh264.visible", false);
user_pref("media.gmp-widevinecdm.enabled", false);
user_pref("media.gmp-widevinecdm.visible", false);
user_pref("media.gmp-manager.updateEnabled", false);
user_pref("media.navigator.enabled", false);
user_pref("media.peerconnection.ice.default_address_only", true);
user_pref("media.peerconnection.ice.no_host", true);
user_pref("media.peerconnection.ice.proxy_only_if_behind_proxy", true);

// Source: 127-netwerk/127-captivedetect-prefs.json
// Description: Privacy preferences for captivedetect
user_pref("captivedetect.canonicalURL", "");

// Source: 127-netwerk/127-lna-prefs.json
// Description: Strict Local Network Access (LNA) - block websites from reaching LAN/localhost while allowing direct browser navigation
user_pref("network.lna.enabled", true);
user_pref("network.lna.blocking", true);
user_pref("network.lna.block_trackers", true);
user_pref("network.lna.websocket.enabled", true);
user_pref("network.lna.local-network-to-localhost.skip-checks", false);
user_pref("network.lna.defer_https_check", false);
user_pref("network.lna.allow_top_level_navigation", false);
user_pref("permissions.default.local-network", 0);
user_pref("permissions.default.loopback-network", 0);

// Source: 127-netwerk/127-network-prefs.json
// Description: Privacy preferences for network
user_pref("network.captive-portal-service.enabled", false);
user_pref("network.connectivity-service.enabled", false);
user_pref("network.prefetch-next", false);
user_pref("network.predictor.enabled", false);
user_pref("network.predictor.enable-prefetch", false);
user_pref("network.http.network_error_logging.enabled", false);
user_pref("network.http.idempotencyKey.enabled", false);
user_pref("network.http.dictionaries.enable", false);
user_pref("network.trr.use_ohttp", false);
user_pref("network.proxy.allow_bypass", false);
user_pref("network.proxy.failover_direct", false);
user_pref("network.preconnect", false);
user_pref("network.early-hints.enabled", false);
user_pref("network.early-hints.preconnect.enabled", false);
user_pref("network.trr.confirmation_telemetry_enabled", false);
user_pref("network.http.speculative-parallel-limit", 0);
user_pref("network.trr.mode", 5);
user_pref("network.dns.disablePrefetch", true);
user_pref("network.dns.disablePrefetchFromHTTPS", true);
user_pref("network.IDN_show_punycode", true);
user_pref("network.http.microsoft-entra-sso.enabled", false);
user_pref("network.http.windows-sso.enabled", false);
user_pref("network.file.disable_unc_paths", true);
user_pref("network.early-hints.preconnect.max_connections", 0);
user_pref("network.http.referer.XOriginTrimmingPolicy", 2);
user_pref("network.http.http3.enable_0rtt", false);

// Source: 133-security/133-security-prefs.json
// Description: Privacy preferences for security
user_pref("security.remote_settings.intermediates.enabled", true);
user_pref("security.remote_settings.crlite_filters.enabled", false);
user_pref("security.OCSP.enabled", 0);
user_pref("security.OCSP.require", false);
user_pref("security.ssl.enable_ocsp_must_staple", false);
user_pref("security.enterprise_roots.enabled", true);
user_pref("security.certerrors.mitm.priming.enabled", false);
user_pref("security.tls.enable_0rtt_data", false);
user_pref("security.ssl.treat_unsafe_negotiation_as_broken", true);
user_pref("security.csp.reporting.enabled", false);
user_pref("dom.reporting.enabled", false);
user_pref("dom.reporting.header.enabled", false);
user_pref("dom.reporting.crash.enabled", false);
user_pref("dom.reporting.featurePolicy.enabled", false);
user_pref("security.ssl.require_safe_negotiation", true);
user_pref("security.tls.version.enable-deprecated", false);
user_pref("security.qwacs.enabled", false);
user_pref("security.cert_pinning.enforcement_level", 2);
user_pref("browser.safebrowsing.downloads.remote.url", "");

// Source: 134-services/134-identity-prefs.json
// Description: Disable FxAccounts/Sync and clear FxA/pairing/tokenserver endpoints for defense-in-depth
user_pref("identity.fxaccounts.enabled", false);
user_pref("identity.fxaccounts.pairing.enabled", false);
user_pref("identity.fxaccounts.auth.uri", "");
user_pref("identity.fxaccounts.remote.root", "");
user_pref("identity.fxaccounts.remote.profile.uri", "");
user_pref("identity.fxaccounts.remote.oauth.uri", "");
user_pref("identity.fxaccounts.remote.pairing.uri", "");
user_pref("identity.sync.tokenserver.uri", "");
user_pref("identity.fxaccounts.autoconfig.uri", "");

// Source: 134-services/134-remotesettings-prefs.json
// Description: Privacy preferences for RemoteSettings (whitelist mode + LibreWolf defense)
user_pref("services.settings.server", "https://%.invalid");

// Source: 134-services/134-services-fallback-prefs.json
// Description: Force RS local fallback (fallbackToCache + fallbackToDump + LOAD_DUMPS)
user_pref("patch.services.settings.fallback.enabled", true);

// Source: 134-services/134-services-prefs.json
// Description: Privacy preferences for services
user_pref("patch.services.settings.enabled", true);
user_pref("patch.services.settings.attachments.enabled", true);

// Source: 142-toolkit/142-breakpad-prefs.json
// Description: Privacy preferences for breakpad
user_pref("breakpad.reportURL", "");

// Source: 142-toolkit/142-datareporting-prefs.json
// Description: Privacy preferences for datareporting
user_pref("datareporting.policy.dataSubmissionEnabled", false);
user_pref("datareporting.healthreport.uploadEnabled", false);
user_pref("datareporting.usage.uploadEnabled", false);

// Source: 142-toolkit/142-pdfjs-prefs.json
// Description: Disable PDF.js AI alt-text, model downloads, and embedded JavaScript while keeping local viewing and editing
user_pref("pdfjs.enableGuessAltText", false);
user_pref("pdfjs.enableAltTextModelDownload", false);
user_pref("pdfjs.enableScripting", false);
user_pref("pdfjs.enableWebGPU", false);

// Source: 142-toolkit/142-signon-prefs.json
// Description: Privacy preferences for signon
user_pref("signon.rememberSignons", false);
user_pref("signon.autofillForms", false);
user_pref("signon.generation.enabled", false);
user_pref("signon.management.page.breach-alerts.enabled", false);
user_pref("signon.firefoxRelay.feature", "");

// Source: 142-toolkit/142-toolkit-dap-prefs.json
// Description: Disable DAP report generation/upload (including non-Telemetry callers), User Characteristics Ping, and first-session shutdown ping sender
user_pref("patch.telemetry.dap.enabled", true);

// Configuration values
user_pref("toolkit.telemetry.user_characteristics_ping.opt-out", true);
user_pref("toolkit.telemetry.user_characteristics_ping.send-once", false);
user_pref("toolkit.telemetry.dap.leader.url", "");
user_pref("toolkit.telemetry.dap.helper.url", "");
user_pref("toolkit.telemetry.dap.leader.hpke", "");
user_pref("toolkit.telemetry.dap.helper.hpke", "");
user_pref("dap.ohttp.relayURL", "");
user_pref("toolkit.telemetry.shutdownPingSender.enabledFirstSession", false);

// Source: 142-toolkit/142-toolkit-pingsender-prefs.json
// Description: Privacy preferences for pingsender
user_pref("patch.telemetry.pingsender.enabled", true);

// Source: 142-toolkit/142-toolkit-prefs.json
// Description: Privacy preferences for toolkit
user_pref("app.update.enabled", false);
user_pref("app.update.auto", false);
user_pref("toolkit.telemetry.unified", false);
user_pref("toolkit.telemetry.archive.enabled", false);
user_pref("toolkit.telemetry.newProfilePing.enabled", false);
user_pref("toolkit.telemetry.updatePing.enabled", false);
user_pref("toolkit.telemetry.bhrPing.enabled", false);
user_pref("toolkit.telemetry.firstShutdownPing.enabled", false);
user_pref("toolkit.telemetry.shutdownPingSender.enabled", false);
user_pref("toolkit.telemetry.dailyPing.enabled", false);
user_pref("toolkit.coverage.enabled", false);
user_pref("toolkit.coverage.endpoint.base", "");
user_pref("browser.ml.modelHubRootUrl", "");
user_pref("toolkit.shopping.ohttpConfigURL", "");
user_pref("toolkit.shopping.ohttpRelayURL", "");
user_pref("toolkit.telemetry.server", "");
user_pref("default-browser-agent.enabled", false);
user_pref("nimbus.rollouts.enabled", false);
user_pref("privacy.fingerprintingProtection.remoteOverrides.enabled", false);
user_pref("privacy.trackingprotection.allow_list.baseline.enabled", false);
user_pref("privacy.trackingprotection.allow_list.convenience.enabled", false);

// Source: 142-toolkit/142-toolkit-search-prefs.json
// Description: Search engine filtering - DDG only as default
user_pref("patch.search.engines.enabled", true);

// Source: 142-toolkit/142-toolkit-urlformatter-prefs.json
// Description: URL template variable fingerprinting reduction
user_pref("patch.privacy.urlformatter.enabled", true);

// Source: 142-toolkit/142-update-prefs.json
// Description: Runtime defense-in-depth for updater (primary disable is --disable-updater in mozconfig)
user_pref("app.update.auto", false);
user_pref("app.update.service.enabled", false);

// Source: 154-netwerk/154-netwerk-addon-origin-prefs.json
// Description: Control extension Origin header UUID leakage
user_pref("network.http.addonOriginBehavior", 0);

// Source: 190-container/190-container-fingerprint-prefs.json
// Description: Container + Fingerprint Integration (Pure Prefs, No Patch Required)
user_pref("privacy.userContext.enabled", true);
user_pref("permissions.isolateBy.userContext", true);
user_pref("privacy.fingerprintingProtection", true);
user_pref("privacy.fingerprintingProtection.overrides", "+AllTargets,-CSSPrefersColorScheme,-SiteSpecificZoom");
user_pref("privacy.resistFingerprinting.randomization.daily_reset.enabled", false);
user_pref("privacy.resistFingerprinting.randomization.daily_reset.private.enabled", false);
user_pref("network.cookie.cookieBehavior", 4);
user_pref("network.cookie.lifetimePolicy", 0);

// Source: 200-ui/200-ui-extensions-prefs.json
// Description: Force-install privacy extensions from AMO on first launch
user_pref("extensions.autoDisableScopes", 0);
user_pref("extensions.enabledScopes", 15);
user_pref("extensions.webextensions.keepStorageOnUninstall", true);
user_pref("extensions.webextensions.keepUuidOnUninstall", true);

// Source: 200-ui/200-ui-preferences-visibility-prefs.json
// Description: Hide disabled Settings categories when their underlying feature prefs are off
user_pref("patch.ui.preferences.sync.hide", true);
user_pref("patch.ui.preferences.passwords.hide", true);
user_pref("patch.ui.preferences.ai.hide", true);

// Source: 200-ui/200-ui-welcome-prefs.json
// Description: Disable Firefox onboarding/about:welcome, use pref-pane instead
user_pref("browser.aboutwelcome.enabled", false);
user_pref("startup.homepage_welcome_url", "");
user_pref("startup.homepage_welcome_url.additional", "");

// Source: 201-portable/201-portable-prefs.json
// Description: Privacy preferences for portable

// ========================================================================
// === END OF LACUNA PREFS ===
// ========================================================================