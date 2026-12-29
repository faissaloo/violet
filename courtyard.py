"""Render with the Violet bpy interpreter. Pass --draft for a quick proof."""
from studio import b,s,mat,Vector,Path
from math import *
import sys,random
random.seed(45)
rand=random.uniform
draft='--draft' in sys.argv
s.render.resolution_x,s.render.resolution_y=1920,1200
s.render.resolution_percentage=35 if draft else 100
s.cycles.samples=4 if draft else 32
s.cycles.adaptive_min_samples=3 if draft else 8
s.cycles.adaptive_threshold=.055
s.render.film_transparent=False
s.render.image_settings.color_mode='RGB'
for ob in list(s.objects):
 if ob.type=='LIGHT': b.data.objects.remove(ob,do_unlink=True)
cam=s.camera
cam.data.type='PERSP'
cam.data.lens=24
cam.data.clip_end=600
cam.location=(0,-12,3.3)
cam.rotation_euler=(pi/2-.015,0,0)
world=s.world.node_tree
nodes=world.nodes
bg=nodes.get('Background')
sky=nodes.new('ShaderNodeTexSky')
sky.sky_type='NISHITA' if 'NISHITA' in sky.bl_rna.properties['sky_type'].enum_items.keys() else 'MULTIPLE_SCATTERING'
sky.sun_elevation=.301
sky.sun_rotation=-.285
sky.sun_size=.023
sky.air_density=1.05
sky.aerosol_density=.28
world.links.new(sky.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=.081
s.world.cycles.sample_map_resolution=1024
# Warm light reflected back from the sunlit terrace.
b.ops.object.light_add(type='AREA',location=(-9,1,16))
key=b.context.object
key.rotation_euler=(Vector((0,23,9))-key.location).to_track_quat('-Z','Y').to_euler()
key.data.shape='DISK'
key.data.size=22
key.data.energy=3500
key.data.color=(1,.84,.71)
# Share the Violet icon studio's microstructure, with larger-scale variation
# in the stone, enamel glaze and metal patina measured in scene metres.
from studio import surface
def finish(rgb,kind,metal,rough,scale,depth,glow=0,vein=False):
 a=surface(mat(rgb,metal,rough,glow),kind)
 tree=a.node_tree
 new=tree.nodes.new
 link=tree.links.new
 p=tree.nodes.get('Principled BSDF').inputs
 for f in tree.nodes:
  if f.type=="BUMP" and kind=="alloy":f.inputs["Strength"].default_value=.09
  if f.type=="MAP_RANGE" and f.outputs[0].links[0].to_socket==p['Roughness']:
   f.inputs[3].default_value=max(.025,rough-.12)
   f.inputs[4].default_value=rough+.12
 noise=new('ShaderNodeTexNoise')
 noise.inputs['Scale'].default_value=scale
 noise.inputs['Detail'].default_value=5
 noise.inputs['Distortion'].default_value=.45
 link(new('ShaderNodeTexCoord').outputs['Object'],noise.inputs[0])
 ramp=new('ShaderNodeValToRGB')
 cr=ramp.color_ramp
 cr.elements[0].position=.27
 cr.elements[0].color=(.32,.33,.42,1)
 cr.elements[1].position=.73
 cr.elements[1].color=(1.6,1.53,1.43,1)
 if vein:
  for x,v in [(.416,.74),(.431,.18),(.443,.82),(.54,1),(.55,.54),(.56,1.12)]:
   cr.elements.new(x).color=(v,v,v,1)
 link(noise.outputs[0],ramp.inputs[0])
 tint=new('ShaderNodeMixRGB')
 tint.blend_type='MULTIPLY'
 tint.inputs[0].default_value=depth
 link(p['Base Color'].links[0].from_socket,tint.inputs[1])
 link(ramp.outputs[0],tint.inputs[2])
 link(tint.outputs[0],p['Base Color'])
 if kind=='enamel':p['Coat Weight'].default_value=.06
 return a
stone=finish('bbb6c4','stone',0,.43,1.25,.69,vein=True)
sand=finish('42434c','stone',0,.43,1.65,.82,vein=True)
gold=finish('e2b97d','alloy',.85,.29,3,.4)
silver=finish('c2c9d7','alloy',.85,.25,4,.45)
tile=finish('673cab','enamel',0,.39,3.5,.76)
ink=finish('211a39','enamel',0,.41,2.4,.65)
aqua=finish('8260c5','enamel',0,.29,3,.86)
lapis=finish('233563','enamel',0,.27,4,.88)
water=finish('214262','glass',.62,.065,1.4,.24)
tree=water.node_tree
for f in tree.nodes:
 if f.type=="MAP_RANGE" and f.outputs[0].links[0].to_socket.name=="Roughness":
  f.inputs[3].default_value=.012;f.inputs[4].default_value=.056
n=tree.nodes
noise=n.new('ShaderNodeTexNoise')
noise.inputs['Scale'].default_value=3.6
noise.inputs['Detail'].default_value=4
bump=n.new('ShaderNodeBump')
bump.inputs['Distance'].default_value=.004
normal=n.get('Principled BSDF').inputs['Normal']
tree.links.new(normal.links[0].from_socket,bump.inputs['Normal'])
tree.links.new(n.new('ShaderNodeTexCoord').outputs['Object'],noise.inputs[0])
tree.links.new(noise.outputs[0],bump.inputs['Height'])
tree.links.new(bump.outputs[0],normal)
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
def circle(x,y,z,r,N=32):
 return [(x+cos(i*tau/N)*r,y+sin(i*tau/N)*r,z) for i in range(N)]
def drum(x,y,z,r,R,h,c,N=32):
 solid(circle(x,y,z,r,N),circle(x,y,z+h,R,N),c)
def braid(project,count,width,thickness,colors=(gold,silver),angular=False):
 # Stagger the depth of each ribbon at every crossing.
 for k,c in enumerate(colors):
  points=[]
  for i in range(count*32+1):
   t=tau*i/32+k*tau/len(colors)
   v=sin(t) if not angular else max(-1,min(1,asin(sin(t))*1.08))
   points.append(project(i/(count*32),width*v,thickness*1.32*cos(t)))
  pipe(points,thickness,c)
def pipe(points,r,c):
 curve=curves.setdefault((c,r),[])
 curve.append(points)
curves={}
# A low terrace at the lip of a mountain valley.
box(0,7,-.6,56,34,.62,ink)
box(0,10.5,.021,3.8,27,.026,water)
for side in [-1,1]:
 for x,w,c in [(1.95,.18,stone),(2.06,.045,gold),(2.25,.34,ink),(2.435,.05,gold)]:
  box(side*x,10.5,.025,w,27,.065,c)
 braid(lambda t,u,d:(side*2.25+u,-3+27*t,.11+d),27,.122,.011,angular=True)
for y,l,c in [(-3.08,.18,stone),(-3.19,.05,gold),(-3.37,.32,ink),(-3.55,.05,gold)]:
 box(0,y,.025,4.93,l,.065,c)
braid(lambda t,u,d:(4.88*t-2.44,-3.37+u,.11+d),5,.12,.011,angular=True)
for side in [-1,1]:box(side*2.57,10.5,.02,.27,27,.045,sand)
# Continuous three-rhombus zellige. Smaller inset lozenges trace the bands.
R=.47
dy=R*sqrt(3)
for i in range(-32,33):
 x=i*R*1.5
 for j in range(-12,30):
  y=dy*(j+.5*(i%2))
  if abs(x)<2.45 and y>-3.5:continue
  if abs(x)>max(5,(y+13)*.9):continue
  p=circle(x,y,.073,R*.99,6)
  bright=(abs(i)+2*j)%9 in [1,2]
  for k,c in enumerate([aqua,lapis,stone] if bright else [tile,ink,sand]):
   quad=[(x,y,.073),p[2*k],p[2*k+1],p[(2*k+2)%6]]
   face(quad,c)
   u,v=(x+p[2*k+1][0])/2,(y+p[2*k+1][1])/2
   if bright:
    for scale,z,material in [(.62,.075,gold),(.55,.076,c)]:
     face([(u+(a-u)*scale,v+(b-v)*scale,z) for a,b,_ in quad],material)
  pipe(p+[p[0]],.006,gold)
# Layered mountain ranges. Combine shaped summit envelopes with ridged fractal relief.
from mathutils import noise as terrain
def mountains(layer,y0,width,peaks,col,haze):
 rock=finish(col,'stone',0,.89,.46,.59,haze)
 snow=finish('e5dfef','stone',0,.8,.79,.48,.105)
 shale=finish('73738b','stone',0,.79,.4,.7,.14)
 nx,ny=660,111
 verts=[];faces=[];indices=[]
 for j in range(ny):
  t=j/(ny-1)
  for i in range(nx):
   x=width*(2*i/(nx-1)-1)
   y=y0+(t-.64)*width*.46
   dx=x+3*sin(y*.154+layer)+1.5*cos(y*.28+x*.12)
   summit=max(h-slope*hypot(dx-a,(t-.65)*width*.54) for a,h,slope in peaks)
   f=terrain.ridged_multi_fractal(Vector((x*.067,y*.075,layer*3.7+.37)),.88,2.09,7,1,2)
   z=summit+(f-.84)*(2.1+layer*2.8)-max(0,.32-t)*52
   verts.append((x,y,z))
   if i and j:
    v=len(verts)-1
    for tri in [(v-nx-1,v-nx,v),(v-nx-1,v,v-1)]:
     faces.append(tri)
     slope=max(abs(z-verts[q][2]) for q in tri)/(width*2/nx)
     line=25+2.6*sin(.35*x)+1.6*cos(.54*y)+min(6,slope*1.2)
     indices.append(1 if z>line else 2 if z>line-3 else 0)
 m=b.data.meshes.new('Alpine ridge')
 m.from_pydata(verts,[],faces)
 for c in [rock,snow,shale]:m.materials.append(c)
 m.polygons.foreach_set('material_index',indices)
 m.polygons.foreach_set('use_smooth',[True]*len(faces))
 s.collection.objects.link(b.data.objects.new('Alpine ridge',m))
# Ridges
# Raking light breaks up the rock faces on the distant slopes.
b.ops.object.light_add(type='AREA',location=(-65,58,57))
rim=b.context.object
rim.rotation_euler=(Vector((2,110,21))-rim.location).to_track_quat('-Z','Y').to_euler()
rim.data.energy=90000
rim.data.size=32
rim.data.color=(1,.82,.74)
mountains(2,122,135,[(-102,36,.67),(-65,30,.75),(-26,33,.84),(-12,26,1),(10,45,1.34),(26,33,1.12),(49,24,.8),(78,39,.81),(110,29,.6)],'666f88',.34)
mountains(1,79,88,[(-68,25,.48),(-43,22,.6),(-22,9,.76),(28,12,.57),(39,23,.62),(61,20,.64)],'41496a',.29)
mountains(0,47,56,[(-35,15,.48),(-24,10,.57),(26,8,.55),(41,18,.63)],'273951',.24)
# Flowering cherries. Linked sprays keep the individual petals affordable.
bark=finish('553440','oak',0,.77,4,.9)
petals=[finish(c,'velvet',0,.58,14,.35,.27) for c in ['ffcadc','fff1ed','ec8bab','ffb3cc','ffdce6']]
def spray():
 mesh=b.data.meshes.new('Cherry blossom spray')
 vertices=[];polys=[];colors=[]
 for m in petals:mesh.materials.append(m)
 for j in range(125):
  a=rand(0,tau);r=rand(0,.46)**.6
  pos=Vector((cos(a)*r,sin(a)*r,rand(-.29,.29)*(1-r*.76)))
  normal=Vector((rand(-1,1),rand(-1,1),rand(-.8,1))).normalized()
  axis=normal.orthogonal().normalized()
  across=normal.cross(axis)
  c=random.randrange(5)
  size=rand(.046,.115)
  for k in range(5):
   t=k*tau/5
   out=axis*cos(t)+across*sin(t)
   lateral=normal.cross(out)
   start=len(vertices)
   for u,v,z in [(0,0,0),(.64,-.41,.12),(1,-.24,.36),(.89,0,.32),(1,.24,.36),(.64,.41,.12)]:
    vertices.append(tuple(pos+size*(out*u+lateral*v+normal*z)))
   polys.append(tuple(range(start,start+6)));colors.append(c)
 mesh.from_pydata(vertices,[],polys)
 mesh.polygons.foreach_set('material_index',colors)
 return mesh
sprays=[spray() for i in range(8)]
def bloom(pos,size):
 ob=b.data.objects.new('Blossom',random.choice(sprays))
 ob.location=pos;ob.scale=(size,size,size*rand(.7,1.2))
 ob.rotation_euler=(rand(-.6,.6),rand(-.4,.4),rand(0,tau))
 s.collection.objects.link(ob)
wood=b.data.curves.new('Cherry limbs','CURVE')
wood.dimensions='3D';wood.bevel_depth=1;wood.bevel_resolution=2
wood.materials.append(bark)
s.collection.objects.link(b.data.objects.new('Cherry limbs',wood))
def limb(a,d,r,R):
 sp=wood.splines.new('BEZIER');sp.bezier_points.add(3)
 for i,pt in enumerate(sp.bezier_points):
  t=i/3
  pt.co=a.lerp(d,t)+Vector([rand(-.1,.1) for _ in range(3)])*(0 if i in (0,3) else 1)
  pt.handle_left_type=pt.handle_right_type='AUTO'
  pt.radius=r+(R-r)*t
def cherry(x,y,h):
 base=Vector((x,y,.55))
 fork=base+Vector((rand(-.54,.54),rand(-.31,.31),h*.43))
 limb(base,fork,.24,.152)
 for j in range(7):
  a=j*2.4+rand(-.3,.3)
  direction=Vector((cos(a),sin(a),0))
  swing=Vector((-sin(a),cos(a),0))
  spread=rand(1.3,2.5) if j else .6
  tip=fork+direction*spread+Vector((0,0,rand(.58,2.02) if j else h*.63))
  knee=fork.lerp(tip,.49)+swing*rand(-.45,.45)+Vector((0,0,.34))
  limb(fork,knee,.123,.08);limb(knee,tip,.082,.038)
  for i in range(5):
   origin=knee.lerp(tip,i/4)
   end=origin+direction*rand(-.16,.88)+swing*rand(-1.09,1.09)+Vector((0,0,rand(.1,1.07)))
   limb(origin,end,.04,.009)
   bloom(end,rand(.68,1.02))
   for sign in [-1,1]:
    twig=end+direction*rand(.12,.67)+swing*sign*rand(.13,.61)+Vector((0,0,rand(-.44,.38)))
    limb(origin.lerp(end,.64),twig,.017,.004)
    bloom(twig,rand(.44,.84))
for side in [-1,1]:
 for i in range(5):
  x=side*[6.55,8.7,6.45,10.5,7.8][i];y=-1.55+i*5.7
  drum(x,y,.08,1,1,.43,stone,48)
  drum(x,y,.51,1.02,1.02,.07,gold,48)
  drum(x,y,.58,.93,.93,.02,bark,48)
  cherry(x,y,rand(4.35,5.85) if i else (5.2 if side>0 else 4.6))
# Scattered petals collect at the water's edge.
scatter=random.Random(26)
for side in [-1,1]:
 for i in range(510):
  x=side*(2.6+scatter.random()**1.6*3.6)
  y=scatter.uniform(-6,12)
  z=.082+scatter.random()*.004
  if i<110:
   x=side*(1.8-scatter.random()**2*1.7)
   z=.049; y=scatter.uniform(-2.8,12)
  a=scatter.uniform(0,tau)
  w=scatter.uniform(.012,.034)
  face([(x+w*(u*cos(a)-v*sin(a)),y+w*(v*cos(a)+u*sin(a)),z+w*dz) for u,v,dz in [(-1,0,.1),(.2,-.62,0),(.92,-.37,.18),(.71,0,.12),(.96,.34,.26),(.23,.62,.14)]],scatter.choice(petals))
mesh=b.data.meshes.new('Courtyard')
mesh.from_pydata(V,[],[a for a,c in F])
mats=list(dict.fromkeys(c for a,c in F))
for c in mats:mesh.materials.append(c)
mesh.polygons.foreach_set('material_index',[mats.index(c) for a,c in F])
s.collection.objects.link(b.data.objects.new('Courtyard',mesh))
for (c,r),lines in curves.items():
 data=b.data.curves.new('Filigree','CURVE')
 data.dimensions='3D';data.bevel_depth=r;data.bevel_resolution=3
 data.materials.append(c)
 for line in lines:
  sp=data.splines.new('POLY');sp.points.add(len(line)-1)
  sp.points.foreach_set('co',[v for p in line for v in (*p,1)])
 s.collection.objects.link(b.data.objects.new('Filigree',data))
s.render.filepath=str(Path('build/cherry-terrace-proof.png' if draft else 'build/cherry-terrace.png').resolve())
assert all(c.get("finish") for c in mats+petals+[c for c,r in curves])
print("Textured materials",len(set(mats+petals).union(c for c,r in curves)),flush=True)
del V,F,curves
import gc
gc.collect()
b.ops.render.render(write_still=True)
