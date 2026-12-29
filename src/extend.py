"""Extend an active installation, without changing any existing model or Exec line."""
from install import data,state,share,load,dump,atomic,digest,notify,run,entries,config
from update_series import signature
from gtk_theme import configure
from pathlib import Path
import os,sys,shutil,tempfile,time,hashlib,subprocess
build=Path('build')
new_launchers='--new-launchers' in sys.argv
if new_launchers and '--icons-only' in sys.argv:
    raise SystemExit('Choose either --icons-only or --new-launchers')
icons_only='--icons-only' in sys.argv or new_launchers
baseline=build/('common' if (build/'common/icons.json').exists() else 'apps')
old=load(baseline/'icons.json')
previous=old
oldrows={x['id']:x for x in load(baseline/'plan.json')}
models=load(build/'icons.json')
theme=Path('icons/Violet')
base=data/theme
staged=share/theme
meshdir=Path('scalable/apps')
backup=Path((state/'latest').read_text())
manifest=load(backup/'manifest.json')
# The old generic code file became sourcefile to free the launcher ID for VS Code.
renames={'code':'sourcefile'} if models.get('code')=='bluebench' else {}
assert {renames.get(v,v) for v in old.values()}<=set(models.values())
assert all(models[k]==v for k,v in old.items() if v in Path(__file__).with_name('approved.txt').read_text().split() and k in models and k==v)
work=[]
def stage(src,dst,allow_existing=True):
    before=signature(dst)
    after=signature(src)
    if not after:raise FileNotFoundError(src)
    if dst==src or before==after:return
    if not allow_existing and before:raise FileExistsError(dst)
    if after[0]=='link' and Path(after[1]).name!=after[1]:raise ValueError(src)
    work.append((src,dst,before))
for model in set(models.values()):
    glb=build/'live/Violet'/meshdir/(model+'.glb')
    assert (build/'masters'/(model+'.png')).read_bytes() in glb.read_bytes(),model
    if model in set(old.values()):assert signature(base/meshdir/glb.name)==signature(glb),model
    subprocess.run(['plank-reloaded/violet/target/release/live-icon','check',glb],check=True,stdout=subprocess.DEVNULL)
for folder in staged.glob('*x*/apps'):
    for k,v in models.items():
        src=folder/(k+'.png')
        dst=data/src.relative_to(share)
        if k in old and renames.get(old[k],old[k])==v:assert digest(src)==digest(dst),k
        if k=='code' and k in renames and digest(dst) not in (digest(src),digest(folder/'sourcefile.png')):
            raise FileExistsError(dst)
        stage(src,dst,k in previous)
if not icons_only:
    for name in ['index.theme','README.md','DESIGN.md']:
        stage(staged/name,base/name)
for model in set(models.values()):assert models.setdefault(model,model)==model,model
for key,model in models.items():
    name=key+'.glb'
    dst=base/meshdir/name
    if key==model:
        src=build/'live/Violet'/meshdir/name
    else:
        src=baseline/'links'/model/name
        src.parent.mkdir(exist_ok=True,parents=True)
        if not src.is_symlink():src.symlink_to(model+'.glb')
        if dst.exists() and not dst.is_symlink():
            if key not in renames or signature(dst)!=signature(build/'live/Violet'/meshdir/(renames[key]+'.glb')):
                raise FileExistsError(dst)
    stage(src,dst,key in previous or key==model and dst.is_symlink())
style=share/'plasma/desktoptheme/Violet'
if not icons_only:
    for src in [*(style/'icons').glob('*.svg'),style/'metadata.json']:
        stage(src,data/src.relative_to(share))
current={r['id']:r for r in entries()}
overrides={row['dest']:row for row in manifest['launchers']}
edits=[]
planned=load(build/'plan.json')
if set(current)!={r['id'] for r in planned}:raise RuntimeError('Launcher list changed. Run src/rescan.py --merge and rebuild.')
for row in planned:
    entry=current[row['id']]
    assert row['actions']==entry['actions'],row['id']
    if entry['icon']==row['target']:continue
    was=oldrows.get(row['id'])
    if icons_only and (not new_launchers or was):
        raise RuntimeError('Unexpected launcher edit: '+row['id'])
    assert (was['target'] if was else row['icon'])==entry['icon'],row['id']
    src=Path(entry['path'])
    dst=data/'applications'/entry['relative']
    if dst.is_symlink() or (dst!=src and dst.exists()):raise FileExistsError(dst)
    if str(dst) in overrides:
        assert overrides[str(dst)]['digest']==digest(dst),dst
    text=src.read_bytes().decode().splitlines(keepends=True)
    group=''
    changed=0
    for i,line in enumerate(text):
        if line.startswith('['):group=line.strip()
        if group=='[Desktop Entry]' and line.startswith('Icon='):
            text[i]='Icon='+row['target']+'\n'
            changed+=1
    assert changed==1,entry['id']
    contents=''.join(text).encode()
    patch=baseline/'launchers'/entry['relative']
    patch.parent.mkdir(parents=True,exist_ok=True)
    patch.write_bytes(contents)
    stage(patch,dst)
    edits.append((src,dst,digest(patch)))
work.sort(key=lambda item:(item[0].is_symlink(), 'applications' in item[1].parts))
print(len(work),'files to update including',len(edits),'launcher icon fields',flush=True)
if new_launchers:
    print('New launcher fields:',*[dst.name for _,dst,_ in edits],flush=True)
if [a for a in sys.argv[1:] if a not in ('--icons-only','--new-launchers')]!=['apply']:sys.exit()
assert os.geteuid()!=0 and (base/'index.theme').is_file()
if work:
    saved=backup/('coverage-'+time.strftime('%Y%m%d-%H%M%S'))
    saved.mkdir(mode=0o700)
    dump(saved/'changes.json',[str(dst.relative_to(data)) for _,dst,_ in work])
    shutil.copy2(backup/'manifest.json',saved/'old-manifest.json')
    for src,dst,before in work:
        if before:
            prior=saved/dst.relative_to(data)
            prior.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(dst,prior,follow_symlinks=False)
    print('Backup',saved,flush=True)
    for src,dst,before in work:
        if signature(dst)!=before:raise FileExistsError(dst)
        dst.parent.mkdir(exist_ok=True,parents=True)
        if src.is_symlink():
            with tempfile.TemporaryDirectory(dir=dst.parent) as tmp:
                link=Path(tmp)/'alias'
                link.symlink_to(os.readlink(src))
                os.replace(link,dst)
        else:atomic(dst,src.read_bytes(),dst.stat().st_mode if 'applications' in dst.parts and before else 0o644)
    for src,dst,checksum in edits:
        if str(dst) in overrides:overrides[str(dst)]['digest']=checksum
        else:
            original=str((saved/dst.relative_to(data)).relative_to(backup)) if src==dst else ''
            manifest['launchers'].append(dict(source=str(src),dest=str(dst),original=original,digest=checksum))
    if edits:dump(backup/'manifest.json',manifest)
    assert all(signature(src)==signature(dst) for src,dst,_ in work)
if not icons_only:configure(backup,config,atomic)
notify()
if any('desktoptheme' in dst.parts for _,dst,_ in work):
    run('plasma-apply-desktoptheme','default')
    time.sleep(.65)
    run('plasma-apply-desktoptheme','Violet')
