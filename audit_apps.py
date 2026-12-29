"""Report application name coverage without starting programs or recording command lines."""
from pathlib import Path
import csv, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET
from inventory import entries,home,data
from application_names import installed_icon_names,launcher_names
from pack import build
import common_apps

def gui_names():
    # A linkage scan catches X11 and GTK/Qt tools without launchers. It also
    # includes command-line helpers that link to a window-system library.
    libs=rb'lib(gtk(?:mm)?[-a-z]*|Qt[456](?:Gui|Widgets|Quick)|wx_gtk|adwaita|gdk-|SDL[23]*|X11|fltk|Xm\.|Xt\.|tk8|glfw|wayland-client|gdkmm)[-a-zA-Z0-9_.]*\.so'
    scripts=rb'(?m)^(from (?:PyQt|PySide|gi.repository import (?:Gtk|Gdk))|import (?:tkinter|gtk|PyQt|gi.repository|wx)|use (?:Gtk|Tk|Qt))'
    for root in [home/'bin',home/'.local/bin',Path('/usr/bin'),Path('/usr/games'),Path('/usr/sbin'),Path('/usr/local/bin')]:
        if not root.is_dir():continue
        for path in root.iterdir():
            if not path.is_file() or not os.access(path,os.X_OK|os.R_OK):continue
            with path.open('rb') as f:header=f.read(2_000_000)
            if header.startswith(b'\x7fELF') and (header[8:11] in (b'AI\x01',b'AI\x02') or re.search(libs,header)):yield path.name
            elif header.startswith(b'#!') and re.search(scripts,header):yield path.name

def appstream():
    for root in [Path('/usr/share/metainfo'),Path('/usr/share/appdata')]:
        for path in root.glob('*.xml'):
            app=ET.parse(path).getroot()
            if app.get('type') not in ('desktop-application','desktop'):continue
            for node in [*app.findall('id'),*app.findall("launchable[@type='desktop-id']")]:
                if node.text:yield node.text.removesuffix('.desktop')

def classes(rows):
    for row in rows:
        file=Path(row['path'])
        if file.is_file():
            text=file.read_text(errors='replace').partition('[Desktop Action')[0]
            for name in re.findall(r'^StartupWMClass=(.+)$',text,re.M):yield name,row['id']

def open_windows():
    if not os.getenv('DISPLAY'):return
    ids=subprocess.check_output(['xprop','-root','_NET_CLIENT_LIST'],text=True)
    for wid in re.findall('0x[a-fA-F0-9]+',ids):
        p=subprocess.run(['xprop','-id',wid,'WM_CLASS','_KDE_NET_WM_DESKTOP_FILE'],capture_output=True,text=True)
        for name in re.findall(r'"([^"\n]+)"',p.stdout):
            if '/' not in name:yield name.removesuffix('.desktop')

def autostart():
    for prefix in (home/'.config/autostart',Path('/etc/xdg/autostart')):
        for f in prefix.glob('*.desktop'):
            if not f.is_file():continue
            lines=f.read_text(errors='replace').splitlines()
            if 'Hidden=true' not in lines:yield f.stem

def local_programs():
    # Supplemental application bundles do not always export their shortcuts.
    for root in (home/'Applications',home/'Desktop',home/'.local/opt',Path('/opt')):
        if not root.is_dir():continue
        for f in root.rglob('*.desktop'):
            if f.is_file() and 'Type=Application' in f.read_text(errors='replace').splitlines():
                yield f.stem
    for root in (home,home/'Applications',home/'.local/opt',Path('/opt')):
        for pattern in ('*.[Aa]pp[Ii]mage','*/*.[Aa]pp[Ii]mage'):
            for f in root.glob(pattern):
                if f.is_file() and os.access(f,os.X_OK):yield f.name
    for pattern in ('*/ghidraRun','jdk*/bin/jconsole','jdk*/bin/jhsdb','Android/Sdk/emulator/emulator',
                    'Android/Sdk/platform-tools/adb','Android/Sdk/platform-tools/fastboot',
                    'Java_ME*/bin/device-*','Java_ME*/bin/wma-tool','Java_ME*/bin/update-center'):
        for f in home.glob(pattern):
            if f.is_file() and os.access(f,os.X_OK):yield f.name

def windows_programs():
    # Read the Portable Executable subsystem field without loading the program.
    for root in [home/'.wine/drive_c',*(home/'.PlayOnLinux/wineprefix').glob('*/drive_c')]:
        for f in root.rglob('*.[Ee][Xx][Ee]'):
            if not f.is_file() or not os.access(f,os.R_OK):continue
            with f.open('rb') as stream:
                header=stream.read(64)
                if len(header)!=64 or header[:2]!=b'MZ':continue
                stream.seek(int.from_bytes(header[60:64],'little'))
                pe=stream.read(94)
                if pe[:4]==b'PE\0\0' and pe[92:94]==b'\x02\0':yield f.name

def main():
    plan=json.loads((build/'plan.json').read_text())
    names=json.loads((build/'icons.json').read_text())
    current={x['id']:x for x in entries()}
    errors=[]
    report=[]
    def check(kind,items):
        requested=set(items)
        missing=requested-names.keys()
        for item in sorted(requested):report.append((kind,item,names.get(item,'')))
        print(kind,len(requested),'missing',len(missing),sorted(missing)[:16] if missing else '')
        errors.extend(missing)
    check('Desktop IDs',current)
    check('Launcher icons',[r['target'] for r in plan])
    check('Desktop actions',[a for row in plan for a in row['actions'].values()])
    check('Application image names',installed_icon_names())
    check('Additional application names',common_apps.lookups)
    errors.extend(key for key,model in common_apps.lookups.items() if names.get(key)!=model)
    check('AppStream',appstream())
    check('Autostart IDs',autostart())
    check('Graphical toolkit or AppImage',gui_names())
    check('Bundled launchers and tools',local_programs())
    check('Snap commands',(p.name for p in Path('/snap/bin').glob('*') if p.is_file()))
    check('Wine GUI subsystem',windows_programs())
    check('StartupWMClass',[n for n,_ in classes(current.values())])
    commands=dict(launcher_names(plan))
    check('Single-program launch names',commands)
    errors.extend(key for key,model in commands.items() if names.get(key)!=model)
    check('Window identities',open_windows())
    for row in plan:
        key=row['id']
        if key not in current or names.get(key)!=row['model'] or names.get(row['target'])!=row['model']:errors.append(key)
        elif '--installed' in sys.argv and (current[key]['icon']!=row['target'] or current[key]['actions']!=row['actions']):errors.append(key)
    for key,ident in classes(current.values()):
        if names.get(key)!=names.get(ident):errors.append(key)
    missing_rows=set(current)-{row['id'] for row in plan}
    errors.extend(missing_rows)
    if '--installed' in sys.argv:
        base=data/'icons/Violet'
        for key,model in names.items():
            if not (base/'22x22/apps'/(key+'.png')).is_file() or (base/'scalable/apps'/(key+'.glb')).resolve()!=base/'scalable/apps'/(model+'.glb'):
                errors.append(key)
    with (build/'application-coverage.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['Source','Icon name','Model']);w.writerows(report)
    print('Launcher models',len({r['model'] for r in plan}),'for',len(plan),'entries')
    if errors:raise SystemExit('Unresolved names or mismatches: '+', '.join(sorted(set(errors))[:48]))
if __name__=='__main__':main()
