def dart(x,y,z,a,scale=1,col=nickel):
 sub(x,y,z,a,scale)
 shape=[(-2.209,0),(-.246,1.919),(-.246,.819),(1.853,.819),(2.206,.433),(2.206,-.433),(1.853,-.819),(-.246,-.819),(-.246,-1.919)]
 plate(shape,0,.424,graphite,.078)
 for sc,d,material in [(1,.243,silver),(.925,.327,navy),(.854,.395,col)]:
  plate([(u*sc,v*sc) for u,v in shape],d,.105,material,.046)
 for i in range(3):
  box(.784+.277*i,0,.455,.097,.876,.042,steel,.007,-.204)
 pin(-.898,0,.461)
 for d in [-1,1]:line(-1.563,0,-.539,d*.96,.453,.043,graphite)
 for d in [-1,1]:pin(1.693,d*.362,.454,brass)
 pop()
def star(x,y,z,r,c=brass):
 pts=[(x+r*(.465 if i%2 else 1)*sin(pi*i/5),y+r*(.465 if i%2 else 1)*cos(pi*i/5)) for i in range(10)]
 plate(pts,z,.137,c,.043)
def cabinet(c=indigo,tab=True):
 # Open bifold stationery folio, reinforced corners and riveted hinge rail.
 box(0,.126,-.516,4.029,3.362,.219,c)
 if tab:
  plate([(-1.981,1.624),(-1.981,2.099),(-.511,2.099),(-.052,1.624)],-.507,.214,c)
 for i in range(5):
  sub(0,.141-i*.047,-.302+i*.183,.063-.024*i)
  g.rotation_euler.x=.057*i
  box(0,0,0,3.802,3.179,.081,cream if i%2 else buff)
  box(.841-i*.314,1.597,.058,.641,.232,.021,[azure,indigo,honey,emerald,ruby][i])
  pop()
 sub(0,-.448,.792)
 g.rotation_euler.x=.246
 box(0,0,0,4.277,2.621,.171,c)
 for j in [-1,1]:
  box(j*2.021,-.966,.1,.217,.684,.128,nickel)
  box(j*1.794,-1.214,.106,.611,.174,.111,nickel)
  pin(j*2.019,-.788,.186)
 for d in [-1,1]:
  for j in range(11):box(d*1.974,-.513+j*.152,.093,.026,.088,.019,buff,.003)
 for y in [1.204,-1.201]:box(0,y,.102,3.871,.026,.034,lilac)
 pop()
def bin_mesh(full):
 root.rotation_euler=(.341,-.219,.039)
 for j in range(16):
  a=j*pi/8
  wire([(r*cos(a),y,r*sin(a)) for r,y in [(1.266,-1.824),(1.689,1.776)]],.081,nickel)
 for i in range(9):
  y=-1.792+i*.441
  ring(0,y,0,1.26+i*.054,.059 if 0<i<8 else .139,steel if i%2 else silver).rotation_euler.x=pi/2
 disc(0,-1.789,0,1.297,.162,graphite).rotation_euler.x=pi/2
 if full:
  for i in range(6):
   sub(.69*sin(i),.691,.633*cos(i),.184*(i-2))
   box(0,0,0,1.327,2.429,.114,[cream,buff,ruby][i%3])
   pop()
def locator(x,y,z,sc=1):
 sub(x,y,z,0,sc)
 ring(-.617,.584,0,1.378,.218,silver)
 ring(-.617,.584,.098,1.217,.064,brass)
 arc(-.617,.584,.072,1.024,1.496,2.691,.035,ice)
 line(.289,-.406,1.963,-2.041,0,.492,oak)
 for t in [.473,.671,1.816]:box(t,-t-.092,0,.162,.621,.591,brass,.051,-.782)
 pop()
@register('apps back close desktop docs download expand folder forward globe grid list maximize menu minimize next remove screen search start-here trash up')
def navigation(k):
 root.rotation_euler=(-.126,-.185,.027)
 if k in ['back','forward','up']:
  dart(0,0,0,{'back':0,'forward':pi,'up':-pi/2}[k],1,aluminium)
 elif k=='next':
  for x in [-.962,.799]:plate([(x-.87,1.716),(x+.969,0),(x-.87,-1.716),(x-.87,-.792),(x+.013,0),(x-.87,.792)],.09,.432,silver,.079)
 elif k=='download':
  root.rotation_euler=(.289,-.248,.022)
  box(0,-1.696,0,4.099,.426,1.716,graphite)
  box(0,-1.606,.881,4.068,.479,.146,silver)
  for x in [-1.844,1.844]:box(x,-1.282,0,.344,.817,1.766,nickel)
  disc(1.293,-1.603,.971,.098,.057,green)
  dart(0,.396,.711,pi/2,.789,emerald)
 elif k in ['grid','list','menu']:
  n=3 if k=='grid' else 1
  for i in range(3):
   for j in range(n):
    y=1.311-1.313*i
    x=(j-1)*1.311 if n==3 else -1.39
    c=[azure,honey,emerald][i] if k=='menu' else nickel
    box(x,y,0,1.011,1.011,.341,graphite,.104)
    box(x,y,.171,.894,.894,.164,c,.058)
    if n==1:
     for u in [0,1]:box(.667-u*.129,y+.168-u*.352,.149,2.777-u*.248,.208,.244,silver)
  if k=='menu':pencil(1.119,-.283,.494,-.467,honey,3.858)
 elif k=='apps':
  # Cantilever tool chest.
  box(0,-.694,0,4.118,2.098,1.926,indigo)
  for j in range(2):
   box(0,-.364-j*.819,.977,3.837,.746,.246,graphite)
   handle(0,-.364-j*.819,1.172,1.732)
  box(0,1.169,-.839,4.099,1.517,.218,indigo)
  sub(-.137,.783,-.259,-1.228,.849)
  spanner(0,0,0,0);pop()
  hinge(0,.241,.711,.168,4.193,nickel)
  for x in [-1.823,1.823]:pin(x,1.669,-.694)
 elif k in ['close','maximize','minimize','expand']:
  if k=='close':
   for a in [-.785,.785]:box(0,0,.016,4.823,.871,.47,ruby,.104,a)
   pin(0,0,.274)
  elif k=='minimize':
   box(0,-.872,0,4.268,.831,.571,silver,.093)
   box(0,-.869,.292,3.97,.385,.066,graphite)
  elif k=='maximize':
   for sign in [-1,1]:
    box(sign*1.756,0,0,.395,3.857,.416,silver)
    box(0,sign*1.743,0,3.789,.433,.431,silver)
   box(0,1.116,0,3.744,.371,.428,nickel)
  else:
   for i in range(4):
    sub(a=i*pi/2)
    plate([(.366,1.979),(1.979,1.979),(1.979,.366),(1.398,.954),(.591,.152),(.152,.591),(.954,1.398)],0,.431,nickel)
    pop()
 elif k=='folder':cabinet()
 elif k=='docs':
  for i in range(3):sheet((i-1)*.183,-.088,.126*i,3.114,3.858,.22-.17*i)
  sub(-.747,1.343,.481,-.227)
  wire([(-.239,.871,.023),(-.239,-.611,.023),(-.071,-.751,.023),(.178,-.751,.023),(.322,-.629,.023),(.322,.711,.023),(.178,.889,.023),(-.079,.889,.023),(-.079,-.436,.023)],.066,silver)
  pop()
  box(1.204,-1.346,.631,.541,1.541,.083,ruby, .023,-.138)
  star(1.211,-1.118,.712,.251)
 elif k=='remove':
  # A dismantled package and socket wrench.
  box(-.229,-.344,0,3.08,2.687,2.08,buff)
  box(-.191,-.348,1.064,.602,2.671,.107,oak)
  for a in [-pi/4,pi/4]:box(.659,-.241,1.319,3.307,.519,.303,ruby,.05,a)
  for x in [-1,1]:box(x*1.202-.19,1.402,0,1.558,.128,2.054,walnut,.031,-x*.697)
 elif k=='trash':bin_mesh(False)
 elif k=='search':locator(0,0,0)
 elif k in ['screen','desktop']:
  root.rotation_euler=(.036,-.364,-.013)
  box(0,.414,0,4.625,3.041,.276,nickel,.065)
  box(0,.441,.134,4.478,2.911,.061,black)
  if k=='desktop':print_photo(0,.461,.171,4.293,2.677,photograph('Clouds_by_Tibor_Mokanszki.jpg'))
  else:
   for j,col in enumerate([cream,honey,cyan,emerald,indigo,ruby,navy]):
    box(-1.846+.616*j,.457,.19,.616,2.619,.076,col,.006)
   for j in range(8):box(-1.883+j*.536,-.63,.246,.536,.458,.059,steel if j%2 else black)
  box(0,-1.417,-.109,.611,1.102,.288,steel)
  box(0,-1.886,.061,2.805,.228,1.46,graphite)
  if k=='desktop':
   sub(0,-1.752,1.36,0,.921)
   g.rotation_euler.x=-1.152
   programmer_dvorak()
 elif k=='globe':
  root.rotation_euler=(.157,-.147,-.123);root.scale=(.876,)*3;root.location.x=.143
  ball(0,.291,0,1.634,mat('0d6482',.27,.223))
  for i in range(6):ring(0,.291,0,1.641,.036,nickel).rotation_euler.y=i*pi/6
  for i in range(-2,3):ring(0,.291+i*.527,0,m.sqrt(1.642**2-(i*.527)**2),.049,brass).rotation_euler.x=pi/2
  for j in [-1,1]:line(0,.291,j*1.993,-1.441,1.396,.153,steel)
  for x,y in [(0,.291),(-1.913,-1.417),(1.913,-1.417)]:
   disc(x,y,1.594,.397,.246,silver)
   disc(x,y,1.739,.269,.111,indigo)
 elif k=='start-here':
  # An inset silver face, polished lip and separate dark machined sidewall.
  root.rotation_euler=(-.105,-.133,.006)
  for size,z,c in [(1,-.288,graphite),(.994,-.109,silver),(.966,.077,aluminium)]:
   parent=root
   ubuntu(parent,(0,0,z),size)
   for ob in list(root.children)[-1].children:ob.data.materials[0]=c
  for x,y in [(-1.677,.135),(1.079,1.574),(.931,-1.619)]:ring(x,y,.27,.397,.028,nickel)

@register('compass mail-sent widget-alternatives')
def desktop_requests(k):
 if k=='compass':
  # Liquid-filled field compass with a sighting line and jewel bearing.
  root.rotation_euler=(.31,-.218,-.061)
  ring(0,2.01,-.169,.334,.083,brass)
  disc(0,-.142,0,2.119,.648,graphite,.119)
  disc(0,-.142,.324,2.003,.216,brass)
  disc(0,-.142,.438,1.843,.068,cream)
  ring(0,-.142,.493,1.855,.052,nickel)
  for i in range(72):
   a=i*pi/36
   length=.241 if i%6==0 else .108
   r=1.759-length/2
   box(r*sin(a),r*cos(a)-.142,.482,.038,length,.014,ink,.003,-a)
  for i,letter in enumerate('NESW'):
   a=i*pi/2
   text(1.253*sin(a),1.253*cos(a)-.142,.489,letter,.414,ruby if not i else ink)
  for i in range(8):
   a=pi*i/4
   plate([(.97*sin(a),.97*cos(a)-.142),(.18*cos(a),-.142-.18*sin(a)),(-.18*cos(a),-.142+.18*sin(a))],.49,.018,steel,.003)
  sub(0,-.142,.569,-.531)
  for d,c in [(1,ruby),(-1,navy)]:
   for q in [-1,1]:facet([(0,1.608*d,0),(q*.306,0,0),(0,0,.221)],c if q*d>0 else (orange if d>0 else steel))
  disc(0,0,.192,.213,.133,brass)
  pin(0,0,.263)
  pop()
 elif k=='mail-sent':
  root.rotation_euler=(.12,-.202,0)
  box(-.227,.221,0,3.96,2.94,.242,navy,.057)
  facet([(-2.171,-1.219,.136),(1.712,-1.219,.136),(-.224,.488,.237)],cream)
  facet([(-2.171,1.643,.137),(1.712,1.643,.137),(-.224,.031,.373)],buff)
  for j in range(16):box(-2.045+.242*j,1.526,.205,.152,.161,.052,ruby if j%2 else azure,.008,-.329)
  for d in [-1,1]:line(-.224,.034,-.224+d*1.933,1.617,.382,.037,brass)
  swipe(.782,-.962,.562,.746,mint)
 else:
  # Two removable tiles in a selector rack.
  root.rotation_euler=(.211,-.244,.01)
  for d,c in [(-1,indigo),(1,teal)]:
   sub(d*1.049,d*.402,-d*.173)
   box(0,0,0,1.986,3.079,.505,graphite,.081)
   box(0,0,.251,1.809,2.841,.105,c)
   for q in [-1,1]:pin(q*.688,1.242,.318)
   if d<0:
    for i in range(4):box((i%2-.5)*.733,(i//2-.5)*.766,.355,.578,.639,.163,nickel)
   else:
    for i in range(3):box(0,.594-i*.594,.355,1.396,.372,.163,cream)
   pop()
  dart(.037,-1.409,.519,pi,.462,brass)
 frame_object()

@register('elementaryfiles')
def elementary_files(k):
 # Enamel card-index cabinet. The top drawer slides out along nickel runners.
 root.rotation_mode='YXZ'
 root.rotation_euler=(.275,-.316,0)
 paint=mat('196a76',.18,.394)
 panel=mat('359fa8',.08,.406)
 box(0,0,-.29,3.847,3.568,2.192,paint,.102)
 box(0,1.783,-.29,3.874,.095,2.202,nickel)
 for d in [-1,1]:
  box(1.411*d,-1.844,-.301,.474,.154,1.819,graphite)
  box(d*1.709,.778,1.528,.133,1.309,1.818,steel)
  box(d*1.781,.438,1.531,.074,.176,1.761,nickel)
 box(0,.816,.818,3.555,1.631,.068,black)
 box(0,.149,1.593,3.417,.122,1.688,graphite)
 for j in range(6):
  z=1.012+j*.233
  y=1.144-.082*j
  box(0,y,z,3.226,1.532,.086,buff if j%2 else cream,.012)
  x=-1.286+(j%3)*1.199
  box(x,y+.784,z,.71,.226,.076,[ruby,honey,indigo][j%3])
  stamp(x,y+.79,z+.043,chr(65+4*j),.181,white)
 for y,z,letter in [(-.859,.891,'M – Z'),(.811,2.451,'A – L')]:
  box(0,y,z,3.56,1.524,.188,panel,.067)
  box(0,y+.239,z+.123,1.63,.513,.103,brass)
  box(0,y+.239,z+.176,1.337,.373,.039,cream)
  stamp(0,y+.241,z+.201,letter,.302,ink)
  for d in [-1,1]:pin(1.548*d,y+.494,z+.105)
  handle(0,y-.314,z+.171,1.132)
 frame_object()

@register('violet-kde-preview')
def style_preview(k):
 # A working window sample and a fan of anodised finish chips.
 root.rotation_mode='YXZ'
 root.rotation_euler=(.127,-.215,0)
 sash(.217,.524,0,1.154,indigo,0,'list')
 sub(-1.46,-1.744,.637,0,.731)
 for i,colors in enumerate([[cream,aluminium,steel,graphite],
                            [ice,cyan,azure,navy],
                            [lilac,violet,indigo,deep]]):
  swatch(0,0,.208*i,-.201-.548*i,1,colors)
 pop()
 frame_object()
