# Building and installing Violet

[Back to Violet](../README.md) · [Build the theme](#native-plasma-5-theme) · [Restore](#restore-the-previous-theme) · [Dock](#violet-dock-and-live-models) · [Troubleshooting](#checking-a-missing-icon)

Start with a [recursive clone](../README.md#get-started). If you already cloned the repository, run `git submodule update --init --recursive` to fetch the dock and widgets. For a preview without changing your desktop, open [index.html](../index.html) locally.

## Project workspace

Run commands from the repository root, such as `~/projects/theming`. Keep source and reference artwork here. The installed desktop, user preferences, inventory and private recovery files are separate from the source.

| Location | Contents |
| --- | --- |
| [DESIGN.md](../DESIGN.md) and [docs](../docs/) | Application guide, visual references, HTML template, generator and browser checks |
| [src/theme.py](../src/theme.py) and [src/native_preview.py](../src/native_preview.py) | Palette, native frames and reference window |
| [src/studio.py](../src/studio.py), [icons](../preview/icons/) and [controls](../preview/controls/) | Shared Cycles setup, artwork sources in `src/` and preview assets |
| [wallpapers](../wallpapers/) and [src/courtyard.py](../src/courtyard.py) | Cherry Terrace master, earlier studies and current scene |
| [Violet Dock](https://github.com/faissaloo/plank-reloaded/blob/violet-wayland/violet/README.md) and [Plasma widgets](https://github.com/faissaloo/plank-reloaded/blob/violet-wayland/violet/plasma/README.md) | Dock, live icon tools, settings and widget sources in the nested Plank repository |
| `build/` | Generated renders, reports, local inventory and staged packages. Preserve the pre-install inventory while launcher overrides are active. |

Use the local `.venv/bin/python` for rendering and documentation. The desktop integration scripts still use Ubuntu's `/usr/bin/python3` for Qt, GIO and D-Bus. To recreate the environment on this workstation, run the following from the project root.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r src/requirements-render.txt -r docs/requirements.txt
```

After editing the Markdown or template, regenerate the browser copy and check its links, images, palette and interactive controls. The check uses a temporary Chrome profile and accepts a `CHROME` executable override.

```sh
.venv/bin/python docs/build_guide.py
.venv/bin/python docs/check_guide.py
```

## Theme catalogue

Violet includes [74 additional applications](../src/common_apps.txt) independently of which packages are installed. Each row gives a model ID, display name and alternate launcher names. Search the Collection section of the generated catalogue or view `build/collection.png` for the whole set. The application scan checks these assignments separately from the installed launchers. Adding an icon leaves the menu and installed software unchanged.

Run the local build below to produce `build/catalogue.html` with icon names and previews at ten sizes. The gallery covers applications, controls, device indicators and status frames. The inventory and coverage reports reflect the applications installed on the machine that generates them. Keep them local.

## Native Plasma 5 theme

The per-user installation includes an XDG icon theme, a KDE colour scheme, a Plasma desktop style, an Aurorae decoration and a solid wallpaper. Install the [Violet Qt and GTK styles](../src/styles/README.md) separately for square, bevelled application controls. Plasma uses 36 Violet SVG atlases. The battery widget selects a complete cell at each 10% step and superimposes a bolt when charging. Wireless and mobile signal levels, lock state and warnings use separate renders. The installer selects the same icon theme in GTK 2, 3 and 4, XSettings and GSettings. It preserves widget styles, fonts and panel layout. The native desktop uses the existing panel. The browser’s global menu and reflective dock are separate from these theme components.

The local inventory in `build/applications.csv` includes desktop IDs, original icon fields, selected model and installed lookup name. Menu candidates exclude Hidden, NoDisplay and entries restricted to other desktops. TryExec, menu rules and missing executables can further limit the actual menu. The scan covers application desktop entries, including nested Wine shortcuts and Snap exports.

`src/audit_apps.py` checks those entries and their actions, AppStream, autostart, application pixmaps, hicolor names, window classes and unambiguous program names. It includes bundled desktop files under the local and system opt directories, Snap commands, GUI executables in Wine and local SDK tools. It also looks for AppImage headers, toolkit libraries and graphical script imports in common executable directories. This catches standalone tools without adding menu entries. That second scan can include command-line helpers and can miss wrappers, private program directories and dynamically loaded interfaces. Programs that supply their own window or tray art can bypass theme lookup. Breeze supplies unassigned names and dynamic status symbols outside this set.

These commands describe the original Ubuntu workstation build. The icon mappings and checks depend on the local application inventory. Review the check output before applying any changes. Use system Python for Qt, D-Bus and Pillow. Keep the inventory from before installation while per-user overrides are active.

```sh
/usr/bin/python3 src/inventory.py
.venv/bin/python src/miniatures.py $(cat src/approved.txt)
.venv/bin/python src/atelier.py
/usr/bin/python3 src/pack.py
/usr/bin/python3 src/catalogue.py
/usr/bin/python3 src/audit_apps.py
/usr/bin/python3 src/theme.py
QT_QPA_PLATFORM=offscreen /usr/bin/python3 src/check_native.py
/usr/bin/python3 src/check_coverage.py
/usr/bin/python3 src/install.py check
```

### Apply the theme

After the checks pass, run these commands as the desktop user. This changes the active theme and creates per-user launcher overrides.

```sh
/usr/bin/python3 src/install.py apply
/usr/bin/python3 src/check_native.py --installed
/usr/bin/python3 src/check_coverage.py --installed
```

The [browser study](artwork.md#browser-study) retains its original art. For the installed set, `src/miniatures.py` and `src/objects.py` provide the forty approved designs listed in `src/approved.txt`. All other models use `src/atelier.py` and the geometry modules registered in `src/series.py`. Use `python3 src/series.py signals utility_art` to list the IDs from those two modules. Run the appropriate renderer with individual model names to revise a design. The shared studio and Programmer Dvorak assembly are in `src/studio.py` and `src/hardware.py`. The catalogue in `src/catalog.py`, `src/more_names.py`, `src/desktop_names.py` and `src/application_names.py` maps desktop entries, application aliases and control names. Add new desktop IDs there if the inventory changes. The application models use original geometry. See [the revised objects](../docs/reference/objects.png) for the flame-wrapped globe, folded airmail plane and other custom tools. Third-party names remain with their owners. Keep the machine-specific output local.

The installer refuses to overwrite existing theme packages. It writes a private backup under `~/.local/state/violet-kde` and creates or updates user launchers for absolute, absent or shared icon fields. Only Icon fields change. Per-user copies can shadow later package changes. Review the inventory after launcher updates, especially if a package moves or is removed. No system launchers are edited.

### Restore the previous theme

To return to the previous appearance and restore affected launchers, run this from the project folder in the same desktop session.

```sh
/usr/bin/python3 src/install.py restore
```

Restore keeps later edits to affected settings and skips modified launchers. It leaves the theme files available in System Settings. The backup path is recorded in `~/.local/state/violet-kde/latest`.

### Refresh individual assets

For frame-only revisions, regenerate with `/usr/bin/python3 src/theme.py` and update the installed Violet artwork with `/usr/bin/python3 src/refresh_frames.py`. If Plasma retains its old frame cache, switch the Plasma style to default and back to Violet. Run `/usr/bin/python3 src/native_preview.py` on X11 to show and capture the temporary Qt test window. The capture covers just its frame rectangle.

To revise existing application artwork, render the named masters with Blender, run `/usr/bin/python3 src/refresh_icons.py firefox telegram-desktop_telegram-desktop` to rebuild their ten sizes and corresponding dock meshes, and check the catalogue. Repeat the refresh command with `--install` to back up and replace just those assets and notify the KDE icon loader. Use model names from the inventory. The mesh step runs only if the separate live models are installed.

To refresh the complete catalogue after rendering all masters, use `/usr/bin/python3 src/refresh_icons.py --all-artwork`. This also rebuilds the embedded Plasma icon sheets. After checking the staged artwork and live meshes, add `--install` to back up and replace the artwork in the current installation. Restart Violet Dock to reload cached textures.

## Violet Dock and live models

The [Plasma widget guide](https://github.com/faissaloo/plank-reloaded/blob/violet-wayland/violet/plasma/README.md) covers World Clock, Stereo and Audio separately.

The [Rust dock](https://github.com/faissaloo/plank-reloaded/blob/violet-wayland/violet/README.md) chooses Wayland or X11 automatically. Right-click the shelf to open Dock settings. Drag a pin to reorder, drag it away to unpin, or drop applications, folders and documents on the shelf. The normal KDE PNGs and the dock's live models share icon names.

After generating the application masters and running src/pack.py, build the dock and its model tools. Run the exporter in the theme root with the same bpy environment used for the Cycles sources.

```sh
cargo build --manifest-path plank-reloaded/violet/Cargo.toml --workspace --release --locked
.venv/bin/python src/export_live.py
python3 src/install_live.py --check
python3 src/install_live.py
```

The exporter writes self-contained GLBs to build/live/Violet/scalable/apps. It reduces curved surface tessellation and projects the existing Cycles artwork onto the meshes. Run it with individual model names to narrow the export. The installer validates every model and adds relative aliases from build/icons.json under the per-user icon directory. It refuses to replace a different regular file. For a deliberate single-model update, use `live-icon install Violet NAME FILE.glb`. The model files and aliases reflect the local application inventory and should stay local. KDE continues to load the PNGs. The optional live files are used by clients implementing the [live icon loader](https://github.com/faissaloo/plank-reloaded/blob/violet-wayland/violet/live-icons/README.md).

## Checking a missing icon

Check both the toolkit setting and the requested name. Compare `gtk-query-settings gtk-icon-theme-name`, `gsettings get org.gnome.desktop.interface icon-theme` and `kreadconfig5 --group Icons --key Theme`. Run the two installed checks above. The GTK check verifies the resolved files at all ten sizes, reads the installed widget and service icon declarations, reports observed KDE cache misses, and renders the Plasma atlases. Reopen a GTK application that cached the former theme.

PulseAudio Volume Control uses `multimedia-volume-control` for System Sounds and `audio-card` when a stream supplies no icon metadata. Two such streams share the same sound card even when their application names differ. No stream properties or audio routing settings are modified.

## Updating the application inventory

Run `/usr/bin/python3 src/rescan.py` to list new and removed launchers. Check the proposed assignments and add missing program identities in `src/application_names.py`. Register their geometry in a module listed in `src/series.py`. Use `/usr/bin/python3 src/rescan.py --merge` to merge the changes into the original inventory. This keeps the pre-installation icon fields for existing launchers and records retired IDs separately. Render the new models, export their dock meshes and rebuild the pack and catalogue before checking the new names.

This machine's in-place extension uses the pre-update snapshots in `build/common` for the collection and `build/apps` for the earlier release. Run `/usr/bin/python3 src/extend.py check --icons-only` to compare the staged icons with the active installation. It verifies the preserved artwork and dock models. Running `/usr/bin/python3 src/extend.py apply --icons-only` backs up changed files and updates the icon files without applying desktop settings or editing launchers. VS Code uses the launcher name `code`. The original source document is preserved under `sourcefile`. Run both installed toolkit checks and `/usr/bin/python3 src/audit_apps.py --installed` afterwards.

When a newly inventoried application shares a generic icon name, use `/usr/bin/python3 src/extend.py check --new-launchers` to review the new desktop files that need their own icon field. The corresponding `apply --new-launchers` command includes these icon fields in the artwork update. It refuses changes to launchers already present in the baseline snapshot. Existing command lines and desktop settings are preserved.
