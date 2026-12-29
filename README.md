# Violet

A KDE Plasma 5 desktop with charcoal window frames, violet highlights and hand-modelled icons. The icons are rendered in Blender Cycles and double as 3D models on the dock.

![Violet desktop with Audio on the left, World Clock and Stereo in album view on the right, and a 3D dock below Cherry Terrace](docs/screenshots/violet-desktop-album-view.png)

[Cherry Terrace wallpaper](wallpapers/cherry-terrace.png) · [Icon gallery](docs/reference/objects.png) · [Design language](DESIGN.md)

<details>
<summary>Compare the earlier World Clock dial</summary>

![Earlier Violet desktop with a larger globe, white time digits and city times along the bottom of the widget](docs/screenshots/world-clock-earlier.png)

</details>

## Get started

[Download Ubuntu 24.04 packages](https://github.com/faissaloo/violet/releases/tag/v0.1.0) · [Install the full desktop or individual components](docs/packages.md)

```sh
git clone --recurse-submodules https://github.com/faissaloo/violet.git
cd violet
```

Open `index.html` locally to browse the desktop study without changing your settings. The recursive clone also fetches the dock and widgets.

- [Build, install or restore the theme](docs/setup.md)
- [Set up Violet Dock on Wayland or X11](https://github.com/faissaloo/plank-reloaded/tree/violet-wayland/violet)
- [Add World Clock, Stereo and Audio](https://github.com/faissaloo/plank-reloaded/tree/violet-wayland/violet/plasma)
- [Render the icons and explore the artwork credits](docs/artwork.md)
