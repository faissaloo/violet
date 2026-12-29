"""Change and restore just the icon key on GTK desktops."""
from pathlib import Path
import os,re,subprocess,json
from gi.repository import Gio

def configure(folder,config,atomic,restore=False):
    marker=folder/'gtk-icons.json'
    if restore and not marker.exists():return
    state=json.loads(marker.read_text()) if marker.exists() else {}
    files=[Path.home()/'.gtkrc-2.0',config/'gtk-3.0/settings.ini',config/'gtk-4.0/settings.ini',config/'xsettingsd/xsettingsd.conf']
    changes=[]
    for path in files:
        if not path.exists():continue
        if path.is_symlink():raise ValueError(path)
        old=path.read_text()
        pattern=r'(?m)^((?:gtk-icon-theme-name\s*=\s*|Net/IconThemeName\s+)"?)([^"\n]+)("?)$'
        match=re.search(pattern,old)
        if not match:continue
        key=str(path)
        if restore:
            if key not in state or match[2]!='Violet':continue
            value=state[key]
        else:
            if match[2]=='Violet':continue
            state.setdefault(key,match[2])
            value='Violet'
        changes.append((path,old,old[:match.start(2)]+value+old[match.end(2):]))
    settings=Gio.Settings.new('org.gnome.desktop.interface')
    current=settings.get_string('icon-theme')
    if not restore:
        if current!='Violet':
            state.setdefault('gsettings',current)
            state.setdefault('explicit',settings.get_user_value('icon-theme') is not None)
        atomic(marker,json.dumps(state,indent=2).encode())
    for path,old,new in changes:
        if old!=path.read_text():raise RuntimeError(path)
        atomic(path,new.encode(),path.stat().st_mode)
    if not restore and current!='Violet':
        if not settings.set_string('icon-theme','Violet'):raise RuntimeError('Cannot select Violet in GTK')
    elif restore and current=='Violet' and 'gsettings' in state:
        if state['explicit']:settings.set_string('icon-theme',state['gsettings'])
        else:settings.reset('icon-theme')
    Gio.Settings.sync()
    if changes:
        subprocess.run(['pkill','-HUP','-u',str(os.getuid()),'-x','xsettingsd'],check=False)
    print('GTK icons',settings.get_string('icon-theme'),len(changes),'files updated')
if __name__=='__main__':
    import sys
    from install import state,atomic,config
    if sys.argv[1:]!=['apply'] or os.geteuid()==0:raise SystemExit('Use apply as the desktop user')
    configure(Path((state/'latest').read_text()),config,atomic)
