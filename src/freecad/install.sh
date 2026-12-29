#!/bin/sh
# Run src/freecad/install.sh to associate FreeCAD documents and backups with
# the FreeCAD Snap. Pass another installed desktop ID for a different package.
set -eu
cd "$(dirname "$0")"
desktop=${1:-freecad_freecad.desktop}
data=${XDG_DATA_HOME:-"$HOME/.local/share"}
mime=application/x-extension-fcstd

/usr/bin/python3 - "$desktop" <<'PY'
import sys
from gi.repository import Gio

if not Gio.DesktopAppInfo.new(sys.argv[1]):
    sys.exit(f"FreeCAD launcher {sys.argv[1]} was not found")
PY

install -Dm644 local-freecad-documents.xml "$data/mime/packages/local-freecad-documents.xml"
update-mime-database "$data/mime"
xdg-mime default "$desktop" "$mime"
if command -v kbuildsycoca5 >/dev/null; then
    kbuildsycoca5
fi
