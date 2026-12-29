"""Enumerate desktop IDs in XDG lookup order, including nested Wine and Snap entries."""
import os, json
from pathlib import Path
home=Path.home()
data=Path(os.getenv('XDG_DATA_HOME',home/'.local/share'))
roots=[data,*map(Path,os.getenv('XDG_DATA_DIRS','/usr/local/share:/usr/share').split(':')),data/'flatpak/exports/share',Path('/var/lib/flatpak/exports/share')]
def entries():
    seen=set()
    for root in roots:
        apps=root/'applications'
        for path in sorted(apps.rglob('*.desktop')):
            rel=path.relative_to(apps)
            ident='-'.join(rel.parts)
            if ident in seen: continue
            seen.add(ident)
            group=''
            fields={}
            actions={}
            for line in path.read_text(errors='replace').splitlines():
                if line.startswith('['): group=line.strip()
                key,sep,val=line.partition('=')
                if not sep: continue
                if group=='[Desktop Entry]': fields[key]=val.strip()
                elif group.startswith('[Desktop Action ') and key=='Icon': actions[group]=val.strip()
            if fields.get('Type')!='Application' or fields.get('Hidden')=='true':continue
            other=set(fields.get('OnlyShowIn','').split(';'))-{''}
            status='hidden' if fields.get('NoDisplay')=='true' else 'other' if (other and 'KDE' not in other) or 'KDE' in fields.get('NotShowIn','').split(';') else 'menu'
            yield dict(id=ident[:-8],path=str(path),relative=str(rel),name=fields.get('Name',ident),icon=fields.get('Icon',''),actions=actions,status=status)
if __name__=='__main__':
    rows=list(entries())
    Path('build').mkdir(exist_ok=True)
    Path('build/inventory.json').write_text(json.dumps(rows,indent=2))
    for a in rows: print(a['status'][0],a['id'],a['icon'] if not a['icon'].startswith('/') else '/'+Path(a['icon']).name)
