# Violet artwork and credits

[Back to Violet](../README.md) · [Design language](../DESIGN.md) · [Renderer setup](setup.md#project-workspace)

![A cottage, a printed page and a CD case rendered in Blender](../preview/closeups.png)

Run commands from the repository root. For the native desktop theme and its complete icon catalogue, follow the [build guide](setup.md#native-plasma-5-theme).

## Desktop icons on the dock

For a freestanding model, set the elevation, yaw and bottom clearance in [stance.py](../src/stance.py). Rotate around the vertical first. Use a shallow elevation that reveals the top and keeps the base on the shelf. Measure clearance in the dock’s 76-pixel reference frame. Allow for the individual pin offsets in `plank-reloaded/violet/src/pins.rs`. The studio measures the projected geometry after modifiers and applies the same framing to the Cycles image and live mesh. Handheld and flying objects can keep a deliberate diagonal in their own builders.

After rendering the affected masters, use `/usr/bin/python3 src/refresh_icons.py --stance` to rebuild the dock set. With live models enabled, run `/usr/bin/python3 src/check_stance.py` to check the shelf line, image bounds and embedded textures. Both commands also accept individual model names in place of the full set. Inspect the results at dock size before running `/usr/bin/python3 src/refresh_icons.py --stance --install`. Restart Violet Dock to reload its cached meshes.

## Browser study

Open [index.html](../index.html) locally and click an app to preview selection. Type in Search to filter the list. Use the grid and list buttons to change views. Double-click an app icon or click a sidebar or dock icon to inspect its render. Alt-click either view button to inspect its icon. Click the enlarged image or press Esc to return. Other controls are visual samples. The wallpaper and window are drawn in the browser. Opening this page leaves KDE settings unchanged.

The ten transparent icons are rendered with Blender Cycles. Run from the repository root with Python and bpy 5.2.6 using `.venv/bin/python src/render.py` or give individual names, e.g. `.venv/bin/python src/render.py dolphin kate`.

Run `sh preview/preview.sh` to capture the desktop at 3600 × 2250 (preview/preview.png) and 1540 × 946 (preview/desktop.png). Set CHROME to a Chromium headless shell executable for the same viewport as the supplied PNG.

## Art direction and credits

Use square title-bar buttons and hard, stepped bevels. Application icons use textured paper, enamel, brass, wood and warm grey hardware. Any keyboard in an icon must use Programmer Dvorak. Reuse the programmer_dvorak() assembly in `src/hardware.py`. Its legends follow XKB us(dvp), with shifted punctuation and numbers at upper right. Rendering Konsole also writes preview/keyboard.png, a front view of those same keys.

The launcher (preview/icons/start-here.png) and both Meta keys share a solid silver version of Ubuntu’s Circle of Friends, modeled from /usr/share/pixmaps/ubuntu-logo.svg. The logo belongs to Canonical. The desktop panel is part of the mockup.

## Studio and controls

Run `.venv/bin/python src/controls.py` for the 18 transparent interface assets (384 px, with Home at 896 px and Documents at 1024 px). The script also accepts specific names such as `.venv/bin/python src/controls.py home search`. Both render scripts load the shared materials, studio lights and modeling functions from `src/studio.py`. Run them from the repository root. The rendered PNGs and HTML work offline without Blender.

For re-rendering, this workstation has DejaVu fonts under /usr/share/fonts/truetype/dejavu and the ubuntu-wallpapers-noble package under /usr/share/backgrounds. The Spectacle prints, KMail stamp and Desktop monitor use cropped and perspective-mapped photographs from that package. The source images are Clouds by Tibor Mokánszki and Northan lights by Hajime Mizuno. The photographs and their adaptations in those three PNGs are provided under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See /usr/share/doc/ubuntu-wallpapers-noble/copyright for the package credits.

## Palette and inscriptions

The window and menu share a flat charcoal background. The browser study uses a solid deep violet desktop. Palette variables are at the top of `preview/finish.css`. The reflective dock and global menu are a visual study of the reference desktop. Reflections use Chromium’s box reflection support. See the [earlier taskbar study](../preview/revision6.png).

Kate and Documents carry the opening page of Emily Brontë’s [Wuthering Heights](https://www.gutenberg.org/files/768/768-h/768-h.htm). Elisa’s CD references My Chemical Romance’s [Three Cheers for Sweet Revenge](https://store.warnermusic.com.au/products/three-cheers-for-sweet-revenge-deluxe-edition-cd). The rose artwork is original. KCalc shows τ = 2π, computed to nine decimal places. No audio is included.

Run `sh preview/sheets.sh` with ImageMagick to rebuild the close-ups from the individual transparent renders.


## Detail renders

Home uses src/cottage.py for the door, lantern, interior shades, curtains, reflective panes and woodwork. src/flowers.py builds two roses on the CD booklet from 90 petal meshes. src/studio.py applies spatially varying colour, roughness and bump to the icon materials using object coordinates. Metal, glass, oak, fired clay, stone, cotton, paper and petals have separate finishes.

The preview/chapter.png print texture is included. To change the page, edit src/typeset.py and run `python3 src/typeset.py` with Cairo, DejaVu Serif and Inkscape installed. Then run `.venv/bin/python src/render.py kate` and `.venv/bin/python src/controls.py docs` with the Blender interpreter. The source layout is in `preview/chapter.svg`. The three large 1024 px renders are Kate, Documents and Elisa. They are intended for inspection at full size.

## Modern devices

Elisa uses a clear CD jewel case and a disc with angular diffraction colours. src/jewel.py defines the case and disc. src/electronics.py contains the seven-segment clock, the two-line solar scientific calculator and the M.2 2242 SSD. The clock shows the same sample time as the panel. KCalc and Partition Manager use 768 px masters. The System entry in the sidebar reuses the SSD render.

Run `.venv/bin/python src/render.py elisa kclock kcalc partitionmanager` to rebuild these four icons. The assets are static renders, so the display readings stay fixed.

## Lighting and typography

Open [preview/lighting.html](../preview/lighting.html) to compare all 29 icons. The files under preview/before/ are the previous studio renders. The split view changes the divider position without changing the render scale. Open index.html to see the current desktop. Run `python3 src/verify.py` with CHROME set to the Chromium executable to test both pages.

Both revisions use Cycles. The new setup uses the CC0 interior.exr environment supplied with Blender (Greg Zaal, Poly Haven, Hotel Room), broad key and rim lights, adaptive sampling with up to 32 samples for apps and 24 for controls, and a limit of eight bounces. src/studio.py sets separate reflection and roughness properties for conductors and dielectrics. Spectacle’s front lens is transmissive glass over a modeled iris. The CD uses an artistic diffraction shader, and transparent overlays on the jewel case and cottage still use a mix of transparent and reflective surfaces.

The mockup uses the workstation's installed KDE fonts. The general and toolbar font is Hack 12 pt. Menu and small text use Hack 11 pt. The active title uses OCR-A 16 pt. The terminal screen also uses Hack. Device legends and printed book pages retain their own typography. These fonts are referenced locally and are not redistributed. Use the full-resolution preview PNG to see this workstation's typography on machines without the same fonts.
