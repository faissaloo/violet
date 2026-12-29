"""Botanical geometry in sleeve-local coordinates. Each bloom has its own phyllotaxis."""
import random
def botanical_patch(name,nu,nv,position,materials,thickness):
 verts=[position(2*i/nu-1,j/nv) for j in range(nv+1) for i in range(nu+1)]
 faces=[]
 for j in range(nv):
  for i in range(nu):
   k=j*(nu+1)+i
   faces.append((k,k+nu+1,k+nu+2,k+1))
 mesh=b.data.meshes.new(name)
 mesh.from_pydata(verts,[],faces)
 obj=b.data.objects.new(name,mesh)
 s.collection.objects.link(obj)
 obj.parent=g
 for c in materials:mesh.materials.append(c)
 for f in mesh.polygons:
  f.use_smooth=True
  f.material_index=1 if f.index//nu==nv-1 else 0
 solid=obj.modifiers.new('cuticle','SOLIDIFY')
 solid.thickness=thickness
 solid.material_offset_rim=1
 return obj
def botanical():
 global g
 sleeve=g
 reds=[]
 for c in ['680414','930819','ad0519','c6091b','ae0215','d60c20','e2152a']:
  petal=surface(mat(c,0,.69),'velvet')
  p=petal.node_tree.nodes.get('Principled BSDF').inputs
  p['Coat Weight'].default_value=0
  p['Specular IOR Level'].default_value=.168
  p['Sheen Weight'].default_value=.052
  p['Sheen Tint'].default_value=(.63,.035,.053,1)
  reds.append(petal)
 rim=mat('bc232f',0,.61)
 leaf=surface(mat('315120',0,.41),'velvet')
 vein=mat('809248',0,.49)
 def foliage(x,y,angle,size):
  global g
  g=group(sleeve,(x,y,.115),(0,.055,angle))
  g.scale=(size,)*3
  def shape(u,t):
   w=m.sin(pi*t)**.82
   return (.254*w*u*(1+.049*m.sin(88*t)),t,.11*w*(1-.68*abs(u))+.072*t+.019*u*m.sin(9*t))
  botanical_patch('Lamina',18,93,shape,[leaf,leaf],.004)
  def rib(first,last,r):
   x,y,z=first
   X,Y,Z=last
   v=Vector((X-x,Y-y,Z-z))
   b.ops.mesh.primitive_cylinder_add(vertices=7,radius=r,depth=v.length,location=((x+X)/2,(y+Y)/2,(z+Z)/2+.005))
   o=finish(vein)
   o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
  for i in range(12):rib(shape(0,i/12),shape(0,(i+1)/12),.008)
  for i in range(1,7):
   for side in [-1,1]:rib(shape(0,i*.111),shape(side*.892,i*.111+.156),.0039)
 for params in [(-1.01,-.54,2.72,1.12),(-1.09,-.31,-2.48,.91),(-.893,-.693,-1.98,.788),(-1.049,.239,.91,.86),(-1.137,-1.07,2.566,.742)]:foliage(*params)
 def rose(x,y,scale,rot,seed):
  global g
  rng=random.Random(seed)
  g=group(sleeve,(x,y,.139),rot)
  g.scale=(scale,)*3
  ball(0,0,.328,.253,reds[0]).scale.z=1.19
  for k in range(45):
   # The outer guard petals flare and curl back, while the inner whorl remains furled.
   q=(k/44)**.91
   theta=k*2.399963+seed+rng.uniform(-.104,.104)
   radius=.04+.909*q
   extent=(1.34-.794*q)*rng.uniform(.92,1.19)
   phase=rng.random()*6.28
   lip=.71-.391*q**2+rng.uniform(-.047,.045)
   def shape(u,v):
    a=theta+u*extent*(.42+.58*v**.53)+.414*(1-v)
    roll=max(0,v-.728)/.272
    wave=(.009*m.sin(8*u+phase)+.004*m.sin(17*u+phase)+.003*m.sin(32*u))*(.42+q)
    r=radius*(.17+.83*v**.85)+.064*q*m.sin(pi*v)
    r+=radius*(.109*u+.064*m.sin(4*u+phase)-.155*u*u)*v
    r+=roll**2*(.026+.142*q)*(1+.21*m.cos(5*u+phase))+wave*v*v
    z=.084+v*(lip+.053*m.cos(3*u+phase)-.153*u*u)
    z+=.17*q*m.sin(pi*v)-roll**3*(q*.108+.012)+wave*v
    z-=.04*m.exp(-((u-.14*m.sin(phase))/.119)**2)*roll
    return (r*m.cos(a),r*m.sin(a),z)
   color=reds[min(6,int(1+q*4+rng.uniform(-1,2)))]
   botanical_patch('Rose petal',46,35,shape,[color,rim],.0038)
 rose(-.965,.196,.776,(.062,-.049,.43),14)
 rose(-1.296,-.974,.444,(-.145,.128,-.63),27)
 g=sleeve
