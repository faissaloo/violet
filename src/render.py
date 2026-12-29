from pathlib import Path
exec(Path(__file__).with_name('studio.py').read_text())
exec(Path(__file__).with_name('hardware.py').read_text())
start(-.12,-.14)
ubuntu(root,(0,0,0),1)
# A reflected strip of light across the machined faces.
b.ops.object.light_add(type='AREA',location=(2,-2,8))
strip=b.context.object
strip.data.shape='RECTANGLE'
strip.data.size=9
strip.data.size_y=1.9
strip.data.energy=134
# Angle the light away from the mirror finish to keep the grain readable.
studio_rotation=mapping.inputs['Rotation'].default_value.z
mapping.inputs['Rotation'].default_value.z=-1.57
save('start-here')
mapping.inputs['Rotation'].default_value.z=studio_rotation
b.data.objects.remove(strip,do_unlink=True)
aluminium=grain('bcc2c9',(3,170,5),.72,.31)
lacquer=mat('100e17',.34,.15)
champagne=mat('e8ba67',.88,.235)
def fleck(surface,contrast):
 tree=surface.node_tree
 base=tree.nodes.get('Principled BSDF').inputs['Base Color']
 ramp=tree.nodes.new('ShaderNodeValToRGB')
 for elem,d in zip(ramp.color_ramp.elements,[-1,1]):
  elem.position=.5+d*.274
  elem.color=tuple(max(0,min(1,v*(1+d*contrast))) for v in base.default_value[:3])+(1,)
 tree.links.new(tree.nodes.get('Noise Texture').outputs['Fac'],ramp.inputs[0])
 tree.links.new(ramp.outputs[0],base)
 return surface
card=fleck(grain('6c32ad',(11,198,3),.09,.63),.496)
aluminium=fleck(aluminium,.348)
start(.16,-.26,-.04)
box(0,0,-.62,4.23,3.25,.1,deep)
box(-1.25,1.71,-.62,1.68,.47,.1,card)
box(-1.25,1.76,-.56,1.25,.18,.024,paper)
for i in range(6):
 g=group(root,(0,.19-.033*i,-.5+.146*i),(.035*i,0,.057-.019*i))
 box(0,0,0,3.95,3.14,.044,(paper if i%2 else white),.01)
 for j in range(4):box(-.25,1.36-.1*j,.024,2.71,.018,.004,steel)
g=group(root,(0,-.35,.68),(.209,0,0))
box(0,0,0,4.37,2.85,.093,card)
for y in [-1.32,-1.24,-1.16,1.31]:
 box(0,y,.051,4.33,.035,.015,deep)
 box(0,y-.023,.058,4.33,.01,.012,lilac)
box(0,1.39,.059,4.26,.046,.031,lilac)
box(0,.33,.068,2.39,.91,.06,aluminium)
box(0,.33,.109,2.09,.63,.038,steel)
box(0,.33,.133,1.99,.54,.014,paper)
typography(0,.33,.143,'Dolphin',.311,ink,'Sans-Bold')
for x in [-1.122,1.122]:screw(x,.33,.106)
for side in [-1,1]:
 box(side*2.112,-1.124,.062,.104,.547,.069,aluminium,.01)
 box(side*1.908,-1.38,.071,.528,.082,.069,aluminium,.014)
 screw(side*2.092,-1.014,.102)
for j in range(26):box(-1.986+j*.159,1.189,.053,.104,.016,.018,lilac,.003)
save('dolphin')
start(.135,-.208)
box(0,.38,-.07,4.45,3.34,.4,aluminium,.11)
box(0,.51,.13,4.34,2.95,.11,lacquer,.044)
box(0,.5,.19,4.01,2.6,.025,antireflective('08121b'))
box(0,-1.53,-.31,1.31,.95,.26,aluminium)
box(0,-1.91,-.07,2.29,.14,1.44,aluminium)
disc(1.94,-1.14,.145,.041,.015,green)
hack_path=Path.home()/'.local/share/fonts/Hack-Regular.ttf'
terminal_font=b.data.fonts.load(str(hack_path) if hack_path.exists() else '/usr/share/fonts/truetype/hack/Hack-Regular.ttf')
for i,t in enumerate(['violet:~ $ uname -s','Linux','violet:~ $ pwd','/home/user']):
 typography(-1.83,1.57-i*.224,.218,t,.192,paper,'SansMono','LEFT').data.font=terminal_font
typography(-1.81,.183,.222,'>_',.955,green,'SansMono-Bold','LEFT').data.font=terminal_font
g=group(root,(0,-1.717,1.27),(-1.134,0,0))
programmer_dvorak()
if len(sys.argv)==1 or 'keyboard' in sys.argv or ('konsole' in sys.argv and '--icon-only' not in sys.argv):
 # Render an orthographic detail from the same assembly.
 g.parent=None
 g.location=(0,0,0)
 g.rotation_euler=(0,0,0)
 root.location.x=20
 s.camera.data.ortho_scale=4.14
 s.render.resolution_x,s.render.resolution_y=1440,558
 texture_scene()
 s.render.filepath=str(Path('preview/keyboard.png').resolve())
 b.ops.render.render(write_still=True)
 s.camera.data.ortho_scale=5.25
 s.render.resolution_x=s.render.resolution_y=512
 root.location.x=0
 g.parent=root
 g.location=(0,-1.717,1.27)
 g.rotation_euler=(-1.134,0,0)
save('konsole')
start(-.31,-.16,.126)
bookpaper=fleck(stock('fff5dd',79),.157)
for i in range(3):box(-.18,0,i*.056,3.19,4.22,.047,[buff,paper,bookpaper][i],.009,.059*(i-2))
printed_page(-.18,0,.138,3.178,4.205)
g=group(root,(1.747,-.16,.412),(0,0,-.178))
def barrel(y,r,h,c):
 disc(0,y,0,r,h,c,.012).rotation_euler.x=pi/2
barrel(.28,.172,3.03,lacquer)
barrel(1.29,.212,1.57,mat('48121c',.28,.17))
for y in [2.07,1.99,.61,.53,-.89,-1.18]:barrel(y,.218 if y>0 else .188,.044,champagne)
box(0,1.49,.224,.077,1.13,.054,champagne)
ball(0,.918,.234,.065,champagne)
g=group(g,(0,-1.19,0))
slab([(-.129,0),(-.21,-.289),(0,-.946),(.21,-.289),(.129,0)],.067,champagne,.018)
box(0,-.623,.039,.019,.591,.01,ink)
disc(0,-.337,.047,.045,.02,black)
s.render.resolution_x=s.render.resolution_y=1024
save('kate')
s.render.resolution_x=s.render.resolution_y=512
start(-.19,-.09,.043)
for i,name in enumerate(['Clouds_by_Tibor_Mokanszki.jpg','Northan_lights_by_mizuno.webp']):
 g=group(root,(-.24+i*.423,.235-i*.323,i*.104),(0,0,.227-.337*i))
 box(0,0,0,3.82,3.5,.081,white,.016)
 print_photo(0,.18,.042,3.54,2.88,photograph(name))
g=group(root,(.73,-.68,.64),(.29,-.279,0))
for z,r,t,c in [(0,1.17,.89,dark),(.32,1.2,.068,silver),(.45,1.15,.21,black),(.57,.92,.054,steel),(.61,.852,.042,glass)]:
 disc(0,0,z,r,t,c)
for i in range(54):
 a=i*pi/27
 box(1.172*m.sin(a),1.172*m.cos(a),-.056,.045,.043,.62,steel,.009,-a)
for i in range(5):ring(0,0,.65,.57+i*.061,.021,steel if i==4 else dark)
# Tinted front element over a recessed iris, with true transmission.
front=surface(mat('bdd6ff',0,.052),'glass')
inputs=front.node_tree.nodes.get('Principled BSDF').inputs
inputs['Transmission Weight'].default_value=1
inputs['IOR'].default_value=1.52
disc(0,0,.646,.536,.024,mat('253754',.64,.253))
for i in range(9):
 a=i*2*pi/9
 box(.334*m.cos(a),.334*m.sin(a),.666+.001*i,.272,.233,.008,steel,.004,a+.3)
disc(0,0,.682,.228,.01,glass)
ring(0,0,.69,.502,.022,steel)
ball(0,0,.852,.551,front).scale.z=.263
ring(0,0,.837,.564,.038,black)
for i in range(2,11):
 a=i*pi/6
 box(1.023*m.sin(a),1.023*m.cos(a),.562,.036,.092,.015,white,.004,-a)
for i,t in enumerate('1:1.4   50mm'):
 a=(i-5.5)*.126
 typography(1.035*m.sin(a),1.035*m.cos(a),.582,t,.131,white,'Sans-Bold').rotation_euler.z=-a
ring(0,0,.564,1.129,.013,brass)
save('spectacle')
exec(Path(__file__).with_name('electronics.py').read_text())
if len(sys.argv)==1 or 'kcalc' in sys.argv:scientific()
if len(sys.argv)==1 or 'elisa' in sys.argv:
 for module in ['flowers.py','jewel.py']:exec(Path(__file__).with_name(module).read_text())
 jewel()
start(-.177,-.18,.145)
box(0,0,0,4.333,3.067,.094,bookpaper,.013)
for i in range(16):
 for y in [-1.391,1.391]:box(-1.973+i*.263,y,.05,.156,.198,.006,red if i%2 else ink,.001,-.47)
for i,t in enumerate(['Ada Lovelace','12 Oxford Street','London']):
 typography(-.948,-.096-i*.373,.063,t,.263,ink,'Serif-Italic','LEFT')
box(-1.453,.862,.076,1.126,.442,.021,mat('1b5088',0,.65))
typography(-1.453,.92,.091,'AIR MAIL',.189,white,'Sans-Bold')
typography(-1.453,.771,.091,'PAR AVION',.129,white,'Sans')
box(1.478,.717,.074,.932,1.006,.022,white)
print_photo(1.478,.717,.092,.811,.89,photograph('Northan_lights_by_mizuno.webp'))
typography(1.666,.47,.095,'5',.315,white,'Serif-Bold')
for r in [.442,.536]:ring(.776,.646,.116,r,.017,ink)
typography(.776,.659,.136,'21 JUN',.178,ink,'Sans-Bold')
for i in range(4):box(.024,.455+i*.127,.126,1.047,.025,.009,ink)
save('kmail')
if len(sys.argv)==1 or 'kclock' in sys.argv:digital_clock()
start(-.499,-.31,-.047)
box(0,0,0,4.11,4.09,.69,grain('722e11',(83,2,3),0,.411),.071)
box(0,0,.319,3.627,4.021,.26,grain('373238',(4,160,6),.67,.376),.047)
box(0,.777,.461,3.351,.326,.02,mat('961327',.31,.36))
typography(0,.777,.482,'STEREO   •   MONITOR MIX',.154,paper,'Sans-Bold')
box(0,1.447,.47,3.343,.941,.064,ink)
for x in [-.79,.79]:
 box(x,1.461,.507,1.475,.691,.036,mat('ffdd8c',0,.45,.211))
 for i in range(17):
  a=(i-8)*.102
  box(x+.739*m.sin(a),.945+.739*m.cos(a),.533,.032,.106,.013,black if i<13 else red,.002,-a)
 line(x,1.146,x+.281,1.648,.545,.039,red)
 typography(x-.107,1.304,.549,'VU',.168,ink,'Sans-Bold')
for x,y in [(-1.091,.129),(0,-1.216),(1.091,-.448)]:
 box(x,-.51,.46,.207,2.39,.052,black)
 for i in range(13):box(x-.28,i*.191-1.68,.457,.193 if i%3==0 else .1,.031,.015,paper)
 box(x,y,.599,.684,.571,.283,black,.068)
 for j in [-2,-1,1,2]:box(x,y+.081*j,.743,.575,.032,.019,steel)
 box(x,y,.752,.662,.059,.031,red)
for x in [-1.594,1.594]:screw(x,-1.797,.457)
for i,x in enumerate([-1.09,0,1.09]):
 typography(x,-1.795,.49,['L','M','R'][i],.16,paper,'Sans-Bold')
 for j in range(9):box(x+.272,-1.348+.229*j,.473,.061,.116,.022,[green,brass,red][min(2,j//4)] if j<[6,3,8][i] else black,.01)
save('kmix')
if len(sys.argv)==1 or 'partitionmanager' in sys.argv:solid_state()
