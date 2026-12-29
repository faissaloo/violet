"""Lay out the two Cycles renders, KDE colours and installed icon samples."""
from pathlib import Path
import base64
import configparser
from html import escape
from PIL import Image
import numpy as np
home=Path.home()
root=home/'.local/share/icons/Violet/64x64/apps'
cfg=configparser.ConfigParser(interpolation=None,strict=False)
cfg.read(home/'.config/kdeglobals')
def rgb(s):return bytes(map(int,s.split(','))).hex()
svg=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1240" height="844"><rect width="100%" height="100%" fill="#202127"/>']
def label(x,y,t,size=16,col='f5f4fa',weight=400):
 svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{size}" font-weight="{weight}" fill="#{col}">{escape(t)}</text>')
def pic(f,x,y,w,h):
 data=base64.b64encode(Path(f).read_bytes()).decode()
 svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{data}"/>')
def swatches(y,colors):
 for i,(name,c) in enumerate(colors):
  x=32+i*148
  svg.append(f'<rect x="{x}" y="{y}" width="138" height="36" fill="#{c}" stroke="#686775"/>')
  label(x,y+57,name,14)
  label(x,y+78,'#'+c.upper(),14,'b3afc3')
label(32,43,'Violet    /    Courtyard studies',26,'f5f4fa',700)
for i,name in enumerate(['dolphin','konsole','firefox','vlc','kate','steam','thunderbird','gimp']):
 pic(root/(name+'.png'),668+i*68,4,54,54)
label(32,90,'KDE desktop colors',18,'d3c5fe',700)
colors=[(k,rgb(cfg['Colors:'+k]['BackgroundNormal'])) for k in ['View','Sidebar' if 'Colors:Sidebar' in cfg else 'Complementary','Window','Button','Selection']]
colors[1]=('Sidebar',colors[1][1])
colors+=[('Focus',rgb(cfg['Colors:Window']['DecorationFocus'])),('Text',rgb(cfg['Colors:Window']['ForegroundNormal'])),('Desktop','251b3b')]
swatches(105,colors)
paths={f.resolve() for f in root.glob('*.png') if f.exists()}
pixels=[]
for f in sorted(paths):
 im=np.array(Image.open(f).convert('RGBA'))
 pixels.append(im[im[:,:,3]>220,:3])
p=np.concatenate(pixels)
q=Image.fromarray(p[::10,None,:]).quantize(12,method=2)
pal=q.getpalette()
label(32,223,f'Icon colors sampled from {len(paths)} installed files',18,'d3c5fe',700)
swatches(237,[(f'{100*n/q.height:.1f}% of pixels',bytes(pal[i*3:i*3+3]).hex()) for n,i in sorted(q.getcolors(),reverse=True)[:8]])
label(32,343,'Approximate color groups from app icon pixels above 86% opacity at 64 × 64. Each source file is counted once.',14,'b3afc3')
for i,(name,f) in enumerate([('01    Turquoise and sandstone','courtyard.png'),('02    Violet enamel and silver','courtyard-violet.png')]):
 x=32+596*i
 label(x,392,name,19,'f5f4fa',700)
 pic(Path('build')/f,x,412,580,362.5)
label(32,815,'Blender Cycles     /     1920 × 1200     /     Identical camera position and lens',15,'c1bdcf')
svg.append('</svg>')
Path('build/courtyard-palette.svg').write_text(''.join(svg))
