"""Render with the Violet bpy interpreter. Pass --draft for a quick proof."""
from studio import b,s,mat,Vector,Path
from math import *
from terrace import mosaic
import sys,random
random.seed(45)
rand=random.uniform
draft='--draft' in sys.argv
s.render.resolution_x,s.render.resolution_y=1920,1200
s.render.resolution_percentage=35 if draft else 100
s.cycles.samples=4 if draft else 48
s.cycles.adaptive_min_samples=3 if draft else 12
s.cycles.adaptive_threshold=.045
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
sky.sun_elevation=.256
sky.sun_rotation=-.398
sky.sun_size=.011
sky.sun_intensity=.97
sky.air_density=1.16
sky.aerosol_density=1.12
world.links.new(sky.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=.091
s.world.cycles.sample_map_resolution=2048
s.cycles.diffuse_bounces=5
# Warm light reflected back from the sunlit terrace.
b.ops.object.light_add(type='AREA',location=(-9,1,16))
key=b.context.object
key.rotation_euler=(Vector((0,23,9))-key.location).to_track_quat('-Z','Y').to_euler()
key.data.shape='DISK'
key.data.size=22
key.data.energy=1750
key.data.color=(1,.79,.60)
key.data.specular_factor=0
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
gold=finish('e2b97d','alloy',.85,.29,3,.4)
silver=finish('c2c9d7','alloy',.85,.25,4,.45)
ink=finish('211a39','enamel',0,.41,2.4,.65)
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
mosaic(face,finish)
# The stream cuts through forested foothills between the two villages.
# Use the same height field for planting and laying the stone foundations.
from mathutils import noise as terrain
land=random.Random(671)
def field(x,y,z=0):
 return terrain.noise(Vector((x,y,z)),noise_basis='PERLIN_NEW')

def hillside(x,y):
 bank=abs(x-1.7*sin(.28*y))
 grade=.54*min(19,bank)+.345*(y-39)-1.24
 folds=1.12*sin(.48*x+.19*y)+.55*cos(.72*x-.35*y)
 return (grade+folds+field(x*.37,y*.33)*.68+field(x*1.32,y*1.32)*.13
         -max(0,y-52)*.91-max(0,36-y)*.63)

def ridge_mesh(name,verts,nx,materials,select,smooth):
 faces=[];indices=[]
 for v in range(nx+1,len(verts)):
  if v%nx==0:continue
  a,b1,c,d=v-nx-1,v-nx,v,v-1
  # Split along the shorter diagonal to follow the rock's natural creases.
  pairs=((a,b1,c),(a,c,d)) if abs(verts[a][2]-verts[c][2])<abs(verts[b1][2]-verts[d][2]) else ((a,b1,d),(d,b1,c))
  for tri in pairs:
   faces.append(tri)
   if select:
    p,q,r=(Vector(verts[k]) for k in tri)
    normal=(q-p).cross(r-p).normalized()
    indices.append(select((p+q+r)/3,normal))
 mesh=b.data.meshes.new(name)
 mesh.from_pydata(verts,[],faces)
 for material in materials:mesh.materials.append(material)
 if select:mesh.polygons.foreach_set('material_index',indices)
 mesh.polygons.foreach_set('use_smooth',[smooth]*len(faces))
 s.collection.objects.link(b.data.objects.new(name,mesh))

def snowpack(rock,snow):
 # Blend snow at shading points, so that the snow line can cross a triangle.
 tree=rock.node_tree
 new,link=tree.nodes.new,tree.links.new
 geometry=new('ShaderNodeNewGeometry')
 def height(vector):
  xyz=new('ShaderNodeSeparateXYZ')
  link(vector,xyz.inputs[0])
  return xyz.outputs[2]
 def combine(a,factor,bias):
  node=new('ShaderNodeMath')
  node.operation='MULTIPLY_ADD'
  link(a,node.inputs[0])
  node.inputs[1].default_value=factor
  if isinstance(bias,(int,float)):node.inputs[2].default_value=bias
  else:link(bias,node.inputs[2])
  return node.outputs[0]
 def drift(scale):
  noise=new('ShaderNodeTexNoise')
  noise.inputs['Scale'].default_value=scale
  noise.inputs['Detail'].default_value=5
  noise.inputs['Roughness'].default_value=.64
  link(geometry.outputs['Position'],noise.inputs[0])
  return noise.outputs[0]
 # High, sheltered ledges hold snow. Vertical ribs show through the cap.
 level=combine(height(geometry.outputs['Normal']),15,combine(height(geometry.outputs['Position']),.61,0))
 cover=combine(drift(.245),18,level)
 cover=combine(drift(1.86),10,cover)
 blend=new('ShaderNodeMapRange')
 blend.inputs[1].default_value=34.2
 blend.inputs[2].default_value=39.8
 link(cover,blend.inputs[0])
 ice=new('ShaderNodeBsdfPrincipled')
 ice.inputs['Base Color'].default_value=snow
 ice.inputs['Roughness'].default_value=.84
 bump=new('ShaderNodeBump')
 bump.inputs['Distance'].default_value=.103
 link(drift(3.5),bump.inputs['Height'])
 link(bump.outputs[0],ice.inputs['Normal'])
 mix=new('ShaderNodeMixShader')
 link(blend.outputs[0],mix.inputs[0])
 link(tree.nodes.get('Principled BSDF').outputs[0],mix.inputs[1])
 link(ice.outputs[0],mix.inputs[2])
 link(mix.outputs[0],tree.nodes.get('Material Output').inputs[0])

def mountains(layer,y0,width,peaks,col,haze):
 rock=finish(col,'stone',0,.89,.94,.95,haze,vein=True)
 if layer==2:snowpack(rock,(.77,.81,.95,1))
 nx,ny=1081,221
 verts=[]
 for j in range(ny):
  t=j/(ny-1)
  for i in range(nx):
   x=width*(2*(i+land.uniform(-.22,.22))/(nx-1)-1)
   y=y0+(t-.64)*width*.46+land.uniform(-.052,.052)
   dx=x+3*sin(y*.154+layer)+1.5*cos(y*.28+x*.12)
   summit=max(h-slope*hypot(dx-a,(t-.65)*width*.54) for a,h,slope in peaks)
   f=terrain.ridged_multi_fractal(Vector((x*.067,y*.075,layer*3.7+.37)),.88,2.09,7,1,2)
   z=summit+(f-.84)*(2.1+layer*2.8)-max(0,.32-t)*52
   # Slanting buttresses, broken ledges and fine fluting below the snow.
   flute=terrain.ridged_multi_fractal(Vector((x*.46+y*.14,y*.17,layer+.7)),.81,2.12,5,1,2)
   bed=sin(z*3.7+.8*x+field(x*.26,y*.24)*3)
   z+=1.34*(flute-.88)+.18*field(x*1.6,y*1.3)+.082*bed
   # Offset the rock surface across the fall line, breaking up long cliffs.
   ledge=field(x*.58,z*.66,y*.24)*.53+.145*field(x*2.3,z*2.7,y)
   verts.append((x+ledge*.32,y+ledge,z))
 ridge_mesh('Alpine ridge',verts,nx,[rock],None,True)

# Raking light on the high ridges.
b.ops.object.light_add(type='AREA',location=(-65,58,57))
rim=b.context.object
rim.rotation_euler=(Vector((2,110,21))-rim.location).to_track_quat('-Z','Y').to_euler()
rim.data.energy=100000
rim.data.size=19
rim.data.color=(1,.79,.59)
mountains(2,122,135,[(-102,36,.67),(-65,30,.75),(-26,33,.84),(-12,26,1),(10,45,1.34),(26,33,1.12),(49,24,.8),(78,39,.81),(110,29,.6)],'5e6382',.19)
mountains(1,79,88,[(-68,25,.48),(-43,22,.6),(-22,9,.76),(28,12,.57),(39,23,.62),(61,20,.64)],'41496a',.16)
meadow=[finish(c,'velvet',0,.86,2.94,.93,.13) for c in ['506746','7f894b','2b514b','4d474d']]
def ground(p,n):
 if n.z<.40:return 3
 patch=field(p.x*.45,p.y*.48)
 return 1 if patch>.22 else 2 if patch<-.14 else 0
nx=521
verts=[]
for j in range(250):
 for i in range(nx):
  x=(i-260)*.14
  y=24.1+j*.144
  verts.append((x,y,hillside(x,y)))
ridge_mesh('Juniper valley',verts,nx,meadow,ground,True)
del verts

# The village gets all its light from the sky, sun and reflected daylight.
plaster=[finish(c,'stone',0,.78,6,.36) for c in ['ffebcc','f6d8af','fdf8ee','edc29d']]
roof=[finish(c,'terracotta',0,.73,7,.5) for c in ['bc5c38','8e4c41','396d70']]
foundation=finish('76645b','stone',0,.87,5,.81)
limestone=finish('cdb99e','stone',0,.8,11,.64)
timber=finish('593525','oak',0,.69,8,.6)
cedar=finish('934927','oak',0,.65,7,.55)
shutters=[finish(c,'oak',0,.68,7,.49) for c in ('225353','49636d','653837')]
panes=[finish(c,'glass',.08,.36,3,.21) for c in ('182537','23394c','1d3341','39546a')]
village_materials=plaster+roof+shutters+panes+[foundation,limestone,timber,cedar]
assert all(m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value==0
           for m in village_materials)

houses=[]
def dwelling(x,y,scale):
 origin=x,y
 start=len(V)
 detail=random.Random(f'house-{len(houses)}')
 z=hillside(x,y)
 w=scale*land.uniform(.87,1.27);d=w*.76
 floor=z+.23*w
 wall=land.choice(plaster)
 cap=land.choice(roof)
 shutter=detail.choice(shutters)
 # The retaining wall flares downhill. Alternate masonry courses and coping.
 def base(z,r):
  return [(x+i*w*.595*r,y+j*d*.645*r,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 solid(base(floor-1.65*w,1.64),base(floor,1),foundation)
 for i in range(1,8):
  depth=i*.18
  r=1+depth*.64/1.65
  solid(base(floor-depth*w,r+.023),base(floor-(depth-.026)*w,r+.016),limestone)
 box(x,y,floor,w*1.26,d*1.37,.065*w,limestone)
 floor+=.065*w
 levels=land.choice([1,1,2,2,2,3])
 for k in range(levels):
  front=y-d/2
  h=.46*w
  balcony=k>0 and (k==levels-1 or detail.random()<.56)
  # Set the glazing back from the face. Build the jambs and lintels around it.
  box(x,y+.042*w,floor,w,d-.084*w,h,wall)
  for i,col in enumerate((-.31,0,.31)):
   cx=x+col*w
   pane=land.choice(panes)
   door=i==1 and (k==0 or balcony)
   sill=0 if door else .135
   opening=.205 if door else .173
   left=-.5 if i==0 else col-.155
   right=.5 if i==2 else col+.155
   def facade(a,b,bottom,top):
    box(x+(a+b)*w/2,front+.042*w,floor+bottom*w,(b-a)*w,.084*w,(top-bottom)*w,wall)
   facade(left,col-opening/2,0,.46)
   facade(col+opening/2,right,0,.46)
   facade(col-opening/2,col+opening/2,.365,.46)
   if sill:facade(col-opening/2,col+opening/2,0,sill)
   box(cx,front+.06*w,floor+sill*w,opening*w,.054*w,(.365-sill)*w,cedar if door else pane)
   box(cx,front-.017*w,floor+.355*w,(opening+.075)*w,.074*w,.041*w,limestone)
   if not door:
    box(cx,front-.016*w,floor+.11*w,.233*w,.1*w,.035*w,limestone)
    box(cx,front+.022*w,floor+.135*w,.019*w,.033*w,.23*w,timber)
    for side in (-1,1):
     box(cx+side*.118*w,front-.016*w,floor+.135*w,.055*w,.036*w,.218*w,shutter)
   elif k==0:
    box(cx,front-.078*w,floor+.39*w,.35*w,.22*w,.045*w,cap)
    box(cx,front-.089*w,floor,.3*w,.18*w,.039*w,limestone)
  for side in (-1,1):
   for pos in (-.17,.11):
    box(x+side*w*.5,y+pos*w,floor+.13*w,.021*w,.14*w,.215*w,panes[0])
    box(x+side*w*.51,y+pos*w,floor+.11*w,.057*w,.19*w,.028*w,limestone)
  if balcony:
   box(x,front-.091*w,floor,.99*w,.21*w,.046*w,limestone)
   box(x,front-.19*w,floor+.155*w,.99*w,.034*w,.028*w,cedar)
   for post in range(9):
    box(x+(post-4)*.117*w,front-.19*w,floor,.026*w,.03*w,.16*w,timber)
   for side in (-1,1):
    box(x+side*.466*w,front-.178*w,floor,.041*w,.041*w,h,timber)
  floor+=h
  box(x,y-.025*w,floor,w*1.1,d+.19*w,.023*w,timber)
  box(x,y-.025*w,floor+.023*w,w*1.11,d+.2*w,.023*w,limestone)
  floor+=.046*w
  if k==0 and levels>1:
   x+=w*land.uniform(-.1,.1);w*=.82;d*=.87
 # A mix of shaded roof terraces and hipped tile roofs breaks up the skyline.
 terrace=land.random()<.52
 if terrace:
  box(x,y,floor,w*1.09,d*1.12,.047*w,limestone)
  for side in (-1,1):
   box(x+side*.49*w,y,floor,.065*w,d,.144*w,wall)
   box(x,y+side*.47*d,floor,w,.064*w,.121*w,wall)
  box(x+.205*w,y+.067*w,floor,.42*w,d*.58,.32*w,wall)
  box(x+.205*w,y+.067*w,floor+.32*w,.51*w,d*.72,.064*w,cap)
  box(x+.205*w,y+.052*w-d*.29,floor+.133*w,.169*w,.042*w,.156*w,shutter)
  for i in range(3):
   box(x+(-.46+i*.18)*w,y-.31*w,floor,.026*w,.026*w,.298*w,timber)
  box(x-.27*w,y-.14*w,floor+.29*w,.52*w,.48*w,.036*w,cap)
 else:
  rise=detail.uniform(.19,.315)*w
  def course(t,lip):
   return [(x+i*w*(.61-.43*t+lip),y+j*w*(.547-.527*t+lip)-.05*w,
            floor+rise*t) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  for i in range(5):
   solid(course(i/5,.015),course((i+1)/5,0),cap)
  box(x,y-.05*w,floor+rise,.48*w,.103*w,.052*w,cedar)
  box(x+.27*w,y+.108*w,floor,.109*w,.131*w,rise+.105*w,wall)
  box(x+.27*w,y+.108*w,floor+rise+.105*w,.158*w,.157*w,.046*w,cap)
 # Rotate the whole assembly without changing the layout or forest random stream.
 angle=detail.choice((-1,1))*detail.uniform(.13,.43)
 u,v=origin
 for i in range(start,len(V)):
  px,py,pz=V[i]
  V[i]=(u+(px-u)*cos(angle)-(py-v)*sin(angle),v+(px-u)*sin(angle)+(py-v)*cos(angle),pz)
 houses.append((x,y,scale))
# Groups of homes climb the slopes, leaving a wooded ravine at the centre.
for cx,cy,count,size in [(-7.4,42,10,1.01),(-5.6,49,8,.74),(5.4,45,10,1.01),(11.9,49,8,.78),(-15,50,6,.79),(2.2,51,4,.66)]:
 for j in range(count):
  for _ in range(60):
   x=cx+land.uniform(-3,3);y=cy+land.uniform(-2.4,2.4)
   if hillside(x,y)<.25:continue
   if all(hypot(x-a,y-b1)>1.35*size for a,b1,_ in houses):
    dwelling(x,y,size)
    break

# Contour paths connect neighbouring homes. Low retaining walls catch the sun
# on the downhill edge. Follow the grade in short segments even on tight bends.
ochre=finish('d4b283','stone',0,.89,8,.75,.12)
def footpath(a,b):
 x,y,_=a
 dx,dy=b[0]-x,b[1]-y
 length=hypot(dx,dy)
 count=ceil(length*13)
 last=None
 for i in range(count+1):
  t=i/count
  bend=.135*sin(t*tau)
  section=[]
  for offset in (-.093,.093):
   px=x+dx*t-dy*(bend+offset/length)
   py=y+dy*t+dx*(bend+offset/length)
   z=hillside(px,py)+.043
   section.append((px,py,z))
  if last:
   strip(last,section,ochre,False)
   for p,q in zip(last,section):
    face([p,q,(*q[:2],q[2]-.145),(*p[:2],p[2]-.145)],foundation)
  last=section
linked=houses[:1]
remaining=houses[1:]
while remaining:
 distance,a,d=min((hypot(u[0]-v[0],u[1]-v[1]),u,v) for u in linked for v in remaining)
 if distance<5.6:footpath(a,d)
 linked.append(d)
 remaining.remove(d)

# Each conifer has overlapping, ragged skirts with tips that catch the light.
needles=[finish(c,'velvet',0,.84,4,.75,.16) for c in ['173837','285449','416348','527040','768b44','38625a']]
def grove():
 verts=[];polys=[];colors=[]
 for j in range(9200):
  x=land.uniform(-29,29);y=land.uniform(26,55)
  z=hillside(x,y)
  if z< -1.7 or z>14 or field(x*.39,y*.38)<-.26:continue
  if any(abs(x-a)<.84*w and abs(y-b1)<.85*w for a,b1,w in houses):continue
  garden=any(abs(x-a)<1.22*w and 0<b1-y<2.5*w for a,b1,w in houses)
  h=land.uniform(.36,1.48)*(.62 if z>10 else 1)
  if land.random()<.24:h*=.41
  if garden:h*=.56
  width=h*land.uniform(.13,.29)
  tint=land.choice([0,1,1,2,2,3,4,5])
  lean=land.uniform(-.07,.07)*h
  for k in range(5):
   angle=land.random()*tau
   start=len(verts)
   for i in range(14):
    a=angle+i*tau/14
    r=width*(1-k*.163)*land.uniform(.75,1.25)*(.64 if i%2 else 1.1)
    verts.append((x+cos(a)*r+lean*k*.25,y+sin(a)*r,z+h*(k*.158+land.uniform(-.055,.036)+(.075 if i%2 else 0))))
   verts.append((x+lean*(k+1)*.25,y,z+h*(.39+.153*k)))
   for i in range(14):
    polys.append((start+i,start+(i+1)%14,start+14))
    colors.append(tint if k<3 or tint>2 else tint+1)
 mesh=b.data.meshes.new('Mountain forest')
 mesh.from_pydata(verts,[],polys)
 for m in needles:mesh.materials.append(m)
 mesh.polygons.foreach_set('material_index',colors)
 s.collection.objects.link(b.data.objects.new('Mountain forest',mesh))
grove()

# A second, more distant tree line steps down into the pass. Cooler pigments
# here let the closer cedar groves and plaster walls stand out in sunlight.
def treeline(x,y):
 return (9.6+.34*abs(x+3)+1.35*sin(.39*x+y*.2)+.9*cos(.66*x-.31*y)
         +1.56*field(x*.32,y*.28)-abs(y-70)*.84)
farwoods=[finish(c,'velvet',0,.87,2,.84,.32) for c in ['324c5a','415a65','35495e','516967']]
verts=[]
for j in range(98):
 for i in range(285):
  x=(i-142)*.18
  y=54+j*.22
  verts.append((x,y,treeline(x,y)))
ridge_mesh('Wooded pass',verts,285,farwoods,lambda p,n:1 if n.z>.68 else 0,True)
del verts
# Small broken crowns silhouette against the distant rock. Use a separate
# random stream to keep the settlement and cherry trees stable.
brush=random.Random(442)
for j in range(4900):
 x=brush.uniform(-20,20);y=brush.uniform(56,71)
 z=treeline(x,y)
 if field(x*.51,y*.6)<-.23:continue
 height=brush.uniform(.29,.98)
 width=height*brush.uniform(.16,.34)
 color=brush.choice(farwoods)
 lean=brush.uniform(-.06,.06)
 for tier in range(3):
  ring=circle(x+lean*tier/3,y,z+height*(tier*.3-.21),width*(1-.23*tier),6)
  ring=[(px,py,pz+(.09*height if i%2 else 0)) for i,(px,py,pz) in enumerate(ring)]
  tip=(x+lean*(tier+1)/3,y,z+height*(.44+tier*.28))
  for k in range(6):face([ring[k-1],ring[k],tip],color)

# Low orchard crowns cluster around the footpaths and soften retaining walls.
orchard=[finish(c,'velvet',0,.86,5,.76,.18) for c in ['617739','abb04f','769749','c18c49','426a47']]
for x,y,w in houses:
 for i in range(9):
  px=x+brush.uniform(-.96,.96)*w
  py=y-brush.uniform(.58,1.06)*w
  z=hillside(px,py)
  radius=brush.uniform(.09,.245)*w
  c=brush.choice(orchard)
  last=circle(px,py,z-radius*.49,radius*.65,7)
  for dz,r in [(.39,1),(.95,.81),(1.31,.34)]:
   ring=[(a,b1,h+brush.uniform(-.14,.14)*radius)
         for a,b1,h in circle(px,py,z+radius*dz,radius*r,7)]
   strip(last,ring,c)
   last=ring
  face(last,c)

# Alternate pale and carmine sprays, each built around a branching spur.
# A small transmitted component lets the sun illuminate the back of each blade.
def foliage(rgb,transmission):
 m=finish(rgb,'velvet',0,.58,16,.42)
 tree=m.node_tree
 p=tree.nodes.get('Principled BSDF')
 back=tree.nodes.new('ShaderNodeBsdfTranslucent')
 mix=tree.nodes.new('ShaderNodeMixShader')
 mix.inputs[0].default_value=transmission
 tree.links.new(p.inputs['Base Color'].links[0].from_socket,back.inputs[0])
 tree.links.new(p.outputs[0],mix.inputs[1])
 tree.links.new(back.outputs[0],mix.inputs[2])
 tree.links.new(mix.outputs[0],tree.nodes.get('Material Output').inputs[0])
 return m

bark=finish('784748','oak',0,.68,5,.96,vein=True)
# Broken, horizontal lenticels over the long grain of the cherry wood.
def lenticels(m):
 tree=m.node_tree
 new,link=tree.nodes.new,tree.links.new
 p=tree.nodes.get('Principled BSDF').inputs
 scale=new('ShaderNodeVectorMath')
 scale.operation='MULTIPLY'
 scale.inputs[1].default_value=(8,8,53)
 link(new('ShaderNodeTexCoord').outputs['Object'],scale.inputs[0])
 spots=new('ShaderNodeTexNoise')
 spots.inputs['Scale'].default_value=1
 spots.inputs['Detail'].default_value=2
 link(scale.outputs[0],spots.inputs[0])
 mask=new('ShaderNodeMapRange')
 mask.inputs[1].default_value=.604
 mask.inputs[2].default_value=.71
 link(spots.outputs[0],mask.inputs[0])
 color=new('ShaderNodeMixRGB')
 color.inputs[2].default_value=(.54,.29,.19,1)
 link(mask.outputs[0],color.inputs[0])
 link(p['Base Color'].links[0].from_socket,color.inputs[1])
 link(color.outputs[0],p['Base Color'])
 relief=new('ShaderNodeBump')
 relief.inputs['Distance'].default_value=.013
 link(mask.outputs[0],relief.inputs['Height'])
 link(p['Normal'].links[0].from_socket,relief.inputs['Normal'])
 link(relief.outputs[0],p['Normal'])
lenticels(bark)
petals=[foliage(c,.27) for c in ['c12f61','e6447e','fc6999','ff98bc','ffc0d1','ffe3dc']]
leaves=[foliage(c,.19) for c in ['315348','617f43','9eac52','a35344','586b37']]
pollen=finish('ffbf55','paper',0,.6,24,.32)
soil=finish('382429','stone',0,.9,28,.94)
up=Vector((0,0,1))
def spray(tone):
 mesh=b.data.meshes.new('Cherry blossom spray')
 verts=[];polys=[];colors=[]
 palette=petals+leaves+[bark,pollen]
 for m in palette:mesh.materials.append(m)
 def add(points,faces,m,heart=None):
  start=len(verts)
  verts.extend(points)
  for index,f in enumerate(faces):
   polys.append(tuple(start+i for i in f))
   colors.append(palette.index(heart if index==0 and heart is not None else m))
 def stem(a,b,r):
  axis=(b-a).normalized()
  side=axis.orthogonal().normalized()
  across=axis.cross(side)
  ring=[side*cos(i*tau/4)+across*sin(i*tau/4) for i in range(4)]
  add([a+v*r for v in ring]+[b+v*r*.52 for v in ring],
      [((i-1)%4,i,i+4,(i-1)%4+4) for i in range(4)],bark)
 def leaf(pos,direction):
  # Raised midrib, folded halves, curved tip and asymmetric shoulders.
  blade=direction.normalized()*rand(.145,.259)
  width=blade.cross(up)*rand(.21,.30)
  lift=up*blade.length
  add([pos+blade*u+width*v+lift*h for u,v,h in
       [(0,0,0),(.36,-1,.07),(.71,-.72,.02),(1,0,-.17),
        (.73,.65,0),(.38,1,.055),(.4,0,.19),(.72,0,.12)]],
      [(0,1,6),(1,2,7,6),(2,3,7),(7,3,4),(6,7,4,5),(0,6,5)],random.choice(leaves))
 def flower(pos,normal,tint):
  axis=normal.orthogonal().normalized()
  across=normal.cross(axis)
  size=rand(.048,.095)
  heart=petals[max(0,tint-2)]
  cup=rand(.18,.58)
  for k in range(5):
   t=k*tau/5+rand(-.07,.07)
   out=axis*cos(t)+across*sin(t)
   lateral=normal.cross(out)
   # Two curved lobes and a small cleft on each petal.
   add([pos+size*(out*u+lateral*v+normal*z) for u,v,z in
        [(0,0,0),(.36,-.22,.11),(.36,.22,.11),(.69,-.42,cup*.74),
         (.94,-.32,cup),(1,-.12,cup),(.88,0,cup*.74),(1,.13,cup),
         (.95,.31,cup),(.69,.42,cup*.78),(.63,0,cup*.36)]],
       [(0,1,2),(1,3,10,2),(3,4,5,6,10),(6,7,8,9,10),(10,9,2)],petals[tint],heart)
  add([pos+size*(normal*.09+(axis*cos(t*tau/6)+across*sin(t*tau/6))*.16)
       for t in range(6)]+[pos+size*normal*.24],
      [(i,(i+1)%6,6) for i in range(6)],pollen)
 for j in range(9):
  a=j*2.4+rand(-.4,.4)
  out=Vector((cos(a),sin(a),0))
  side=out.cross(up)
  tip=out*rand(.29,.62)+up*rand(-.32,.36)
  elbow=tip*.5+up*.075+side*rand(-.12,.12)
  stem(Vector(),elbow,.012)
  stem(elbow,tip,.008)
  for i in range(4):
   origin=elbow.lerp(tip,i/3)
   ray=out*.48+side*(-1)**i+up*rand(-.8,.92)
   leaf(origin,ray)
   bud=origin+ray*rand(.028,.104)
   stem(origin,bud,.004)
   for _ in range(random.randint(1,3)):
    normal=Vector((rand(-1,1),rand(-1,1),rand(-.88,1))).normalized()
    stem(bud,bud+normal*.026,.003)
    flower(bud+normal*.026,normal,min(5,max(1,tone+random.choice([-1,0,0,1]))))
 mesh.from_pydata(verts,[],polys)
 mesh.polygons.foreach_set('material_index',colors)
 return mesh
sprays=[spray(tone) for tone in (2,3,4,3,4,5,3,4,2,4)]
def bloom(pos,size):
 ob=b.data.objects.new('Blossom',random.choice(sprays))
 ob.location=pos;ob.scale=(size,size,size*rand(.7,1.2))
 ob.rotation_euler=(rand(-.6,.6),rand(-.4,.4),rand(0,tau))
 s.collection.objects.link(ob)
wood=b.data.curves.new('Cherry limbs','CURVE')
wood.dimensions='3D';wood.bevel_depth=1;wood.bevel_resolution=4;wood.resolution_u=6
wood.materials.append(bark)
s.collection.objects.link(b.data.objects.new('Cherry limbs',wood))
def limb(a,d,r,R,bend=.1):
 sp=wood.splines.new('BEZIER');sp.bezier_points.add(3)
 for i,pt in enumerate(sp.bezier_points):
  t=i/3
  pt.co=a.lerp(d,t)+Vector([rand(-bend,bend) for _ in range(3)])*(0 if i in (0,3) else 1)
  pt.handle_left_type=pt.handle_right_type='AUTO'
  pt.radius=r+(R-r)*t
def cherry(x,y,h):
 base=Vector((x,y,.55))
 fork=base+Vector((rand(-.54,.54),rand(-.31,.31),h*.43))
 limb(base,fork,.232,.156)
 roots=random.Random(x*37+y)
 for j in range(9):
  a=j*2.4
  radial=Vector((cos(a),sin(a),0))
  elbow=base+radial*.259+up*.095
  limb(base.lerp(fork,roots.uniform(.17,.32)),elbow,.121,.082,.026)
  limb(elbow,base+radial*roots.uniform(.53,.86)-up*.027,.082,.016,.023)
 for j in range(7):
  a=j*2.4+rand(-.3,.3)
  direction=Vector((cos(a),sin(a),0))
  swing=Vector((-sin(a),cos(a),0))
  spread=rand(1.3,2.5) if j else .6
  tip=fork+direction*spread+Vector((0,0,rand(.58,2.02) if j else h*.63))
  knee=fork.lerp(tip,.49)+swing*rand(-.45,.45)+Vector((0,0,.34))
  limb(base.lerp(fork,rand(.83,1)),knee,.117,.068);limb(knee,tip,.071,.031)
  for i in range(5):
   origin=knee.lerp(tip,i/4)
   end=origin+direction*rand(-.16,.88)+swing*rand(-1.09,1.09)+Vector((0,0,rand(.1,1.07)))
   limb(origin,end,.04,.009)
   bloom(end,rand(.68,1.02))
   for sign in [-1,1]:
    twig=end+direction*rand(.12,.67)+swing*sign*rand(.13,.61)+Vector((0,0,rand(-.44,.38)))
    limb(origin.lerp(end,.64),twig,.017,.004)
    bloom(twig,rand(.44,.84))
# Moss cushions and windfall at the foot of each trunk.
moss=[finish(c,'velvet',0,.87,32,.85) for c in ['485537','6a773a','728846']]
def understory(x,y):
 rng=random.Random(x*31+y)
 for j in range(68):
  a=rng.uniform(0,tau)
  r=rng.uniform(.32,.84)
  px=x+cos(a)*r;py=y+sin(a)*r
  width=min(.927-r,rng.uniform(.047,.145))
  height=rng.uniform(.022,.071)
  color=rng.choice(moss)
  base=circle(px,py,.597,width,12)
  for t in (.42,.77,.96,1):
   top=circle(px,py,.597+height*t,width*sqrt(1-t*t) if t<1 else .001,12)
   strip(base,top,color)
   base=top
  face(base,color)
 for j in range(92):
  a=rng.uniform(0,tau)
  r=rng.uniform(.42,.89)
  px=x+cos(a)*r;py=y+sin(a)*r
  w=rng.uniform(.011,.034)
  t=rng.uniform(0,tau)
  face([(px+w*(u*cos(t)-v*sin(t)),py+w*(u*sin(t)+v*cos(t)),.602+w*h)
        for u,v,h in [(-1,0,.1),(.2,-.62,0),(.92,-.37,.18),(.71,0,.12),(.96,.34,.26),(.23,.62,.14)]],rng.choice(petals))
for side in [-1,1]:
 for i in range(5):
  x=side*[6.55,8.7,6.45,10.5,7.8][i];y=-1.55+i*5.7
  drum(x,y,.069,1,1,.441,stone,96)
  drum(x,y,.51,1.02,1.02,.07,gold,96)
  drum(x,y,.58,.93,.93,.02,soil,64)
  understory(x,y)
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
materials={m for obj in s.objects if obj.type in {'CURVE','MESH'} for m in obj.data.materials}
assert all(m.get("finish") for m in materials)
print("Textured materials",len(materials),"Hillside homes",len(houses),flush=True)
del V,F,curves
import gc
gc.collect()
b.ops.render.render(write_still=True)
