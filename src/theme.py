"""Generate native Plasma 5 frames, KWin Aurorae decoration, colour scheme and wallpaper."""
from pathlib import Path
import json
from PIL import Image
share=Path('build/share')
aur=share/'aurorae/themes/Violet'
plasma=share/'plasma/desktoptheme/Violet'
colors=share/'color-schemes/Violet.colors'
wall=share/'wallpapers/Violet/contents/images/3840x2160.png'
def write(path,txt):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(txt)
def rgb(h):return ','.join(str(a) for a in bytes.fromhex(h))
frame='42434c'
canvas='202127'
button='676873'
accent='7532db'
field='1b1b21'
sidebar='32333c'
def scheme():
    out='''[General]
Name=Violet
ColorScheme=Violet

[KDE]
contrast=4

[WM]
activeBackground=66,67,76
inactiveBackground=66,67,76
activeForeground=255,255,255
activeBlend=255,255,255
inactiveForeground=192,193,206
inactiveBlend=192,193,206

[ColorEffects:Disabled]
Color=56,56,61
ColorAmount=0
ColorEffect=0
ContrastAmount=0.47
ContrastEffect=1
IntensityAmount=0.05
IntensityEffect=2

[ColorEffects:Inactive]
Enable=false
ChangeSelectionColor=false

'''
    for role,bg,alt in [('View',canvas,'292a33'),('Window',frame,sidebar),('Button',button,'555663'),('Selection',accent,'6424bf'),('Tooltip',field,canvas),('Complementary',sidebar,canvas),('Header',frame,frame),('Header][Inactive',frame,frame)]:
        bright=role in ['Selection','Button']
        palette={'BackgroundNormal':bg,'BackgroundAlternate':alt,'DecorationFocus':'a378ff','DecorationHover':'c3a2ff',
                 'ForegroundNormal':'ffffff' if bright else 'f5f4fa','ForegroundInactive':'e4dbf5' if bright else 'bdbfcb',
                 'ForegroundLink':'faf4ff' if bright else 'd4baff','ForegroundVisited':'f5dafa' if bright else 'efafef',
                 'ForegroundNegative':'ffd5cd' if bright else 'ff9685','ForegroundPositive':'ccffec' if bright else '8fe0bc',
                 'ForegroundNeutral':'ffecb3','ForegroundActive':'ffffff' if bright else 'dabfff'}
        out+=f'[Colors:{role}]\n'+''.join(f'{k}={rgb(v)}\n' for k,v in palette.items())+'\n'
    write(colors,out)
    write(plasma/'colors',out)
def rect(x,y,w,h,fill,ident=''):
    return f'<rect id="{ident}" x="{x}" y="{y}" width="{w}" height="{h}" fill="#{fill}"/>' if ident else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{fill}"/>'
def svg(path,body,w=2048,h=256):
    write(path,f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')
def nine(prefix,c,offset,top=3,pressed=False,margin=0,outline=False,stepped=False):
    light,shade=('17171c','898a96') if pressed else ('898a96','17171c')
    if outline:light=shade='bd96ff'
    out=''
    for i,(x,w,hor) in enumerate([(offset,3,'left'),(offset+5,28,''),(offset+35,3,'right')]):
        for j,(y,h,vert) in enumerate([(0,top,'top'),(top+2,28,''),(top+32,3,'bottom')]):
            key=prefix+(vert+hor or 'center')
            out+=f'<g id="{key}">'+rect(x,y,w,h,c)
            # A docked panel omits the frame border touching the screen.
            # Render the missing steps on its stretched centre instead.
            if stepped:
                highlights=('a2a3af','696a77')
                shadows=('0c0c13','272831')
                if pressed:highlights,shadows=shadows,highlights
            else:highlights,shadows=(light,),(shade,)
            for step,col in enumerate(highlights):
                if i==0 or (i==1 and prefix=='west-'):out+=rect(x+step,y,1,h,col)
                if j==0 or (j==1 and prefix=='north-'):out+=rect(x,y+step,w,1,col)
            for step,col in enumerate(shadows):
                if i==2 or (i==1 and prefix=='east-'):out+=rect(x+w-1-step,y,1,h,col)
                if j==2 or (j==1 and prefix=='south-') or (j==0 and prefix.startswith('decoration-')):out+=rect(x,y+h-1-step,w,1,col)
            out+='</g>'
    if margin:
        for idx,side in enumerate(['top','bottom','left','right']):
            out+=rect(offset+idx*9,80,margin,margin,c,prefix+'hint-'+side+'-margin')
    return out
def decoration():
    write(aur/'metadata.desktop','''[Desktop Entry]
Name=Violet
Comment=Charcoal window frames with sharp stepped edges
X-KDE-PluginInfo-Name=Violet
X-KDE-PluginInfo-Version=1.1
''')
    write(aur/'Violetrc','''[General]
ActiveTextColor=255,255,255
InactiveTextColor=190,191,203
TitleAlignment=Center
TitleVerticalAlignment=Center
UseTextShadow=false
Animation=0
LeftButtons=
RightButtons=IAX

[Layout]
BorderLeft=3
BorderRight=3
BorderBottom=3
TitleEdgeTop=4
TitleEdgeBottom=4
TitleEdgeLeft=6
TitleEdgeRight=6
TitleEdgeTopMaximized=4
TitleEdgeBottomMaximized=4
TitleEdgeLeftMaximized=5
TitleEdgeRightMaximized=5
TitleBorderLeft=4
TitleBorderRight=4
TitleHeight=28
ButtonHeight=26
ButtonWidth=26
ButtonSpacing=3
ButtonMarginTop=1
''')
    body=nine('decoration-',frame,0,36,stepped=True)+nine('decoration-inactive-',frame,48,36,stepped=True)
    for x,pre in [(98,''),(136,'inactive-')]:
        body+=f'<g id="decoration-maximized-{pre}center">'+rect(x,0,32,36,frame)+rect(x,0,32,1,'a2a3af')+rect(x,1,32,1,'696a77')+rect(x,34,32,1,'272831')+rect(x,35,32,1,'0c0c13')+'</g>'
    svg(aur/'decoration.svg',body,180,80)
    paths={'close':'M7 7L19 19M7 19L19 7','minimize':'M6 18H20','maximize':'M6 7H20V19H6ZM6 9H20',
           'restore':'M9 10V6H20V16H17M5 11H16V20H5ZM5 13H16',
           'help':'M8 10Q8 5 13 5Q18 5 18 10Q18 12 13 14V16M13 18V21',
           'alldesktops':'M7 8H19V17H7ZM10 11H16V14H10Z',
           'keepabove':'M6 16L13 9L20 16','keepbelow':'M6 10L13 17L20 10',
           'shade':'M6 8H20M9 16L13 12L17 16'}
    for key,path in paths.items():
        out=''
        for j,state in enumerate(['active','inactive','hover','pressed','deactivated','hover-inactive','pressed-inactive']):
            hot=state.startswith('hover')
            press=state.startswith('pressed')
            muted=state in ['inactive','deactivated']
            fill='575862' if muted else ('ed5039' if hot else 'b83424') if key=='close' else accent if hot else button
            hi,lo=('191920','bbbcc5') if press else ('bbbcc5','191920')
            x=j*30
            out+=f'<g id="{state}-center">'+rect(x,0,26,26,'121219')+rect(x+1,1,24,24,lo)+rect(x+1,1,23,23,hi)+rect(x+2,2,22,22,'393a45' if press else '8e8f9b' if key!='close' else 'e06954')+rect(x+3,3,21,21,fill)+rect(x+23,3,1,21,'898a96' if press else '34353c')+rect(x+3,23,21,1,'898a96' if press else '34353c')
            weight=3 if key in ['close','minimize'] else 2
            fg='c6c6ce' if muted else 'fbfbff'
            out+=f'<path transform="translate({x+int(press)} {int(press)})" d="{path}" stroke="#{fg}" stroke-width="{weight}" fill="none"/></g>'
        svg(aur/(key+'.svg'),out,210,26)
def plasma_style():
    meta={'KPlugin':{'Id':'Violet','Name':'Violet','Description':'Flat charcoal with machined controls','Version':'1.3','EnabledByDefault':True},'X-Plasma-API':'5.0'}
    write(plasma/'metadata.json',json.dumps(meta,indent=2))
    write(plasma/'plasmarc','[ContrastEffect]\nenabled=false\n[AdaptiveTransparency]\nenabled=false\n[BlurBehindEffect]\nenabled=false\n')
    for filename,states in [('widgets/panel-background',['','thick','north','south','east','west']),('dialogs/background',['']),('widgets/tooltip',['']),
        ('widgets/button',['normal','pressed','hover','focus','toolbutton-hover','toolbutton-pressed','toolbutton-focus']),
        ('widgets/lineedit',['base','hover','focus','focusframe']),
        ('widgets/listitem',['normal','section','pressed','hover']),
        ('widgets/tasks',[p+i for p in ['','north-','west-','east-'] for i in ['normal','hover','focus','minimized','progress','attention']])]:
        body=''
        for j,state in enumerate(states):
            k=state.split('-')[-1]
            c=field if filename.endswith(('lineedit','tooltip')) else accent if k in ['pressed','focus','progress'] else '645184' if k=='hover' else '922337' if k=='attention' else button if filename.endswith('button') else sidebar if k in ['section','minimized'] else frame
            margin=3 if 'panel-' in filename else 8 if filename.startswith('dialogs') else 5
            body+=nine(state+'-' if state else '',c,48*j,pressed=k=='pressed' or filename.endswith('lineedit'),margin=margin,outline=k=='focusframe',stepped=filename.endswith(('panel-background','tasks','button','background')))
        svg(plasma/(filename+'.svg'),body,len(states)*48,96)
        if filename=='widgets/panel-background':
            for variant in ['solid','opaque','translucent']:
                svg(plasma/variant/(filename+'.svg'),body,len(states)*48,96)
    from panel_icons import panel_art
    panel_art(plasma,svg)
    wall.parent.mkdir(exist_ok=True,parents=True)
    Image.new('RGB',(3840,2160),'#251b3b').save(wall)
    write(wall.parents[2]/'metadata.json',json.dumps({'KPlugin':{'Id':'Violet','Name':'Violet','Version':'1.0'}}))
if __name__=='__main__':
    scheme()
    decoration()
    plasma_style()
