"""Render isolated application miniatures with Blender's Python module."""
import bpy as b, math as m, sys
from pathlib import Path
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=32
s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.062
s.cycles.adaptive_min_samples=8
s.cycles.sample_clamp_indirect=5
s.cycles.diffuse_bounces=3
s.cycles.glossy_bounces=4
s.cycles.transmission_bounces=6
s.cycles.use_denoising=True
s.cycles.max_bounces=8
s.render.resolution_x=s.render.resolution_y=512
s.render.film_transparent=True
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
# Window-lit HDR environment. The camera looks down local -Z, with Y pointing up.
# Put the horizon behind the camera and keep the brightest windows off-axis.
s.world=b.data.worlds.new('Daylight')
s.world.use_nodes=True
s.world.cycles.sampling_method='MANUAL'
s.world.cycles.sample_map_resolution=256
n=s.world.node_tree.nodes
n.clear()
link=s.world.node_tree.links.new
env=n.new('ShaderNodeTexEnvironment')
env.image=b.data.images.load(str(Path(b.utils.system_resource('DATAFILES'),'studiolights','world','interior.exr')))
mapping=n.new('ShaderNodeMapping')
mapping.inputs['Rotation'].default_value=(-1.52,.05,-2.24)
link(n.new('ShaderNodeTexCoord').outputs['Generated'],mapping.inputs[0])
link(mapping.outputs[0],env.inputs[0])
# Limit the tiny sun disk to avoid stray fireflies at icon resolutions.
limit=n.new('ShaderNodeVectorMath')
limit.operation='MINIMUM'
limit.inputs[1].default_value=(16,17,18)
link(env.outputs[0],limit.inputs[0])
balance=n.new('ShaderNodeVectorMath')
balance.operation='MULTIPLY'
balance.inputs[1].default_value=(.96,.98,1.02)
link(limit.outputs[0],balance.inputs[0])
bg=n.new('ShaderNodeBackground')
bg.inputs[1].default_value=.324
link(balance.outputs[0],bg.inputs[0])
link(bg.outputs[0],n.new('ShaderNodeOutputWorld').inputs['Surface'])
b.ops.object.camera_add(location=(0,0,15))
s.camera=b.context.object
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=5.25
for x,y,z,p,w,h in [(-5.4,6.4,5.3,951,5.4,6.7),(4.1,3.5,-3,460,2.1,5.2)]:
 b.ops.object.light_add(type='AREA',location=(x,y,z))
 l=b.context.object
 l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
 l.data.color=(1,.975,.95) if x<0 else (.79,.89,1)
 l.data.energy=p
 l.data.specular_factor=.26
 l.data.shape='RECTANGLE'
 l.data.size=w
 l.data.size_y=h
def mat(hex,metal=0,rough=.48,glow=0):
 a=b.data.materials.new(hex)
 a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF').inputs
 c=tuple((v/255)**2.2 for v in bytes.fromhex(hex))+(1,)
 for k,v in [('Base Color',c),('Metallic',metal),('Roughness',rough),('Coat Weight',0),('Emission Color',c),('Emission Strength',glow)]:p[k].default_value=v
 return a
silver=mat('e6ecf2',.8,.255)
steel=mat('737984',.78,.29)
black=mat('191920',.36)
dark=mat('32323b',.53)
glass=mat('071015',.35,.1)
violet=mat('9214f7',.05,.48)
lilac=mat('ac79ff',.25)
deep=mat('5304a5',.25)
paper=mat('fff5de',0,.46)
white=mat('ffffff')
gold=mat('ffad1e',.43)
red=mat('ec2815',.17)
green=mat('48ff99',0,.23,1)
ice=mat('67e5ea',.3)
pi=m.pi
def group(parent=None,pos=(0,0,0),rot=(0,0,0)):
 o=b.data.objects.new('assembly',None)
 s.collection.objects.link(o)
 o.parent=parent
 o.location=pos
 o.rotation_euler=rot
 return o
def finish(c,r=0,angle=0):
 o=b.context.object
 o.parent=g
 o.rotation_euler.z=angle
 o.data.materials.append(c)
 if r:
  mod=o.modifiers.new('chamfer','BEVEL')
  mod.width=min(.16,r)
  mod.segments=1
  mod.harden_normals=True
  o.modifiers.new('normals','WEIGHTED_NORMAL')
 return o
def box(x,y,z,w,h,t,c,r=.04,a=0):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 b.context.object.dimensions=(w,h,t)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 part=finish(c,r,a)
 if outdir=='build/masters':
  from joinery import case_joint
  case_joint(part,w,h,t,min(.16,r),black)
 return part
def disc(x,y,z,r,t,c,e=.025):
 b.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=t,location=(x,y,z))
 part=finish(c,e)
 if outdir=='build/masters':
  from joinery import turned_lip
  turned_lip(part,r,t,min(.16,e),len(part.data.vertices)//2,black)
 return part
def ring(x,y,z,r,t,c):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=96,minor_segments=16,location=(x,y,z))
 b.ops.object.shade_smooth()
 return finish(c)
def line(x,y,X,Y,z,w,c):
 box((x+X)/2,(y+Y)/2,z,m.hypot(X-x,Y-y),w,w,c,w*.35,m.atan2(Y-y,X-x))
def label(x,y,z,txt,size,c):
 b.ops.object.text_add(location=(x,y,z))
 o=finish(c)
 o.data.body=txt
 o.data.align_x=o.data.align_y='CENTER'
 o.data.size=size
 o.data.extrude=.01
def screw(x,y,z):
 disc(x,y,z,.075,.04,silver)
 box(x,y,z+.022,.108,.021,.01,black,.003,.7)
def start(rx=-.22,ry=-.28,rz=0):
 global g,root
 root=g=group(rot=(rx,ry,rz))
outdir='preview/icons'
def save(name):
 global g
 if outdir=="build/masters":
  from stance import position
  position(name,root,s,b.context)
 if len(sys.argv)==1 or name in sys.argv:
  texture_scene()
  s.render.filepath=str(Path(outdir,name+'.png').resolve())
  b.ops.render.render(write_still=True)
 for o in list(root.children_recursive)+[root]:b.data.objects.remove(o,do_unlink=True)
def stock(color,scale=110):
 a=mat(color,0,.62)
 n=a.node_tree.nodes
 links=a.node_tree.links
 noise=n.new('ShaderNodeTexNoise')
 noise.inputs['Scale'].default_value=scale
 bump=n.new('ShaderNodeBump')
 bump.inputs['Strength'].default_value=.32
 bump.inputs['Distance'].default_value=.023
 links.new(noise.outputs['Fac'],bump.inputs['Height'])
 links.new(bump.outputs[0],n.get('Principled BSDF').inputs['Normal'])
 return a
def polygon(points,z,c):
 mesh=b.data.meshes.new('cutout')
 mesh.from_pydata([(x,y,z) for x,y in points],[],[list(range(len(points)))])
 o=b.data.objects.new('cutout',mesh)
 s.collection.objects.link(o)
 o.parent=g
 mesh.materials.append(c)
paper=stock('fff6e2')
card=stock('9053ce')
buff=stock('d5c9ad')
brass=mat('cb903d',.68,.31)
ink=mat('202234',0,.6)
walnut=stock('894325',32)
teal=stock('186767')
def slab(points,t,c,r=.05):
 n=len(points)
 mesh=b.data.meshes.new('profile')
 if sum(x*Y-X*y for (x,y),(X,Y) in zip(points,points[1:]+points[:1]))<0:points=points[::-1]
 faces=[list(range(n))[::-1],list(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 mesh.from_pydata([(x,y,z) for z in [-t/2,t/2] for x,y in points],[],faces)
 o=b.data.objects.new('profile',mesh)
 s.collection.objects.link(o)
 b.context.view_layer.objects.active=o
 return finish(c,r)
def ball(x,y,z,r,c):
 b.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(x,y,z))
 b.ops.object.shade_smooth()
 return finish(c)
def photograph(name):
 a=mat('ffffff',0,.34)
 tree=a.node_tree
 tex=tree.nodes.new('ShaderNodeTexImage')
 tex.image=b.data.images.load(str(Path('/usr/share/backgrounds',name)),check_existing=True)
 tree.links.new(tex.outputs[0],tree.nodes.get('Principled BSDF').inputs['Base Color'])
 return a
def print_photo(x,y,z,w,h,c):
 b.ops.mesh.primitive_plane_add(size=1,location=(x,y,z))
 o=finish(c)
 o.scale=(w,h,1)
def typography(x,y,z,body,size,color=ink,font='Serif',align='CENTER'):
 path='/usr/share/fonts/truetype/dejavu/DejaVu'+font+'.ttf'
 fontdata=b.data.fonts.get(Path(path).stem) or b.data.fonts.load(path,check_existing=True)
 label(x,y,z,body,size,color)
 d=b.context.object.data
 d.font=fontdata
 d.extrude=.001
 d.align_x=align
 return b.context.object
def grain(color,scale,metal,rough):
 a=stock(color,1)
 n=a.node_tree.nodes
 p=n.get('Principled BSDF').inputs
 p['Metallic'].default_value=metal
 p['Roughness'].default_value=rough
 coord=n.new('ShaderNodeTexCoord')
 mult=n.new('ShaderNodeVectorMath')
 mult.operation='MULTIPLY'
 mult.inputs[1].default_value=scale
 a.node_tree.links.new(coord.outputs['Generated'],mult.inputs[0])
 a.node_tree.links.new(mult.outputs[0],n.get('Noise Texture').inputs[0])
 n.get('Bump').inputs['Distance'].default_value=.008
 return a

def surface(a,kind=None):
 """Add object-space grain without overwriting the existing print or relief."""
 if a.get('finish'): return a
 tree=a.node_tree
 n=tree.nodes
 link=tree.links.new
 p=n.get('Principled BSDF').inputs
 if kind is None:
  kind='alloy' if p['Metallic'].default_value>.68 or (p['Metallic'].default_value>.4 and p['Roughness'].default_value>=.21) else ('glass' if p['Roughness'].default_value<.21 else 'paper' if p['Roughness'].default_value>.5 else 'enamel')
 a['finish']=kind
 # Handle insulators, conductors and clear optical surfaces separately.
 metal=p['Metallic'].default_value
 if kind=='alloy':
  p['Metallic'].default_value=max(.9,metal)
  p['Anisotropic'].default_value=.45
 elif kind!='glass':
  p['Metallic'].default_value=0
  p['Specular IOR Level'].default_value=.22 if kind in ('paper','stone','terracotta','linen','velvet') else .325
  p['Roughness'].default_value=max(p['Roughness'].default_value,{'paper':.84,'linen':.82,'terracotta':.72,'stone':.79,'oak':.59,'velvet':.69}.get(kind,.47))
 else:
  p['IOR'].default_value=1.49
 # Spatial frequencies, pigment variation, microscopic relief, roughness spread.
 scales,contrast,height,spread={
  'alloy':((3,107,21),.31,.003,.22),
  'glass':((24,24,24),.08,.00032,.056),
  'enamel':((65,65,65),.19,.002,.16),
  'paper':((69,88,54),.226,.004,.12),
  'oak':((52,1.58,8),.87,.009,.24),
  'stone':((14,24,18),.59,.018,.23),
  'terracotta':((14,21,17),.54,.015,.2),
  'velvet':((42,42,16),.35,.002,.19),
  'linen':((106,9,65),.48,.005,.15)
 }[kind]
 uv=n.new('ShaderNodeTexCoord')
 vec=n.new('ShaderNodeVectorMath')
 vec.operation='MULTIPLY'
 vec.inputs[1].default_value=scales
 link(uv.outputs['Object'],vec.inputs[0])
 tex=n.new('ShaderNodeTexNoise')
 tex.inputs['Scale'].default_value=1
 tex.inputs['Detail'].default_value=3
 tex.inputs['Distortion'].default_value=.49 if kind=='oak' else .087
 link(vec.outputs[0],tex.inputs['Vector'])
 # Larger structures survive reduction to dock size. Keep a finer grain
 # underneath for highlights and the sides of folded or machined parts.
 if outdir=='build/masters':
  broad=n.new('ShaderNodeVectorMath')
  broad.operation='MULTIPLY'
  broad.inputs[1].default_value={
   'alloy':(1.3,22,8), 'glass':(2,3,2), 'paper':(13,28,14),
   'oak':(14,.61,4), 'linen':(8,61,23), 'enamel':(12,12,12),
  }.get(kind,(5,9,6))
  link(uv.outputs['Object'],broad.inputs[0])
  grain2=n.new('ShaderNodeTexNoise')
  grain2.inputs['Scale'].default_value=1
  grain2.inputs['Detail'].default_value=4
  grain2.inputs['Distortion'].default_value=.73 if kind=='oak' else .14
  link(broad.outputs[0],grain2.inputs[0])
  mix=n.new('ShaderNodeMath')
  mix.operation='MULTIPLY_ADD'
  mix.inputs[1].default_value={'oak':.72,'alloy':.84,'glass':.29}.get(kind,.56)
  mix.inputs[2].default_value=-.5*mix.inputs[1].default_value
  link(grain2.outputs['Fac'],mix.inputs[0])
  relief=n.new('ShaderNodeMath')
  relief.operation='ADD'
  link(tex.outputs['Fac'],relief.inputs[0])
  link(mix.outputs[0],relief.inputs[1])
  signal=relief.outputs[0]
  if kind=='glass':
   p['Thin Film Thickness'].default_value=315
   p['Thin Film IOR'].default_value=1.32
 else:signal=tex.outputs['Fac']
 def remap(low,high):
  f=n.new('ShaderNodeMapRange')
  f.inputs[1].default_value=.18
  f.inputs[2].default_value=.82
  f.inputs[3].default_value=low
  f.inputs[4].default_value=high
  link(signal,f.inputs[0])
  return f.outputs[0]
 tint=n.new('ShaderNodeMixRGB')
 tint.blend_type='MULTIPLY'
 tint.inputs[0].default_value=1
 base=p['Base Color']
 if base.is_linked:link(base.links[0].from_socket,tint.inputs[1])
 else:tint.inputs[1].default_value=base.default_value
 link(remap(1-contrast,1+contrast),tint.inputs[2])
 link(tint.outputs[0],base)
 rough=p['Roughness'].default_value
 link(remap(max(.025,rough-spread*.5),rough+spread*.5),p['Roughness'])
 bump=n.new('ShaderNodeBump')
 bump.inputs['Strength'].default_value=.42
 bump.inputs['Distance'].default_value=height
 link(signal,bump.inputs['Height'])
 if p['Normal'].is_linked:link(p['Normal'].links[0].from_socket,bump.inputs['Normal'])
 link(bump.outputs[0],p['Normal'])
 return a
def texture_scene():
 for material in b.data.materials:
  if material.users and material.node_tree and material.node_tree.nodes.get('Principled BSDF'):
   surface(material)
surface(walnut,'oak')

def printed_page(x,y,z,w,h):
 a=photograph(Path('preview/chapter.png').resolve())
 p=a.node_tree.nodes.get('Principled BSDF').inputs
 p['Roughness'].default_value=.74
 p['Coat Weight'].default_value=0
 surface(a,'paper')
 print_photo(x,y,z,w,h,a)

def antireflective(tint):
 # Low-reflectance coating on a display, retaining a dim shape of the window.
 material=surface(mat(tint,0,.177),'glass')
 inputs=material.node_tree.nodes.get('Principled BSDF').inputs
 inputs['Specular IOR Level'].default_value=.058
 # Interference colours obscure low-luminance display backgrounds.
 inputs['Thin Film Thickness'].default_value=0
 return material
