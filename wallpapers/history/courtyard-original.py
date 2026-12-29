"""Render with the Violet bpy interpreter. Pass --draft for a quick proof."""
from studio import b,s,mat,Vector,Path
from math import *
import sys,random
random.seed(45)
rand=random.uniform
draft='--draft' in sys.argv
s.render.resolution_x,s.render.resolution_y=1920,1200
s.render.resolution_percentage=35 if draft else 100
s.cycles.samples=4 if draft else 48
s.cycles.adaptive_min_samples=3 if draft else 8
s.cycles.adaptive_threshold=.045
s.render.film_transparent=False
s.render.image_settings.color_mode='RGB'
for ob in list(s.objects):
 if ob.type=='LIGHT': b.data.objects.remove(ob,do_unlink=True)
cam=s.camera
cam.data.type='PERSP'
cam.data.lens=21
cam.data.clip_end=600
cam.location=(0,-12,2.7)
cam.rotation_euler=(pi/2+.092,0,0)
world=s.world.node_tree
nodes=world.nodes
bg=nodes.get('Background')
sky=nodes.new('ShaderNodeTexSky')
sky.sky_type='NISHITA' if 'NISHITA' in sky.bl_rna.properties['sky_type'].enum_items.keys() else 'MULTIPLE_SCATTERING'
sky.sun_elevation=.382
sky.sun_rotation=-.51
sky.sun_size=.027
sky.air_density=1.05
sky.aerosol_density=.28
world.links.new(sky.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=.123
s.world.cycles.sample_map_resolution=1024
stone=mat('fff0d5',.02,.34)
sand=mat('dbb989',.1,.42)
gold=mat('ffc068',.78,.24)
tile=mat('08777f',.3,.21)
ink=mat('113349',.26,.28)
aqua=mat('0aa69f',.3,.23)
water=mat('107e86',.42,.095)
jet=mat('d0fcff',.36,.12,.15)
foam=mat('fff9e6',.05,.24,1.2)
for material,scale,dist in [(water,4,.018),(stone,6,.007),(tile,16,.004)]:
 tree=material.node_tree
 n=tree.nodes
 noise=n.new('ShaderNodeTexNoise')
 noise.inputs['Scale'].default_value=scale
 noise.inputs['Detail'].default_value=4
 bump=n.new('ShaderNodeBump')
 bump.inputs['Distance'].default_value=dist
 tree.links.new(n.new('ShaderNodeTexCoord').outputs['Object'],noise.inputs[0])
 tree.links.new(noise.outputs[0],bump.inputs['Height'])
 tree.links.new(bump.outputs[0],n.get('Principled BSDF').inputs['Normal'])
V,F=[],[]
def face(points,c):
 i=len(V);V.extend(points);F.append((tuple(range(i,len(V))),c))
def strip(a,d,c,loop=True):
 for i in range(0 if loop else 1,len(a)):face([a[i-1],a[i],d[i],d[i-1]],c)
def solid(a,d,c):
 strip(a,d,c);face(a[::-1],c);face(d,c)
def box(x,y,z,w,l,h,c):
 def ring(z):return [(x+i*w/2,y+j*l/2,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 solid(ring(z),ring(z+h),c)
def circle(x,y,z,r,N=16,star=1):
 return [(x+cos(i*tau/N)*r*(star if i%2 else 1),y+sin(i*tau/N)*r*(star if i%2 else 1),z) for i in range(N)]
def drum(x,y,z,r,R,h,c,N=16,star=1):
 solid(circle(x,y,z,r,N,star),circle(x,y,z+h,R,N,star),c)
def pipe(points,r,c):
 curve=curves.setdefault((c,r),[])
 curve.append(points)
curves={}
def arch(x,y,w,h,cross=False):
 # Twin circular arcs meeting at a pointed crown, with stepped archivolts.
 def path(k,d):
  out=[]
  for side in [-1,1]:
   pts=[(w*k,0)]+[(w*((k+.45)*cos(t)-.45),h+w*(k+.45)*sin(t)) for t in [acos(.45/(k+.45))*i/16 for i in range(17)]]
   if side>0:pts=pts[-2::-1]
   for u,z in pts:out.append((x+d*w,y+side*u,z) if cross else (x+side*u,y+d*w,z))
  return out
 for k,l,d,c in [(1,1.23,.16,stone),(.98,1,.17,gold),(1.04,1.14,.165,tile),(1.14,1.155,.18,gold),(1.2,1.23,.19,sand)]:
  a,e,f,g=path(k,-d),path(l,-d),path(l,d),path(k,d)
  for u,v in [(a,e),(e,f),(f,g),(g,a)]:strip(u,v,c,False)
 for side in [-1,1]:
  for z,r,H,c in [(0,.27,.28,sand),(.28,.24,.12,gold),(h-.24,.237,.19,gold),(h-.33,.224,.08,ink)]:
   drum(x if cross else x+side*w*1.11,y+side*w*1.11 if cross else y,z,w*r,w*r,H,c,8)
box(0,14,-.48,105,69,.42,stone)
box(0,4,-.06,11,26,.055,water)
for side in [-1,1]:
 for i in range(7):
  for j in range(17):box(side*(6.64+i*2),-11+j*2,-.055,1.99,1.99,.13,stone if (i+j)%3 else sand)
 for x,w,c in [(5.52,.24,stone),(5.7,.1,gold),(5.93,.35,tile),(6.13,.05,gold)]:
  box(side*x,4,.075,w,26,.055,c)
 for i in range(6):arch(side*8,-5+i*5.55,2.5,4.6,True)
 for i in range(12):
  y=-7+i*2
  pts=circle(side*5.94,y,.134,.18,16,.64)
  pipe(pts+[pts[0]],.014,gold)
# Suspended eightfold screen over the shaded terrace.
for i in range(-5,6):
 for j in range(3):
  x,y=i*2.5,-10+j*2.5
  for a in [0,pi/4]:
   p=[(x+1.25*cos(a+k*pi/2),y+1.25*sin(a+k*pi/2),6.65) for k in range(4)]
   pipe(p+[p[0]],.055,gold)
  p=circle(x,y,6.65,.86,16,.68);pipe(p+[p[0]],.04,ink)
# Pavilion
Y=32
for i in range(-8,9):arch(i*4.44,24,2,2.8)
for z,r,R,h,c in [(0,9,9,5.8,ink),(5.8,10.3,10.5,.34,gold),(6.14,10.3,9.6,.6,stone),(6.74,9.6,9.6,1.5,tile),(8.24,9.9,9.9,.21,gold)]:
 drum(0,Y,z,r,R,h,c,96)
def dome(t,a,extra=0):
 r=9.68*cos(t)+extra
 return (r*cos(a),Y+r*sin(a),8.45+10*sin(t)+.98*(t/(pi/2))**8)
for i in range(32):
 def row(j):return [dome(j*pi/64,k*tau/128) for k in range(128)]
 strip(row(i),row(i+1),tile if i%6 else aqua)
for i in range(32):
 for side in [-1,1]:pipe([dome(k*pi/96,i*tau/32+side*k*.022,.09) for k in range(49)],.075,gold)
 pipe([(9.73*cos(i*tau/32),Y+9.73*sin(i*tau/32),z) for z in [6.7,8.4]],.11,stone)
drum(0,Y,19.35,.37,.014,2.1,gold)
for side in [-1,1]:
 for x,y,H in [(14,28,22),(22,42,16),(9,45,17)]:
  for z,r,R,h,c in [(0,1,.5,.68,stone),(.68,1.13,.68,.03,gold),(.71,.68,.48,.14,tile),(.85,.79,.79,.014,gold),(.864,.6,.04,.136,stone)]:
   drum(x*side,y,z*H,r,R,h*H,c,8)
# Fountain basins and ballistic jets.
def fountain(x,y,r):
 for z,u,v,h,c in [(0,1,1,.055,stone),(.055,.96,.96,.12,tile),(.175,.985,.985,.018,gold),(.193,1,1,.035,stone),(.228,.92,.92,.002,water)]:
  drum(x,y,z*r,u*r,v*r,h*r,c,16,.765)
 for j in range(17):
  a=j*tau/16
  H=1.05 if j==16 else .45 if j%2 else .67
  for k in range(8 if j==16 else 2):
   R=rand(.03,.14) if j==16 else rand(.54,.6)
   def jetpoint(t):
    u=R*t+(.01 if j==16 else .12)
    return (x+r*u*cos(a+k*.85*(j==16)),y+r*u*sin(a+k*.85*(j==16)),r*(.23+4*H*t*(1-t)))
   pipe([jetpoint(i/32) for i in range(33)],.0034*r,jet)
   for i in range(32):
    p=jetpoint(rand(.25,1));q=tuple(n+rand(-.026,.026)*r for n in p)
    drum(*q,.003*r,.002*r,.008*r,foam,4)
fountain(0,1,3.55)
for side in [-1,1]:
 for y in [9,16]:fountain(side*4,y,1.55)
# DETAILS
# Receding relief beyond the terrace
for j,col in enumerate(['59687d','75859a','a9b0ba']):
 c=mat(col,0,.95,.38)
 a=[]
 for k in range(-230,231):
  x=k*.87
  z=6+j*4+2*sin(x*.21+j)+1.4*cos(x*.37+j*8)+rand(-.75,.75)+.6*sin(x*.88)
  a.append((x,68+j*27+rand(-2,2),z))
 for step in range(6):
  d=[(x+rand(-1,1),y-3,z-rand(2,5)) for x,y,z in a]
  for p in range(1,len(a)):
   face([a[p-1],d[p-1],a[p]],c);face([a[p],d[p-1],d[p]],c)
  a=d
for i in range(-3,4):arch(i*2.55,22,1.15,3.6)
for i in range(48):
 a=i*tau/48
 pipe([(9.65*cos(a),Y+9.65*sin(a),z) for z in [6.78,8.23]],.048,gold)
# Patterned paving and raised planters
green=mat('234836',0,.75)
for side in [-1,1]:
 for i in range(8):
  x=side*6.86;y=-6+i*3.5
  for r,c in [(.71,ink),(.65,gold),(.59,tile),(.4,gold),(.36,ink)]:
   face(circle(x,y,.078+.005*(1-r),r,16,.66),c)
 for i in range(9):
  x=side*rand(10.6,12);y=1+i*2.75
  drum(x,y,.08,1,1,.43,stone,8)
  drum(x,y,.51,1.02,1.02,.07,gold,8)
  h=rand(3,5.5)
  for k in range(26):
   t=k/26
   r=.59*(1-t**1.6)**.65
   a=[(u+rand(-.09,.09),v+rand(-.09,.09),w+rand(0,.14)) for u,v,w in circle(x,y,.6+t*h,r,20)]
   if k:strip(prev,a,green)
   prev=a
for j in range(16):
 a,d=circle(0,1,0,3.55,16,.765)[j-1:j+1] if j else (circle(0,1,0,3.55,16,.765)[-1],circle(0,1,0,3.55,16,.765)[0])
 for k in range(5):
  p=[]
  for i in range(16):
   u=i*pi/8;r=.177*(.68 if i%2 else 1)
   t=(k+.5)/5+r*cos(u)/1.96
   p.append(((a[0]*(1-t)+d[0]*t)*.965,1+(a[1]*(1-t)+d[1]*t-1)*.965,.401+r*sin(u)))
  pipe(p+[p[0]],.012,gold)
mesh=b.data.meshes.new('Courtyard')
mesh.from_pydata(V,[],[a for a,c in F])
mats=list(dict.fromkeys(c for a,c in F))
for c in mats:mesh.materials.append(c)
mesh.polygons.foreach_set('material_index',[mats.index(c) for a,c in F])
s.collection.objects.link(b.data.objects.new('Courtyard',mesh))
for (c,r),lines in curves.items():
 data=b.data.curves.new('Filigree','CURVE')
 data.dimensions='3D';data.bevel_depth=r;data.bevel_resolution=1
 data.materials.append(c)
 for line in lines:
  sp=data.splines.new('POLY');sp.points.add(len(line)-1)
  sp.points.foreach_set('co',[v for p in line for v in (*p,1)])
 s.collection.objects.link(b.data.objects.new('Filigree',data))
s.render.filepath=str(Path('build/courtyard-proof.png' if draft else 'build/courtyard.png').resolve())
b.ops.render.render(write_still=True)
