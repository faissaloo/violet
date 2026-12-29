#!/bin/sh
set -eu
cd "$(dirname "$0")"
montage controls/back.png controls/forward.png controls/up.png controls/home.png controls/grid.png controls/list.png controls/search.png controls/next.png controls/expand.png controls/desktop.png controls/docs.png controls/download.png controls/apps.png controls/trash.png controls/network.png controls/minimize.png controls/maximize.png controls/close.png -background '#313239' -tile 6x3 -geometry 228x228+12+12 control-sheet.png
montage controls/home.png controls/up.png controls/docs.png -background '#303138' -tile 3x -geometry 384x384+18+18 detail.png
montage icons/kate.png icons/kmail.png icons/elisa.png icons/kmix.png -background '#24252a' -tile 2x2 -geometry 512x512+14+14 inscriptions.png
montage controls/home.png controls/docs.png icons/elisa.png -background '#26272d' -tile 3x -geometry 560x560+11+16 closeups.png
montage icons/elisa.png icons/partitionmanager.png icons/kclock.png icons/kcalc.png -background '#24252a' -tile 2x2 -geometry 512x512+14+14 devices.png
# Lighting proof. Top row is previous, lower row current.
montage before/icons/spectacle.png before/controls/home.png before/icons/kmix.png icons/spectacle.png controls/home.png icons/kmix.png -background '#202127' -tile 3x2 -geometry 400x400+10+10 lighting.png
