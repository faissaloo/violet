"""Install the theme's GLBs and aliases without modifying KDE's 2D icon theme."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--data-home', type=Path, default=Path(os.getenv('XDG_DATA_HOME',Path.home()/'.local/share')))
parser.add_argument('--check',action='store_true')
args = parser.parse_args()
base = Path('build/live/Violet/scalable/apps')
dest = args.data_home/'icons/Violet/scalable/apps'
tool = Path('plank-reloaded/violet/target/release/live-icon')
mapping = json.loads(Path('build/icons.json').read_text())
for model in set(mapping.values()):
    if mapping.setdefault(model,model)!=model:
        raise ValueError(f'Ambiguous model name {model}')
for name,model in mapping.items():
    if not name or name.startswith('.') or '/' in name:
        raise ValueError(name)
    if model==name:
        subprocess.run([tool,'check',base/(name+'.glb')],check=True,stdout=subprocess.DEVNULL)
    target=dest/(name+'.glb')
    if target.exists() and not target.is_symlink() and not target.read_bytes()==(base/(model+'.glb')).read_bytes():
        raise FileExistsError(f'Existing custom model at {target}')
if not args.check:
    dest.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        for name,model in mapping.items():
            p=Path(tmp)/(name+'.glb')
            if name==model:
                shutil.copyfile(base/p.name,p)
            else:
                p.symlink_to(model+'.glb')
            p.replace(dest/p.name)
    for name in mapping:
        if not (dest/(name+'.glb')).is_file():raise FileNotFoundError(name)
print(len(set(mapping.values())),'models and',len(mapping),'lookup names', 'validated' if args.check else 'installed')
