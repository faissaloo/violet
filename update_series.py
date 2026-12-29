"""Apply the second series to an existing Violet installation and preserve the original rollback."""
from install import data,state,share,load,dump,atomic,digest,notify,run
from pathlib import Path
import os,sys,shutil,tempfile,time,hashlib,subprocess

def signature(path):
    if path.is_symlink():return ('link',os.readlink(path))
    if path.is_file():return ('file',digest(path))
    if path.exists():raise FileExistsError(path)
    return None

def setup():
    source=Path('build')
    base=data/'icons/Violet'
    backup=Path((state/'latest').read_text())
    manifest=load(backup/'manifest.json')
    old=load(source/'v2/icons.json')
    new=load(source/'icons.json')
    keep=set((source/'v2/changed').read_text().split())
    targets=set((source/'v2/todo').read_text().split())
    assert keep.isdisjoint(targets) and keep|targets==set(old.values())
    assert old.keys()<=new.keys()
    assert len(keep)==40 and len(targets)==93
    work=[]
    def queue(src,dst,allowed=True):
        before=signature(dst)
        after=signature(src)
        if before==after:return
        if not allowed and before:raise FileExistsError(dst)
        if after is None:raise FileNotFoundError(src)
        if after[0]=='link' and Path(after[1]).name!=after[1]:raise ValueError(src)
        work.append((src,dst,before))
    for folder in sorted((share/'icons/Violet').glob('*x*/apps')):
        for name,art in new.items():
            src=folder/(name+'.png')
            dst=data/src.relative_to(share)
            if art in keep and name in old and old[name]==art:
                assert digest(src)==digest(dst),name
            queue(src,dst,name in old)
    for f in ['index.theme','README.md','DESIGN.md']:queue(share/'icons/Violet'/f,base/f)
    live=Path('scalable/apps')
    for art in set(new.values()):
        assert new.setdefault(art,art)==art
        mesh=source/'live/Violet'/live/(art+'.glb')
        img=source/'masters'/(art+'.png')
        assert img.read_bytes() in mesh.read_bytes(),art
        if art in keep|targets:
            assert (digest(source/'v2/previous'/img.name)==digest(img))==(art in keep),art
            assert (digest(source/'v2/meshes'/mesh.name)==digest(mesh))==(art in keep),art
        subprocess.run(['plank-reloaded/violet/target/release/live-icon','check',mesh],check=True,stdout=subprocess.DEVNULL)
    for name,art in new.items():
        rel=live/(name+'.glb')
        dst=base/rel
        if name==art:
            src=source/'live/Violet'/rel
            if dst.exists() and signature(dst)!=signature(src):
                assert signature(dst)==signature(source/'v2/meshes'/src.name),dst
            queue(src,dst)
        else:
            src=source/'v2/aliases'/rel.name
            src.parent.mkdir(parents=True,exist_ok=True)
            if not src.is_symlink():src.symlink_to(art+'.glb')
            if dst.exists() and not dst.is_symlink():raise FileExistsError(dst)
            queue(src,dst)
    style=Path('plasma/desktoptheme/Violet')
    for src in [*(share/style/'icons').glob('*.svg'),share/style/'metadata.json']:
        queue(src,data/src.relative_to(share))
    dock=data/'applications/violet-dock.desktop'
    original=dock.read_bytes()
    result=original.replace(b'\nIcon=preferences-desktop\n',b'\nIcon=violet-dock\n')
    if result==original and b'\nIcon=violet-dock\n' not in result:raise ValueError(dock)
    if result!=original:
        assert dock.is_file() and not dock.is_symlink()
        replacement=source/'v2/violet-dock.desktop'
        replacement.write_bytes(result)
        queue(replacement,dock)
    work.sort(key=lambda pair:pair[0].is_symlink())
    print('Files to update',len(work),'including',sum(src.is_symlink() for src,_,_ in work),'aliases',flush=True)
    if sys.argv[1:]!=['apply'] or not work:return
    if not (base/'index.theme').is_file() or os.geteuid()==0:raise RuntimeError('Use the current KDE user')
    saved=backup/('series-'+time.strftime('%Y%m%d-%H%M%S'))
    saved.mkdir(mode=0o700)
    dump(saved/'changes.json',[str(dst.relative_to(data)) for _,dst,_ in work])
    shutil.copy2(backup/'manifest.json',saved/'old-manifest.json')
    for src,dst,before in work:
        if before:
            prior=saved/dst.relative_to(data)
            prior.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(dst,prior,follow_symlinks=False)
    print('Backup',saved,flush=True)
    if result!=original:
        manifest['launchers'].append(dict(dest=str(dock),source=str(dock),original=str((saved/dock.relative_to(data)).relative_to(backup)),digest=hashlib.sha256(result).hexdigest()))
        dump(backup/'manifest.json',manifest)
    for src,dst,before in work:
        if signature(dst)!=before:raise FileExistsError(dst)
        if src.is_symlink():
            with tempfile.TemporaryDirectory(dir=dst.parent) as tmp:
                staged=Path(tmp)/'alias'
                staged.symlink_to(os.readlink(src))
                os.replace(staged,dst)
        else:atomic(dst,src.read_bytes(),dst.stat().st_mode if dst==dock else 0o644)
    assert all(signature(src)==signature(dst) for src,dst,_ in work)
    notify()
    # Force Plasma 5 to invalidate the panel's SVG cache after an in-place update.
    if any('desktoptheme' in dst.parts for _,dst,_ in work):
        run('plasma-apply-desktoptheme','default')
        time.sleep(.65)
        run('plasma-apply-desktoptheme','Violet')
if __name__=='__main__':setup()
