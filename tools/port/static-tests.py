"""Source-level regression checks. These are not iOS runtime tests."""
from pathlib import Path
import plistlib
import re
import unittest

root = Path(__file__).resolve().parents[2]
def read(path):
    return (root / path).read_text()
def swift(path):
    return read('browser/Reynard/' + path)

class PortChecks(unittest.TestCase):
    def test_gecko_not_webkit_entry(self):
        self.assertIn('GeckoRuntime.main(', swift('main.swift'))
        self.assertNotIn('JITController.shared.start()', swift('main.swift'))
        self.assertNotIn('sandbox_extension_issue_file', swift('main.swift'))
        config = read('browser/Configuration/Reynard.xcconfig')
        self.assertIn('/engine/firefox/obj-aarch64-apple-ios/dist', config)
        self.assertIn('APP_DISPLAY_NAME = Gecko Privacy Lab', config)
        self.assertIn('Frameworks/XUL', read('tools/port/build-unsigned.sh'))
        self.assertIn('security.sandbox.content.level", 1', read('patches/mobile/ios/app/mobile.js.patch'))

    def test_no_tor_startup_or_swift_package(self):
        scene = swift('SceneDelegate.swift')
        self.assertIn('window = browserWindow.window', scene)
        self.assertNotIn('getStartWindow', scene)
        self.assertFalse((root / 'browser/Reynard/Tor-Extensions.swift').exists())
        project = read('browser/Reynard.xcodeproj/project.pbxproj')
        self.assertNotIn('TorManager', project)
        self.assertIn('DNSOverHTTPSPreferencesViewController()', swift(
            'Client/Interface/Library/Settings/Sections/Privacy/PrivacySettingsSection.swift'))

    def test_boot_preferences_and_doh_ui_are_consistent(self):
        patch = read('patches/mobile/ios/app/mobile.js.patch')
        expected = {'network.proxy.type': '0', 'network.trr.mode':'3',
            'network.trr.uri': '"https://dns.mullvad.net/dns-query"',
            'privacy.resistFingerprinting':'true', 'media.peerconnection.enabled':'false',
            'toolkit.telemetry.enabled':'false', 'datareporting.healthreport.uploadEnabled':'false',
            'dom.security.https_only_mode':'true', 'javascript.options.ion':'false'}
        for key, val in expected.items():
            self.assertEqual([val], re.findall(r'^\+pref\("' + re.escape(key) + r'", (.*)\);$', patch, re.M),key)
        app_prefs = swift('Client/Preferences/BrowserPreferences.swift')
        self.assertIn('SecureDNSProvider.mullvad.rawValue', app_prefs)
        self.assertIn('DNSOverHTTPSProtectionLevel.maxProtection.rawValue', app_prefs)
        self.assertIn('key("SearchSettings", "showSearchSuggestions"): false', app_prefs)

    def test_app_identity_and_helper_entitlements(self):
        info = plistlib.loads((root/'browser/Reynard/Resources/Info.plist').read_bytes())
        schemes = info['CFBundleURLTypes'][0]['CFBundleURLSchemes']
        self.assertIn('geckoprivacylab', schemes)
        self.assertNotIn('reynard', schemes)
        self.assertIn('geckoprivacylab://open', read('browser/Extensions/OpenIn/OpenInViewController.swift'))
        helper = plistlib.loads((root/'browser/Helper/Entitlements/Reynard-Helper.entitlements').read_bytes())
        self.assertNotIn('get-task-allow', helper)

if __name__ == '__main__':
    unittest.main()
