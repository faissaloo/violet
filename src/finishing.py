"""Applets, games, services and device states."""
def pawn(x,y,z,c):
 sub(x,y,z)
 for lo,hi,r,t in [(-1.667,-1.384,1.067,1.067),(-1.384,-1.132,.994,.727),(-1.132,.447,.697,.311),(.447,.636,.652,.652)]:
  b.ops.mesh.primitive_cone_add(vertices=48,radius1=r,radius2=t,depth=hi-lo,location=(0,(lo+hi)*.5,0))
  finish(c,.063).rotation_euler.x=-pi/2
 ball(0,1.281,0,.717,c)
 for y,r in [(-1.577,1.051),(-1.192,.794),(.513,.632)]:
  ring(0,y,0,r,.035,brass).rotation_euler.x=pi/2
 pop()

def blocks(x,y,z,c,i):
 box(x,y,z,.937,.937,.764,c,.069)
 if i:disc(x,y,z+.39,.226,.098,aluminium)

def bluekey():
 connector(0,1.344,0)
 box(0,-.547,0,2.348,2.817,.847,navy,.119)
 wire([(-.759,.227,.53),(.613,-1.127,.53),(0,-1.571,.53),(0,.652,.53),(.613,.094,.53),(-.759,-1.282,.53)],.119,silver)

def capsule(x,y,z,sc=1):
 sub(x,y,z,0,sc)
 box(0,0,0,1.402,2.421,.749,aluminium,.134)
 box(0,1.254,0,.618,.272,.45,nickel)
 for d in [-1,1]:
  box(d*.152,1.309,.226,.183,.101,.019,brass,.004)
  box(d*.621,0,.387,.051,1.954,.042,steel,.008)
 box(0,0,.351,1.17,2.153,.181,black)
 for i in range(4):box(0,-.748+i*.488,.468,1.004,.418,.091,mint)
 pop()

def state_mark(x,y,z,c):
 disc(x,y,z,.792,.281,nickel)
 disc(x,y,z+.139,.648,.217,c)

@register('trophy playingcards logicboard chessboard strategy toyblocks puzzlegame storm cookiejar proxy recordmode btoff btsend btlevel keylight numlock capslock keycharge keyboardoff mousecharge phonestatus touchdisabled stretchx stretchy warnupdate securityupdate timerprogress updatesready connected limitedwireless mobileoffline')
def finishing(k):
 if k=='trophy':
  for y,r,h in [(-1.917,1.271,.353),(-1.597,.975,.294),(-1.172,.287,.797),(-.728,.741,.249)]:disc(0,y,0,r,h,brass if y>-1.67 else oak).rotation_euler.x=pi/2
  for i in [-1,1]:ring(i*1.184,.887,0,.881,.143,brass)
  b.ops.mesh.primitive_cone_add(vertices=48,radius1=.48,radius2=1.477,depth=2.461,location=(0,.539,0))
  finish(brass,.067).rotation_euler.x=-pi/2
  ring(0,1.77,0,1.468,.095,honey).rotation_euler.x=pi/2
  star(0,.737,1.145,.571,cream)
 elif k=='playingcards':
  for i,t in enumerate(['7','8','A']):
   sub(i*.686-.691,0,.159*i,.479-.426*i)
   box(0,0,0,2.61,3.932,.143,cream,.105)
   for side in [-1,1]:text(side*.932,-side*1.507,.078,t,.677,ruby if i%2==0 else black,'Serif-Bold')
   for j in range(1 if i==2 else 4):
    sub(0 if i==2 else (j%2-.5)*1.097,0 if i==2 else (j//2-.5)*1.363,.091,0,1 if i==2 else .521)
    plate([(-.761,0),(0,1.132),(.761,0),(0,-1.132)],0,.054,ruby if i%2==0 else graphite);pop()
   pop()
 elif k=='logicboard':
  box(0,0,0,3.97,4.03,.455,oak)
  for i,ch in enumerate('71345286'):
   x=(i%3-1)*1.196;y=(1-i//3)*1.213
   box(x,y,.316,1.146,1.166,.219,cream if i%2 else navy)
   stamp(x,y,.435,ch,1.106,ink if i%2 else white)
 elif k=='chessboard':
  root.rotation_euler=(.694,-.361,.113)
  box(0,-1.261,0,4.578,.439,4.578,oak)
  for i in range(36):box((i%6-2.5)*.716,-1.027,(i//6-2.5)*.716,.712,.079,.712,cream if (i+i//6)%2 else graphite)
  for j in range(3):disc((j-1.5)*.716,-.892,(j-1.5)*.716,.331,.273,ruby).rotation_euler.x=pi/2
 elif k=='strategy':
  root.rotation_euler=(.358,-.243,.088)
  pawn(-.967,0,-.311,leather);pawn(.942,0,.792,porcelain)
 elif k in ['toyblocks','puzzlegame']:
  if k=='toyblocks':
   root.rotation_euler=(.539,-.354,.074)
   for x,y,z,c in [(-1,0,0,indigo),(0,0,0,ruby),(1,0,0,emerald),(0,1,0,honey),(-1,0,1,azure),(0,0,1,orange)]:
    blocks(x,y,z,c,False)
    disc(x,y+.489,z,.299,.154,c).rotation_euler.x=pi/2
  else:
   for i,row in enumerate(['..bb','..b.','..b.','ryyy','rrry']):
    for j,c in enumerate(row):
     if c!='.':blocks(j-1.5,2-i,0,{'r':ruby,'b':azure,'y':honey}[c],False)
 elif k=='storm':
  for x,y,r in [(-1.521,.564,.819),(-.579,.924,1.127),(.569,1.298,1.023),(1.337,.513,.935),(.083,.39,.923)]:
   ball(x,y,0,r,aluminium)
  boltmark(.173,-.846,1.151,1.203)
 elif k=='cookiejar':
  for i in range(3):
   sub(-.383*i,.303*i,.441*i,i*.717)
   disc(0,0,0,1.817,.434,oak,.115)
   disc(0,0,.216,1.747,.158,buff,.062)
   for j in range(17):
    a=j*2.4;r=.366*m.sqrt(j)
    disc(cos(a)*r,sin(a)*r,.29,.138+(j%3)*.044,.124,leather)
   pop()
 elif k=='proxy':
  server_unit(0,0,0,navy)
  dart(0,1.429,.169,0,.722,silver);dart(0,-1.431,.169,pi,.722,mint)
 elif k=='recordmode':
  for j,c in enumerate([aluminium,graphite,ruby]):
   disc(0,0,.217*j,2.09-j*.254,.367,c,.137)
  ring(0,0,.624,1.344,.029,red)
 elif k in ['btoff','btsend','btlevel']:
  bluekey()
  if k=='btoff':crossing(1.019,-1.092,.848,1.401)
  if k=='btsend':dart(1.211,.714,.797,pi,.685,ice)
  if k=='btlevel':capsule(1.296,-.477,.861)
 elif k in ['keylight','numlock','capslock','keycharge','keyboardoff']:
  if k in ['numlock','capslock']:
   keycover(0,0,0,'Num' if k=='numlock' else 'Caps',1.743,navy)
   disc(1.053,1.102,.967,.143,.131,mint)
  else:
   sub(0,.152,0,.194);programmer_dvorak();pop()
   if k=='keylight':sun(.814,-.626,.666,.768)
   if k=='keycharge':capsule(1.004,-.397,.72,.875)
   if k=='keyboardoff':crossing(.956,-.589,.596,1.13)
 elif k=='mousecharge':
  device('mouse');capsule(1.223,-.503,1.303,1.148)
 elif k=='phonestatus':
  box(0,0,0,2.313,4.63,.422,graphite,.142)
  box(0,0,.21,2.169,4.476,.115,black)
  capsule(0,-.055,.361)
  box(0,2.01,.291,.691,.111,.069,nickel)
 elif k=='touchdisabled':
  workshop('touchsurface');crossing(.782,-.441,.977,1.515)
 elif k in ['stretchx','stretchy']:
  display(0,.06,0,1,'day')
  sub(0,.252,.637,pi/2 if k=='stretchy' else 0,.834 if k=='stretchy' else 1)
  for i in [-1,1]:dart(i*1.135,0,0,pi if i>0 else 0,.546,honey)
  pop()
 elif k in ['warnupdate','securityupdate','updatesready']:
  root.rotation_euler=(.409,-.318,.076)
  bundle(0,0,0,1,oak)
  if k=='warnupdate':note_symbol(.992,-.437,1.417,.718,honey,'!')
  elif k=='securityupdate':latch(.964,-.432,1.497,1.508)
  else:dart(.862,-.372,1.416,pi/2,.761,mint)
 elif k=='timerprogress':
  action('bell')
  root.scale=(1,1,1)
  ring(1.119,-1.078,1.187,.974,.206,graphite)
  arc(1.119,-1.078,1.198,.971,-2.764,1.571,.223,mint)
 elif k in ['connected','limitedwireless','mobileoffline']:
  waves('cell0' if k=='mobileoffline' else 'wifi100')
  if k=='connected':swipe(1.202,-.948,.673,.657,mint)
  elif k=='limitedwireless':crossing(1.139,-.921,.685,1.367)
  else:crossing(1.365,-.869,.684,1.789)
