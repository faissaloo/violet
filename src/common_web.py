"""KDE applications and browsers."""
def folio(x,y,z,sc,c,a=0):
 sub(x,y,z,a,sc)
 box(0,0,0,3.399,4.17,.58,c,.094)
 for i in range(4):box(.11,-.017,.16+.075*i,3.123,3.935,.067,cream if i%2 else buff)
 sheet(.122,0,.49,3.113,3.92)
 box(-1.47,0,.396,.441,4.174,.379,c,.102)
 for j in range(15):box(-1.361,-1.454+j*.208,.587,.023,.115,.014,buff,.004)
 for y in (-1.667,1.667):box(-1.471,y,.598,.433,.081,.067,brass)
 pop()

def porthole(x,y,z,r,c):
 sub(x,y,z,0,r)
 disc(0,0,0,1.955,.611,graphite)
 ring(0,0,.294,1.759,.22,c)
 for j in range(10):
  a=j*pi/5; pin(1.763*cos(a),1.763*sin(a),.492)
 disc(0,0,.312,1.577,.057,navy)
 ring(0,0,.365,1.499,.033,brass)
 for i in range(24):
  a=i*pi/12
  box(1.421*cos(a),1.421*sin(a),.359,.131 if i%3==0 else .073,.029,.025,nickel,.004,a)
 for i in [-1,0,1]:
  y=i*.684;box(0,y,.387,2*(1.492**2-y*y)**.5,.058,.075,ice)
 for a in [-.82,0,.82]:
  ob=ring(0,0,.392,1.491,.044,ice);ob.scale.x=max(.022,abs(a)*.994)
  if a>0:ob.scale.x=.431
 pop()
@register('bookglass slideview archivepress photolibrary buildbench diarypin disksectors peerhub brassguard racetab theatreportal tideglass icepass sandgarden')
def desktop_collection(k):
 if k=='bookglass':
  folio(-.292,.166,-.21,.969,navy,.117)
  locator(.604,-.327,.782,.868)
 elif k=='slideview':
  print_mount(-.321,.363,-.282,.944,.267)
  sub(.426,-.352,.128,-.104)
  box(0,0,0,3.937,3.366,.349,aluminium)
  print_photo(0,0,.187,3.524,2.834,photograph('Northan_lights_by_mizuno.webp'))
  for x in [-1,1]:
   for y in [-1,1]:pin(1.793*x,1.514*y,.196)
  pop()
 elif k=='archivepress':
  root.rotation_euler=(.279,-.362,.062)
  for j,c in enumerate([indigo,orange,emerald]):
   box(0,-1.153+j*.831,0,3.64,.752,2.448,c,.107)
   box(.126,-1.152+j*.831,1.231,2.89,.542,.044,buff)
  for sign in [-1,1]:
   box(sign*1.429,-.208,1.294,.322,2.911,.13,leather)
   box(0,sign*1.487-.209,0,4.14,.291,2.554,nickel)
  for j in range(7):disc(0,1.56+.081*j,0,.248,.079,steel).rotation_euler.x=pi/2
  hinge(0,2.167,0,.142,2.713,brass)
 elif k=='photolibrary':
  cabinet(navy)
  for j in range(3):print_mount(-.754+.772*j,.829,1+j*.128,.61,.276-.253*j)
  sight(.212,-.676,1.664,1.039)
 elif k=='buildbench':
  toolbox(0,-.152,0,1,azure)
  gear(-.626,1.266,.234,1.242,nickel)
  spanner(.873,.369,1.267,-.538,1.102,brass)
 elif k=='diarypin':
  bind_calendar(-.344,.147,0,.963,'17')
  pinboard(1.276,-.865,.993,orange,.652)
 elif k=='disksectors':
  root.rotation_euler=(.521,-.392,.091)
  disc(0,0,-.241,2.144,.381,steel)
  for j,r in enumerate([.75,1.267,1.792]):
   for i,c in enumerate([ruby,orange,honey,emerald,azure,indigo]):
    a=i*pi/3+j*.736
    arc(0,0,.049,r,a+.019,a+1.022,.239,c)
  knob(0,0,.176,.59,nickel)
 elif k=='peerhub':
  for i,c in enumerate([azure,indigo,mint]):
   a=pi/2+i*2*pi/3
   x=1.653*cos(a);y=1.653*sin(a)
   line(0,0,x,y,0,.267,steel)
   box(x,y,.272,1.39,1.057,.756,c)
   for j in range(4):box(x-.419+j*.277,y,.676,.122,.531,.127,nickel)
  dart(.03,-.41,.887,pi/2,.699,brass)
 elif k=='brassguard':
  porthole(-.338,.29,0,.945,nickel)
  sub(1.017,-.321,.795,-.131,.751)
  shape=[(-1.61,1.581),(0,2.051),(1.61,1.581),(1.34,-.881),(0,-2.167),(-1.34,-.881)]
  for j,(r,c) in enumerate([(1,brass),(.866,orange)]):plate([(x*r,y*r)for x,y in shape],.192*j,.234,c)
  latch(0,.188,.41,1.02);pop()
 elif k=='racetab':
  for j,c in enumerate([steel,navy,ruby]):sash(-.42+j*.42,.58-j*.58,.35*j,.951,c,.104-j*.06,'photo')
  knob(.711,-.713,1.212,1.082,ruby,.848)
 elif k=='theatreportal':
  root.rotation_euler=(.181,-.384,.084)
  for z,r,c in [(0,1.899,brass),(.099,1.661,ruby),(.221,1.417,red)]:
   ob=ring(0,0,z,r,.218,c);ob.scale.x=.786
  for i in [-1,1]:
   for j in range(4):box(i*(1.789+.179*j),0,-.309,.286,4.081-.141*j,.44,ruby,.128)
   box(i*2.015,-.426,.011,.873,.254,.256,brass)
 elif k=='tideglass':
  root.rotation_euler=(.357,-.327,.08)
  porthole(0,.047,0,1,cyan)
  for j,c in enumerate([navy,teal,mint]):
   wire([(-2+i*.1,-.868+.578*sin(i*.142-.98)+j*.269,.671+j*.132)for i in range(41)],.192,c)
 elif k=='icepass':
  porthole(-.246,.277,0,.937,ice)
  for x,y,h in [(-1.175,-1.36,1.817),(.01,-1.62,2.91),(1.297,-1.264,1.713)]:
   plate([(x-1.11,y),(x,y+h),(x+1.139,y)],.611,.157,azure)
   plate([(x,y),(x,y+h),(x+1.139,y)],.714,.048,navy)
   plate([(x-.47,y+.58*h),(x,y+h),(x+.471,y+.58*h)],.772,.079,porcelain)
 elif k=='sandgarden':
  root.rotation_euler=(.454,-.154,-.068)
  box(0,0,0,4.582,3.611,.352,oak)
  box(0,0,.172,4.314,3.367,.099,buff)
  for j in range(6):ring(-.41,-.161,.229,.482+j*.189,.046,cream)
  for x,y,r,c in [(-.897,.124,.849,graphite),(.193,-.534,.613,steel),(1.112,.813,.497,aluminium)]:
   stone=ball(x,y,.434,r,c);stone.scale=(1,.812,.57)
  for j in range(3):box(-1.428+j*.766,1.911,0,.696,.556,.194,[steel,orange,honey][j])
 frame_object()
