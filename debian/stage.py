"""Build portable assets and stage only the selected Debian packages."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path.cwd() / "src"))
import catalog
import pack
import theme

dock = Path("plank-reloaded/violet")
plasma = dock / "plasma"
live = Path("build/live/Violet/scalable/apps")
names = {key: value for key, value in (catalog.direct | catalog.aliases).items()
         if not re.search(r"_[0-9A-Fa-f]{32}", key)}
models = sorted(set(names.values()))
for name in models:
    if names.setdefault(name, name) != name:
        raise ValueError(name)
for key in names:
    if not key or key.startswith(".") or "/" in key:
        raise ValueError(key)


def build():
    masters = Path("build/masters")
    masters.mkdir(parents=True, exist_ok=True)
    missing = {m for m in models if not (masters / (m + ".png")).is_file()}
    first = set(Path("src/approved.txt").read_text().split())
    for script, keys in [("miniatures.py", missing & first), ("atelier.py", missing - first),
                         ("export_live.py", missing | {m for m in models
                          if not (live / (m + ".glb")).is_file()})]:
        if keys:
            subprocess.run([".venv/bin/python", Path("src") / script, *sorted(keys)], check=True)
    theme.scheme()
    theme.decoration()
    theme.plasma_style()


def copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if Path(source).is_dir():
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.so"))
    else:
        shutil.copy(source, target)


def bridge(root, widget, audio):
    arch = os.environ["DEB_HOST_MULTIARCH"]
    inc = os.getenv("QT_INCLUDE_PATH", f"/usr/include/{arch}/qt5")
    args = (["-DVIOLET_AUDIO"] if audio else []) + ["-I"+inc, "-I"+inc+"/QtQml"]
    filename = "libvioletaudio.so" if audio else "libvioletbridge.so"
    module = widget / "contents/ui" / ("AudioBridge" if audio else "Bridge")
    lib = root / "lib" / arch / "violet" / filename
    lib.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([os.getenv("MOC", "moc"), *args, plasma/"bridge.cpp",
                        "-o", tmp+"/bridge.moc"], check=True)
        subprocess.run(["g++", "-std=c++17", "-shared", "-fPIC", *args, "-I"+tmp,
                        "-I"+inc+"/QtCore", "-I"+inc+"/QtDBus", plasma/"bridge.cpp",
                        "-o", lib, "-l:libQt5Qml.so.5", "-l:libQt5DBus.so.5",
                        "-l:libQt5Core.so.5"], check=True)
    (module / filename).symlink_to(os.path.relpath(lib, module))


def applet(root, name):
    share = root / "share"
    widget = share / "plasma/plasmoids" / ("org.violet."+name)
    copy(plasma / name, widget)
    if name == "worldclock":
        for index in ("city", "zone"):
            subprocess.run([sys.executable, plasma/f"{index}-index.py"], check=True,
                           env=dict(os.environ, XDG_DATA_HOME=str(share.resolve())))
        copy("/usr/share/doc/libgweather-4-common/copyright",
             share/"doc/violet-world-clock/libgweather-copyright")
        return
    bridge(root, widget, name == "audio")
    if name == "audio":
        bus = "org.violet.Audio"
        cmd = "/usr/lib/violet/audio/audio-start"
        copy("debian/audio-start", root/"lib/violet/audio/audio-start")
        copy(plasma/"audio_service.py", root/"lib/violet/audio/audio_service.py")
    else:
        bus = "org.mpris.MediaPlayer2.VioletStereo"
        cmd = "/usr/bin/python3 /usr/lib/violet/stereo/stereo.py"
        for file in ("artwork.py", "stereo.py", "recordings.py"):
            copy(plasma/file, root/"lib/violet/stereo"/file)
    service = share / "dbus-1/services" / (bus+".service")
    service.parent.mkdir(parents=True, exist_ok=True)
    service.write_text(f"[D-BUS Service]\nName={bus}\nExec={cmd}\n")


def install(package):
    root = Path("debian") / package / "usr"
    share = root / "share"
    icons = share / "icons/Violet"
    paths = {"violet-colors": theme.colors, "violet-plasma-style": theme.plasma,
             "violet-window-decoration": theme.aur, "violet-wallpapers": theme.wall.parents[2]}
    widgets = {"violet-audio": "audio", "violet-stereo": "music", "violet-world-clock": "worldclock"}
    if package in paths:
        source = paths[package]
        copy(source, share/source.relative_to(theme.share))
        if package == "violet-wallpapers":
            terrace = share / "wallpapers/CherryTerrace"
            copy("wallpapers/cherry-terrace.png", terrace/"contents/images/1920x1200.png")
            (terrace/"metadata.json").write_text(json.dumps({"KPlugin": {
                "Id": "CherryTerrace", "Name": "Cherry Terrace", "Version": "1.0"}}))
    elif package == "violet-icons":
        pack.output = icons
        pack.icons({m: m for m in models} | names)
        for file in ("README.md", "DESIGN.md"):
            (icons/file).unlink()
    elif package == "violet-live-icons":
        for key, model in names.items():
            target = icons / "scalable/apps" / (key+".glb")
            target.parent.mkdir(parents=True, exist_ok=True)
            if key == model:
                copy(live/target.name, target)
            else:
                target.symlink_to(model+".glb")
    elif package in widgets:
        applet(root, widgets[package])
    elif package in ("violet-dock", "violet-live-icon-tools"):
        if package == "violet-dock":
            copy(dock/"violet-dock.desktop", share/"applications/violet-dock.desktop")
        bins = ["violet-dock", "violet-settings"] if package == "violet-dock" else ["live-icon"]
        for file in bins:
            copy(dock/"target/release"/file, root/"bin"/file)
    elif package == "violet-docs":
        guide = share/"doc/violet-docs/guide"
        html = Path("DESIGN.html").read_text()
        for file in {"DESIGN.html", *re.findall(r'(?:href|src)="([^"#]+)"', html)}:
            if not Path(file).resolve().is_relative_to(Path.cwd()):
                raise ValueError(file)
            copy(file, guide/file)
    elif package != "violet":
        raise ValueError(package)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    elif sys.argv[1] == "install":
        for package in sys.argv[2:]:
            install(package)
