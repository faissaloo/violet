"""Create a per-user freedesktop icon pack, launcher plan and catalogue."""
from pathlib import Path
import csv, json, re, shutil
from collections import Counter
from PIL import Image,ImageFont,ImageDraw
from catalog import aliases,choose
build=Path('build')
output=build/'share/icons/Violet'
def master(model):
    if model=='globe' and not (build/'masters/globe.png').exists():return Path('preview/controls/network.png')
    for root in (build/'masters',Path('preview/icons'),Path('preview/controls')):
        p=root/(model+'.png')
        if p.is_file() and (model!='network' or root==build/'masters'):return p
    raise FileNotFoundError(model)

def plan():
    rows=json.loads((build/'inventory.json').read_text())
    mapping=aliases.copy()
    for x in rows:
        art=x['model']=choose(x)
        mapping.setdefault(x['id'],art)
        short=x['id'].removeprefix('org.kde.')
        if x['id'].startswith('org.kde.'):mapping.setdefault(short,art)
        icon=x['icon']
        if icon and '/' not in icon:mapping.setdefault(icon,art)
    for x in rows:
        icon=x['icon']
        # An absolute path, missing field or an ambiguous ID needs a per-launcher icon.
        if mapping.get(icon)==x['model']:x['target']=icon
        else:
            x['target']='violet-'+re.sub('[^a-zA-Z0-9_-]','-',x['model'])
            mapping[x['target']]=x['model']
        for k,v in x['actions'].items():
            if v.startswith('/'):x['actions'][k]=x['target']
            elif v not in mapping:raise KeyError(v)
    retired=build/'retired.json'
    if retired.exists():
        for key,model in json.loads(retired.read_text()).items():mapping.setdefault(key,model)
    from application_names import launcher_names,variants
    for request,model in launcher_names(rows):
        mapping.setdefault(request,model)
    # Direct model IDs also work as PNG names, as they already do in the dock.
    for model in sorted(set(mapping.values())):
        if mapping.setdefault(model,model)!=model:raise ValueError(model)
    variants(mapping)
    for name in mapping:
        if not name or '/' in name or name.startswith('.'):raise ValueError(name)
    return rows,mapping

def icons(mapping):
    output.mkdir(exist_ok=True,parents=True)
    sizes=[16,22,24,32,48,64,96,128,256,384]
    dirs=[f'{size}x{size}/apps' for size in sizes]
    index='[Icon Theme]\nName=Violet\nComment=Window-lit desktop miniatures\nInherits=breeze-dark,breeze,hicolor\nDirectories='+','.join(dirs)+'\n'
    sources={art:Image.open(master(art)).convert('RGBA') for art in set(mapping.values())}
    for size,dirname in zip(sizes,dirs):
        folder=output/dirname
        folder.mkdir(parents=True,exist_ok=True)
        index+=f'\n[{dirname}]\nContext=Applications\nSize={size}\n'
        index+='Type=Fixed\n' if size<384 else 'Type=Scalable\nMinSize=257\nMaxSize=1024\n'
        cache={}
        for name,art in mapping.items():
            path=folder/(name+'.png')
            if art in cache and path.is_symlink() and str(path.readlink())==cache[art]:
                continue
            if path.is_symlink() or path.exists():path.unlink()
            if art in cache:
                path.symlink_to(cache[art])
            else:
                im=sources[art]
                if size<=32:
                    # Trim transparent overscan. Preserve the original aspect ratio.
                    a,b,c,d=im.getchannel('A').point(lambda v:255 if v>48 else 0).getbbox()
                    half=max(c-a,d-b)*.523
                    x,y=(a+c)/2,(b+d)/2
                    im=im.crop((x-half,y-half,x+half,y+half))
                im.resize((size,size),Image.Resampling.LANCZOS).save(path)
                cache[art]=path.name
    (output/'index.theme').write_text(index)
    shutil.copyfile('DESIGN.md',output/'DESIGN.md')
    shutil.copyfile('README.md',output/'README.md')

def gallery(rows):
    items=sorted([x for x in rows if x['status']=='menu'],key=lambda x:x['name'].casefold())
    cols=8
    board=Image.new('RGB',(cols*220,((len(items)+cols-1)//cols)*213+88),'#202127')
    draw=ImageDraw.Draw(board)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',27)
    draw.text((34,25),f'Violet    /    {len(items)} application launchers',font=title,fill='#f6f4ff')
    for i,x in enumerate(items):
        cx=110+(i%cols)*220
        y=87+i//cols*213
        im=Image.open(master(x['model'])).convert('RGBA').resize((163,163),Image.Resampling.LANCZOS)
        board.paste(im,(cx-81,y),im)
        name=x['name']
        if font.getlength(name)>210:
            while font.getlength(name+'…')>210:name=name[:-1]
            name+='…'
        draw.text((cx,y+175),name,font=font,anchor='mt',fill='#efecfa')
    board.save(build/'applications.png')
if __name__=='__main__':
    rows,mapping=plan()
    print(Counter(x['status'] for x in rows),len(mapping),'names',len(set(mapping.values())),'models')
    print('overrides',sum(x['target']!=x['icon'] for x in rows))
    (build/'plan.json').write_text(json.dumps(rows,indent=2))
    (build/'icons.json').write_text(json.dumps(mapping,indent=2))
    with (build/'applications.csv').open('w') as f:
        keys=['status','name','id','icon','target','model']
        writer=csv.DictWriter(f,keys,extrasaction='ignore')
        writer.writeheader()
        writer.writerows(sorted(rows,key=lambda x:(x['status']!='menu',x['name'].lower())))
    missing=[]
    for key in set(mapping.values()):
        try:master(key)
        except FileNotFoundError:missing.append(key)
    if missing:raise SystemExit('Pending models '+str(missing))
    icons(mapping)
    gallery(rows)
