#!/usr/bin/python3
"""Install or restore the per-user Violet widget styles on Plasma 5."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import NamedTemporaryFile

from gi.repository import Gio

src = Path(__file__).resolve().parent
home = Path.home()
config = Path(os.getenv('XDG_CONFIG_HOME', home / '.config'))
data = Path(os.getenv('XDG_DATA_HOME', home / '.local/share'))
state = Path(os.getenv('XDG_STATE_HOME', home / '.local/state')) / 'violet-kde/widget-styles.json'
plugin = home / '.local/lib/violet-qt'
startup = config / 'plasma-workspace/env/violet-widgets.sh'
gtk = ['qdbus', 'org.kde.kded5', '/modules/gtkconfig', 'org.kde.GtkConfig.']
qtstep = re.compile(r'''(?m)^\s*@import ["']qtstep\.css["'];[ \t]*$''')
marker = '/* Violet temporarily replaces the QTStep header bar. */'


def write(path, content, mode=0o600):
    if path.is_symlink():
        raise ValueError(f'Refusing to replace symlink {path}')
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(content)
        os.fchmod(f.fileno(), mode)
    os.replace(f.name, path)


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def gtk_theme():
    return output(*gtk[:-1], gtk[-1] + 'gtkTheme')


def qt_style():
    return output('kreadconfig5', '--file', 'kdeglobals', '--group', 'KDE', '--key', 'widgetStyle')


def assets():
    styles = src.parents[1] / 'build/violet-qt/styles'
    plugins = list(styles.glob('violet-qt[56].so'))
    if not plugins:
        raise SystemExit('Run src/styles/build.sh first')
    dest = data / 'themes/Violet'
    if dest.exists() and not (dest / '.violet-widgets').exists():
        raise FileExistsError(dest)
    if startup.exists() and not state.exists():
        raise FileExistsError(startup)
    legacy = home / '.themes/Violet'
    if legacy.exists() and legacy.resolve() != dest.resolve():
        raise FileExistsError(legacy)
    for lib in plugins:
        write(plugin / 'styles' / lib.name, lib.read_bytes(), 0o755)
    for path in (src / 'Violet').rglob('*'):
        if path.is_file():
            write(dest / path.relative_to(src / 'Violet'), path.read_bytes(), 0o644)
    write(dest / '.violet-widgets', b'')
    legacy.parent.mkdir(exist_ok=True)
    if not legacy.is_symlink():
        legacy.symlink_to(dest, target_is_directory=True)


def session(restore):
    values = dict(line.split('=', 1) for line in output('systemctl', '--user', 'show-environment').splitlines() if '=' in line)
    paths = [p for p in values.get('QT_PLUGIN_PATH', '').split(':') if p and p != str(plugin)]
    if not restore:
        paths.insert(0, str(plugin))
    changes = {'QT_PLUGIN_PATH': ':'.join(paths)}
    if values.get('QT_STYLE_OVERRIDE', '') in ('', 'Violet'):
        changes['QT_STYLE_OVERRIDE'] = '' if restore else 'Violet'
    subprocess.run(['dbus-update-activation-environment', '--systemd',
                    *(f'{k}={v}' for k, v in changes.items())], check=True)
    empty = [k for k, v in changes.items() if not v]
    if empty:
        subprocess.run(['systemctl', '--user', 'unset-environment', *empty], check=True)


def configure(restore):
    if os.geteuid() == 0:
        raise SystemExit('Run as the desktop user')
    if restore and not state.exists():
        return
    current = gtk_theme()
    interface = Gio.Settings.new('org.gnome.desktop.interface')
    if not restore:
        assets()
    if state.exists():
        before = json.loads(state.read_text())
    else:
        before = dict(qt=qt_style(), gtk=current, gnome=interface.get_string('gtk-theme'),
                      explicit=interface.get_user_value('gtk-theme') is not None, imports={})
    edits = []
    for version in (3, 4):
        css = config / f'gtk-{version}.0/gtk.css'
        if not css.exists():
            continue
        old = css.read_text()
        key = str(css)
        if restore:
            new = old.replace(marker, before['imports'].get(key, marker))
        else:
            match = qtstep.search(old)
            if not match:
                continue
            before['imports'].setdefault(key, match[0])
            new = old[:match.start()] + marker + old[match.end():]
        if new != old:
            edits.append((css, old, new))
    if not restore:
        write(state, json.dumps(before, indent=2).encode())
        write(startup, (src / 'session.sh').read_bytes(), 0o755)
    elif startup.is_file() and startup.read_bytes() == (src / 'session.sh').read_bytes():
        startup.unlink()
    for path, old, new in edits:
        if old != path.read_text():
            raise RuntimeError(f'Concurrent edit to {path}')
        write(path, new.encode(), path.stat().st_mode)
    if not restore or qt_style() == 'Violet':
        qt = before['qt'] if restore else 'Violet'
        subprocess.run(['kwriteconfig5', '--file', 'kdeglobals', '--group', 'KDE',
                        '--key', 'widgetStyle', qt or '--delete'], check=True)
    restore_gnome = interface.get_string('gtk-theme') == 'Violet'
    if not restore or current == 'Violet':
        subprocess.run([*gtk[:-1], gtk[-1]+'setGtkTheme', before['gtk'] if restore else 'Violet'], check=True)
    if not restore:
        interface.set_string('gtk-theme','Violet')
    elif restore_gnome:
        if before['explicit']:
            interface.set_string('gtk-theme',before['gnome'])
        else:
            interface.reset('gtk-theme')
    Gio.Settings.sync()
    session(restore)
    if restore:
        state.unlink()
    print('Qt', qt_style(), 'GTK', gtk_theme())


if __name__ == '__main__':
    if sys.argv[1:] not in (['apply'], ['restore']):
        raise SystemExit('Use apply or restore')
    configure(sys.argv[1] == 'restore')
