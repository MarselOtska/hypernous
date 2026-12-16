#!/bin/bash
# Fail closed on development signatures, missing notices and unnotarized bundles.
set -eu
app="${1:-app/build/Hypernous.app}"
test -d "$app" || { echo "Missing app bundle: $app" >&2; exit 1; }
codesign --verify --deep --strict --verbose=2 "$app"
test -s "$app/Contents/Resources/LICENSE.txt" || { echo "Missing license notice" >&2; exit 1; }
info=$(codesign -dv --verbose=4 "$app" 2>&1)
grep -q '^Authority=Developer ID Application:' <<<"$info" || { echo "Local signature only. Developer ID required for distribution." >&2; exit 1; }
test -n "${HYPERNOUS_RELEASE_TEAM:-}" || { echo "Set HYPERNOUS_RELEASE_TEAM to your Apple team ID." >&2; exit 1; }
grep -Fxq "TeamIdentifier=$HYPERNOUS_RELEASE_TEAM" <<<"$info" || { echo "Unexpected signing team." >&2; exit 1; }
grep -Eq '^CodeDirectory .*flags=.*runtime' <<<"$info" || { echo "Hardened runtime required." >&2; exit 1; }
xcrun stapler validate "$app"
spctl --assess --type execute --verbose=2 "$app"
echo "Distribution signature and notarization checks passed. Complete the privacy review separately."
