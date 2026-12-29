def timepiece(x,y,z,sc):
 sub(x,y,z,0,sc)
 disc(0,0,0,1.859,.321,graphite)
 disc(0,0,.164,1.724,.117,cream)
 ring(0,0,.227,1.709,.143,brass)
 for j in range(12):
  a=pi*j/6
  box(1.405*sin(a),1.405*cos(a),.244,.096,.273,.064,ink,.019,-a)
 line(0,0,-.732,.537,.314,.166,ink)
 line(0,0,.291,1.19,.352,.122,ruby)
 pin(0,0,.453)
 pop()
def cutbar(x,y,z,length,ang,col=silver):
 box(x,y,z,length,.367,.257,col,.042,ang)
def swipe(x,y,z,sc,col=emerald):
 sub(x,y,z,0,sc)
 plate([(-2.087,-.256),(-1.55,.332),(-.661,-.493),(1.552,1.812),(2.128,1.204),(-.632,-1.674)],0,.472,col,.058)
 pop()
def soundhorn(level):
 plate([(-2.217,-.684),(-1.304,-.684),(-.28,-1.686),(-.28,1.686),(-1.304,.684),(-2.217,.684)],.08,.649,nickel,.064)
 box(-1.773,0,.421,.681,1.111,.17,graphite)
 for i in range(6):box(-1.773,-.377+i*.151,.51,.493,.061,.038,black,.006)
 box(-.381,0,.415,.117,2.972,.081,steel)
 for y in [-.518,.518]:pin(-1.111,y,.412)
 if level:
  for j in range(level):arc(-.473,0,.19,1.014+.711*j,-.829,.829,.143,[cream,silver,ice][j])
 else:
  for a in [-.784,.784]:box(1.101,0,.288,2.273,.396,.274,ruby,.071,a)
def lock(x,y,z,sz):
 sub(x,y,z,0,sz)
 ring(0,.483,0,.886,.191,silver)
 box(0,-.632,.041,2.916,2.149,.677,brass,.108)
 for d in [-1,1]:
  for q in [-1,1]:pin(d*1.212,-.632+q*.811,.393)
 ring(0,-.417,.408,.369,.046,steel)
 disc(0,-.417,.408,.293,.087,ink)
 box(0,-.829,.421,.261,.632,.039,black)
 pop()

@register('recent favorites photos music movies remote openfolder trashfull newer newfolder archive dock tabs split check clear undo redo reload eject lock suspend bell quiet volume1 volume2 volume3 muted mic micmute')
def action(k):
 s.render.resolution_x=s.render.resolution_y=288
 s.cycles.samples=18
 root.rotation_euler=(-.138,-.178,.049)
 if k in ['recent','favorites','photos','music','movies','remote','newfolder','openfolder']:
  root.rotation_euler=(.156,-.206,.051)
  cabinet({'recent':navy,'favorites':ruby,'photos':teal,'music':indigo,'movies':graphite,'remote':blue,'openfolder':indigo,'newfolder':emerald}[k])
  if k=='recent':timepiece(.609,-.566,1.258,.746)
  elif k=='favorites':star(.214,-.241,1.369,1.679)
  elif k=='photos':
   sub(.273,-.353,1.285,-.19)
   box(0,0,0,2.694,2.183,.112,cream)
   print_photo(0,.103,.067,2.456,1.734,photograph('Northan_lights_by_mizuno.webp'))
  elif k=='music':
   # Jewel sleeve detail with a separate hub and moulded disc.
   sub(.438,-.266,1.349)
   annulus(.188,1.229,0,nickel.copy(),True)
   ring(0,0,.062,.269,.044,brass)
   ring(0,0,.062,1.198,.032,silver)
  elif k=='movies':
   sub(.151,-.478,1.247,-.133,.891);film(0,0,0,0)
  elif k=='remote':
   for j in range(3):arc(.062,-1.114,1.287,.751+.499*j,.693,2.449,.104,ice)
   disc(0,-1.119,1.347,.216,.199,silver)
  elif k=='newfolder':
   for a in [0,pi/2]:box(.678,-.487,1.273,2.502,.629,.374,silver,.053,a)
  else:sheet(.225,.429,1.34,2.312,3.133,-.163)
 elif k=='trashfull':bin_mesh(True)
 elif k=='newer':
  sheet(0,0,0,3.088,3.963)
  for a in [0,pi/2]:box(.816,-.891,.194,2.498,.644,.327,emerald,.053,a)
 elif k=='archive':
  box(0,0,0,3.231,4.061,.663,walnut,.116)
  box(0,0,.34,.729,4.018,.161,black)
  for j in range(13):box(.101*(1 if j%2 else -1),1.852-j*.241,.477,.431,.167,.134,brass)
  box(0,-.978,.643,.911,.776,.327,nickel)
  ring(0,-1.472,.871,.399,.127,silver)
 elif k=='dock':
  root.rotation_euler=(.414,-.264,-.066);root.scale=(.924,)*3
  for i in range(3):
   x=(i-1)*1.292
   box(x,-.279,.168,1.134,1.123,.23,[indigo,nickel,ruby][i])
   pin(x,-.291,.326)
   disc(x,-1.153,.232,.089,.074,ice)
  box(0,-1.302,0,4.463,.224,2.362,graphite)
  box(0,-1.282,1.204,4.508,.182,.113,silver)
  signal_frame(0,.667,-1.07,4.168,2.599,nickel)
  print_photo(0,.668,-.616,3.72,2.129,photograph('Northan_lights_by_mizuno.webp'))
 elif k in ['tabs','split']:
  box(0,0,0,4.123,3.392,.261,nickel)
  for i in range(2):
   x=1.006*(2*i-1)
   box(x,-.16,.184,1.864,2.681,.159,navy if i else indigo)
   for j in range(4):box(x,.66-j*.498,.293,1.413,.183,.062,cream)
  if k=='tabs':
   box(-1,1.692,0,1.893,.716,.266,nickel)
   for a in [0,pi/2]:box(1.116,-.567,.443,2.08,.528,.286,emerald,.052,a)
  else:box(0,0,.381,.267,3.377,.231,brass)
 elif k=='check':swipe(0,0,0,1)
 elif k=='clear':
  plate([(-2.218,0),(-.915,1.448),(2.144,1.448),(2.144,-1.448),(-.915,-1.448)],0,.421,nickel)
  for a in [-.782,.782]:cutbar(.486,0,.339,2.379,a,graphite)
 elif k in ['undo','redo']:
  sub()
  if k=='redo':g.scale.x=-1
  arc(.403,-.201,0,1.394,-1.221,pi*.51,.326,nickel)
  box(-.051,1.191,0,1.046,.647,.531,nickel)
  plate([(-.467,2.201),(-2.219,1.157),(-.467,.094)],0,.493,brass)
 elif k=='reload':
  for i,c in enumerate([mint,silver]):
   sub(a=i*pi)
   arc(0,0,0,1.651,.328,2.749,.281,c)
   plate([(-2.258,1.059),(-1.671,-.128),(-.726,.969)],.113,.489,c)
   pop()
 elif k=='eject':
  plate([(-2.098,-.497),(0,1.948),(2.098,-.497)],0,.541,nickel)
  box(0,-1.388,0,4.081,.782,.549,silver)
 elif k=='lock':lock(0,0,0,1.19)
 elif k=='suspend':
  pts=[(1.93*cos(i*pi/36),1.93*sin(i*pi/36)) for i in range(12,61)]
  pts+=[(1.129+1.677*cos(i*pi/36),1.677*sin(i*pi/36)) for i in range(53,18,-1)]
  plate(pts,0,.377,brass)
  star(1.016,.593,.184,.699,silver)
 elif k in ['bell','quiet']:
  for a,d,l,r in [(-1.116,-.768,1.744,1.261),(-.768,.717,1.261,1.021),(.717,1.264,1.021,.527)]:
   b.ops.mesh.primitive_cone_add(vertices=64,radius1=l,radius2=r,depth=d-a,location=(0,(a+d)/2,0))
   finish(brass,.061).rotation_euler.x=-pi/2
  ring(0,1.51,0,.346,.131,brass)
  ball(0,-1.328,0,.421,steel)
  ring(0,-1.095,0,1.661,.114,nickel).rotation_euler.x=pi/2
  if k=='quiet':cutbar(0,0,1.681,4.81,.812,ruby)
 elif k.startswith('volume') or k=='muted':soundhorn(0 if k=='muted' else int(k[-1]))
 elif k in ['mic','micmute']:
  instrument('praat')
  if k=='micmute':cutbar(.479,0,1.381,4.313,-.858,ruby)
@register('copy cut save plus minus gearbox down restore refreshfolder favorite zoomin zoomout pause play stop prevtrack nexttrack game science colorwheel tablet sourcefile generic photosheet refreshpower tag')
def actions_extra(k):
 s.render.resolution_x=s.render.resolution_y=288
 s.cycles.samples=16
 root.rotation_euler=(-.122,-.133,.042)
 if k=='copy':
  for i in [-1,1]:
   sub(.419*i,.217*i,.261*i,-i*.121)
   box(0,0,0,2.853,3.316,.117,navy)
   sheet(0,0,.089,2.726,3.148)
   pop()
 elif k=='cut':
  for i in [-1,1]:
   ring(i*.887,-1.279,.21*i,.679,.228,ruby if i==1 else indigo)
   plate([(.604*i,-.821),(.174*i,-.066),(-1.456*i,2.125),(-1.551*i,1.372),(.291*i,-.871)],.196*i,.202,nickel)
  pin(0,.077,.38,brass)
 elif k=='save':
  # Solid-state SD card, write contact fingers and recessed label.
  plate([(-1.611,-2.121),(-1.611,2.121),(.792,2.121),(1.601,1.291),(1.601,-2.121)],0,.378,navy,.065)
  for i in range(8):box(-1.329+i*.312,1.581,.236,.231,.767,.088,brass)
  box(0,-.444,.238,2.822,2.826,.09,cream)
  box(0,.603,.309,2.8,.636,.069,ruby)
  stamp(0,.617,.355,'SDXC',.521,cream)
  stamp(0,-.961,.309,'64 GB',.514)
  dart(0,-.193,.369,pi/2,.312,emerald)
 elif k in ['plus','minus','zoomin','zoomout']:
  if k.startswith('zoom'):locator(0,0,0);sub(-.614,.566,.189,0,.578)
  for a in ([0,pi/2] if k in ['plus','zoomin'] else [0]):
   box(0,0,0,3.509,.72,.518,emerald if k in ['plus','zoomin'] else ruby,.073,a)
 elif k=='gearbox':gear(0,0,0,2.184,nickel)
 elif k=='down':dart(0,0,0,pi/2,.992,aluminium)
 elif k=='restore':
  for i in [-1,1]:
   sub(-i*.494,-i*.454,.28*i,0,.813)
   box(0,0,0,3.79,3.76,.349,graphite)
   navigation('maximize')
   pop()
 elif k=='refreshfolder':
  cabinet(teal)
  sub(0,-.231,1.23,0,.731)
  action('reload')
 elif k=='favorite':
  star(0,0,0,2.356,brass);star(0,0,.122,1.959,honey)
 elif k in ['pause','play','stop','prevtrack','nexttrack']:
  if k=='pause':
   for x in [-.914,.914]:box(x,0,0,1.173,3.862,.538,nickel,.072)
  elif k=='stop':box(0,0,0,3.685,3.681,.517,ruby,.092)
  else:
   if k=='prevtrack':root.rotation_euler.z=pi
   plate([(-1.691,-1.922),(-1.691,1.922),(1.494 if k!='play' else 2.117,0)],0,.504,silver,.093)
   if k!='play':box(1.817,0,0,.581,3.963,.513,steel)
 elif k=='game':
  plate([(-2.229,-1.203),(-1.923,.724),(-1.278,1.344),(1.278,1.344),(1.923,.724),(2.229,-1.203),(1.627,-1.551),(.761,-.537),(-.761,-.537),(-1.627,-1.551)],0,.866,graphite,.156)
  for a in [0,pi/2]:box(-1.204,.306,.576,1.108,.358,.302,black,.038,a)
  for i,col in enumerate([ruby,honey,azure,emerald]):disc(1.191+.393*cos(i*pi/2),.33+.393*sin(i*pi/2),.573,.174,.271,col)
  for x in [-.553,.553]:disc(x,-.392,.56,.289,.368,steel)
 elif k=='science':
  # Armillary instrument with an angled brass sight.
  for i in range(4):ring(0,.346,0,1.62,.092,[brass,nickel,copper,azure][i]).rotation_euler=(.391*i,.351*i,-.421*i)
  ball(0,.346,0,.562,blue)
  line(-.508,-1.621,.727,2.007,0,.173,brass)
  box(0,-1.794,0,2.919,.336,1.821,oak)
 elif k=='colorwheel':
  for i,col in enumerate([ruby,orange,honey,emerald,teal,cyan,blue,indigo]):
   ang=i*pi/4
   points=[(r*cos(ang+t*.0314),r*sin(ang+t*.0314)) for r,seq in [(2.079,range(25)),(.76,range(24,-1,-1))] for t in seq]
   plate(points,0,.384,col,.036)
  disc(0,0,0,.732,.499,nickel)
 elif k=='tablet':
  box(0,0,0,3.486,4.196,.389,graphite)
  print_photo(0,0,.212,3.096,3.772,photograph('Northan_lights_by_mizuno.webp'))
  pencil(1.018,.042,.414,-.356,steel)
 elif k in ['generic','sourcefile','photosheet']:
  plate([(-1.672,2.072),(.612,2.072),(1.682,1.014),(1.682,-2.063),(-1.672,-2.063)],0,.133,cream,.031)
  plate([(.61,2.04),(.61,1.013),(1.671,1.013)],.123,.104,buff)
  if k=='sourcefile':
   stamp(0,.124,.093,'{ }',1.446,blue)
   for i in range(3):box(0,-.819-.266*i,.089,2.773,.082,.026,graphite)
  elif k=='photosheet':
   print_photo(0,-.401,.079,2.917,2.686,photograph('Clouds_by_Tibor_Mokanszki.jpg'))
  else:stamp(0,-.299,.084,'?',2.324,steel)
 elif k=='refreshpower':
  arc(0,0,0,1.673,2.166,7.245,.279,silver)
  line(0,.203,0,2.071,.217,.521,emerald)
 elif k=='tag':
  plate([(-2.114,1.739),(-.433,1.889),(2.07,-.621),(.649,-2.103),(-1.901,.391)],0,.317,honey)
  socket(-1.279,1.143,.174,.353)
  for i in range(5):box(-.099+.206*i,.024-.212*i,.183,1.262,.114,.041,ink,.007,.772)
