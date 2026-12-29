"""Hardware and small instruments for system modules."""
def bind_calendar(x,y,z,size,day='29'):
 sub(x,y,z,.103,size)
 box(0,0,0,3.867,3.946,.511,graphite)
 for i in range(4):box(0,-.152+.052*i,.269+.057*i,3.769,3.434,.067,cream)
 box(0,1.274,.458,3.769,.921,.133,ruby)
 stamp(0,1.239,.542,'DEC',.766,white)
 for j in range(6):ring(-1.469+j*.591,1.511,.539,.115,.029,nickel)
 for j in range(15):box(-1.526+j*.218,.702,.483,.129,.025,.021,steel,.003)
 text(0,-.48,.499,day,2.914,ink)
 for i in range(6):ring(-1.469+i*.591,1.817,.331,.363,.082,steel).rotation_euler.y=pi/2
 pop()

def powerbank(x,y,z,a=0,size=1):
 sub(x,y,z,a,size)
 box(0,0,0,2.675,4.07,.927,graphite,.157)
 box(0,0,.438,2.464,3.891,.236,aluminium,.142)
 box(0,1.548,.559,1.791,.373,.051,black)
 for j in range(5):box(-.663+j*.331,1.566,.598,.183,.239,.069,mint)
 for d in [-1,1]:
  pin(d*1.012,-1.726,.573)
  box(d*.571,2.042,0,.654,.042,.283,black)
  box(d*.571,2.069,0,.514,.031,.062,steel)
 boltmark(0,-.327,.65,1.054)
 pop()

def patch(x,y,z,sc=1):
 sub(x,y,z,0,sc)
 box(0,0,0,1.713,1.366,.231,aluminium)
 box(0,-.074,.117,1.456,.939,.168,ink)
 box(0,.411,.126,.619,.329,.133,black)
 for i in range(8):box(-.516+i*.148,-.364,.214,.062,.248,.069,brass)
 for i in [-1,1]:box(.615*i,.467,.149,.262,.138,.081,mint if i<0 else gold)
 pop()

def server_unit(x,y,z,col):
 sub(x,y,z)
 box(0,0,0,4.159,1.096,1.72,col,.102)
 box(0,0,.856,4.039,.966,.207,graphite)
 for j in range(13):box(-1.514+j*.164,0,.961,.086,.714,.054,black)
 for q in [-1,1]:
  box(1.934*q,0,.98,.243,.947,.154,aluminium)
  for w in [-1,1]:pin(1.933*q,.283*w,1.068)
 for i in range(3):disc(1.089+i*.225,.198,.981,.084,.064,[mint,green,honey][i])
 box(1.275,-.187,.979,.888,.19,.071,nickel)
 pop()

def bundle(x,y,z,sc,c):
 sub(x,y,z,.12,sc)
 box(0,0,0,3.814,3.052,1.911,c,.039)
 for i in [-1,1]:
  box(1.262*i,0,.962,.233,3.043,.071,buff)
  box(1.263*i,1.534,0,.234,.067,1.914,buff)
  box(1.262*i,-.579,1.006,.283,.261,.046,steel,.011)
  for j in [-1,1]:box(1.262*i,-.579+.064*j,1.031,.249,.031,.019,nickel,.003)
 for x,w in [(-1.632,.521),(0,2.285),(1.632,.521)]:box(x,1.529,0,w,.015,.027,walnut,.003)
 box(0,0,.962,1.737,1.023,.038,cream)
 for j in range(13):box(-.644+.104*j,0,1,.057 if j%2 else .086,.691,.063,ink)
 pop()

def sim(x,y,z,c,sc=1):
 sub(x,y,z,0,sc)
 plate([(-1.531,-2.08),(1.531,-2.08),(1.531,1.178),(.622,2.08),(-1.531,2.08)],0,.29,c)
 box(0,-.237,.154,2.507,2.618,.13,ink,.151)
 for i in range(3):
  for j in range(3):box(-.798+.799*i,.59-j*.823,.231,.769,.801,.146,brass,.091)
 for x in [-.87,.87]:pin(x,-1.804,.161)
 pop()

@register('datetime calendar planner palettefan pickapp feedback iconrack serverrack themecase patchbay finder poweractivity poweroptions saver locale lockscreen devicehub account fileshare simcard vpn ethernet badcable disconnected flightmode flightoff performance backup vaultsafe vaulterror')
def services(k):
 if k in ['datetime','calendar','planner']:
  bind_calendar(0,0,0,1)
  if k=='datetime':
   sub(.964,-.986,.986,-.128)
   signal_frame(0,0,0,3.589,1.636,graphite)
   stamp(0,0,.425,'12:45',1.018,mint)
   pop()
  if k=='planner':pencil(1.311,-.314,.893,-.472,honey)
 elif k in ['palettefan','themecase']:
  for j,colors in enumerate([(navy,indigo,lilac),(blue,azure,ice),(emerald,teal,mint),(orange,gold,honey),(ruby,red,copper)]):
   swatch(0,-1.407,.171*j,1.105-j*.552,1.218,colors)
  if k=='themecase':
   box(0,-1.537,.863,4.242,1.733,.492,leather)
   handle(0,-1.29,1.211,1.516)
   for i in [-1,1]:pin(i*1.854,-1.577,1.117,brass)
 elif k=='pickapp':
  for j,col in enumerate([azure,indigo,ruby]):sash((j-1)*.636,.517-j*.514,.312*j,.896,col,0,'list')
  swipe(.763,-.771,1.149,.844,emerald)
 elif k=='feedback':
  for j in range(2):
   sub(.792*j,1.072-1.98*j,.395*j,.103-j*.173)
   plate([(-1.866,-.965),(-1.222,-.965),(-1.422,-1.621),(-.28,-.965),(1.866,-.965),(1.866,.965),(-1.866,.965)],0,.327,[indigo,aluminium][j])
   for i in range(3):disc(.881*(i-1),0,.186,.243,.12,[white,navy][j])
   pop()
 elif k=='iconrack':
  box(0,0,0,4.118,3.925,.472,oak)
  for j,c in enumerate([navy,emerald,indigo,ruby]):
   x=(j%2-.5)*1.909;y=(j//2-.5)*1.812
   box(x,y,.232,1.782,1.69,.095,c)
   if j==0:gear(x,y,.417,.795,nickel)
   if j==1:star(x,y,.491,.841,brass)
   if j==2:ball(x,y,.41,.712,ice)
   if j==3:dart(x,y,.461,1.571,.373,aluminium)
 elif k=='serverrack':
  root.rotation_euler=(.389,-.288,.084)
  for i in range(3):server_unit(0,1.213-i*1.199,0,steel)
 elif k in ['patchbay','ethernet','badcable','vpn','disconnected']:
  if k=='patchbay':
   root.rotation_euler=(.411,-.323,.005)
   box(0,0,-.571,4.546,3.08,1.983,navy)
   for j in range(6):patch(-1.47+j%3*1.463,.624-j//3*1.25,.537,.812)
   wire([(-1.462,-.671,.657),(-1.443,-1.669,1.167),(-.514,-1.987,1.416),(.714,-1.611,1.303),(1.474,.659,.716)],.147,honey)
  else:
   patch(-.216,.613,0,2.113)
   for j in range(4):box(-.221,-.334-.243*j,.586,1.544-j*.121,.256,1.106,azure)
   wire([(-.213,-1.206,.587),(-.211,-1.739,.572),(.447,-1.911,.587),(1.733,-1.687,.589)],.274,azure)
   if k=='badcable':crossing(.962,-.624,1.329,1.448)
   if k=='vpn':latch(1.029,-.481,1.169,1.518)
   if k=='disconnected':box(-.277,.113,1.318,5.363,.423,.41,ruby,.104,.786)
 elif k=='finder':
  box(0,0,0,4.339,1.576,.673,steel,.096)
  box(0,0,.337,4.05,1.316,.169,black)
  stamp(-.849,0,.437,'>_',1.147,mint)
  locator(.989,-.437,.843,.732)
 elif k in ['poweractivity','poweroptions','saver','performance']:
  if k=='poweractivity':
   for i in range(3):powerbank(-1.23+i*1.278,.438-i*.492,i*.61,-.13,.72)
   plug(1.537,-1.263,2.05,.587,-.439)
  elif k=='poweroptions':
   plug(-.931,-.033,0,1.237,.216)
   gear(.828,-.538,.696,1.606,brass)
  elif k=='performance':
   for j in range(5):
    for i in [-1,1]:box(1.621*i,-1.761+.873*j,-.318,.746,.366,.345,nickel)
   powerbank(0,0,0)
  else:
   powerbank(-.48,0,0,.211)
   plug(1.06,-.419,.78,.891,-.396)
 elif k=='locale':
  sub(0,0,0,.121)
  for i,t in enumerate(['Aa','Àé','Ωπ']):
   sub(i*.414-.384,.418-.391*i,i*.218,.209-.214*i)
   box(0,0,0,3.18,3.06,.194,[azure,ruby,cream][i])
   text(0,0,.122,t,1.868,[cream,white,ink][i],'Serif-Bold');pop()
  pop()
 elif k=='lockscreen':
  display(0,.187,0,1,'night')
  latch(.826,-.45,.683,1.617)
 elif k=='devicehub':
  root.rotation_euler=(.462,-.361,.069)
  box(0,0,0,4.147,2.454,1.658,aluminium,.171)
  for j in range(3):
   x=-1.29+1.293*j
   box(x,-.248,.831,1.051,.54,.142,ink)
   box(x,-.343,.924,.927,.207,.046,azure)
   disc(x,.443,.834,.116,.12,mint)
  connector(-.879,1.753,-.134)
  gear(1.615,1.32,.762,.929,brass)
 elif k=='account':
  passcard(0,.184,0,.105,1.118,azure,'@')
  latch(1.411,-1.035,.733,1.174)
 elif k=='fileshare':
  cabinet(indigo)
  for i in [-1,1]:dart(.546*i,.341*i-.484,1.392,pi if i>0 else 0,.486,mint if i>0 else silver)
 elif k=='simcard':sim(0,0,0,ruby)
 elif k in ['flightmode','flightoff']:
  root.rotation_euler=(-.243,-.327,-.721)
  ball(0,0,0,.311,porcelain).scale.y=7.45
  for i in [-1,1]:
   plate([(.147*i,.914),(2.684*i,-.273),(2.659*i,-.879),(.123*i,-.171)],0,.151,silver)
   plate([(.104*i,-1.471),(.962*i,-1.967),(.95*i,-2.222),(.109*i,-2.04)],.042,.173,azure)
   disc(i*1.178,.041,.244,.233,.932,graphite).rotation_euler.x=pi/2
  if k=='flightoff':crossing(.753,.557,.878,1.91)
 elif k=='backup':
  for j in range(2):server_unit(-.017,.583-j*1.237,0,steel)
  arc(.893,-.448,1.373,1.243,-2.803,1.593,.233,mint)
  dart(.695,.791,1.408,0,.377,emerald)
 elif k in ['vaultsafe','vaulterror']:
  root.rotation_euler=(.272,-.368,.048)
  box(0,0,0,3.814,3.764,2.991,steel,.189)
  box(0,0,1.507,3.431,3.36,.103,black)
  box(0,0,1.584,3.261,3.187,.146,graphite)
  knob(-.212,.148,1.794,1.069,brass)
  for i in [-1,1]:box(-1.59,1.088*i,1.659,.314,.733,.336,silver)
  handle(.816,-1.092,1.688,.872)
  if k=='vaulterror':crossing(.896,-.942,2.389,1.285)
