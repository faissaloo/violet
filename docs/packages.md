# Violet packages

[Download the 0.1.0 prerelease](https://github.com/faissaloo/violet/releases/tag/v0.1.0) for **Ubuntu 24.04 amd64 with KDE Plasma 5.27**. The widgets use Qt 5 and Plasma 5 APIs. They won't load in Plasma 6.

## Install

Use an empty directory. The small `violet` package depends on matching versions of all twelve components. GitHub hosts the files separately, so give APT all thirteen files together. With the GitHub CLI installed, run

```sh
mkdir violet-0.1.0 && cd violet-0.1.0
gh release download v0.1.0 --repo faissaloo/violet --pattern '*.deb' --pattern SHA256SUMS
sha256sum -c SHA256SUMS && sudo apt install ./violet*.deb
```

For **one component**, download its file and SHA256SUMS from the release. For example, to install the wallpapers alone, run

```sh
sha256sum --ignore-missing -c SHA256SUMS && sudo apt install ./violet-wallpapers_0.1.0_all.deb
```

Each component works independently of the other Violet packages. APT resolves system dependencies from Ubuntu. This release doesn't add an APT repository or automatic updates.

| Package | How to use it |
| --- | --- |
| `violet-colors` | Choose Violet under Appearance → Colours. |
| `violet-window-decoration` | Choose Violet under Window Decorations with Aurorae available. |
| `violet-plasma-style` | Choose Violet under Plasma Style. |
| `violet-wallpapers` | Right-click the desktop and select Cherry Terrace or the solid Violet background. |
| `violet-icons` | Choose Violet under Icons. Breeze supplies missing icons. |
| `violet-live-icons` | Adds 3D models for the dock and compatible applications. |
| `violet-live-icon-tools` | Run `live-icon lookup Violet dolphin` with the models installed. |
| `violet-dock` | Launch Violet Dock from the application menu. Right-click the shelf for settings. |
| `violet-world-clock` | Add Violet World Clock from Add Widgets. |
| `violet-stereo` | Add Violet Stereo and choose a music folder. |
| `violet-audio` | Add Violet Audio and check output preferences before switching devices. |
| `violet-docs` | Open `/usr/share/doc/violet-docs/guide/DESIGN.html`. |

Installation leaves desktop preferences and autostart alone. Sign out and back in if Plasma hasn't discovered new widgets. Existing per-user installations under `~/.local` can take precedence. Run only one instance of the dock. The dock requires OpenGL ES 3 and a composited X11 or layer-shell Wayland session. Dolphin handles the trash.

Stereo and Audio start on demand over the session bus and can remain active after closing the widgets. Audio creates its preferences on first use. With PipeWire, enable PulseAudio compatibility and Bluetooth support. The default policy silences the fallback output when headphones are active. See [widget behaviour](https://github.com/faissaloo/plank-reloaded/tree/violet-wayland/violet/plasma) for details. The source installation scripts are unnecessary.

## Remove

Choose a different theme, remove active widgets and quit the dock first. Removing only the metapackage leaves explicitly installed components in place. To remove this collection after a full install, run

```sh
sudo apt remove violet violet-colors violet-window-decoration violet-plasma-style \
  violet-wallpapers violet-icons violet-live-icons violet-live-icon-tools \
  violet-dock violet-world-clock violet-stereo violet-audio violet-docs
```

Sign out to end any remaining services. Personal settings stay in your account.

## Build and verify

Use a recursive checkout, the [render environment](setup.md#project-workspace), a recent stable Rust toolchain supporting edition 2024, and the build dependencies in [debian/control](../debian/control). Install debhelper, build-essential, libgl-dev, desktop-file-utils and the listed Qt, Python, Node, GStreamer and data packages. Cargo fetches locked dependencies on the first build. Run from the project root.

```sh
mkdir -p build/debs
debian/rules clean
VIOLET_OUTPUT="$PWD/build/debs" debian/rules binary
debian/check-packages build/debs
(cd build/debs && sha256sum violet*.deb > SHA256SUMS)
```

Use an empty output directory for each version. Missing masters and live models are rendered on demand. The cache survives clean builds. After changing artwork, regenerate the corresponding masters and GLBs before packaging. Use a fresh recursive checkout for a complete rerender. The build uses catalogue aliases and requires no launcher inventory. Run the package checks on a matching Plasma host with runtime libraries installed. They simulate APT transactions, extract into a temporary directory and validate the installed files without applying a theme.
