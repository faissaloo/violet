from pathlib import Path
exec(Path(__file__).with_name('studio.py').read_text())
outdir='preview/controls'
s.render.resolution_x=s.render.resolution_y=384
s.cycles.samples=24
chrome=mat('f4f7ff',.59,.25)
jade=mat('77d338',.21,.22)
blue=mat('386bc6',.27,.2)
ruby=mat('ba4124',.23,.32)
import random
rng=random.Random(13)
def blocks(items,materials,edge=.008):
 # Disconnected solids keep individual mortar gaps and chamfers.
 verts=[];faces=[]
 for x,y,z,w,h,t,k in items:
  j=len(verts)
  verts.extend((x+a*w/2,y+d*h/2,z+e*t/2) for e in [-1,1] for a,d in [(-1,-1),(1,-1),(1,1),(-1,1)])
  faces.extend(tuple(j+i for i in face) for face in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 mesh=b.data.meshes.new('masonry')
 mesh.from_pydata(verts,[],faces)
 obj=b.data.objects.new('masonry',mesh)
 s.collection.objects.link(obj)
 b.context.view_layer.objects.active=obj
 finish(materials[0],edge)
 for c in materials[1:]:mesh.materials.append(c)
 for f in mesh.polygons:f.material_index=items[f.index//6][-1]
def cable(points,r,c):
 curve=b.data.curves.new('wire','CURVE')
 curve.dimensions='3D'
 curve.bevel_depth=r
 curve.bevel_resolution=4
 path=curve.splines.new('POLY')
 path.points.add(len(points)-1)
 for p,xyz in zip(path.points,points):p.co=(*xyz,1)
 o=b.data.objects.new('wire',curve)
 s.collection.objects.link(o)
 o.parent=g
 curve.materials.append(c)
def bolt(x,y,z):
 disc(x,y,z,.132,.021,black)
 disc(x,y,z+.017,.107,.029,silver,.01)
 box(x,y,z+.034,.153,.026,.008,ink,.002,.62)
 box(x,y,z+.034,.153,.026,.008,ink,.002,-.95)
brushed=grain('d4dce6',(4,122,4),.64,.32)
gunmetal=grain('464957',(4,98,4),.72,.33)
arrow=[(-2.32,0),(-.127,2.121),(-.127,.908),(2.151,.908),(2.151,-.908),(-.127,-.908),(-.127,-2.121)]
def machined(face):
 slab(arrow,.56,gunmetal,.078)
 for scale,height,z,c,r in [(1,.129,.253,chrome,.049),(.947,.089,.356,dark,.027),(.905,.087,.435,face,.027)]:
  o=slab([(x*scale,y*scale) for x,y in arrow],height,c,r)
  o.location.z=z
 for x,y in [(-1.244,0),(1.58,0)]:bolt(x,y,.483)
 for i in range(3):
  x=.426+i*.228
  box(x,0,.485,.076,1.032,.016,steel,.005)
  box(x-.037,0,.496,.019,1.029,.01,white,.003)
for name,a in [('back',0),('forward',pi),('up',-pi/2)]:
 start(.245,-.181,a)
 machined(brushed)
 save(name)
start(.298,-.527)
root.scale=(.924,)*3
mortar=stock('bca88d')
tile=[surface(stock(c),"terracotta") for c in ['933b20','a74223','bc5832','803323','a2351c']]
stone=[surface(stock(c),"stone") for c in ['e6cfab','e1c7a2','d3ba94','dec6ab']]
slab([(-1.644,-1.76),(1.644,-1.76),(1.644,.39),(0,1.794),(-1.644,.39)],2.64,mortar)
bricks=[]
for j in range(23):
 y=-1.68+j*.153
 half=min(1.644,(1.799-y)*1.16)
 if half<.08:continue
 for i in range(10):
  x=-1.645+i*.409-(j%2)*.207
  l,h=max(-half,x),min(half,x+.396)
  if h-l>.036:bricks.append(((l+h)/2,y,1.325,h-l,.144,.049,rng.randrange(4)))
 if j<14:
  for i in range(7):
   z=-1.348+i*.418
   bricks.append((1.64,y,z+.208,.044,.144,.407,rng.randrange(4)))
blocks(bricks,stone,.005)
for side in [-1,1]:
 g=group(root,(side*.975,1.076,0),(0,0,-side*.722))
 box(0,0,0,2.732,.166,3.266,walnut)
 box(0,0,1.631,2.777,.183,.068,paper)
 roof=[]
 for j in range(9):
  x=side*(1.228-j*.307)
  for i in range(14):
   z=-1.641+i*.245
   roof.append((x,.093+j*.016,z+.119,.328,.092,.238,rng.randrange(5)))
 blocks(roof,tile,.011)
 g=root
box(1.219,1.239,-.636,.557,1.741,.528,walnut)
blocks([(1.218,.62+i*.144,-.631,.571,.134,.55,i%4) for i in range(11)],tile)
box(1.218,2.167,-.631,.694,.129,.713,buff)
box(1.218,2.235,-.631,.439,.026,.453,black)
if len(sys.argv)==1 or 'home' in sys.argv:
 exec(Path(__file__).with_name('cottage.py').read_text())
 cottage()
s.render.resolution_x=s.render.resolution_y=896
save('home')
s.render.resolution_x=s.render.resolution_y=384
start(-.16,-.26)
box(0,-1.85,-.1,2.42,.2,1.47,silver)
box(0,-1.4,-.29,.95,.99,.4,steel)
box(0,.43,0,4.52,3.27,.5,silver,.12)
box(0,.56,.26,4.31,2.81,.05,black)
print_photo(0,.56,.292,4.09,2.57,photograph('Northan_lights_by_mizuno.webp'))
box(0,-.993,.26,4.026,.073,.021,gunmetal)
for j in range(14):box(-1.916+.084*j,-.99,.279,.028,.062,.018,black)
disc(1.883,-.994,.287,.048,.029,green)
box(0,-1.87,.601,2.228,.026,.067,dark)
save('desktop')
start(-.201,-.179,-.124)
for i in range(7):
 g=group(root,(0,.03*i-.099,i*.067),(0,0,.233-.039*i))
 box(0,0,0,3.311,4.138,.053,[walnut,buff,paper,white,paper,buff,paper][i],.007)
printed_page(0,0,.028,3.301,4.126)
g=group(g,(1.336,-1.845,.045),(0,0,.14))
g.scale=(.705,)*3
for x in [-.134,.134]:box(x,-.322,.027,.219,.736,.027,mat('81202a',0,.51),.007,x)
wax=mat('930d1d',.06,.319)
disc(0,0,.079,.482,.07,wax,.029)
ring(0,0,.121,.384,.046,wax)
typography(0,0,.129,'B',.527,brass,'Serif-Italic')
g=group(g.parent,(-1.316,1.742,.107),(0,0,-.296))
wire=[(-.204,-.182,0),(-.204,.301,0)]
wire+=[(.204*m.cos(i*pi/24),.301+.204*m.sin(i*pi/24),0) for i in range(24,-1,-1)]
wire+=[(.204,-.541,0)]+[(.039+.165*m.cos(i*pi/24),-.541-.165*m.sin(i*pi/24),0) for i in range(25)]
wire+=[(-.126,.239,0)]
cable(wire,.044,silver)
s.render.resolution_x=s.render.resolution_y=1024
save('docs')
s.render.resolution_x=s.render.resolution_y=384
start(.25,-.18)
box(0,-1.56,-.1,4.28,.74,2.19,silver,.12)
box(0,-1.49,1.01,3.6,.31,.06,black)
for i in range(25):box(i*.085-1.66,-1.507,1.044,.031,.243,.02,steel)
disc(1.57,-1.5,1.072,.063,.032,green)
for x in [-1.943,1.943]:bolt(x,-1.593,1.009)
g=group(root,(0,.54,.55),(0,0,pi/2))
g.scale=(.82,.94,1)
machined(grain("79bb42",(3,104,2),.32,.34))
save('download')
for name in ['grid','list']:
 start(-.22,-.2)
 if name=='grid':
  for x in [-1.08,1.08]:
   for y in [-1.08,1.08]:
    box(x,y,0,1.887,1.887,.659,dark,.119)
    box(x,y,.31,1.753,1.753,.24,chrome,.087)
    box(x,y,.428,1.477,1.477,.041,steel,.021)
    box(x,y,.46,1.363,1.363,.038,brushed,.015)
 else:
  for y in [-1.53,0,1.53]:
   box(-1.61,y,0,1,1,.66,lilac,.14)
   box(.81,y,0,2.9,.89,.62,brushed,.13)
   for i in [-1,0,1]:box(.81,y+i*.172,.313,2.34,.057,.029,steel)
 save(name)
start(.17,-.18)
g=group(root,(0,0,0),(0,0,-.704))
box(0,0,0,.684,3.19,.493,chrome,.123)
box(0,-.12,.248,.322,2.295,.03,steel)
ring(0,-1.732,0,.492,.231,silver)
slab([(-.359,1),(-.921,1.496),(-.921,2.015),(-.442,2.421),(-.442,1.789),(.448,1.789),(.448,2.421),(.922,2.015),(.922,1.496),(.359,1)],.537,chrome,.078)
g=group(root,(0,0,.594),(0,0,.735))
box(0,0,0,.36,4.871,.356,silver)
box(0,1.168,0,.876,2.38,.864,mat('ea9516',.224,.217),.155)
for x in [-.223,.223]:box(x,1.25,.437,.086,1.687,.02,walnut)
box(0,.114,0,1.01,.294,1.013,dark)
box(0,-2.332,0,.537,.464,.15,steel)
for i in range(8):box(0,1.083+i*.138,.438,.259,.047,.031,brass)
for i in [-1,1]:box(0,i*.071,.543,.941,.019,.027,silver)
save('apps')
start(-.19,-.22)
slab([(-1.61,2.11),(1.542,0),(-1.61,-2.11)],.7,brushed,.136)
save('next')
start(.38,-.08)
for i in range(26):
 a=i*pi/13
 for direction in [-1,1]:
  wire=[]
  for k in range(30):
   v=k/29
   t=a+direction*v*1.171
   r=1.378+.478*v
   wire.append((r*m.cos(t),-1.71+3.42*v,r*m.sin(t)))
  cable(wire,.033,brushed)
for y,r in [(-1.695,1.379),(1.683,1.851)]:
 ring(0,y,0,r,.142,chrome).rotation_euler.x=pi/2
 ring(0,y*.894,0,r,.051,steel).rotation_euler.x=pi/2
disc(0,-1.68,0,1.36,.084,gunmetal).rotation_euler.x=pi/2
save('trash')
start(-.26,-.3,-.32)
ball(0,0,0,1.98,blue)
for i in range(4):ring(0,0,0,2,.076,chrome).rotation_euler.y=i*pi/4
for y in [-1.16,0,1.16]:ring(0,y,0,m.sqrt(4-y*y),.09,chrome).rotation_euler.x=pi/2
for i in range(8):ring(0,0,0,1.991,.018,silver).rotation_euler.y=(2*i+1)*pi/16
for y in [-1.698,-.62,.62,1.698]:ring(0,y,0,m.sqrt(4-y*y),.026,brushed).rotation_euler.x=pi/2
ring(0,0,0,2.091,.088,brass)
for y in [-2.196,2.196]:disc(0,y,0,.206,.167,brass).rotation_euler.x=pi/2
save('network')
start(-.17,-.25)
ring(-.53,.56,0,1.39,.244,chrome)
ball(-.53,.56,0,1.29,mat('71bbd4',.36,.13)).scale.z=.31
line(.48,-.48,2.05,-2.06,0,.63,chrome)
line(.84,-.84,2,-2,.04,.67,walnut)
ring(-.53,.56,.155,1.301,.063,brass)
ring(-.53,.56,.159,1.461,.041,steel)
g=group(root,(1.45,-1.45,.085),(.0,.0,pi/4))
for y in [-.726,-.568,.576,.733]:box(0,y,0,.754,.091,.756,brass,.031)
for i in range(9):box(0,-.431+i*.107,.311,.654,.039,.074,gunmetal,.012)
save('search')
for name in ['close','maximize','minimize','expand']:
 start(-.14,-.14)
 if name=='close':
  for k in [-1,1]:line(-1.81,1.81*k,1.81,-1.81*k,0,1,white)
 if name=='maximize':
  for k in [-1,1]:box(1.93*k,0,0,.68,4.38,.52,white)
  box(0,1.62,0,4.52,1.21,.56,white)
  box(0,-1.92,0,4.52,.63,.56,white)
 if name=='minimize':box(0,-1.32,0,4.39,1.09,.58,brushed)
 if name=='expand':slab([(-2.28,1.45),(2.28,1.45),(0,-1.66)],.72,brushed,.15)
 save(name)
