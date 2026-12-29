"""Violet second series. Each registered model supplies an independent silhouette."""
from pathlib import Path
exec(Path(__file__).with_name('studio.py').read_text())
# Share existing solid geometry tools without instantiating the first series.
src=Path(__file__).with_name('miniatures.py').read_text()
exec(src[src.index('blue=mat('):src.index('def brand(')])
exec(Path(__file__).with_name('hardware.py').read_text())
outdir='build/masters'
Path(outdir).mkdir(exist_ok=True,parents=True)
s.render.threads_mode='FIXED'
s.render.threads=8
aluminium=grain('cad0d5',(4,122,4),.74,.32)
oak=grain('96462a',(3,78,8),0,.56)
mint=mat('5fe6be',.09,.33,.19)
indigo=mat('692abc',.25,.321)
leather=surface(stock('472d26',135),'linen')
porcelain=mat('faf6ed',0,.37)
cyan=mat('00b6d8',.11,.21,.16)
crystal=antireflective('09111a')
models={}
def register(keys):
 def decor(fn):
  for k in keys.split():
   assert k not in models
   models[k]=fn
  return fn
 return decor

def plate(pts,z,h,c,r=.03):
 o=slab(pts,h,c,r);o.location.z=z
 return o
def sub(x=0,y=0,z=0,a=0,scale=1):
 global g
 g=group(g,(x,y,z),(0,0,a));g.scale=(scale,)*3
def pop():
 global g
 g=g.parent
def stamp(x,y,z,msg,h,col=ink):
 return text(x,y,z,msg,h,col,'SansMono-Bold')
def pin(x,y,z,c=steel):
 disc(x,y,z-.012,.118,.022,graphite,.006)
 disc(x,y,z,.096,.037,c)
 box(x,y,z+.02,.129,.026,.015,ink,.005,.78)
def hinge(x,y,z,r,h,c):
 o=disc(x,y,z,r,h,c)
 o.rotation_euler.y=pi/2
def sight(x,y,z,r):
 disc(x,y,z,r,.129,black)
 for i,c in enumerate([silver,graphite,brass]):
  ring(x,y,z+.091,r*(.963-.092*i),.028,c)
 # Overlapping iris blades and a recessed optical stop under coated glass.
 for j in range(9):
  a=j*2*pi/9
  def point(rad,da):return (x+r*rad*cos(a+da),y+r*rad*sin(a+da))
  plate([point(.725,0),point(.725,.691),point(.396,1.067),point(.396,.379)],z+.118,.026,navy if j%2 else graphite,.004)
 disc(x,y,z+.116,r*.396,.027,glass,.005)
 ring(x,y,z+.137,r*.386,.012,steel)
 coating=antireflective('4c73ad')
 p=coating.node_tree.nodes['Principled BSDF'].inputs
 p['Specular IOR Level'].default_value=.66
 p['Roughness'].default_value=.125
 tree=coating.node_tree
 mix=tree.nodes.new('ShaderNodeMixShader')
 mix.inputs[0].default_value=.28
 tree.links.new(tree.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1])
 tree.links.new(tree.nodes['Principled BSDF'].outputs[0],mix.inputs[2])
 tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs['Surface'])
 ball(x,y,z+.147,r*.724,coating).scale.z=.168
def pencil(x,y,z,a,c=gold,L=3.98):
 sub(x,y,z,a)
 for low,high,ra,rb,material in [(-.50,-.453,.144,.144,ruby),(-.453,-.383,.15,.15,silver),(-.383,.36,.138,.138,c),(.36,.475,.138,.033,buff),(.475,.5,.033,.002,black)]:
  b.ops.mesh.primitive_cone_add(vertices=6,radius1=ra,radius2=rb,depth=(high-low)*L,location=(0,(low+high)*L/2,0))
  finish(material,.005).rotation_euler.x=-pi/2
 for y in [-.442,-.429,-.399]:
  ring(0,y*L,0,.139,.013,graphite).rotation_euler.x=pi/2
 box(0,-.213*L,.125,.057,.418,.014,brass,.004)
 pop()
def clip(x,y,z,w):
 box(x,y,z,w,.427,.134,silver,.069)
 for sign in [-1,1]:pin(x+sign*w*.37,y,z+.074)
 ring(x,y+.212,z,.199,.069,steel)
def sheet(x,y,z,w,h,tilt=0):
 sub(x,y,z,tilt)
 box(0,0,0,w,h,.043,cream,.009)
 printed_page(0,0,.025,w*.943,h*.957)
 pop()
def graph(x,y,z,w,h,c,steps=28,phase=0):
 last=None
 for i in range(steps+1):
  pt=(x+(i/steps-.5)*w,y+h*(.28*sin(i*.52+phase)+.17*sin(i*1.64)+.06*cos(i*.176)))
  if last:line(*last,*pt,z,.059,c)
  last=pt
def pad(x,y,z,w,h,c,caption=''):
 box(x,y,z-.054,w+.021,h+.019,.104,black,.033)
 box(x,y,z,w,h,.159,c,.047)
 if caption:stamp(x,y,z+.084,caption,min(h*.88,w*1.7/len(caption)),white if c!=cream else ink)
def arc(x,y,z,r,a,d,w,c):
 wire([(x+r*cos(a+(d-a)*i/48),y+r*sin(a+(d-a)*i/48),z) for i in range(49)],w,c)

@register('base calc draw impress math startcenter writer dia prerex vprerex tex font info bookmarks clipboard logs textedit kwrite pdf')
def office(k):
 root.rotation_euler=(-.221,-.247,.081)
 if k=='base':
  # Rotary card database with stepped filing tabs.
  root.rotation_euler=(.412,-.314,.091);root.scale=(.924,)*3
  box(0,-1.445,0,3.994,.433,3.117,graphite,.12)
  for sign in [-1,1]:
   box(1.733*sign,-.491,0,.28,1.629,1.258,indigo)
   hinge(1.94*sign,.12,0,.481,.44,nickel)
   hinge(2.18*sign,.12,0,.314,.092,brass)
  for i in range(21):
   sub(0,.124,0)
   g.rotation_euler.x=-1.229+i*.129
   box(0,.696,0,3.031,1.623,.063,buff if i%3 else cream,.023)
   if i%4==0:
    box(-1.194+.118*i,1.579,0,.583,.391,.087,indigo)
    stamp(-1.194+.118*i,1.582,.053,chr(65+i),.299,cream)
   for j in range(4):box(0,.54+.233*j,.038,2.54,.027,.014,steel)
   pop()
 elif k=='calc':
  # Spreadsheet ledger beneath a brass counting frame.
  sub(-.19,.188,0,.064)
  box(0,0,0,3.473,3.904,.293,emerald)
  box(.113,0,.173,3.048,3.677,.1,cream)
  for j in range(9):box(-1.29+.343*j,0,.236,.019,3.394,.011,steel)
  for j in range(13):box(.089,1.672-.278*j,.237,2.776,.018,.01,steel)
  for i in range(6):
   for j in range(4):stamp(-.776+.684*j,1.519-.277*i,.257,str((i+7)*(j+12)),.206,ink)
  pop()
  sub(.27,-.788,.49,-.184)
  for x in [-1.733,1.733]:box(x,0,0,.206,2.036,.341,oak)
  for y in [-.913,.913]:box(0,y,0,3.637,.19,.314,oak)
  for i in range(3):
   y=.531-i*.531
   hinge(0,y,0,.054,3.481,brass)
   for j in range(8):hinge(-1.473+.276*j+(.986 if j>[2,5,3][i] else 0),y,0,.224,.229,[emerald,ruby,honey][i])
  for x in [-1.72,1.72]:
   for y in [-.911,.911]:pin(x,y,.177)
 elif k=='draw':
  box(-.136,.121,0,3.725,3.745,.161,oak)
  box(-.132,.104,.109,3.548,3.541,.081,cream)
  for i,c in enumerate([honey,orange,ruby]):
   box(-.948+.398*i,.757,.206,.725,.845,.057,c,.014,-.36*i)
  # Triangular set square built from three broad beams.
  for a,b1 in [((-1.739,-1.549),(-1.739,.334)),((-1.739,-1.549),(1.39,-1.549)),((-1.739,.334),(1.39,-1.549))]:
   line(*a,*b1,.343,.274,brass)
  for i in range(17):box(-1.664+i*.18,-1.596,.485,.024,.169 if i%4==0 else .089,.009,ink)
  pencil(.997,.09,.628,-.439,orange)
 elif k=='impress':
  root.rotation_euler=(-.113,-.243,.054)
  for x in [-1.323,0,1.323]:line(0,-.146,x,-2.079,-.241,.147,steel)
  box(0,.532,0,3.933,2.799,.09,cream)
  for y in [-.832,1.962]:hinge(0,y,.089,.149,4.32,graphite)
  for d in [-1,1]:
   for y in [-.832,1.962]:hinge(2.119*d,y,.089,.183,.151,nickel)
   box(1.303*d,-2.068,-.241,.326,.187,.322,black)
  pin(0,-.825,.253)
  for j,c in enumerate([orange,ruby,honey]):
   pts=[(-.728,.512)]+[(-.728+.941*cos(i*pi/72),.512+.941*sin(i*pi/72)) for i in range(48*j,48*(j+1)+1)]
   plate(pts,.139,.145,c)
  for j,h in enumerate([.625,1.099,1.749]):
   box(.561+.439*j,-.409+h*.5,.146,.328,h,.131,[orange,ruby,honey][j])
 elif k=='math':
  root.rotation_euler=(-.209,-.239,.149)
  box(0,0,0,4.162,3.519,.337,oak,.083)
  box(0,0,.172,3.873,3.233,.11,stock('164439'))
  text(-.209,.772,.245,'∫ x² dx',.818,cream,'Serif')
  text(.194,-.093,.246,'= x³ / 3 + C',.509,cream,'Serif')
  box(0,-1.52,.381,4.204,.14,.515,oak)
  hinge(1.123,-1.296,.456,.119,1.165,white)
  for j in range(3):box(-1.416,-1.208,.456+j*.082,.79,.444,.084,[walnut,buff,walnut][j])
  for d in [-1,1]:
   for q in [-1,1]:pin(d*1.972,q*1.671,.198,brass)
 elif k=='startcenter':
  root.rotation_euler=(-.375,-.336,.027)
  for j,col in enumerate([blue,emerald,orange]):
   y=j*1.036-1.373
   box(0,y,.1*j,3.906,.225,2.65,graphite)
   for side in [-1,1]:box(side*1.821,y+.297,.096*j,.204,.67,2.679,col)
   for i in range(3):box(0,y+.146+.093*i,.233+.131*i,3.363,.087,2.526,cream if i!=1 else buff)
   box(0,y+.477,1.584,1.223,.254,.187,col)
   for d in [-1,1]:
    box(d*1.817,y+.637,-.843,.139,1.044,.198,nickel)
    pin(d*1.831,y+.313,1.472)
   stamp(0,y+.474,1.687,['DOC','XLS','PPT'][j],.196,cream)
  sheet(-.046,1.263,-.632,2.986,1.628,.124)
 elif k=='writer':
  # Manuscript emerging from an electric type roller.
  sheet(.021,.718,-.222,3.189,2.982)
  for x in [-1.989,1.989]:hinge(x,-.643,.047,.412,.415,graphite)
  hinge(0,-.656,0,.338,3.903,steel)
  box(0,-1.304,0,4.003,1.033,1.092,blue,.152)
  box(0,-1.244,.57,3.876,.091,.086,silver)
  for i in range(35):box(-1.762+i*.103,-1.097,.568,.018,.121 if i%5 else .211,.034,white)
  box(.706,-1.26,.675,.251,.484,.22,red)
  for d in [-1,1]:
   for j in range(12):
    a=j*pi/6
    hinge(d*1.987,-.643+.406*sin(a),.406*cos(a)+.047,.039,.373,steel)
   box(d*1.59,-1.863,0,.388,.12,.663,black)
  pencil(1.542,.124,.991,-.346,navy)
 elif k in ['prerex','dia','vprerex']:
  # Node diagram, a prerequisite chart and a chart under an inspection lens.
  if k!='dia':
   box(-.21,.037,-.294,3.457,4.084,.348,teal if k=='prerex' else navy)
   box(-.192,0,-.083,3.219,3.82,.1,cream)
   stamp(-.19,1.527,.012,'CS  /  101',.34)
  pts=([(-1.417,1.249),(1.252,1.217),(-.272,-.017),(-1.358,-1.523),(1.317,-1.39)] if k=='dia' else [(-.291,.849),(-1.238,.019),(.564,.019),(-1.22,-1.151),(.571,-1.151)])
  for i,j in [(0,1),(0,2),(1,2),(2,3),(2,4),(3,4)]:line(*pts[i],*pts[j],.133,.128,nickel if k=='dia' else graphite)
  for i,(x,y) in enumerate(pts):
   c=[azure,honey,ruby,emerald,indigo][i]
   if k=='dia':
    if i in [1,3]:disc(x,y,.231,.646,.435,c)
    else:box(x,y,.231,1.2,1.094,.427,c,.089,.785 if i==2 else 0)
    pin(x,y,.466)
   else:pad(x,y,.214,1.104,.435,c,str(101+i*50))
  if k=='vprerex':
   ring(.436,.159,.562,1.136,.143,silver)
   line(1.203,-.62,2.152,-1.824,.551,.391,walnut)
  if k=='prerex':pencil(1.376,.069,.553,-.316,emerald)
 elif k=='tex':
  for i,col in enumerate([navy,emerald,ruby]):
   sub(0,i*.971-1.239,0,.116*i-.11)
   box(0,0,0,3.853,.891,2.569,col)
   box(.072,0,.116,3.731,.657,2.532,buff)
   box(-.803,0,1.374,2.183,.847,.105,col)
   text(-.819,0,1.44,['TeX','LaTeX','METAFONT'][i],.349,cream,'Serif-Bold')
   pop()
 elif k=='font':
  for i,c in enumerate([graphite,navy,walnut]):
   sub(0,.257,.191*i,(i-1)*.382)
   box(0,0,0,2.337,3.839,.156,cream)
   text(0,.419,.09,['B','G','A'][i],2.146,c,['Sans','SansMono','Serif-Bold'][i])
   for j in [-.426,1.283]:box(0,j,.101,2.214,.022,.009,ruby)
   pin(0,-1.564,.1,brass)
   pop()
 elif k=='info':
  root.rotation_euler=(-.143,-.3,-.052)
  box(0,-.589,0,.295,3.05,.294,nickel)
  disc(0,-1.994,0,1.08,.24,steel).rotation_euler.x=pi/2
  box(0,.607,0,3.249,3.022,.238,silver)
  box(0,.607,.132,3.099,2.88,.09,blue)
  text(0,.633,.183,'i',2.95,cream,'Serif-Bold')
  for x in [-1.34,1.34]:
   for y in [-.623,1.836]:pin(x,y,.189)
 elif k in ['logs','textedit','kwrite','pdf','clipboard','bookmarks']:
  if k=='logs':
   for y in [-1.654,1.654]:hinge(0,y,0,.447,3.421,buff)
   box(0,0,.419,3.252,3.384,.052,cream)
   for j in range(12):
    y=1.397-.247*j
    stamp(0,y,.458,'12:%02d   %s'%(j+13,'ERR 042' if j==5 else 'ACK %03d'%(7*j)),.244,ruby if j==5 else ink)
    for x in [-1.434,1.434]:disc(x,y,.452,.057,.014,graphite)
  elif k=='bookmarks':
   for j,c in enumerate([ruby,honey,emerald]):
    sub((j-1)*1.22,0,j*.211,(1-j)*.149)
    plate([(-.649,1.963),(.649,1.963),(.649,-2.053),(0,-1.396),(-.649,-2.053)],0,.184,c)
    ring(0,1.439,.137,.209,.059,brass);pop()
  elif k=='clipboard':
   box(0,0,0,3.338,4.086,.237,oak)
   box(0,-.134,.151,3.021,3.48,.049,cream)
   clip(0,1.76,.235,1.919)
   for j in range(5):
    y=1.041-j*.559
    box(.326,y,.187,1.764,.038,.018,steel)
    box(-.961,y,.199,.364,.346,.03,ink)
    box(-.961,y,.219,.295,.274,.021,cream)
    if j<3:wire([(-1.147,y,.267),(-.936,y-.149,.267),(-.632,y+.298,.267)],.047,emerald)
  else:
   box(0,0,0,3.39,4.091,.192,{'kwrite':indigo,'pdf':ruby,'textedit':teal}[k])
   sheet(.057,0,.15,3.102,3.928)
   if k=='pdf':
    sub(.193,-.67,.306,-.22)
    box(0,0,0,3.73,1.147,.277,ruby,.083)
    stamp(0,0,.148,'PDF',1.04,white)
    for x in [-1.55,1.55]:pin(x,0,.162)
   elif k=='textedit':
    for j in range(10):ring(-1.58,-1.699+j*.377,.169,.233,.058,silver).rotation_euler.x=1.246
    pencil(.987,-.019,.363,-.416,ruby)
   else:
    sub(.992,.032,.457,-.491)
    box(0,.37,0,.364,3.141,.311,navy,.12)
    for y in [1.25,1.379,-1.196]:box(0,y,0,.371,.079,.323,brass)
    plate([(-.206,-1.239),(.206,-1.239),(0,-1.995)],0,.141,brass)
    line(0,-1.317,0,-1.975,.081,.021,ink)
from series import modules,state_ids
for module in modules:
 path=Path(__file__).with_name(module+'.py')
 if path.exists():exec(path.read_text())
for name,builder in models.items():
 if len(sys.argv)>1 and name not in sys.argv:continue
 s.render.resolution_x=s.render.resolution_y=384
 s.cycles.samples=24
 start(-.192,-.231,.073)
 builder(name)
 if builder.__module__==__name__ and builder.__name__ in ("display_settings","workshop","services","desktop_art","utilities","finishing"):frame_object()
 save(name)
