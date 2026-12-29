"""Merge new desktop entries without replacing pre-installation icon fields."""
import json,sys
from pathlib import Path
from inventory import entries
from pack import build
from catalog import choose

def merge(write=False):
    source=build/'inventory.json'
    original=json.loads(source.read_text())
    before={e['id']:e for e in original}
    found={e['id']:e for e in entries()}
    disappeared=before.keys()-found.keys()
    if disappeared:print('Launchers no longer present:',*sorted(disappeared))
    additional=[]
    for ident in found.keys()-before.keys():
        entry=found[ident]
        try:model=choose(entry)
        except ValueError:model='UNASSIGNED'
        print('New launcher',ident,'->',model)
        additional.append(entry)
    if write:
        for entry in additional:choose(entry)
        if disappeared:
            archive=build/'retired.json'
            retired=json.loads(archive.read_text()) if archive.exists() else {}
            prior={x['id']:x for x in json.loads((build/'plan.json').read_text())}
            for key in disappeared:
                retired[key]=prior[key]['model']
            archive.write_text(json.dumps(retired,indent=2))
            original=[row for row in original if row['id'] in found]
        if additional or disappeared:
            original.extend(sorted(additional,key=lambda e:e['id']))
            source.write_text(json.dumps(original,indent=2))
    return found
if __name__=='__main__':
    print('Active launcher entries',len(merge(sys.argv[1:]==['--merge'])))
