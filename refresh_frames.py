"""Refresh only the generated Aurorae and Plasma files, preserving other desktop settings."""
from install import *
from theme import aur,plasma as style
folder=Path((state/'latest').read_text())/('frames-'+time.strftime('%Y%m%d-%H%M%S'))
for root in [aur,style]:
    for src in root.rglob('*'):
        if not src.is_file():continue
        relative=src.relative_to(share)
        dst=data/relative
        if dst.is_file():
            if digest(dst)==digest(src):continue
            copy=folder/relative
            copy.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(dst,copy)
        atomic(dst,src.read_bytes(),0o644)
        print(relative)
run('qdbus','org.kde.KWin','/KWin','reconfigure')
