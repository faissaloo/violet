"""Per-user Plasma 5 installation. Never run with sudo."""
import json, os, shutil, subprocess, sys, tempfile, hashlib, re, time
from pathlib import Path
import dbus
from inventory import data,home,entries
from theme import share,wall

config=Path(os.getenv('XDG_CONFIG_HOME',home/'.config'))
state=Path(os.getenv('XDG_STATE_HOME',home/'.local/state'))/'violet-kde'
cfgs=['kdeglobals','kwinrc','plasmarc']
packages=['color-schemes/Violet.colors','aurorae/themes/Violet','plasma/desktoptheme/Violet','wallpapers/Violet']
packages += ['icons/Violet/'+p.name for p in sorted((share/'icons/Violet').iterdir())]
bus=dbus.SessionBus()
plasma=dbus.Interface(bus.get_object('org.kde.plasmashell','/PlasmaShell'),'org.kde.PlasmaShell')
def run(*args):
    subprocess.run(args,check=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(p,contents,mode=0o600):
    p.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as out:
        out.write(contents)
        os.fchmod(out.fileno(),mode&0o777)
    os.replace(out.name,p)
def dump(file,obj):
    atomic(file,json.dumps(obj,indent=2).encode())
def load(path):return json.loads(path.read_text())
def desktops():
    raw=plasma.evaluateScript('''var a=[];desktops().forEach(function(d){if(d.screen<0)return;
    d.currentConfigGroup=["Wallpaper",d.wallpaperPlugin,"General"];
    a.push({id:d.id,plugin:d.wallpaperPlugin,image:d.readConfig("Image","")})});print(JSON.stringify(a));''')
    return json.loads(str(raw))
def wallpaper(items):
    # Preserve screen assignments and untouched activities.
    script='''var items=%s;desktops().forEach(function(d){
    items.forEach(function(a){if(a.id==d.id && d.wallpaperPlugin==a.plugin){
    d.currentConfigGroup=["Wallpaper",d.wallpaperPlugin,"General"];
    d.writeConfig("Image",a.image);}});});'''%json.dumps(items)
    reply=str(plasma.evaluateScript(script))
    if reply.strip():raise RuntimeError(reply)
def notify():
    run('kbuildsycoca5','--noincremental')
    run('qdbus','org.kde.KWin','/KWin','reconfigure')
    for key,arg in [(0,0)]+[(4,j) for j in range(7)]:
        msg=dbus.lowlevel.SignalMessage('/KGlobalSettings','org.kde.KGlobalSettings','notifyChange')
        msg.append(key,arg,signature='ii')
        bus.send_message(msg)
    refresh_icons()
def refresh_icons():
    for group in range(6):
        msg=dbus.lowlevel.SignalMessage('/KIconLoader','org.kde.KIconLoader','iconChanged')
        msg.append(group,signature='i')
        bus.send_message(msg)
    bus.flush()
def launchers():
    rows=load(Path('build/plan.json'))
    current={e['id']:e for e in entries()}
    for row in rows:
        a=current[row['id']]
        assert a['icon']==row['icon'] and a['path']==row['path'],row['id']
        if a['icon']==row['target'] and a['actions']==row['actions']:continue
        src=Path(a['path'])
        dst=data/'applications'/a['relative']
        if dst.is_symlink() or (dst!=src and dst.exists()):raise FileExistsError(dst)
        lines=src.read_bytes().decode().splitlines(keepends=True)
        group=''
        result=[]
        for s in lines:
            if s.startswith('['):group=s.strip()
            if s.startswith('Icon=') and (group=='[Desktop Entry]' or group in row['actions']):
                s='Icon='+(row['target'] if group=='[Desktop Entry]' else row['actions'][group])+'\n'
            result.append(s)
        if not any(s.startswith('Icon=') for s in lines[:next((j for j,s in enumerate(lines) if s.startswith('[Desktop Action ')),len(lines))]):
            index=next(i for i,s in enumerate(lines) if s.strip()=='[Desktop Entry]')
            result.insert(index+1,'Icon='+row['target']+'\n')
        assert [s for s in lines if not s.startswith('Icon=')]==[s for s in result if not s.startswith('Icon=')]
        yield src,dst,''.join(result).encode()
def change(file,group,key,value):
    run('kwriteconfig5','--file',file,'--group',group,'--key',key,str(value))
def cfg_scope(fn,section,key):
    if fn=='kwinrc':return section=='org.kde.kdecoration2' and key in ['library','theme','ButtonsOnRight']
    if fn=='plasmarc':return section=='Theme' and key=='name'
    return (section.startswith(('Colors:','ColorEffects:')) or (section=='Icons' and key=='Theme')
        or (section=='General' and key in ['Name','ColorScheme','ColorSchemeHash','AccentColor'])
        or (section=='KDE' and key in ['contrast','ColorScheme']) or (section=='WM' and key.startswith(('active','inactive')) and 'font' not in key.lower()))
def scoped(fn,p):
    lines=p.read_text().splitlines()
    section=''
    result={}
    for s in lines:
        if s.startswith('['):section=s[1:-1]
        elif '=' in s and cfg_scope(fn,section,s.split('=',1)[0]):
            result[(section,s.split('=',1)[0])]=s
    return result
def restore_settings(fn,folder):
    path=config/fn
    before=scoped(fn,folder/fn)
    after=scoped(fn,folder/(fn+'.applied')) if (folder/(fn+'.applied')).exists() else scoped(fn,path)
    now=scoped(fn,path)
    edits={k for k in set(before)|set(after) if before.get(k)!=after.get(k) and now.get(k)==after.get(k)}
    if not edits:return
    lines=path.read_text().splitlines()
    result=[]
    section=''
    for s in lines:
        if s.startswith('['):section=s[1:-1]
        k=section,s.split('=',1)[0]
        if k in edits:
            if k in before:result.append(before[k])
            edits.discard(k)
        else:result.append(s)
    for k in sorted(edits):
        heading='['+k[0]+']'
        if heading not in result:result+=['',heading]
        result.insert(result.index(heading)+1,before[k])
    atomic(path,('\n'.join(result)+'\n').encode(),path.stat().st_mode)
def restore(folder):
    from gtk_theme import configure
    configure(folder,config,atomic,restore=True)
    info=load(folder/'manifest.json')
    old=folder/'plasmarc'
    raw=scoped('plasmarc',old)
    theme=raw.get(('Theme','name'),'name=default').split('=',1)[1]
    if scoped('plasmarc',config/'plasmarc').get(('Theme','name'))=='name=Violet':
        run('plasma-apply-desktoptheme',theme)
    current={w['id']:w['image'] for w in desktops()}
    wallpaper([w for w in info['wallpapers'] if current.get(w['id'])==info['image']])
    for fn in cfgs:restore_settings(fn,folder)
    for row in info['launchers']:
        dst=Path(row['dest'])
        if not dst.exists() or digest(dst)!=row['digest']:
            print('Kept changed launcher',dst.name)
            continue
        if row['original']:shutil.copy2(folder/row['original'],dst)
        else:dst.unlink()
    notify()
    print('Previous appearance restored. Violet remains available in System Settings.')
def install():
    if os.geteuid()==0:raise RuntimeError('Run as desktop user')
    for file in packages:
        if (data/file).exists() or (data/file).is_symlink():raise FileExistsError(data/file)
    jobs=list(launchers())
    current=desktops()
    assert current and all(w['plugin']=='org.kde.image' for w in current),current
    folder=state/time.strftime('%Y%m%d-%H%M%S')
    folder.mkdir(parents=True,mode=0o700)
    for fn in cfgs:shutil.copy2(config/fn,folder/fn)
    info=dict(image=(data/wall.relative_to(share)).as_uri(),wallpapers=current,launchers=[])
    for i,(src,dst,contents) in enumerate(jobs):
        original=f'launcher-{i}.desktop' if src==dst else ''
        if original:shutil.copy2(dst,folder/original)
        info['launchers'].append(dict(dest=str(dst),source=str(src),original=original,digest=hashlib.sha256(contents).hexdigest()))
    dump(folder/'manifest.json',info)
    atomic(state/'latest',str(folder).encode())
    print('Backup',folder,flush=True)
    for file in packages:
        src,dst=share/file,data/file
        dst.parent.mkdir(parents=True,exist_ok=True)
        if src.is_dir():shutil.copytree(src,dst,symlinks=True)
        else:shutil.copy2(src,dst)
    print('Installed files',flush=True)
    try:
        for src,dst,contents in jobs:atomic(dst,contents,src.stat().st_mode if src==dst else 0o644)
        run('plasma-apply-colorscheme','Violet')
        run('plasma-apply-desktoptheme','Violet')
        change('kdeglobals','Icons','Theme','Violet')
        from gtk_theme import configure
        configure(folder,config,atomic)
        change('kdeglobals','KDE','ColorScheme','Violet')
        for key,value in [('library','org.kde.kwin.aurorae'),('theme','__aurorae__svg__Violet'),('ButtonsOnRight','IAX')]:
            change('kwinrc','org.kde.kdecoration2',key,value)
        wallpaper([dict(w,image=info['image']) for w in current])
        notify()
        for fn in cfgs:shutil.copy2(config/fn,folder/(fn+'.applied'))
    except BaseException:
        restore(folder)
        raise
    print('Activated Violet with',len(jobs),'launcher overrides')
if __name__=='__main__':
    if sys.argv[1:]==['apply']:install()
    elif sys.argv[1:]==['restore']:restore(Path((state/'latest').read_text()))
    elif sys.argv[1:]==['check']:
        print(len(list(launchers())),'launcher edits validated',len(desktops()),'active desktop(s)')
        print('Existing destinations',[p for p in packages if (data/p).exists()])
    else:raise SystemExit('Use check, apply or restore')
