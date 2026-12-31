#!/usr/bin/env bash
# Build on macOS without touching the system SDK or installing on a device.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$root"
[[ "$(uname -s)" == Darwin ]] || { echo "macOS with Xcode is required for this iOS build." >&2; exit 2; }
for tool in xcodebuild xcrun python3 cargo rustup; do
  command -v "$tool" >/dev/null || { echo "Missing: $tool" >&2; exit 2; }
done
xcrun --sdk iphoneos --show-sdk-version
[[ ! -e dist/GeckoPrivacyLab.xcarchive ]] || { echo "Remove or move the old archive first." >&2; exit 2; }
git submodule update --init --depth 1 -- engine/firefox
./tools/development/update-gecko.sh
./tools/development/apply-patches.sh </dev/null
./tools/development/build-deps.sh
bash ./tools/development/build-gecko.sh
mkdir -p dist
xcodebuild archive -project browser/Reynard.xcodeproj -scheme Reynard \
  -destination 'generic/platform=iOS' -configuration Release \
  -archivePath dist/GeckoPrivacyLab.xcarchive CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO
test -f 'dist/GeckoPrivacyLab.xcarchive/Products/Applications/Gecko Privacy Lab.app/Frameworks/XUL'
