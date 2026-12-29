"""Original geometry for individual applications. No imported brand artwork."""
def facet(points,c,thickness=.024):
 mesh=b.data.meshes.new('fold')
 if (Vector(points[1])-Vector(points[0])).cross(Vector(points[2])-Vector(points[0])).z<0:points=points[::-1]
 mesh.from_pydata(points,[],[list(range(len(points)))])
 ob=b.data.objects.new('fold',mesh)
 s.collection.objects.link(ob)
 b.context.view_layer.objects.active=ob
 finish(c)
 ob.modifiers.new('stock','SOLIDIFY').thickness=thickness
 ob.modifiers.new('edge','BEVEL').width=thickness*.42
 return ob

def wire(points,r,c,closed=False):
 curve=b.data.curves.new('bent wire','CURVE')
 curve.dimensions='3D'
 curve.bevel_depth=r
 curve.bevel_resolution=3
 sp=curve.splines.new('POLY')
 sp.points.add(len(points)-1)
 for p,co in zip(sp.points,points):p.co=(*co,1)
 sp.use_cyclic_u=closed
 ob=b.data.objects.new('wire',curve)
 s.collection.objects.link(ob)
 ob.parent=g
 curve.materials.append(c)
 return ob

def telegram():
 # A real folded letter. Four planes meet along the keel. Place ink on the wing surfaces.
 root.rotation_euler=(-.21,-.139,.015)
 stock_blue=stock('147bb8')
 cobalt=stock('114682')
 tip=(2.334,1.889,.174)
 left=(-2.374,.468,.538)
 spine=(-1.018,-.483,.425)
 keel=(-.82,-1.761,-.774)
 ridge=(-.422,-.89,.452)
 right=(1.281,-2.205,.49)
 for x,y,c in [(left,spine,cream),(spine,keel,cobalt),(keel,ridge,stock_blue),(ridge,right,stock('d5edff'))]:
  facet([x,y,tip],c,.045)
 def ink_on(a,b,x,y):
  origin=Vector(a)
  return tuple(origin+(Vector(b)-origin)*x+(Vector(tip)-origin)*y+Vector((0,0,.014)))
 for a,v in [(left,spine),(right,ridge)]:
  def band(x,y,w,h,c):
   facet([ink_on(a,v,i,j) for i,j in [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]],c,.008)
  band(0,0,.92,.064,stock_blue)
  band(0,.071,.92,.013,cobalt)
  for j in range(10):
   t=.089+j*.083
   band(.014,t,.043,.054,stock_blue if j%2==0 else cobalt)
  # Perforated fold guide tapering towards the nose.
  for i in range(15):
   t=.11+.054*i
   band(.68*(1-t),t,.012,.031,cobalt)
  wire([a,tip],.014,azure)
 wire([spine,tip],.015,silver)
 wire([ridge,tip],.013,cream)

def firefox():
 # Vitreous blue globe held in a tilted meridian yoke, with tapered blown-glass flames.
 root.rotation_euler=(-.066,-.139,.037)
 ocean=mat('11419e',.26,.165)
 ball(0,.12,0,1.61,ocean)
 meridian=mat('73d6ff',.52,.33)
 for i in range(8):
  ring(0,.12,0,1.614,.012,meridian).rotation_euler=(0,pi*i/8,-.255)
 for i in [-3,-2,-1,0,1,2,3]:
  y=i*.392
  ring(y*sin(.255),.12+y*cos(.255),0,m.sqrt(1.615**2-y*y),.016,meridian).rotation_euler=(pi/2,0,-.255)
 ring(0,.12,0,1.77,.063,brass).rotation_euler=(0,.814,-.255)
 for sign in [-1,1]:
  disc(.465*sign,.12+1.747*sign,0,.127,.267,brass).rotation_euler=(pi/2,0,-.255)
  for depth in (1.652,1.79):
   ring(depth*sin(.255)*sign,.12+depth*cos(.255)*sign,0,.137,.028,nickel).rotation_euler=(pi/2,0,-.255)
 # Brass graduation dots follow the tilted equator on the globe.
 for i in range(24):
  a=i*pi/12
  x=1.621*cos(a)
  ball(x*cos(.255),.12-x*sin(.255),1.621*sin(a),.041 if i%3 else .063,brass)
 # Swept ribbons with a narrow spine, thick cast edge, and paler inner ridges.
 def flame(ctrl,col):
  pts=[]
  for j in range(len(ctrl)-1):
   a,v,w,d=[Vector(ctrl[max(0,min(k,len(ctrl)-1))]) for k in [j-1,j,j+1,j+2]]
   for i in range(12):
    t=i/12
    pts.append(.5*(2*v+(-a+w)*t+(2*a-5*v+4*w-d)*t*t+(-a+3*v-3*w+d)*t*t*t))
  pts.append(Vector(ctrl[-1]))
  vertices=[];faces=[]
  for i,(x,y,z,width) in enumerate(pts):
   delta=pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]
   norm=Vector((-delta.y,delta.x)).normalized()
   for u,h in [(-1,0),(-.29,.363),(.91,.076),(.99,-.143),(-.95,-.19)]:
    vertices.append((x+width*u*norm.x,y+width*u*norm.y,z+h*width))
   if i:
    for p in range(5):
     previous=5*(i-1)
     faces.append([previous+p,previous+(p+1)%5,previous+5+(p+1)%5,previous+5+p])
  mesh=b.data.meshes.new('flame')
  mesh.from_pydata(vertices,[],faces)
  o=b.data.objects.new('flame',mesh);s.collection.objects.link(o);o.parent=g
  for c in col:mesh.materials.append(c)
  for j,f in enumerate(mesh.polygons):f.material_index=min(j%5,len(col)-1)
 amber=mat('ff8b05',.22,.247,.082)
 vermilion=mat('ef3104',.17,.294)
 fire=mat('ffce46',.18,.25,.139)
 bronze=mat('b2280a',.72,.376)
 flame([(-.53,-1.536,.41,.038),(-1.804,-.897,.692,.324),(-2,.207,.362,.268),(-1.579,1.096,.37,.152),(-1.596,1.913,.18,.008)],[amber,vermilion,bronze])
 flame([(-1.7,-.058,1,.014),(-1.191,-1.323,1.327,.443),(-.042,-1.74,1.177,.518),(1.359,-1.33,.919,.491),(1.964,-.142,.326,.313),(1.722,1.131,.239,.25),(1.953,1.975,.139,.009)],[vermilion,amber,bronze])
 flame([(-1.48,-.95,1.045,.01),(-.512,-1.66,1.591,.226),(.661,-1.43,1.425,.338),(1.362,-.64,1.22,.339),(1.304,.273,1.301,.199),(.877,1.194,1.121,.007)],[amber,fire,copper])
 flame([(-.692,-1.553,1.737,.005),(.379,-1.057,1.809,.229),(.791,-.338,1.691,.15),(.724,.37,1.671,.006)],[fire,amber,copper])

def thunderbird():
 root.rotation_euler=(-.151,-.31,.098)
 for i in range(3):
  box(-.103*i,.269*i-.255,-.367*i,3.82,2.553,.13,cream if i!=1 else azure,.029,.084*i)
 box(0,-.251,.084,4.059,2.686,.172,blue)
 a,bottom,c,d=(-2,1.07,.19),(-2,-1.561,.19),(2,-1.561,.19),(2,1.07,.19)
 facet([a,bottom,(.21,-.27,.319)],azure)
 facet([d,c,(-.21,-.27,.319)],azure)
 facet([bottom,c,(0,.269,.337)],mat('2675d0'))
 facet([a,d,(0,-.808,.588)],cream)
 wire([a,(0,-.817,.583),d],.04,nickel)
 # Folded pocket seams and a matching airmail border on the bottom hem.
 for sign in (-1,1):
  wire([(1.981*sign,-1.49,.21),(.625*sign,-.284,.382)],.018,silver)
 for i in range(17):
  box(-1.873+i*.234,.962,.241,.139,.149,.028,ruby if i%2 else blue,.004,-.344)
  box(-1.873+i*.234,-1.447,.247,.137,.133,.024,ruby if i%2 else cream,.004,-.344)
 disc(.026,-.554,.694,.679,.147,navy)
 ring(.026,-.554,.774,.556,.016,brass)
 for j in range(16):
  a=j*pi/8
  disc(.026+.591*cos(a),-.554+.591*sin(a),.78,.019,.016,cream,.003)
 ring(.026,-.554,.771,.642,.054,silver)
 slab([(.103,-.061),(-.337,-.621),(-.039,-.621),(-.177,-1.054),(.339,-.456),(.072,-.456)],.089,honey).location.z=.824

def onion():
 root.rotation_euler=(-.131,-.44,.105)
 # Turned onion section with alternating ceramic layers and a green shoot.
 outline=[(0,1.752),(.23,1.354),(.456,1.09),(1.19,.686),(1.607,.283),(1.79,-.105),(1.866,-.593),(1.757,-1.107),(1.502,-1.491),(1.092,-1.812),(.406,-2.006),(0,-2.044)]
 for i in range(12):
  r=1-.078*i
  pts=[(x*r,-.415+(y+.415)*r) for x,y in outline]+[(-x*r,-.415+(y+.415)*r) for x,y in outline[-2:0:-1]]
  slab(pts,.21 if i else .765,[deep,stock('dec6ff'),mat('77268e'),cream][i%4],.065).location.z=.074*i if i else -.278
 for j in range(3):
  slab([(-.186,1.336),(.162,1.321),((j-1)*.74,2.28-.142*(j%2))],.162,emerald if j!=1 else mat('61a737'),.022)
 for x in [-.42,-.15,.15,.42]:
  wire([(x,-1.88,0),(x*1.29,-2.09,0),(x*.86,-2.219,.02)],.038,brass)

def artbench(k):
 if k=='gimp':
  # Oiled pearwood painter's palette with a thumb hole, smears and a sable brush.
  global g
  root.rotation_euler=(-.33,-.24,.171)
  pts=[(2.203*cos(i*pi/42),1.957*sin(i*pi/42)) for i in range(84)]
  plate=slab(pts,.28,grain('af6539',(2,69,3),0,.52),.076)
  hole=disc(.934,-.706,0,.448,.778,ink,0)
  mod=plate.modifiers.new('Thumb','BOOLEAN');mod.object=hole;mod.operation='DIFFERENCE'
  hole.hide_render=True;hole.display_type='WIRE'
  for i,c in enumerate([white,azure,deep,ruby,orange,honey,emerald]):
   a=.214+i*.601
   x,y=1.687*cos(a),1.457*sin(a)
   ball(x,y,.172,.322,c).scale=(.957,.93,.443)
   for j in range(4):ball(x-j*.079,y+.074*j,.209,.192-j*.031,c).scale.z=.629
  paintbrush(.537,.023,-.903)
 elif k=='org.inkscape.Inkscape':
  root.rotation_euler=(-.169,-.18,-.091)
  slab([(-2.19,-1.495),(-.538,1.196),(.013,.818),(.675,1.86),(2.133,-1.495)],.489,graphite,.065)
  facet([(-2.163,-1.454,.262),(-.53,1.203,.275),(-.389,-1.454,.918)],silver)
  facet([(-.389,-1.454,.918),(-.53,1.203,.275),(.017,.769,.266)],steel)
  facet([(-.395,-1.457,.911),(.667,1.86,.273),(1.26,-1.451,.626)],black)
  facet([(.667,1.86,.273),(1.26,-1.451,.626),(2.123,-1.453,.294)],nickel)
  for x,y,r in [(-.129,-1.636,.843),(-1.312,-1.848,.237),(1.164,-1.874,.304)]:ball(x,y,.603,r,glass).scale=(1.248,.524,.17)
  # Fountain pen nib
  g=group(root,(.47,-.185,1.194),(0,0,-.44))
  slab([(-.423,1.097),(.423,1.097),(.634,.114),(0,-1.532),(-.634,.114)],.166,brass,.041)
  line(0,-1.379,0,.201,.097,.047,ink)
  disc(0,.209,.099,.162,.034,ink)
  box(0,1.32,0,.981,.583,.382,black,.072)
  for y in [1.054,1.188,1.593]:box(0,y,.18,.992,.072,.072,silver)
 elif k=='freecad_freecad':
  # Vernier caliper laid over a drilled gear and ruled plan.
  root.rotation_euler=(-.248,-.363,.127)
  box(0,0,0,3.692,3.673,.129,navy)
  for j in range(15):
   for a in [0,pi/2]:
    u=(j-7)*.234
    box(u*cos(a),u*sin(a),.073,.014,3.51,.009,azure,.001,a)
  gear(.423,.14,.269,1.434,silver)
  g=group(root,(.179,-.155,.846),(0,0,-.814))
  box(0,0,0,4.885,.438,.186,nickel)
  for j in range(38):box(-1.821+j*.109,.094,.1,.023,.219 if j%5==0 else .124,.023,ink)
  for x,sign in [(-2.115,1),(.333,-1)]:
   slab([(x-.21*sign,.198),(x+.213*sign,.198),(x+.213*sign,-1.323),(x-.179*sign,-.849)],.3,ruby,.026).location.z=.129
   screw(x,-.111,.284)
  box(.721,0,.295,1.227,.813,.376,ruby)
  box(.721,0,.499,1.003,.508,.079,black)
  text(.721,0,.551,'24.60',.339,green,'SansMono')
 elif k=='vim':
  root.rotation_euler=(-.231,-.32,.149)
  box(0,0,0,3.382,4.173,.422,emerald,.071)
  box(.128,-.026,.209,3.071,3.923,.242,buff)
  box(0,0,.382,3.396,4.115,.125,surface(stock('126545'),'linen'))
  box(-1.456,0,.124,.474,4.169,.782,graphite,.104)
  for i in range(6):box(-1.463,-1.673+i*.666,.519,.455,.059,.035,brass)
  text(.191,.671,.463,':wq',1.287,cream,'SansMono-Bold')
  text(.202,-.466,.464,'VIM',.553,brass,'Serif-Bold')
  box(.238,-1.16,.475,2.196,.078,.024,brass)
  paintbrush(1.38,-.191,-.356)
 elif k=='pulsar':
  root.rotation_euler=(-.187,-.119,-.403)
  ball(0,0,0,.67,mat('a970f1',.35,.21,.29))
  for i in range(3):
   a=pi*i/3
   ring(0,0,0,2.114,.087,[nickel,brass,lilac][i]).rotation_euler=(1.165,0,a)
   ball(2.114*cos(a),2.114*sin(a),0,.227,[gold,white,violet][i])
   ball(-2.114*cos(a),-2.114*sin(a),0,.134,nickel)
  wire([(0,-2.187,0),(0,2.187,0)],.041,ice)
 elif k in ['discord_discord','audacity']:
  voice=k=='discord_discord'
  root.rotation_euler=(-.202,-.192,-.036)
  c=mat('574dc7') if voice else blue
  for r,th,col in [(1.872,.157,steel),(1.796,.119,nickel),(1.911,.122,c)]:
   wire([(r*cos(a*pi/56),r*sin(a*pi/56),0) for a in range(57)],th,col)
  wire([(1.664*cos(a*pi/56),1.664*sin(a*pi/56),0) for a in range(13,44)],.179,black)
  for sign in [-1,1]:
   box(1.884*sign,-.159,0,.281,.927,.422,c,.072)
   screw(1.878*sign,.063,.228)
   for x,r,col in [(1.879,.417,c),(1.497,.397,graphite),(1.295,.27,black)]:
    ball(x*sign,-.831,.07,r,col).scale=(1,.868/r,.684/r)
   box(1.631*sign,-.822,.711,.184,1.059,.1,nickel,.061)
  if voice:
   wire([(1.85,-.842,.672),(1.856,-1.486,.809),(1.316,-1.922,.97),(.268,-1.922,1.194)],.076,silver)
   ball(.151,-1.922,1.192,.267,graphite).scale.x=1.796
   slab([(-1.056,.676),(.952,.676),(1.02,-.469),(-.133,-.469),(-.641,-.951),(-.641,-.469),(-1.056,-.469)],.281,c,.082).location.z=.353
   for x in [-.565,0,.565]:disc(x,.111,.518,.153,.091,cream)
  else:
   for i,h in enumerate([.36,.68,1.192,.743,1.696,1.156,.534,1.249,2.155,.794,1.364,.848,.521,.347,.199]):
    box((i-7)*.138,-.294,.333,.114,h,.172,orange if h>1.199 else honey,.013)
 elif k=='transmission-qt':
  root.rotation_euler=(-.25,-.31,.124)
  box(0,-1.146,0,4.046,1.678,1.419,nickel,.124)
  box(0,-1.166,.688,3.891,1.442,.223,graphite)
  for i in range(3):
   box(-.244,-.743-.417*i,.827,2.972,.299,.149,black)
   disc(1.546,-.743-.417*i,.841,.102,.091,green)
   box(-.259,-.74-.417*i,.913,2.56,.109,.047,steel)
   for j in range(4):box(-1.411+j*.122,-.74-.417*i,.945,.062,.084,.018,black)
  for d in [-1,1]:
   for z in [-.427,.427]:box(1.483*d,-2.034,z,.386,.156,.349,black)
  slab([(-1.369,.641),(0,-.713),(1.369,.641),(.499,.641),(.499,2.109),(-.499,2.109),(-.499,.641)],.331,ruby,.053).location.z=.984
  for y in [1.354,1.613,1.872]:box(0,y,1.157,.656,.054,.023,silver)
 elif k=='sparrowwallet-Sparrow':
  root.rotation_euler=(-.27,-.259,.151)
  leather=surface(stock('553326'),'linen')
  box(0,-.28,0,4.182,2.978,.665,leather,.129)
  for i in range(2):box(.343*i,.859+i*.187,-.109,2.906,1.828,.066,[emerald,cream][i],.036,.088+i*.091)
  box(0,-.425,.388,4.148,2.519,.147,leather,.102)
  for i in range(23):
   for y in [-1.53,.687]:box(-1.826+i*.167,y,.481,.088,.025,.027,buff)
  ring(.383,.893,.638,.677,.171,brass)
  box(.383,-.354,.741,1.884,1.57,.434,nickel,.092)
  disc(.383,-.232,.972,.222,.058,black)
  box(.383,-.546,.972,.178,.477,.04,black)
  for x in [-.373,1.139]:screw(x,-.966,.973)

def mechanics(k):
 if k=='steam':
  root.rotation_euler=(-.223,-.281,.034)
  # Steam engine with a cast flywheel, connecting rod and pressure cylinder.
  x,y=.767,.561
  for r,w,c in [(1.381,.13,steel),(1.294,.093,nickel),(1.159,.076,navy)]:
   ring(x,y,0,r,w,c)
  for i in range(8):
   a=i*pi/4
   line(x,y,x+1.297*sin(a),y+1.297*cos(a),0,.173,navy)
   screw(x+1.298*sin(a),y+1.298*cos(a),.118)
  for r,z,col in [(.569,.049,graphite),(.491,.206,silver),(.337,.324,brass)]:
   disc(x,y,z,r,.257,col)
  line(-1.726,-1.713,-.916,-.91,.228,.713,navy)
  for t in [-1.997,-1.627,-1.271,-.931]:
   box(t,t,.27,1.156,.146,.826,nickel,.042,-pi/4)
  line(-.926,-.923,x,y,.426,.393,silver)
  line(-.874,-.863,x,y,.641,.111,graphite)
  for a,d in [(x,y),(-.822,-.813)]:
   disc(a,d,.632,.411,.232,nickel)
   disc(a,d,.756,.261,.101,steel)
   screw(a,d,.822)
 elif k=='google-chrome':
  # Gimballed compass. Individually machined enamel sectors with engraved bearings.
  root.rotation_euler=(-.37,-.193,-.112)
  disc(0,-.143,-.297,2.114,.699,graphite,.124)
  disc(0,-.143,.037,2.081,.157,silver)
  disc(0,-.143,.097,1.974,.173,navy)
  for i,col in enumerate([ruby,emerald,honey]):
   pts=[(r*cos(.411+i*2*pi/3+j*pi/90),r*sin(.411+i*2*pi/3+j*pi/90)-.143) for r,ran in [(1.964,range(60)),(1.392,range(59,-1,-1))] for j in ran]
   slab(pts,.175,col,.024).location.z=.232
  for j in range(48):
   a=j*pi/24
   box(1.829*sin(a),1.829*cos(a)-.143,.338,.024,.211 if j%3==0 else .107,.027,cream,.004,-a)
  for j,t in enumerate('NESW'):
   a=j*pi/2
   text(1.139*sin(a),1.139*cos(a)-.143,.223,t,.431,silver)
  ring(0,-.143,.299,1.37,.047,nickel)
  for f,c in [(1,red),(-1,silver)]:
   tip=(.752*f,1.393*f-.143,.524)
   for side,col in [(1,c),(-1,brass if f>0 else steel)]:
    facet([tip,(0,-.143,.708),(.413*side,-.264*side-.143,.404)],col,.081)
  disc(0,-.143,.657,.28,.19,silver)
  ball(0,-.143,.783,.209,blue).scale.z=.573
  ring(0,2.076,-.233,.321,.073,brass)
 elif k=='chromium_chromium':
  # Pocket sextant with blue filter and vernier.
  root.rotation_euler=(-.23,-.233,.163)
  for x in [-1.949,1.949]:line(0,1.875,x,-1.184,0,.294,nickel)
  for x in [-1.091,1.091]:line(0,-1.553,x,.068,0,.182,steel)
  arc=lambda r,t:(r*sin(t),1.875-r*cos(t))
  pts=[arc(r,j*.014) for r,ran in [(3.941,range(-43,44)),(3.412,range(43,-44,-1))] for j in ran]
  slab(pts,.282,azure,.053)
  for i in range(-22,23):
   x,y=arc(3.701,i*.026)
   box(x,y,.163,.026,.327 if i%5==0 else .149,.023,silver,.004,i*.026)
  line(0,1.875,.821,-1.941,.274,.331,brass)
  disc(0,1.872,.313,.481,.288,nickel)
  disc(0,1.872,.469,.32,.096,blue)
  screw(0,1.872,.531)
  box(.81,-1.704,.482,.891,.431,.293,graphite,.031,.214)
  line(-1.549,-.652,.188,.328,.614,.609,navy)
  for x in [-1.507,-.947,.095]:
   disc(x,.565*x+.226,.633,.447,.192,silver).rotation_euler.y=-.789
  disc(-1.653,-.609,.784,.403,.183,mat('084298',.119,.161)).rotation_euler.y=-.789
 elif k=='slack':
  root.rotation_euler=(-.192,-.245,-.181)
  # Four stacked thread markers, each with a recessed type line.
  for i,c in enumerate([mat('27b4d1'),mat('29a977'),mat('edaf29'),mat('d51452')]):
   dx=(-1 if i%2==0 else 1)*.394
   y=1.62-i*.997
   sign=1 if i%2==0 else -1
   profile=[(-1.652,.469),(1.653,.469),(1.653,-.422),(-.746,-.422),(-1.255,-.879),(-1.255,-.422),(-1.652,-.422)]
   slab([(dx+x*sign,y+h) for x,h in profile],.254,c,.062).location.z=.051*i
   for j in range(3):disc(dx+(-1.15+.353*j)*sign,y,.175+i*.051,.109,.051,cream)
   for j in [0,1]:box(dx+.573*sign,y+.125-.192*j,.214+i*.051,1.562-j*.477,.068,.039,cream,.021)

def camera():
 root.rotation_euler=(-.205,-.216,.125)
 box(0,-.054,0,4.206,3.395,1.134,graphite,.191)
 box(0,.989,.021,4.224,1.038,1.21,nickel,.107)
 box(-1.261,1.699,.116,.801,.307,.677,brass,.068)
 box(1.307,1.048,.653,1.018,.506,.137,glass,.081)
 for i in range(5):box(-1.712+i*.147,.98,.635,.127,.991,.053,[ruby,orange,honey,emerald,blue][i])
 for r,z,c in [(1.336,.612,steel),(1.24,.767,black),(1.103,.97,nickel),(.92,1.026,graphite)]:
  disc(.196,-.265,z,r,.235,c)
 ball(.196,-.265,1.118,.814,mat('171135',.16,.121)).scale.z=.25
 for r in [.79,.871]:ring(.196,-.265,1.172,r,.026,brass)
 disc(-1.603,-1.152,.614,.153,.112,red)

def parcel(update):
 root.rotation_euler=(-.368,-.454,.023)
 box(0,-.244,0,3.351,2.981,2.229,stock('bb8754'),.065)
 box(0,.96,0,3.388,.733,2.298,stock('dba568'),.035)
 box(0,-.195,0,.684,3.063,2.337,grain('aa692e',(5,66,2),0,.57),.029)
 box(-.734,-.694,1.161,1.369,1.042,.063,cream)
 for i in range(12):box(-1.282+i*.097,-.964,1.202,.016*(1+i%4),.323,.021,ink)
 text(-.733,-.439,1.212,'PKG',.352,ink)
 if update:
  slab([(-.529,.449),(.738,1.834),(2.043,.449),(1.257,.449),(1.257,-1.477),(.236,-1.477),(.236,.449)],.297,emerald,.054).location.z=1.356
 else:
  gear(.919,-.451,1.37,1.122,nickel)

def type_tray():
 root.rotation_euler=(-.341,-.196,.188)
 box(0,0,0,3.796,3.796,.478,walnut,.079)
 box(0,0,.215,3.569,3.569,.197,graphite)
 for j,t in enumerate('♥★♫☀'):
  x,y=j%2*1.714-.858,.858-j//2*1.714
  box(x,y,.453,1.618,1.618,.419,cream,.106)
  text(x,y,.675,t,1.532,[ruby,brass,deep,orange][j],'Sans')

def type_tool(k):
 global g
 root.rotation_euler=(-.263,-.23,.128)
 if k=='fontforge':
  # A metal type punch and an adjustable drafting curve with Bézier handles.
  box(0,0,0,3.777,3.804,.482,graphite,.089)
  box(0,0,.231,3.548,3.546,.129,steel,.053)
  text(-.273,-.214,.354,'F',3.74,nickel,'Serif-Bold').data.extrude=.125
  pts=[]
  for i in range(47):
   t=i/46
   pts.append((2.986*t-1.319,-.815+3.165*sin(t*pi*.5)**3-.743*t,.641))
  wire(pts,.05,honey)
  for x,y in [(-1.319,-.815),(1.666,1.608)]:
   box(x,y,.672,.234,.229,.144,brass)
  for x in [-1.622,1.622]:
   for y in [-1.597,1.597]:screw(x,y,.364)
 elif k=='chars':
  for i,t in enumerate(['Ω','æ','¶']):
   g=group(root,((i-1)*1.12,.358 if i==1 else -.338,i*.319),(0,0,.26*(1-i)))
   box(0,0,0,1.863,2.761,.497,graphite,.105)
   box(0,0,.249,1.744,2.624,.119,[brass,silver,copper][i],.059)
   text(0,.059,.321,t,1.65,ink,'Serif-Bold').data.extrude=.093
   box(0,-.957,.322,1.386,.054,.071,graphite)
 elif k=='help':
  # Open handbook with a brass question mark projecting above the gutter.
  for sign in [-1,1]:
   g=group(root,(0,-.289,0),(0,.236*sign,0))
   box(1.057*sign,0,0,2.114,3.206,.224,navy)
   box(1.019*sign,0,.231,2.028,2.998,.237,buff)
   printed_page(1.022*sign,0,.359,1.941,2.898)
  g=root
  text(.169,.417,.851,'?',4.46,brass,'Serif-Bold').data.extrude=.181

def handset(k):
 # Tiny terminal UI on a physical phone, with the tool's action in front.
 global g
 if k=='igdm':return camera()
 root.rotation_euler=(-.198,-.338,.077)
 if k.startswith('java'): root.location.x=-.398
 box(0,0,0,2.59,4.328,.487,nickel,.129)
 box(0,0,.209,2.495,4.249,.114,black,.074)
 box(0,0,.273,2.315,3.653,.028,antireflective('132337'))
 box(0,1.995,.276,.744,.079,.031,steel)
 for i in range(8):disc(-.301+i*.086,1.996,.298,.023,.014,ink)
 for y in [.864,.227]:box(1.309,y,0,.07,.477,.166,graphite)
 for y in [-1.733,1.644]:box(1.291,y,0,.032,.047,.397,black)
 disc(-.637,2,.279,.079,.038,navy)
 box(0,-1.962,.282,.643,.054,.034,cream)
 for i in range(4):box(-1+i*.071,1.608+.023*i,.299,.054,.067+i*.039,.011,cream)
 box(.854,1.649,.303,.293,.106,.022,green)
 if k=='virtual':
  text(0,1.199,.321,'VoIP',.356,ice)
  for j,t in enumerate('123456789*0#'):
   x,y=(j%3-1)*.612,.687-j//3*.477
   box(x,y,.314,.527,.411,.031,graphite)
   text(x,y,.341,t,.379)
  box(0,-1.391,.323,1.705,.468,.064,emerald)
  text(0,-1.391,.362,'CALL',.299)
 elif k=='waydroid':
  for j in range(12):
   x,y=(j%3-1)*.689,1.039-j//3*.733
   box(x,y,.349,.534,.528,.121,[azure,emerald,honey,red,lilac][j%5],.067)
   if j%3==0:ring(x,y,.417,.138,.031,cream)
   elif j%3==1:
    for t in range(3):box(x,y+.089-t*.089,.421,.25-.044*t,.038,.021,cream)
   else:
    for t in range(3):box(x-.094+t*.093,y-.051+t*.041,.422,.052,.126+t*.08,.026,cream)
  text(0,-1.491,.322,'Waydroid',.324)
 else:
  text(0,1.177,.313,'Java ME',.453,cream)
  for j in range(7):
   n=.563+(j*7%4)*.391
   box(-.905+n/2,.706-j*.253,.314,n,.087,.031,[ice,green,cream][j%3])
  if k=='java-editor':paintbrush(1.109,-.366,-.419)
  elif k=='java-update':
   slab([(-.063,.226),(1.199,1.307),(2.461,.226),(1.668,.226),(1.668,-1.726),(.733,-1.726),(.733,.226)],.198,emerald).location.z=.625
  elif k=='java-remove':
   for a in [-pi/4,pi/4]:box(1.286,-.845,.683,2.524,.565,.327,ruby,.079,a)
  elif k=='java-select':
   slab([(.311,.746),(.293,-1.666),(.999,-1.173),(1.548,-1.998),(1.94,-1.726),(1.4,-.927),(2.251,-.853)],.259,silver).location.z=.773
  elif k=='java-emu':gear(1.385,-.739,.706,1.168,brass)
