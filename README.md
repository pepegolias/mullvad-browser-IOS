# Gecko Privacy Lab for iOS

Experimental, unofficial source port inspired by Mullvad Browser. The UIKit
host and Gecko bridge are adapted from Onion Cider and Reynard. This is not a
Mullvad release, a Tor browser, or an anonymity claim.

* Works toward the Gecko/GeckoView path using the pinned Firefox submodule and
  iOS patches, not WKWebView. The intended app path does not wait on Tor or
  configure its SOCKS proxy. It uses the device's normal network routing:
  without a VPN, sites see your network's public IP address.
* Boot-time and app defaults include Mullvad DNS-over-HTTPS, HTTPS-only mode,
  tracking protection, and disabled search suggestions. The engine profile
  explicitly sets fingerprinting resistance, disables WebRTC and telemetry
  upload preferences, and disables JIT/WebAssembly for this experiment. These
  settings are not equivalent to Mullvad's full mitigation set and are not
  evidence of zero network requests. Tabs, data storage and add-ons retain
  the inherited app behavior; no private-session or installed-add-on parity
  is claimed.
* Sources: Onion Cider commit
  [4a2feabd](https://github.com/tladesignz/onion-cider/commit/4a2feabd1c89f966d9178a2ac8e7b8d007fb880e);
  Mullvad desktop [profile reference](https://github.com/mullvad/mullvad-browser/blob/75a5d3fb8abea0138d886e77c1ca891623250023/browser/app/profile/000-mullvad-browser.js).
  Keep the Onion Cider GPL-3.0 and Gecko/MPL-2.0 license notices included here.

## Build and validation status

Python source checks: `python3 tools/port/static-tests.py -v`.
These do not compile Swift, Gecko, or prove the runtime policy.

On a Mac with Xcode and the iOS SDK the intended entry point is
`tools/port/build-unsigned.sh` from a Git checkout (the accompanying bundle
contains the original submodule refs). It requests an unsigned archive for
arm64. No SDK modification, private signing profiles or installation steps
are part of that build entry point. An unsigned archive is not installable.
The inherited iOS Gecko bridge still needs review against Apple-supported
APIs before a signed or distributed version. If Gecko does not build with a
given Xcode/SDK, use a verified compatible build environment rather than
modifying the system SDK.

Pending: Xcode compile/link, actual rendering on a device, DNS/VPN behavior,
sandbox and privacy tests, compatibility and distribution. Do not use as a
daily browser or as a replacement for Tor/Mullvad for sensitive activity.
See [upstream notes](docs/ONION-CIDER-UPSTREAM.md) for provenance only; its
distribution scripts/settings are not part of this port's build verification.
