def socket(x,y,z,r=.231,c=nickel):
 disc(x,y,z,r,.134,c)
 disc(x,y,z+.077,r*.689,.048,black)
 ring(x,y,z+.12,r*.577,.024,brass)
 ring(x,y,z+.109,r*.402,.013,steel)
 disc(x,y,z+.106,r*.166,.029,copper,.009)
def handle(x,y,z,w):
 for q in [-1,1]:box(x+q*w/2,y,z,.163,.166,.288,steel)
 hinge(x,y,z+.138,.095,w+.061,silver)
 for q in [-1,1]:hinge(x+q*(w*.5-.114),y,z+.138,.113,.065,graphite)
def connector(x,y,z):
 box(x,y,z,1.523,1.328,.54,nickel,.069)
 for q in [-1,1]:box(x+.336*q,y+.168,z+.279,.251,.213,.031,black)
 for i in range(4):box(x-.449+.301*i,y+.624,z+.294,.116,.101,.031,brass)
def spanner(x,y,z,a,L=1,c=nickel):
 sub(x,y,z,a,L)
 plate([(-.203,-1.38),(.203,-1.38),(.213,.991),(.618,1.271),(.65,1.773),(.353,2.083),(.342,1.452),(-.343,1.452),(-.364,2.092),(-.659,1.783),(-.632,1.248),(-.204,.953)],0,.312,c,.052)
 box(0,-.163,.16,.182,1.879,.034,steel)
 for j in range(6):box(0,-.83+j*.106,.182,.156,.034,.018,graphite,.006)
 stamp(0,.567,.183,'12',.133,cream)
 ring(0,-1.632,0,.345,.17,c)
 pop()
def key(x,y,z,size,a,c):
 sub(x,y,z,a,size)
 ring(0,1.173,0,.739,.249,c)
 ring(0,1.173,.167,.747,.061,nickel)
 plate([(-.231,.616),(.231,.616),(.231,-.902),(.684,-.902),(.684,-1.29),(.368,-1.29),(.368,-1.441),(.761,-1.441),(.761,-1.918),(-.231,-1.918)],0,.253,c)
 box(-.039,-.779,.138,.075,1.86,.017,graphite)
 pop()
def usb_shell(color):
 box(0,-.554,0,1.992,3.097,.853,color,.148)
 box(0,-.764,.435,1.771,2.184,.119,graphite,.072)
 connector(0,1.518,0)
 for j in range(5):box(0,.983-j*.112,.433,1.69,.046,.035,silver)
 disc(0,-1.556,.517,.091,.076,green)
def antenna(x,y,z):
 line(x,y,x*1.179,y+2.603,z,.137,graphite)
 line(x,y,x*1.091,y+1.322,z,.236,black)

@register('settings gnome-settings drivers chip firmware deskey baobab battery bluetooth disk ime keyboard typing keys mouse nautilus network power printer usb wallet')
def device(k):
 global g,aluminium
 if k=='settings':
  root.rotation_euler=(-.283,-.325,.132)
  gear(-.479,-.138,0,1.853,nickel)
  gear(.964,1.237,.241,1.026,brass)
  spanner(.34,-.07,.743,-.614,1.056,silver)
 elif k=='gnome-settings':
  box(0,0,0,3.621,4.157,.459,steel,.118)
  box(0,0,.238,3.462,4.011,.083,navy)
  for i,y in enumerate([.539,-.876,1.172]):
   x=i*1.102-1.102
   box(x,0,.296,.137,3.388,.127,black)
   for j in range(13):box(x-.291,1.573-.256*j,.291,.174 if not j%3 else .081,.039,.024,cream)
   box(x,y,.427,.721,.721,.296,silver,.079)
   box(x,y,.584,.667,.118,.022,[ruby,blue,emerald][i])
 elif k=='drivers':
  root.rotation_euler=(-.372,-.266,.189)
  box(-.054,0,0,3.827,2.673,.177,emerald)
  box(-2.073,0,0,.269,3.439,.817,nickel)
  box(-.22,-1.451,0,2.863,.329,.119,brass)
  for i in range(28):box(-1.503+.098*i,-1.493,.066,.018,.254,.023,graphite)
  disc(-.489,0,.231,1.12,.362,graphite)
  for j in range(11):
   a=j*pi/5.5
   box(-.489+.669*cos(a),.669*sin(a),.451,.688,.257,.093,steel,.059,a-.467)
  disc(-.489,0,.488,.377,.153,nickel)
  for j in range(4):box(1.214,.856-j*.572,.146,.831,.441,.189,black)
 elif k in ['chip','firmware']:
  root.rotation_euler=(-.396,-.346,.474)
  box(0,0,0,3.467,3.467,.314,emerald if k=='chip' else navy,.105)
  for i in range(11):
   for sign in [-1,1]:
    v=-1.449+.29*i
    box(1.756*sign,v,.013,.422,.116,.124,brass)
    box(v,1.756*sign,.013,.116,.422,.124,brass)
  box(0,0,.288,2.793,2.793,.233,nickel,.095)
  if k=='chip':
   box(0,0,.434,2.417,2.417,.098,graphite)
   for j in range(4):
    for i in range(4):
     box(i*.544-.817,j*.544-.817,.497,.508,.501,.044,[teal,navy,copper,indigo][(j+i//2)%4])
     for l in range(4):box(i*.544-1.002+l*.108,j*.544-.817,.524,.023,.399,.013,brass)
  else:
   sub(0,0,.591,-.473)
   plate([(-.98,.191),(0,1.145),(.98,.191),(.383,.191),(.383,-.481),(-.383,-.481),(-.383,.191)],0,.195,indigo,.039)
   for y in [-.756,-.988]:box(0,y,0,.779,.127,.196,indigo)
 elif k=='deskey':
  root.rotation_euler=(-.27,-.299,-.611)
  usb_shell(ruby)
  key(0,-.732,.614,.479,0,brass)
 elif k=='usb':
  # Swivel drive and tether.
  root.rotation_euler=(-.149,-.304,-.374)
  usb_shell(azure)
  sub(0,-1.457,.539,.747)
  box(0,1.096,0,1.431,3.28,.148,nickel,.147)
  box(0,1.391,.093,1.207,2.113,.118,black)
  stamp(0,1.41,.172,'128',.543,cream)
  ring(0,0,.149,.441,.091,brass)
  disc(0,0,.116,.359,.159,steel)
 elif k=='disk':
  # Removable SATA SSD on a slotted aluminium tray.
  root.rotation_euler=(-.43,-.411,.222)
  box(0,0,0,3.194,4.115,.52,nickel)
  box(0,0,.257,2.957,3.833,.193,graphite)
  for x in [-1.304,1.304]:
   for y in [-1.68,1.68]:pin(x,y,.364)
  for j in range(7):box(0,1.517-.151*j,.372,2.163,.078,.077,steel)
  stamp(0,-.061,.378,'SSD',.991,cream)
  for i in range(2):
   x=-.661+i*1.219
   box(x,-1.114,.417,1.062,.639,.143,black)
   for j in range(7):box(x-.416+j*.142,-1.128,.5,.089,.484,.048,brass)
  handle(0,-1.943,.399,1.966)
 elif k=='baobab':
  # Exploded storage allocation rings.
  root.rotation_euler=(-.641,-.133,-.104)
  for i,(r,R,n) in enumerate([(.267,.882,3),(.922,1.509,5),(1.563,2.17,9)]):
   for j in range(n):
    pts=[(u*cos(t),u*sin(t)) for u,ids in [(r,range(25)),(R,range(24,-1,-1))] for t in [(j+a/25)*2*pi/n+.16*i for a in ids]]
    plate(pts,.093*(j%4),.54,[azure,indigo,honey,emerald,ruby][(j+i)%5],.028)
  disc(0,0,.248,.241,.771,silver)
 elif k=='battery':
  root.rotation_euler=(-.356,-.253,.524)
  for i in [-1,1]:
   for y,h,r,c in [(0,3.546,.777,emerald if i==1 else navy),(-1.767,.228,.788,silver),(1.396,.651,.793,brass),(1.766,.091,.777,black),(1.898,.253,.323,nickel)]:
    disc(i*.827,y,0,r,h,c).rotation_euler.x=pi/2
   stamp(i*.827,1.334,.798,'+',.614,black)
   stamp(i*.827,-1.342,.797,'−',.557,cream)
  plate([(-.14,1.26),(-.83,-.134),(-.123,-.134),(-.313,-1.356),(.846,.332),(.194,.332),(.491,1.26)],.948,.169,honey)
 elif k=='bluetooth':
  root.rotation_euler=(-.134,-.278,.258)
  connector(0,1.353,0)
  box(0,-.625,0,2.285,2.939,.873,blue,.15)
  box(0,-.625,.408,2.029,2.697,.153,navy,.107)
  wire([(-.744,.125,.603),(.649,-1.216,.603),(0,-1.749,.603),(0,.563,.603),(.649,.016,.603),(-.744,-1.381,.603)],.113,silver)
  for j in range(2):arc(.046,-.59,0,1.717+j*.412,-.722,.722,.075,ice)
 elif k in ['keyboard','typing','ime']:
  root.rotation_euler=(-.394,-.107,.311)
  sub(0,-.441,0,0,1.077)
  aluminium=graphite
  programmer_dvorak()
  box(0,-.971,-.028,3.914,.463,.131,oak if k=='keyboard' else black)
  pop()
  if k=='keyboard':
   wire([(0,.244,0),(0,1.127,0),(.344,1.486,0),(1.398,1.486,0),(1.637,1.193,0)],.074,black)
   box(1.635,1.054,0,.519,.416,.287,graphite)
  elif k=='typing':
   for i,t in enumerate('AOE'):
    x=-1.139+i*1.154
    box(x,1.211,0,.961,.986,.423,[emerald,blue,indigo][i],.099)
    stamp(x,1.211,.232,t,.779,white)
  else:
   sub(-.487,1.103,.31,-.244)
   plate([(-1.471,.684),(1.479,.684),(1.479,-.441),(.21,-.441),(-.276,-.912),(-.276,-.441),(-1.471,-.441)],0,.196,teal)
   stamp(0,.099,.119,'α → β',.759,cream)
 elif k=='keys':
  ring(0,1.266,0,.959,.117,silver)
  key(-.66,-.558,.126,.884,-.399,brass)
  key(.657,-.559,.461,.916,.407,nickel)
 elif k=='mouse':
  root.rotation_euler=(-.201,-.303,-.506)
  for y,z,r,c in [(0,-.147,1.366,graphite),(.037,.112,1.304,indigo)]:
   ball(0,y,z,r,c).scale=(1,1.568,.651)
  for sign in [-1,1]:
   ball(.592*sign,.847,.427,.614,nickel).scale=(.936,1.933,1.012)
  box(0,.843,.992,.311,1.274,.15,black,.083)
  hinge(0,.973,1.089,.381,.216,graphite)
  for i in range(9):hinge(0,.686+.065*i,1.403-.004*(i-4)**2,.014,.19,silver)
  line(-.337,-1.391,.337,-1.391,.798,.065,mint)
 elif k=='nautilus':
  # Stacked hanging files on exposed rails.
  root.rotation_euler=(.433,-.287,.105)
  box(0,-.719,0,3.767,2.172,2.894,blue)
  for j in range(6):
   z=-1.214+j*.456
   box(0,.239,z,3.428,2.516,.119,[buff,cream,teal][j%3])
   box(-1.13+.446*j,1.608,z,1.062,.397,.143,[azure,brass,emerald][j%3])
   stamp(-1.13+.446*j,1.626,z+.076,'0'+str(j+1),.274,cream)
  box(0,-.722,1.459,3.627,1.976,.167,navy)
  handle(0,-.58,1.684,1.976)
 elif k=='network':
  root.rotation_euler=(.27,-.179,.019)
  box(0,-.969,0,4.096,1.248,2.362,graphite,.13)
  for j in range(4):
   x=-1.431+j*.96
   box(x,-.961,1.189,.806,.573,.127,nickel)
   box(x,-.971,1.268,.684,.456,.083,black)
   for a in range(8):box(x-.262+.075*a,-1.114,1.319,.032,.166,.019,brass)
   box(x,-.769,1.313,.307,.114,.037,black)
   stamp(x,-.54,1.218,str(j+1),.167,cream)
   disc(x-.287,-.508,1.216,.068,.067,green)
  for sign in [-1,1]:antenna(1.581*sign,-.404,-.682)
  for j in range(13):box(-1.166+.194*j,-.341,.046,.082,.024,1.106,black)
  for j in range(3):arc(0,.256,.252,.456+j*.473,.661,2.481,.104,cyan)
  disc(0,.218,.236,.166,.18,mint)
 elif k=='power':
  root.rotation_euler=(-.304,-.371,.184)
  box(0,0,0,3.443,4.061,.527,graphite,.146)
  box(0,0,.217,3.211,3.841,.321,nickel)
  box(0,0,.426,2.258,3.17,.306,black)
  sub(0,0,.717)
  g.rotation_euler.x=.199
  box(0,0,0,2.014,2.943,.477,ruby,.142)
  line(0,.393,0,1.115,.286,.163,cream)
  ring(0,-.717,.263,.371,.074,cream)
 elif k=='printer':
  root.rotation_euler=(.312,-.288,.063);root.scale=(.923,)*3
  sheet(0,1.273,-.901,2.799,2.054)
  box(0,-.453,0,4.184,2.134,2.255,steel,.117)
  box(0,-.171,1.019,3.964,1.336,.453,graphite)
  box(0,-.443,1.254,3.391,.204,.091,black)
  for i in range(4):disc(.654+.318*i,.153,1.291,.097,.071,[cyan,ruby,honey,green][i])
  sub(0,-.986,1.867)
  g.rotation_euler.x=-.692
  sheet(0,0,0,2.774,1.551)
 elif k=='wallet':
  root.rotation_euler=(-.249,-.396,.133)
  box(0,-.193,0,3.972,2.739,.791,leather,.133)
  for j,col in enumerate([cream,emerald,navy]):
   sub(-.327+j*.276,1.178-j*.281,.116*j,.181-j*.14)
   box(0,0,0,3.246,1.899,.097,col,.074)
   box(-.893,.374,.061,.683,.457,.026,brass)
   stamp(.68,.406,.066,'•• 08',.269,cream)
   pop()
  box(0,-.357,.473,3.962,2.496,.253,oak,.124)
  for j in range(22):
   for y in [-1.438,.72]:box(-1.777+j*.167,y,.607,.089,.021,.016,cream)
  key(0,-.267,.766,.872,1.398,brass)
