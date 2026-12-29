# Violet · KDE desktop

Violet is a desktop theme for KDE Plasma 5 with square window frames, charcoal surfaces and hand-modelled application icons. It includes the Cycles scenes, a Rust dock, Plasma widgets and an [application design guide](DESIGN.md).

![Violet desktop study with the application browser and dock](desktop.png)

## Get the complete project

```sh
git clone --recurse-submodules https://github.com/faissaloo/violet.git theming
cd theming
```

For an existing clone, run `git submodule update --init --recursive`. The [Plank fork](https://github.com/faissaloo/plank-reloaded/tree/violet-wayland/violet) contains the dock and widgets. The parent project pins a tested revision. A GitHub source ZIP omits submodule contents.

Open [index.html](index.html) or [DESIGN.html](DESIGN.html) locally for the desktop study and interactive guide. Both work offline without installing a theme. Browse the [native Qt window](docs/reference/native.png), [object sheet](docs/reference/objects.png) and [Cherry Terrace wallpaper](wallpapers/cherry-terrace.png).

## Project workspace

Work from `~/projects/theming`. Keep source and reference artwork here. The installed desktop, user preferences, inventory and private recovery files are separate from the source.

| Location | Contents |
| --- | --- |
| [DESIGN.md](DESIGN.md) and [docs](docs/) | Application guide, visual references, HTML template, generator and browser checks |
| [theme.py](theme.py) and [native_preview.py](native_preview.py) | Palette, native frames and reference window |
| [studio.py](studio.py), [icons](icons/) and [controls](controls/) | Shared Cycles setup, artwork sources in the project root and preview assets |
| [wallpapers](wallpapers/) and [courtyard.py](courtyard.py) | Cherry Terrace master, earlier studies and current scene |
| [Violet Dock](plank-reloaded/violet/README.md) and [Plasma widgets](plank-reloaded/violet/plasma/README.md) | Dock, live icon tools, settings and widget sources in the nested Plank repository |
| `build/` | Generated renders, reports, local inventory and staged packages. Preserve the pre-install inventory while launcher overrides are active. |

Use the local `.venv/bin/python` for rendering and documentation. The desktop integration scripts still use Ubuntu's `/usr/bin/python3` for Qt, GIO and D-Bus. To recreate the environment on this workstation, run the following from the project root.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-render.txt -r docs/requirements.txt
```

After editing the Markdown or template, regenerate the browser copy and check its links, images, palette and interactive controls. The check uses a temporary Chrome profile and accepts a `CHROME` executable override.

```sh
.venv/bin/python docs/build_guide.py
.venv/bin/python docs/check_guide.py
```

## Theme catalogue

Violet includes [74 additional applications](common_apps.txt) independently of which packages are installed. Each row gives a model ID, display name and alternate launcher names. Search the Collection section of the generated catalogue or view `build/collection.png` for the whole set. The application scan checks these assignments separately from the installed launchers. Adding an icon leaves the menu and installed software unchanged.

Run the local build below to produce `build/catalogue.html` with icon names and previews at ten sizes. The gallery covers applications, controls, device indicators and status frames. The inventory and coverage reports reflect the applications installed on the machine that generates them. Keep them local.

## Browser study

Open index.html locally and click an app to preview selection. Type in Search to filter the list. Use the grid and list buttons to change views. Double-click an app icon or click a sidebar or dock icon to inspect its render. Alt-click either view button to inspect its icon. Click the enlarged image or press Esc to return. Other controls are visual samples. The wallpaper and window are drawn in the browser. Opening this page leaves KDE settings unchanged.

The ten transparent icons are rendered with Blender Cycles. Run from this folder with Python and bpy 5.2.6 using `python render.py` or give individual names, e.g. `python render.py dolphin kate`. On this workstation the interpreter is `.venv/bin/python`.

Run `sh preview.sh` to capture the desktop at 3600 × 2250 (preview.png) and 1540 × 946 (desktop.png). Set CHROME to a Chromium headless shell executable for the same viewport as the supplied PNG.

## Art direction

Use square title-bar buttons and hard, stepped bevels. Application icons use textured paper, enamel, brass, wood and warm grey hardware. Any keyboard in an icon must use Programmer Dvorak. Reuse the programmer_dvorak() assembly in hardware.py. Its legends follow XKB us(dvp), with shifted punctuation and numbers at upper right. Rendering Konsole also writes keyboard.png, a front view of those same keys.

The launcher (icons/start-here.png) and both Meta keys share a solid silver version of Ubuntu’s Circle of Friends, modeled from /usr/share/pixmaps/ubuntu-logo.svg. The logo belongs to Canonical. The desktop panel is part of the mockup.

## Studio and controls

Run `python controls.py` for the 18 transparent interface assets (384 px, with Home at 896 px and Documents at 1024 px). The script also accepts specific names such as `python controls.py home search`. Both render scripts load the shared materials, studio lights and modeling functions from studio.py. Run them from this folder. The rendered PNGs and HTML work offline without Blender.

For re-rendering, this workstation has DejaVu fonts under /usr/share/fonts/truetype/dejavu and the ubuntu-wallpapers-noble package under /usr/share/backgrounds. The Spectacle prints, KMail stamp and Desktop monitor use cropped and perspective-mapped photographs from that package. The source images are Clouds by Tibor Mokánszki and Northan lights by Hajime Mizuno. The photographs and their adaptations in those three PNGs are provided under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See /usr/share/doc/ubuntu-wallpapers-noble/copyright for the package credits.

## Palette and inscriptions

The window and menu share a flat charcoal background. The desktop is solid deep violet. Palette variables are at the top of finish.css. The reflective dock and global menu are a visual study of the reference desktop. Reflections use Chromium’s box reflection support. The taskbar version can be seen in revision6.png.

Kate and Documents carry the opening page of Emily Brontë’s [Wuthering Heights](https://www.gutenberg.org/files/768/768-h/768-h.htm). Elisa’s CD references My Chemical Romance’s [Three Cheers for Sweet Revenge](https://store.warnermusic.com.au/products/three-cheers-for-sweet-revenge-deluxe-edition-cd). The rose artwork is original. KCalc shows τ = 2π, computed to nine decimal places. No audio is included.

Run `sh sheets.sh` with ImageMagick to rebuild the close-ups from the individual transparent renders.


## Detail renders

Home uses cottage.py for the door, lantern, interior shades, curtains, reflective panes and woodwork. flowers.py builds two roses on the CD booklet from 90 petal meshes. studio.py applies spatially varying colour, roughness and bump to the icon materials using object coordinates. Metal, glass, oak, fired clay, stone, cotton, paper and petals have separate finishes.

The chapter.png print texture is included. To change the page, edit typeset.py and run `python3 typeset.py` with Cairo, DejaVu Serif and Inkscape installed. Then run `python render.py kate` and `python controls.py docs` with the Blender interpreter. The source layout is in chapter.svg. The three large 1024 px renders are Kate, Documents and Elisa. They are intended for inspection at full size.

## Modern devices

Elisa uses a clear CD jewel case and a disc with angular diffraction colours. jewel.py defines the case and disc. electronics.py contains the seven-segment clock, the two-line solar scientific calculator and the M.2 2242 SSD. The clock shows the same sample time as the panel. KCalc and Partition Manager use 768 px masters. The System entry in the sidebar reuses the SSD render.

Run `python render.py elisa kclock kcalc partitionmanager` to rebuild these four icons. The assets are static renders, so the display readings stay fixed.

## Lighting and typography

Open lighting.html to compare all 29 icons. The files under before/ are the previous studio renders. The split view changes the divider position without changing the render scale. Open index.html to see the current desktop. Run `python3 verify.py` with CHROME set to the Chromium executable to test both pages.

Both revisions use Cycles. The new setup uses the CC0 interior.exr environment supplied with Blender (Greg Zaal, Poly Haven, Hotel Room), broad key and rim lights, adaptive sampling with up to 32 samples for apps and 24 for controls, and a limit of eight bounces. studio.py sets separate reflection and roughness properties for conductors and dielectrics. Spectacle’s front lens is transmissive glass over a modeled iris. The CD uses an artistic diffraction shader, and transparent overlays on the jewel case and cottage still use a mix of transparent and reflective surfaces.

The mockup uses the workstation's installed KDE fonts. The general and toolbar font is Hack 12 pt. Menu and small text use Hack 11 pt. The active title uses OCR-A 16 pt. The terminal screen also uses Hack. Device legends and printed book pages retain their own typography. These fonts are referenced locally and are not redistributed. Use the full-resolution preview PNG to see this workstation's typography on machines without the same fonts.

## Violet Dock and live models

The [Rust dock](plank-reloaded/violet/README.md) chooses Wayland or X11 automatically. Right-click the shelf to open Dock settings. Drag a pin to reorder, drag it away to unpin, or drop applications, folders and documents on the shelf. The normal KDE PNGs and the dock's live models share icon names.

After generating the application masters and running pack.py, build the dock and its model tools. Run the exporter in the theme root with the same bpy environment used for the Cycles sources.

```sh
cargo build --manifest-path plank-reloaded/violet/Cargo.toml --workspace --release --locked
.venv/bin/python export_live.py
python3 install_live.py --check
python3 install_live.py
```

The exporter writes self-contained GLBs to build/live/Violet/scalable/apps. It reduces curved surface tessellation and projects the existing Cycles artwork onto the meshes. Run it with individual model names to narrow the export. The installer validates every model and adds relative aliases from build/icons.json under the per-user icon directory. It refuses to replace a different regular file. For a deliberate single-model update, use `live-icon install Violet NAME FILE.glb`. The model files and aliases reflect the local application inventory and should stay local. KDE continues to load the PNGs. The optional live files are used by clients implementing the [live icon loader](plank-reloaded/violet/live-icons/README.md).

## Native Plasma 5 theme

The per-user installation includes an XDG icon theme, a KDE colour scheme, a Plasma desktop style, an Aurorae decoration and a solid wallpaper. The Windows Qt widget style supplies the square controls. Plasma uses 36 Violet SVG atlases. The battery widget selects a complete cell at each 10% step and superimposes a bolt when charging. Wireless and mobile signal levels, lock state and warnings use separate renders. The installer selects the same icon theme in GTK 2, 3 and 4, XSettings and GSettings. It preserves widget styles, fonts and panel layout. The native desktop uses the existing panel. The browser’s global menu and reflective dock are separate from these theme components.

The local inventory in `build/applications.csv` includes desktop IDs, original icon fields, selected model and installed lookup name. Menu candidates exclude Hidden, NoDisplay and entries restricted to other desktops. TryExec, menu rules and missing executables can further limit the actual menu. The scan covers application desktop entries, including nested Wine shortcuts and Snap exports.

`audit_apps.py` checks those entries and their actions, AppStream, autostart, application pixmaps, hicolor names, window classes and unambiguous program names. It includes bundled desktop files under the local and system opt directories, Snap commands, GUI executables in Wine and local SDK tools. It also looks for AppImage headers, toolkit libraries and graphical script imports in common executable directories. This catches standalone tools without adding menu entries. That second scan can include command-line helpers and can miss wrappers, private program directories and dynamically loaded interfaces. Programs that supply their own window or tray art can bypass theme lookup. Breeze supplies unassigned names and dynamic status symbols outside this set.

Run the following from this directory on the original machine for a clean build, before activation. Use system Python for Qt, D-Bus and Pillow. Keep the inventory from before installation while per-user overrides are active.

```sh
/usr/bin/python3 inventory.py
.venv/bin/python miniatures.py $(cat approved.txt)
.venv/bin/python atelier.py
/usr/bin/python3 pack.py
/usr/bin/python3 catalogue.py
/usr/bin/python3 audit_apps.py
/usr/bin/python3 theme.py
QT_QPA_PLATFORM=offscreen /usr/bin/python3 check_native.py
/usr/bin/python3 check_coverage.py
/usr/bin/python3 install.py check
/usr/bin/python3 install.py apply
/usr/bin/python3 check_native.py --installed
/usr/bin/python3 check_coverage.py --installed
```

The browser study above retains its original art. For the installed set, `miniatures.py` and `objects.py` provide the forty approved designs listed in `approved.txt`. All other models use `atelier.py` and the geometry modules registered in `series.py`. Use `python3 series.py signals utility_art` to list the IDs from those two modules. Run the appropriate renderer with individual model names to revise a design. The shared studio and Programmer Dvorak assembly are in `studio.py` and `hardware.py`. The catalogue in `catalog.py`, `more_names.py`, `desktop_names.py` and `application_names.py` maps desktop entries, application aliases and control names. Add new desktop IDs there if the inventory changes. The application models use original geometry. See [the revised objects](docs/reference/objects.png) for the flame-wrapped globe, folded airmail plane and other custom tools. Third-party names remain with their owners. Keep the machine-specific output local.

The installer refuses to overwrite existing theme packages. It writes a private backup under `~/.local/state/violet-kde` and creates or updates user launchers for absolute, absent or shared icon fields. Only Icon fields change. Per-user copies can shadow later package changes. Review the inventory after launcher updates, especially if a package moves or is removed. No system launchers are edited.

To return to the previous appearance and restore affected launchers, run this from the project folder in the same desktop session.

```sh
/usr/bin/python3 install.py restore
```

Restore keeps later edits to affected settings and skips modified launchers. It leaves the theme files available in System Settings. The backup path is recorded in `~/.local/state/violet-kde/latest`.

For frame-only revisions, regenerate with `/usr/bin/python3 theme.py` and update the installed Violet artwork with `/usr/bin/python3 refresh_frames.py`. If Plasma retains its old frame cache, switch the Plasma style to default and back to Violet. Run `/usr/bin/python3 native_preview.py` on X11 to show and capture the temporary Qt test window. The capture covers just its frame rectangle.

To revise existing application artwork, render the named masters with Blender, run `/usr/bin/python3 refresh_icons.py firefox telegram-desktop_telegram-desktop` to rebuild their ten sizes and corresponding dock meshes, and check the catalogue. Repeat the refresh command with `--install` to back up and replace just those assets and notify the KDE icon loader. Use model names from the inventory. The mesh step runs only if the separate live models are installed.


## Checking a missing icon

Check both the toolkit setting and the requested name. Compare `gtk-query-settings gtk-icon-theme-name`, `gsettings get org.gnome.desktop.interface icon-theme` and `kreadconfig5 --group Icons --key Theme`. Run the two installed checks above. The GTK check verifies the resolved files at all ten sizes, reads the installed widget and service icon declarations, reports observed KDE cache misses, and renders the Plasma atlases. Reopen a GTK application that cached the former theme.

PulseAudio Volume Control uses `multimedia-volume-control` for System Sounds and `audio-card` when a stream supplies no icon metadata. Two such streams share the same sound card even when their application names differ. No stream properties or audio routing settings are modified.

## Updating the application inventory

Run `/usr/bin/python3 rescan.py` to list new and removed launchers. Check the proposed assignments and add missing program identities in `application_names.py`. Register their geometry in a module listed in `series.py`. Use `/usr/bin/python3 rescan.py --merge` to merge the changes into the original inventory. This keeps the pre-installation icon fields for existing launchers and records retired IDs separately. Render the new models, export their dock meshes and rebuild the pack and catalogue before checking the new names.

This machine's in-place extension uses the pre-update snapshots in `build/common` for the collection and `build/apps` for the earlier release. Run `/usr/bin/python3 extend.py check --icons-only` to compare the staged icons with the active installation. It verifies the preserved artwork and dock models. Running `/usr/bin/python3 extend.py apply --icons-only` backs up changed files and updates the icon files without applying desktop settings or editing launchers. VS Code uses the launcher name `code`. The original source document is preserved under `sourcefile`. Run both installed toolkit checks and `/usr/bin/python3 audit_apps.py --installed` afterwards.
