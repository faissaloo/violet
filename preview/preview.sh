#!/bin/sh
set -eu
cd "$(dirname "$0")"
profile=$(mktemp -d)
capture_preview() {
 "${CHROME:-google-chrome}" --headless --disable-gpu --hide-scrollbars --user-data-dir="$profile" --force-device-scale-factor="$1" --window-size="$2" --screenshot="$PWD/$3" "file://$PWD/../index.html"
}
capture_preview 2 1800,1125 preview.png
capture_preview 1 1540,946 desktop.png
