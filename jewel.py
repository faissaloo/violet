"""Hinged polystyrene case with a metallized compact disc."""
import colorsys
def acrylic(tint,reflection):
 a=mat(tint,.36,.125)
 tree=a.node_tree
 mix=tree.nodes.new('ShaderNodeMixShader')
 mix.inputs[0].default_value=reflection
 tree.links.new(tree.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1])
 tree.links.new(tree.nodes.get('Principled BSDF').outputs[0],mix.inputs[2])
 tree.links.new(mix.outputs[0],tree.nodes.get('Material Output').inputs['Surface'])
 return a

def annulus(inner,outer,z,c,iridescent=False):
 n=360
 mesh=b.data.meshes.new('optical layer')
 verts=[]; colors=[]
 for i in range(n):
  a=2*pi*i/n
  for r in [inner,outer]:
   verts.append((r*m.cos(a),r*m.sin(a),z))
   # Diffracted studio strips occupy narrow sectors of the recording surface.
   t=m.sin(2*a+.44+.111*r)
   light=.44+.31*m.cos(4*a-.48)+.21*m.sin(8*a+.45)
   rgb=colorsys.hsv_to_rgb((1.259*t+.44+.049*r)%1,.724,1)
   strength=.88*m.exp(-4.85*t*t)
   colors.extend([max(.04,(1-strength)*light+v*strength) for v in rgb]+[1])
 mesh.from_pydata(verts,[],[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)])
 if iridescent:
  attr=mesh.color_attributes.new(name='Diffraction',type='FLOAT_COLOR',domain='POINT')
  attr.data.foreach_set('color',colors)
  node=c.node_tree.nodes.new('ShaderNodeVertexColor')
  node.layer_name='Diffraction'
  shader=c.node_tree.nodes.get('Principled BSDF')
  for field in ['Base Color','Emission Color']:
   c.node_tree.links.new(node.outputs['Color'],shader.inputs[field])
  shader.inputs['Emission Strength'].default_value=.255
 o=b.data.objects.new('CD layer',mesh)
 s.collection.objects.link(o)
 o.parent=g
 mesh.materials.append(c)

def jewel():
 global g
 start(-.153,-.13,.015)
 root.scale=(.937,)*3
 g=group(root,(-.426,.065,-.329),(0,0,.104))
 g.scale=(.923,)*3
 clear=acrylic('cedff8',.234)
 box(-.191,0,-.126,4.37,4.019,.284,black,.055)
 box(0,0,.037,3.761,3.846,.072,fleck(stock('131116'),.534),.015)
 for x in [-2.333,1.947]:box(x,0,.011,.071,3.996,.525,clear,.019)
 for y in [-1.953,1.953]:
  box(-.195,y,.056,4.33,.093,.41,clear,.013)
  box(-.177,y,.269,4.29,.022,.016,silver,.004)
  for x in [-1.36,1.39]:box(x,y*.961,.173,.369,.187,.18,clear,.027)
 box(-2.082,0,.11,.389,3.847,.136,dark,.02)
 for j in range(14):box(-2.247+.026*j,0,.187,.011,3.823,.045,steel,.004)
 for y in [-1.796,1.796]:
  box(-2.121,y,.186,.456,.196,.209,clear)
  disc(-2.134,y,.292,.063,.018,silver)
 for x in [-1.879,1.895]:
  box(x,0,.237,.036,3.886,.065,silver,.013)
  box(x+.029,0,.237,.017,3.89,.066,white,.005)
 typography(-1.649,1.533,.079,'MY CHEMICAL ROMANCE',.255,paper,'Serif-Bold','LEFT')
 typography(-1.629,1.205,.079,'THREE CHEERS FOR SWEET REVENGE',.16,paper,'Sans-Bold','LEFT')
 # Shallow relief behind the transparent lid.
 g=group(g,(0,0,.078))
 g.scale.z=.689
 botanical()
 g=g.parent
 print_photo(0,0,.75,3.77,3.85,acrylic('a7bada',.054))
 g=group(root,(.894,-.464,.831),(-.13,-.021,-.079))
 ring(0,0,-.023,1.651,.034,silver)
 annulus(.219,1.666,0,clear)
 annulus(.53,1.625,.012,surface(mat('c9d9ed',.64,.204),'glass'),True)
 annulus(.428,.529,.015,silver)
 for r,c in [(.209,steel),(.251,silver),(.405,steel),(.532,dark),(1.604,silver),(1.64,white)]:
  ring(0,0,.021,r,.012,c)
 for j,t in enumerate('MCR  •  HELENA  •  2004'):
  a=(j-11)*.108
  typography(.477*m.sin(a),.477*m.cos(a),.019,t,.069,black,'Sans-Bold').rotation_euler.z=-a
 s.render.resolution_x=s.render.resolution_y=1024
 save('elisa')
 s.render.resolution_x=s.render.resolution_y=512
