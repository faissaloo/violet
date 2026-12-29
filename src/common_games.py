"""Game libraries, engines and terminals. The console prompt is an instrument marking."""
def stickbase(x,y,z,r,c):
 sub(x,y,z,0,r)
 box(0,-.951,0,3.779,1.163,2.731,graphite,.226)
 box(0,-.513,0,3.814,.236,2.741,c,.088)
 for j in range(3):disc(-.479,-.224+j*.181,0,.828-.154*j,.213,black).rotation_euler.x=pi/2
 box(-.479,.631,0,.29,1.381,.291,steel)
 ball(-.479,1.461,0,.743,c)
 for d in [-1,1]:
  pin(1.562*d,-.98,1.399)
  for q in [-1,1]:box(1.417*d,-1.567,.912*q,.412,.159,.361,black)
 box(-.723,-1.019,1.374,.779,.223,.076,black)
 box(-.722,-1.018,1.411,.486,.084,.045,nickel)
 for j in [-1,1]:disc(1.164,-.281,j*.619,.351,.242,ruby if j>0 else honey).rotation_euler.x=pi/2
 pop()
def promptbox(x,y,z,r,c,light,mark='>_'):
 sub(x,y,z,0,r)
 signal_frame(0,0,0,4.057,2.908,c)
 for d in [-1,1]:
  for q in [-1,1]:pin(1.873*d,1.29*q,.349)
 for j in range(11):box(0,-.784+.165*j,.428,3.366,.012,.008,navy)
 disc(1.498,-.94,.436,.058,.048,mint)
 stamp(0,.176,.456,mark,1.926 if len(mark)==2 else 1.33,light)
 for j in range(4):box(-1.488+j*.213,-.941,.458,.137,.076,.041,steel)
 pop()
@register('arcadestick champions portableflask gamepocket stageblocks axisframe heatpipes nightconsole spoolconsole dualshell tileconsole shadeconsole')
def game_terminal(k):
 root.rotation_euler=(.326,-.318,.044)
 if k=='arcadestick':
  stickbase(0,0,0,1,orange)
  for i in range(3):box(.593+.266*i,-1.007,1.386,.166,.347,.104,[red,honey,green][i])
 elif k=='champions':
  disc(0,-1.688,0,1.331,.664,navy).rotation_euler.x=pi/2
  disc(0,-.953,0,.401,1.026,brass).rotation_euler.x=pi/2
  for i in [-1,1]:ring(i*1.269,.713,0,.787,.18,brass)
  b.ops.mesh.primitive_cone_add(vertices=48,radius1=.527,radius2=1.416,depth=1.932,location=(0,.425,0))
  finish(brass,.042).rotation_euler.x=-pi/2
  ring(0,1.378,0,1.417,.141,gold).rotation_euler.x=pi/2
  disc(0,1.384,0,1.389,.071,oak).rotation_euler.x=pi/2
  star(0,.475,1.082,.81,navy)
 elif k=='portableflask':
  for x,c in [(-.932,azure),(.932,teal)]:
   sub(x,0,0)
   for y,r,t,material in [(-.694,.899,2.366,c),(.485,.758,.386,c),(.919,.367,1.141,c),(1.597,.466,.452,nickel)]:
    disc(0,y,0,r,t,material,.104).rotation_euler.x=pi/2
   for j in range(3):ring(0,1.426+j*.159,0,.456,.034,graphite).rotation_euler.x=pi/2
   for j in range(4):box(0,-1.261+j*.39,.901,.71 if j%2 else .389,.078,.046,porcelain)
   pop()
 elif k=='gamepocket':
  box(0,0,0,4.501,2.321,.877,graphite,.342)
  box(0,0,.483,4.336,2.118,.214,steel,.214)
  for d in [-1,1]:
   for q in [-1,1]:pin(d*1.887,q*.794,.591)
   box(d*1.223,1.19,0,1.164,.192,.628,black)
  for j in range(4):box(-.258+j*.172,.496,.604,.12,.056,.055,mint if not j else graphite)
  for a in [0,pi/2]:box(-1.197,0,.729,.423,1.397,.287,black,.066,a)
  for j,c in enumerate([ruby,blue,mint,honey]):
   a=j*pi/2
   disc(1.187+.493*cos(a),.493*sin(a),.701,.253,.299,c)
   stamp(1.187+.493*cos(a),.493*sin(a),.858,'AXYB'[j],.279,cream)
  for i in [-1,1]:
   box(.191*i,-.436,.613,.298,.157,.158,ink,.054,.42)
   stamp(.241*i,-.689,.609,'SEL' if i<0 else 'RUN',.128,ink)
  for j in range(4):
   a=j*pi/2
   plate([(-1.197+r*cos(a+t),r*sin(a+t)) for r,t in [(.603,0),(.428,.181),(.428,-.181)]],.876,.017,steel,.003)
 elif k=='stageblocks':
  root.rotation_euler=(.437,-.516,.047)
  for j,(x,y,z) in enumerate([(-1.282,-.858,.682),(.034,-.211,-.128),(1.394,.554,-.927)]):
   box(x,y,z,1.379,.941,1.377,navy)
   box(x,y+.46,z,1.469,.21,1.461,cyan)
   for i in [-1,1]:pin(x+i*.47,y,z+.691)
   ring(x,y+1.244,z,.474,.125,brass)
  star(.114,2.11,0,.681,honey)
 elif k=='axisframe':
  root.rotation_euler=(.582,-.661,.089)
  for axis,c in enumerate([ruby,mint,azure]):
   v=[0,0,0];v[axis]=1.493
   d=[.169]*3;d[axis]=3.032
   box(*v,*d,c)
   v[axis]=3.041
   ball(*v,.335,c)
  for i in range(8):
   x,y,z=[.648 if i&(1<<j) else -.648 for j in range(3)]
   box(x,y,z,1.061,1.061,1.061,graphite if i%3 else nickel)
 elif k=='heatpipes':
  promptbox(0,.163,0,.982,steel,orange)
  for i in range(4):
   box(0,-1.443-i*.16,0,3.782,.081,.719,graphite)
   for d in [-1,1]:box(1.869*d,-1.443-i*.16,0,.231,.109,.797,nickel)
  for j in range(2):
   x=-2.181-j*.263
   wire([(-1.431,1.289,-.123),(x,1.297,-.123),(x,-1.669,.079),(-1.393,-1.681,.079)],.121,copper)
 elif k=='nightconsole':
  box(0,.204,-.237,3.949,3.319,2.813,leather,.246)
  promptbox(0,.381,.971,.893,graphite,mint,'~ $')
  for i in range(9):box(-1.449+i*.186,-1.156,1.203,.118,.236,.107,black)
  for i in [1.011,1.471]:knob(i,-1.132,1.208,.225,nickel)
  hinge(0,2.226,0,.179,2.653,oak)
  for j in range(7):box(1.976,.271,-1.121+.184*j,.032,1.519,.097,graphite)
  for d in [-1,1]:box(d*1.451,-1.486,.066,.458,.158,1.894,black)
  for d in [-1,1]:box(1.264*d,1.986,0,.238,.642,.273,nickel)
 elif k=='spoolconsole':
  box(0,-.651,0,4.059,2.321,1.815,navy)
  hinge(0,.691,0,.504,3.981,steel)
  box(0,1.301,.349,3.186,1.807,.098,cream)
  for j in range(4):stamp(-.623,1.905-j*.36,.416,['$ pwd','/home','$ ls','bin/'][j],.317,ink)
  promptbox(0,-.672,.993,.649,aluminium,ice)
  for i in [-1,1]:
   box(1.681*i,-.686,.94,.258,1.431,.142,steel)
   for j in range(6):disc(i*1.427,1.026+j*.201,.403,.048,.015,graphite)
 elif k=='dualshell':
  for d in [-1,1]:
   sub(1.157*d,0,0)
   g.rotation_euler.y=-d*.193
   box(0,0,0,2.284,3.821,.638,graphite)
   for j in [-1,1]:promptbox(0,j*.867,.423,.525,steel,red if d==j else cream)
   pop()
  for j in [-1,0,1]:disc(0,.823*j,.68,.197,.761,nickel).rotation_euler.x=pi/2
 elif k=='tileconsole':
  root.rotation_euler=(-.279,-.293,.086)
  for i,(x,y,r) in enumerate([(-.818,.014,.687),(1.409,.696,.412),(1.409,-.571,.412)]):
   promptbox(x,y,.241*i,r,[navy,azure,teal][i],cream)
  box(0,-1.357,0,4.385,.262,.794,aluminium)
  for d in [-1,1]:pin(d*1.79,-1.35,.421)
 else:
  root.rotation_euler=(-.103,-.303,.078)
  promptbox(0,-.21,0,.941,graphite,mint)
  hinge(0,1.396,0,.346,4.317,aluminium)
  for d in [-1,1]:hinge(d*2.122,1.396,0,.413,.219,navy)
  box(0,-1.791,0,4.026,.189,.819,steel)
  dart(1.116,-.947,.821,pi/2,.643,indigo)
 frame_object()
