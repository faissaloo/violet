# Violet application styles

Violet supplies a Qt Widgets style for Qt 5 and 6, a GTK 3 and 4 theme and a GTK 2 colour and spacing fallback. Qt uses the Windows style for native geometry, text and uncustomised controls. GTK uses the toolkit's built-in dark assets. Both use square raised buttons, recessed fields and violet focus indicators. KWin draws the matching title bars through the separate Violet Aurorae decoration.

## Install on Plasma 5

On Ubuntu, use the system compiler, qtbase5-dev, qt6-base-dev, python3-gi, qdbus, the KDE GTK configuration module and the desktop user's systemd session. Run these commands from the repository root as the desktop user.

```sh
src/styles/build.sh
src/styles/manage.py apply
```

The installer places both plugins under `~/.local/lib/violet-qt/styles`, installs the GTK theme under the XDG data directory and links it into `~/.themes`. It records the original selections in the XDG state directory under `violet-kde/widget-styles.json`. It temporarily disables the previous QTStep header bar import in user GTK stylesheets. Reapply after rebuilding to update the files.

Reopen applications to refresh GTK. Sign out and back in to give all launchers the Qt plugin path. The Plasma startup script sets the default Qt style override while Violet is selected so Qt 6 apps on Plasma 5 also use it. A Qt 6 diagnostic about skipping the Qt 5 binary in the shared directory is harmless if Violet loads. Apps with bundled toolkits, sandbox restrictions, libadwaita or custom controls may keep their own appearance.

After installing the main theme and generating its inventory, check Qt style selection, all four title bar states and icon resolution with the following command.

```sh
/usr/bin/python3 src/check_native.py --installed --quick --widgets
```

## Restore

Run `src/styles/manage.py restore` separately from the main theme restore and sign out and back in. This restores the previous widget selections and QTStep imports and removes the session hook. The style files remain available for reuse.
