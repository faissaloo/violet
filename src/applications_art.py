"""Window-lit freestanding models for desktop software installed outside the menu."""
def rails(x,y,z,w,h):
 for i in [-1,1]:
  box(x+i*w/2,y,z,.312,h,.41,graphite,.039)
  box(x+i*w/2,y,z+.219,.163,h-.101,.074,aluminium)
  for j in [-1,1]:
   pin(x+i*w/2,y+j*(h/2-.214),z+.293)
  box(x,y+h*i/2,z,w+.28,.282,.488,steel)

def reel(x,y,z,r,c=azure):
 sub(x,y,z,0,r)
 disc(0,0,0,1.544,.334,graphite,.12)
 ring(0,0,.194,1.407,.071,aluminium)
 for j in range(6):
  a=j*pi/3
  xx=1.029*cos(a);yy=1.029*sin(a)
  disc(xx,yy,.149,.304,.089,ink)
  ring(xx,yy,.191,.308,.043,c)
 disc(0,0,.228,.471,.18,nickel)
 pin(0,0,.328)
 pop()

def mobile_case(x,y,z,sc,a=0,c=graphite):
 sub(x,y,z,a,sc)
 box(0,0,0,2.352,4.491,.349,c,.155)
 box(0,0,.157,2.241,4.344,.112,black,.142)
 box(0,-.018,.201,2.103,3.842,.058,navy,.086)
 print_photo(0,-.018,.236,2.064,3.768,photograph('Northan_lights_by_mizuno.webp'))
 box(0,2.03,.224,.61,.091,.044,nickel)
 disc(.546,2.021,.221,.077,.041,graphite)
 disc(.546,2.021,.246,.041,.014,azure,.004)
 for j in range(5):disc(-.212+j*.106,2.031,.249,.028,.009,ink,.003)
 box(0,-2.074,.221,.733,.054,.028,nickel,.008)
 for yy in [-.374,.768]:box(1.193,yy,.038,.059,.723,.184,steel)
 pop()

def toolbox(x,y,z,sc,col):
 sub(x,y,z,0,sc)
 box(0,-.581,0,4.124,2.182,1.781,col,.154)
 box(0,.107,.903,4.061,.219,.163,nickel)
 for i in [-1,1]:
  box(i*1.342,-.335,.932,.497,.94,.196,graphite,.09)
  box(i*1.342,-.366,1.037,.372,.429,.118,aluminium)
  pin(i*1.342,-.011,1.042)
  hinge(i*1.342,-.619,1.101,.055,.412,nickel)
  for j in range(3):box(i*1.342,-.273-j*.093,1.099,.237,.029,.017,steel,.004)
 pop()

def bench_meter(x,y,z,col,scale):
 sub(x,y,z,0,scale)
 box(0,0,0,3.644,2.868,1.832,col,.136)
 signal_frame(0,.53,.834,3.284,1.357,black)
 graph(0,.514,1.259,2.94,1.114,mint)
 for i in [-1,1]:knob(i*1.068,-.778,1.042,.49,nickel,.689*i)
 for j in range(4):box(0,-.543-.154*j,.957,.667,.111,.064,[ruby,honey,mint,cream][j])
 pop()

@register('slicebench swfprojector flashmovie violetcontrols mobilelab blockengine blockworld walletswap javaantenna sdkbridge javamessage ffmonitor inkslides counterdeck nanonotes pagertext webterminal terminalmixer sourceprobe audioassist')
def freestanding(k):
 root.rotation_euler=(.266,-.336,.044)
 if k=='slicebench':
  # A three-axis fused-filament printer building a hollow blue vessel.
  box(0,-1.703,0,4.391,.528,3.536,graphite,.086)
  box(0,-1.384,0,3.78,.134,3.011,aluminium)
  for j in range(10):
   box((j-4.5)*.366,-1.304,0,.011,.01,2.936,ink)
   box(0,-1.302,(j-4.5)*.298,3.654,.009,.015,steel)
  rails(0,.432,-.706,3.755,3.632)
  for i in [-1,1]:hinge(0,.838+i*.211,-.304,.068,3.661,silver)
  for j in range(14):
   r=.785-.282*sin((j/13)*pi)+.083*cos(j*.61)
   disc(-.288,-1.214+.087*j,.348,r,.09,cyan if j%4 else azure,.026).rotation_euler.x=pi/2
  box(-.213,.819,.319,1.146,1.027,.982,navy)
  driver(-.21,.849,.841,.416,steel)
  b.ops.mesh.primitive_cone_add(vertices=8,radius1=.076,radius2=.297,depth=.401,location=(-.241,.147,.381))
  finish(brass,.016).rotation_euler.x=-pi/2
  wire([(-.283,1.278,.351),(-.263,2.565,.414),(.938,2.769,.369),(1.409,2.308,.11)],.081,azure)
  box(1.084,-1.749,1.768,1.122,.362,.093,navy)
  stamp(1.09,-1.75,1.819,'215°C',.286,mint)
 elif k in ['swfprojector','flashmovie']:
  if k=='swfprojector':
   box(0,-.439,0,4.226,2.281,2.05,oak,.152)
   box(0,-.442,.986,4.142,2.096,.316,dark,.114)
   for i in range(9):box(-1.886+i*.157,-.493,1.156,.062,1.389,.058,nickel)
   lens(.769,-.364,1.281,1.028)
   for i in [-1,1]:
    box(i*1.51,-1.629,.524,.393,.316,.667,graphite)
    reel(.989*i,1.359,-.193,.686,orange)
   disc(-.341,.315,1.212,.093,.063,mint)
  else:
   sub(0,.413,0,.082,1.113);film(0,.216,0,0);pop()
   reel(-.824,-.657,.327,.917,ruby)
   boltmark(1.042,-.325,.768,1.617)
 elif k=='violetcontrols':
  box(0,0,0,4.435,3.012,.972,indigo,.154)
  box(0,0,.494,4.202,2.803,.141,graphite)
  for i in [-1,1]:
   for j in [-1,1]:pin(1.904*i,1.219*j,.569)
  for j,c in enumerate([lilac,aluminium,mint]):fader(-1.361+1.066*j,0,.607,[.726,-.517,.209][j],c,2.114)
  knob(1.502,.506,.668,.536,steel)
  disc(1.463,-.663,.674,.296,.202,violet)
  box(0,-1.371,1.263,4.426,.218,.917,aluminium)
  for j,c in enumerate([azure,honey,indigo,emerald,red]):box(-1.643+.815*j,-1.127,1.284,.598,.616,.441,c,.082)
 elif k=='mobilelab':
  display(-.764,0,-.418,1,'calibrate')
  mobile_case(1.26,-.15,.807,.902,-.145,aluminium)
  gear(1.743,-1.342,1.317,.873,emerald)
 elif k in ['blockengine','blockworld']:
  root.rotation_euler=(.576,-.677,.261)
  if k=='blockworld':
   for i in range(4):
    for j in range(4):
     for t in range(4):
      if i not in [0,3] and t not in [0,3] and j not in [0,3]:continue
      c=([emerald,teal,emerald,mint] if j==3 else [leather,oak,walnut,oak])[(i*3+j+t*5)%4]
      box(i-1.5,j-1.5,t-1.5,.998,.998,.998,c,.013)
  else:
   box(0,0,0,3.514,3.514,3.514,graphite,.081)
   for side in [-1,1]:
    for sign in [-1,1]:
     box(side*1.581,0,sign*1.581,.471,3.759,.471,orange)
     box(0,side*1.585,sign*1.585,3.72,.471,.472,steel)
   gear(0,0,1.916,1.528,brass)
   sub(0,1.984,0);g.rotation_euler.x=-pi/2;gear(0,0,0,1.476,nickel);pop()
 elif k=='walletswap':
  for i,c in enumerate([brass,aluminium]):
   x=-1.042+i*2.079
   for j in range(5):
    disc(x,-1.269+.248*j,0,1.042,.219,c).rotation_euler.x=pi/2
   dart(-.241+.482*i,.517+1.365*i,.118,pi*i,.727,[orange,azure][i])
 elif k=='javaantenna':
  box(0,-.651,0,2.676,3.013,1.233,graphite,.168)
  for x in [-.911,.911]:antenna(x,.729,0)
  for i in range(8):box(0,-.551-.183*i,.618,1.845,.074,.079,aluminium)
  signal_frame(0,.247,.474,2.342,.914,black)
  stamp(0,.264,.888,'ME 8.3',.546,mint)
  for j in [-1,1]:arc(0,1.745,0,1.421,(0 if j>0 else pi)-.535,(0 if j>0 else pi)+.535,.113,ice)
 elif k=='sdkbridge':
  mobile_case(-1.342,0,0,.913,.083)
  connector(1.394,.942,0)
  box(1.391,-.086,.011,1.916,1.264,.803,azure)
  wire([(-1.259,-1.979,.048),(-.545,-2.397,.051),(1.148,-2.34,.048),(1.394,-.643,.01)],.173,steel)
 elif k=='javamessage':
  mobile_case(.676,.126,0,1.013,-.092,navy)
  sub(-.677,-.651,.817,.182,.662);services('feedback');pop()
 elif k=='ffmonitor':
  display(0,0,0,1,'night')
  film(-.742,-.988,.723,.178,2)
  for x in [.641,1.563]:plate([(x-.502,-1.329),(x-.502,.132),(x+.586,-.596)],.934,.294,honey)
 elif k=='inkslides':
  print_mount(.126,0,0)
  for i in [-1,1]:
   x=i*1.423
   line(x,-.842*i,x,.962*i,.352,.067,nickel)
   for j in [-1,1]:disc(x,i*j*.899,.359,.149,.136,brass)
  wire([(-1.423,.886,.391),(-.694,-.613,.391),(.866,.659,.391),(1.423,-.919,.391)],.123,navy)
  locator(.911,-.544,.721,.695)
 elif k=='counterdeck':
  root.rotation_euler=(.549,-.172,.035)
  box(0,0,0,4.149,2.328,2.434,aluminium,.126)
  signal_frame(0,.207,1.079,3.814,1.294,black)
  stamp(0,.257,1.512,'00:42.6',.987,mint)
  for j in range(6):pad(-1.456+j*.571,-.753,1.243,.475,.365,graphite if j else ruby)
  for i in [-1,1]:disc(i*.991,1.223,0,.747,.193,navy).rotation_euler.x=pi/2
 elif k in ['nanonotes','pagertext','webterminal']:
  sash(0,.117,0,1.29,emerald if k=='nanonotes' else indigo,0,'code')
  if k=='nanonotes':
   keycover(-1.422,-1.317,.721,'Ctrl',.814,cream)
   keycover(.043,-1.317,.743,'O',.764,navy)
   pencil(1.533,-.292,.914,-.476,ruby)
  if k=='pagertext':
   sheet(.401,-.644,.416,2.873,3.561,-.237)
   dart(1.488,-.81,.884,pi/2,.574,honey)
  if k=='webterminal':
   sub(1.217,-.662,.698,0,.671)
   ball(0,0,0,1.97,azure)
   for j in range(4):ring(0,0,0,1.989,.071,brass).rotation_euler.y=pi*j/4
   for j in range(-2,3):ring(0,j*.676,0,m.sqrt(4-(j*.676)**2),.061,ice).rotation_euler.x=pi/2
   pop()
 elif k=='terminalmixer':
  signal_frame(0,0,0,4.264,3.461,graphite)
  for j in range(7):
   x=-1.584+.529*j
   for i in range(8):
    box(x,-.741+i*.27,.481,.381,.219,.095,([mint]*5+[honey]*2+[red])[i] if i<[3,6,8,5,3,5,7][j] else steel)
   stamp(x,-1.21,.47,str(j+1),.284,cream)
 elif k=='sourceprobe':
  bench_meter(-.283,.138,0,aluminium,1.062)
  wire([(-1.208,-.862,1.531),(-1.006,-1.849,1.576),(1.501,-1.961,1.337),(2.207,-.712,1.528)],.094,ruby)
  sub(1.66,.487,1.531,.398)
  box(0,0,0,.338,2.754,.376,ruby)
  box(0,1.593,0,.116,.653,.104,silver);pop()
 elif k=='audioassist':
  cabinet_speaker(-.569,0,0,.911)
  sub(.669,-.535,1.172,-.127,.631);services('feedback');pop()
 frame_object()
