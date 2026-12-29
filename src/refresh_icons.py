"""Rebuild and replace selected artwork only, including matching locally installed 3D models."""
import argparse,subprocess,shutil,time
from pathlib import Path
from pack import build,gallery,icons,output
from install import data,load,atomic,state,digest,refresh_icons
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('models',nargs='*')
parser.add_argument('--install',action='store_true')
parser.add_argument('--stance',action='store_true',help='Include all models with dock poses')
args=parser.parse_args()
models=set(args.models)
if args.stance:
    from stance import poses
    models.update(poses)
if not models:parser.error('choose model names or --stance')
mapping=load(build/'icons.json')
assert models<=set(mapping.values())
chosen={name:art for name,art in mapping.items() if art in models}
live=Path('scalable/apps')
meshroot=build/'live/Violet'/live
installed=data/'icons/Violet'
if not args.install:
    icons(chosen)
    gallery(load(build/'plan.json'))
    if (installed/live).exists():
        bpy='.venv/bin/python'
        subprocess.run([bpy,Path(__file__).with_name('export_live.py'),*sorted(models)],check=True)
else:
    changes=[]
    folder=Path((state/'latest').read_text())/('artwork-'+time.strftime('%Y%m%d-%H%M%S'))
    def add(src,relative):
        dst=installed/relative
        if dst.is_symlink() or not dst.is_file():raise ValueError(dst)
        if digest(src)!=digest(dst):changes.append((src,dst,folder/relative))
    sizes=list(output.glob('*x*/apps'))
    assert len(sizes)==10
    for name in chosen:
        for directory in sizes:
            p=directory/(name+'.png')
            if p.is_symlink():
                assert (installed/p.relative_to(output)).readlink()==p.readlink()
            else:add(p,p.relative_to(output))
    if (installed/live).exists():
        for art in models:
            mesh=meshroot/(art+'.glb')
            subprocess.run(['plank-reloaded/violet/target/release/live-icon','check',mesh],check=True,stdout=subprocess.DEVNULL)
            assert (build/'masters'/(art+'.png')).read_bytes() in mesh.read_bytes(),art
            add(mesh,live/mesh.name)
    if not args.stance:
        for name in ['README.md','DESIGN.md']:add(output/name,name)
    for src,dst,backup in changes:
        backup.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(dst,backup)
    for src,dst,backup in changes:atomic(dst,src.read_bytes(),0o644)
    refresh_icons()
    print(len(changes),'files refreshed, backup at',folder)
