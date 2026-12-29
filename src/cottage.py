# Joinery and lit window recesses. Positive local Z points out of each wall.
def cottage():
 global g
 oak=surface(mat('75402a',0,.48),'oak')
 door=surface(mat('164443',.05,.41),'oak')
 trim=surface(mat('f5e3bf',0,.43),'oak')
 limestone=surface(mat('c7ad86',0,.71),'stone')
 muslin=surface(mat('ffe6bd',0,.79,.15),'linen')
 amber=mat('ffb54c',0,.55,1.08)
 lamp=mat('ffd780',0,.46,2.48)
 def window(where,angle):
  global g
  g=group(root,where,(0,angle,0))
  box(0,0,.014,.852,1.057,.049,oak,.006)
  box(0,0,.043,.765,.949,.015,amber,.003)
  # Recessed lamp behind the sash, wall rails, folded cotton curtains.
  for y in [-.337,.332]:box(0,y,.056,.704,.019,.014,brass,.003)
  box(.109,-.232,.077,.018,.358,.022,oak,.003)
  b.ops.mesh.primitive_cone_add(vertices=32,radius1=.132,radius2=.072,depth=.178,location=(.109,-.116,.072),rotation=(-pi/2,0,0))
  finish(lamp)
  for side in [-1,1]:
   for j in range(7):
    x=side*(.188+j*.027)
    box(x,.168,.091+.014*(j%2),.039,.578,.027,muslin,.009,side*.179)
    box(x,-.289,.092+.014*(j%2),.037,.351,.029,muslin,.009,-side*.241)
   box(side*.293,-.123,.115,.171,.033,.024,brass)
   box(side*.386,0,.131,.059,1.051,.121,trim,.009)
   box(0,side*.493,.139,.798,.074,.123,trim,.009)
  # A reflective pane with a clear transmission path to the interior.
  pane=mat('95c6ed',.34,.163)
  tree=pane.node_tree
  mix=tree.nodes.new('ShaderNodeMixShader')
  mix.inputs[0].default_value=.18
  tree.links.new(tree.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1])
  tree.links.new(tree.nodes.get('Principled BSDF').outputs[0],mix.inputs[2])
  tree.links.new(mix.outputs[0],tree.nodes.get('Material Output').inputs['Surface'])
  print_photo(0,0,.138,.724,.919,pane)
  for y in [-.166,.159]:box(0,y,.168,.729,.032,.044,trim,.005)
  box(0,0,.168,.034,.948,.046,trim,.005)
  box(0,-.565,.096,.954,.102,.266,limestone,.014)
  box(0,.573,.073,.936,.103,.184,limestone,.013)
  for x in [-.318,.318]:box(x,-.661,.083,.11,.096,.139,limestone,.011)
 for side in [-1,1]:window((side*1.018,-.583,1.352),0)
 for z in [-.668,.655]:window((1.665,-.583,z),pi/2)
 g=root
 # Circular loft light and concentric painted reveals.
 disc(0,.851,1.359,.292,.056,amber)
 for r,z,c in [(.345,1.373,limestone),(.282,1.405,trim)]:
  ring(0,.851,z,r,.046,c)
 for a in [0,pi/2]:box(0,.851,1.418,.559,.035,.046,trim,.003,a)
 # Narrow, recessed painted door. The vertical boards have separate grain.
 g=group(root,(0,-.991,1.355))
 box(0,0,.027,.785,1.496,.054,oak,.007)
 box(0,0,.064,.666,1.381,.041,door,.005)
 for j in range(7):
  box((j-3)*.091,0,.098,.087,1.359,.032,door,.006)
 for x in [-.374,.374]:
  box(x,.008,.116,.097,1.494,.206,limestone,.01)
  box(x*.912,.009,.137,.028,1.442,.083,trim,.004)
  box(x*.771,-.028,.122,.063,1.304,.037,door,.005)
 for y in [-.607,-.012,.591]:box(0,y,.127,.569,.089,.041,door,.004)
 box(0,.319,.147,.478,.405,.043,oak,.011)
 box(0,.319,.172,.432,.364,.017,amber,.004)
 for x in [-.073,.073]:box(x,.318,.197,.022,.386,.028,door,.003)
 box(0,.318,.197,.445,.02,.029,door,.003)
 box(0,-.044,.165,.236,.062,.018,brass,.006)
 box(0,-.044,.177,.191,.016,.01,black,.001)
 box(.228,-.144,.146,.046,.144,.028,brass,.004)
 ball(.229,-.113,.194,.037,brass)
 disc(.229,-.182,.164,.009,.006,black,.001)
 box(0,.786,.106,.935,.135,.235,limestone,.013)
 box(0,.873,.191,1.049,.065,.493,oak,.009)
 box(0,.961,.214,1.111,.069,.572,steel,.012).rotation_euler.x=.252
 for x in [-.383,.383]:
  box(x,.688,.268,.063,.452,.059,oak,.005).rotation_euler.x=.885
 for i in range(3):
  box(0,-.747-i*.078,.131+i*.164,.938+i*.157,.089,.36,limestone,.013)
 # Brass and glass wall lantern.
 for y in [.336,.557]:box(-.507,y,.132,.142,.038,.124,brass,.007)
 box(-.507,.449,.139,.118,.194,.099,lamp,.006)
 for x in [-.566,-.449]:box(x,.448,.195,.014,.199,.016,oak,.002)
 g=root
