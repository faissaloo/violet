def film(x,y,z,ang,n=3):
 sub(x,y,z,ang)
 box(0,0,0,1.292*n,1.76,.096,black)
 for i in range(n):
  dx=(i-(n-1)/2)*1.279
  print_photo(dx,0,.052,1.168,1.185,photograph(['Northan_lights_by_mizuno.webp','Clouds_by_Tibor_Mokanszki.jpg'][i%2]))
  for j in range(5):
   for side in [-1,1]:box(dx+(j-2)*.256,.746*side,.057,.137,.134,.022,cream,.005)
 pop()
def lens(x,y,z,r):
 sub(x,y,z,0,r)
 for a,c in enumerate([graphite,steel,black]):
  disc(0,0,a*.181,1.105-.054*a,.219,c)
 for i in range(32):
  a=i*pi/16
  box(.91*cos(a),.91*sin(a),.485,.133,.024,.022,silver,.004,a)
 sight(0,0,.486,.854)
 pop()
def gridlines(x,y,z,w,h,col=steel):
 for j in range(9):box(x+w*(j/8-.5),y,z,.014,h,.012,col)
 for j in range(7):box(x,y+h*(j/6-.5),z,w,.014,.012,col)
def signal_frame(x,y,z,w,h,c):
 box(x,y,z,w,h,.713,c,.118)
 box(x,y,z+.345,w-.251,h-.251,.093,black)
 box(x,y,z+.397,w-.426,h-.412,.051,crystal)
 for j in range(5):box(x-w*.38+j*.112,y-h/2+.091,z+.398,.073,.042,.026,steel,.004)
 disc(x+w*.376,y-h/2+.091,z+.404,.038,.027,mint,.006)

@register('lagrange kdenlive eog image sound praat mpv vlc monitor gnome-monitor htop speed terminal xterm uxterm phoenix python runner net.minetest.minetest')
def instrument(k):
 if k=='lagrange':
  # Desktop orrery for a Gemini client.
  root.rotation_euler=(.277,-.294,.073)
  for r,y,c in [(1.646,-1.707,oak),(1.51,-1.547,brass),(1.327,-1.413,navy)]:
   disc(0,y,0,r,.207,c).rotation_euler.x=pi/2
  line(0,-1.418,0,.522,0,.156,brass)
  ball(0,.464,0,.862,mat('f59223',.39,.324))
  for i,(a,r,c) in enumerate([(.165,1.497,teal),(2.874,2.083,azure),(-.987,1.893,ruby)]):
   y=.172-.23*i
   ring(0,y,0,r,.044,silver).rotation_euler.x=pi/2
   x,z=r*cos(a),r*sin(a)
   wire([(0,y,0),(x,y,z),(x,y+.467,z)],.052,brass)
   ball(x,y+.467,z,.368 if i!=2 else .271,c)
 elif k=='kdenlive':
  # Hinged slate with individually enamelled stripes and an editor timeline.
  root.rotation_euler=(-.176,-.281,.049)
  box(0,-.502,0,3.952,2.846,.39,graphite,.066)
  box(0,-.606,.198,3.806,2.391,.06,navy)
  for i in range(2):
   sub(-1.937,.786+i*.183,.244,i*.267)
   box(1.942,0,0,3.89,.478,.262,black)
   for j in range(5):box(.414+.758*j,0,.137,.337,.531,.038,cream,.006,.527*(-1)**i)
   pop()
  for i in range(3):
   y=.073-i*.579
   for j in range(4):
    box(-1.306+j*.87,y,.261,.784,.442,.051,[azure,emerald,ruby,steel][(j+i)%4])
    box(-1.386+j*.87,y+.093,.299,.47,.024,.015,cream)
  line(.377,.504,.377,-1.525,.353,.047,honey)
  disc(-1.752,.896,.434,.273,.131,nickel);pin(-1.752,.896,.524)
 elif k=='eog':
  for i,(ang,c) in enumerate([(.27,'Clouds_by_Tibor_Mokanszki.jpg'),(-.109,'Northan_lights_by_mizuno.webp')]):
   sub(.091*i,.386-i*.456,.146*i,ang)
   box(0,0,0,3.479,2.964,.067,cream)
   print_photo(0,.114,.041,3.227,2.477,photograph(c))
   pop()
  ring(.127,.049,.508,1.113,.123,brass)
  arc(.127,.049,.561,.967,1.465,2.86,.043,cream)
  line(.897,-.765,2.023,-2.025,.498,.316,oak)
 elif k=='image':
  # Optical colour splitter over a four-channel calibration print.
  box(0,0,0,3.77,3.629,.139,cream)
  for i,c in enumerate([cyan,mat('c0186c'),honey,black]):
   for j in range(4):box(-1.306+.862*j,1.242-.823*i,.091,.811,.742,.049,c)
  sub(.173,-.106,.367,-.413)
  for a in [0,2*pi/3,4*pi/3]:
   wire([(1.426*cos(t+a),1.426*sin(t+a),0) for t in [0,2*pi/3]],.158,nickel)
  pop();pencil(1.259,-.04,.763,-.371,black)
 elif k=='mpv':
  # Compact DLP projector, focus barrel, cooling vents and light cone.
  root.rotation_euler=(.458,-.375,.061)
  box(0,0,0,3.991,2.22,2.59,indigo,.162)
  box(0,-.013,1.26,3.888,2.004,.141,graphite)
  lens(-.743,0,1.375,.886)
  for d in [-1,1]:
   for q in [-1,1]:box(d*1.484,-1.145,q*.924,.327,.169,.299,black)
  for j in range(9):box(1.995,-.045,-.898+.192*j,.046,1.324,.091,graphite)
  for j in range(3):disc(.361+j*.412,1.129,.389,.144,.098,steel).rotation_euler.x=pi/2
  for i in range(8):box(.526+i*.16,.12,1.343,.083,1.275,.061,black)
  for j in range(3):disc(.741+j*.378,-.748,1.359,.085,.062,green if not j else steel)
  for i in range(5):hinge(.882,1.115,-.923+i*.22,.036,1.301,black)
 elif k=='vlc':
  root.rotation_euler=(.235,-.39,-.104)
  root.scale=(.841,)*3
  root.location.y=.434
  cone()
  sub(.092,-1.299,1.859,-.082,.963)
  film(0,0,0,0)
  plate([(-.421,-.582),(-.421,.582),(.551,0)],.19,.189,silver)
 elif k=='sound':
  # Headphone amplifier with a physical detented volume dial.
  root.rotation_euler=(.388,-.32,.031)
  box(0,0,0,3.952,2.967,1.962,oak,.109)
  box(0,0,1.019,3.834,2.849,.174,nickel)
  for i in range(23):
   a=(-.827+i*.075)*pi
   box(.51+1.132*sin(a),1.132*cos(a),1.119,.037,.193 if i%2 else .109,.034,ink,.009,-a)
  disc(.51,0,1.43,.943,.631,graphite,.094)
  ring(.51,0,1.742,.827,.041,silver)
  line(.701,.141,1.159,.544,1.765,.072,cream)
  for j in range(2):
   disc(-1.221,.594-j*1.111,1.228,.342,.224,brass)
   disc(-1.221,.594-j*1.111,1.357,.221,.058,black)
  for i in range(8):hinge(0,1.494,-.718+.189*i,.039,2.504,steel)
  for d in [-1,1]:
   for q in [-1,1]:
    pin(d*1.733,q*1.246,1.114)
    disc(d*1.487,-1.543,q*.663,.241,.14,black).rotation_euler.x=pi/2
  for i in range(48):
   a=i*pi/24
   box(.51+.946*cos(a),.946*sin(a),1.441,.046,.033,.443,steel,.007,a)
  disc(-.642,-1.004,1.129,.067,.08,mint)
  for j,t in enumerate(['IN','OUT']):stamp(-1.221,1.032-j*1.036,1.117,t,.175,ink)
  stamp(.51,-1.162,1.125,'VOLUME',.173,ink)
 elif k=='praat':
  # Ribbon microphone in a two-axis yoke.
  root.rotation_euler=(-.153,-.435,.18)
  box(0,.513,0,2.043,2.778,1.306,steel,.154)
  box(0,.523,.683,1.853,2.63,.133,black)
  for j in range(15):box(0,-.609+j*.161,.813,1.95,.077,.143,silver)
  box(0,.523,.889,.243,2.571,.121,brass)
  wire([(-1.312,.278,0),(-1.312,-1.032,0),(-.954,-1.384,0),(.954,-1.384,0),(1.312,-1.032,0),(1.312,.278,0)],.126,brass)
  hinge(0,.269,0,.222,3.105,nickel)
  line(0,-1.371,0,-1.987,0,.343,graphite)
  box(0,-2.048,0,2.485,.276,1.215,nickel)
 elif k=='monitor':
  # Benchtop oscilloscope
  root.rotation_euler=(.291,-.273,.049)
  box(0,0,0,4.262,3.217,1.948,graphite,.129)
  box(0,0,.967,4.132,3.087,.159,buff)
  signal_frame(-.421,.148,.864,2.957,2.536,steel)
  gridlines(-.421,.148,1.294,2.388,1.891)
  graph(-.421,.148,1.34,2.394,1.859,green)
  for d in [-1,1]:
   for q in [-1,1]:
    pin(d*1.922,q*1.386,1.063)
    box(d*1.601,-1.654,q*.68,.381,.164,.302,black)
  for j in range(7):box(2.132,.234,-.657+j*.18,.027,1.534,.089,black)
  for i in range(3):
   disc(1.548,.952-.921*i,1.159,.364,.357,black)
   disc(1.548,.952-.921*i,1.351,.265,.061,[honey,steel,azure][i])
   pin(1.548,.952-.921*i,1.394)
 elif k=='gnome-monitor':
  signal_frame(0,.262,0,3.993,3.504,steel)
  gridlines(0,.51,.449,3.21,2.04)
  for i,c in enumerate([mint,orange,lilac]):graph(0,.881-.411*i,.49+i*.069,3.228,1.38,c,24,i*2)
  for i in range(8):box(-1.387+i*.393,-.916,.444,.259,.134,.077,green if i<5 else steel)
  box(0,-1.633,-.081,.572,.711,.546,steel)
  box(0,-1.914,0,2.573,.182,1.033,black)
 elif k=='htop':
  root.rotation_euler=(-.184,-.213,.201)
  box(0,0,0,3.674,4.081,.589,graphite)
  box(0,0,.293,3.479,3.883,.074,black)
  for i,n in enumerate([8,4,10,6,7,11,3,6]):
   y=1.48-i*.384
   stamp(-1.334,y,.355,str(i+1),.237,cream)
   for j in range(11):box(-.929+j*.237,y,.38,.177,.273,.087,steel if j>=n else green if j<7 else honey if j<9 else red)
  stamp(.041,-1.642,.36,'CPU    8 CORES',.234,mint)
 elif k=='speed':
  # Gold racing stopwatch with side pushers, lap scale and motion streaks.
  root.rotation_euler=(-.331,-.18,-.266)
  root.scale=(.909,)*3
  dial(2.12,blue)
  for i in range(12):
   a=i*pi/6
   stamp(1.49*sin(a),1.49*cos(a),.134,str(i*5),.311,cream)
  line(-.226,-.252,.997,1.139,.221,.119,honey)
  disc(0,0,.264,.182,.135,silver)
  stamp(0,-.814,.138,'LAP 02',.31,white)
  for a in [-.644,0,.644]:
   sub(0,0,0,a)
   box(0,2.217,0,.26,.358,.252,nickel)
   box(0,2.445,0,.602,.226,.367,ruby if a else brass)
   pop()
 elif k in ['xterm','uxterm','terminal','runner','python','phoenix']:
  if k=='runner':
   signal_frame(0,.491,0,4.424,1.587,nickel)
   stamp(-.378,.49,.442,'> run_',.777,green)
   for j in range(3):line(-1.62+j*.477,-.694,-1.147+j*.477,-1.219,.124,.149,steel)
   plate([(.176,-.725),(1.064,-.725),(1.064,-.339),(2.177,-.994),(1.064,-1.692),(1.064,-1.237),(.176,-1.237)],.207,.208,indigo)
  elif k=='python':
   # Spiral-bound interpreter notebook.
   box(0,0,0,3.422,4.051,.276,navy)
   box(.096,.01,.196,3.069,3.801,.123,cream)
   for j,t in enumerate(['>>> 2 ** 8','256','>>> len("abc")','3','>>> _']):stamp(.163,1.233-j*.523,.279,t,.305,blue if j%2==0 else ink)
   for j in range(8):ring(-1.629,1.597-j*.463,.189,.207,.047,brass).rotation_euler.x=1.221
   pencil(1.463,0,.421,-.236,honey)
  elif k=='phoenix':
   # Phone service interface and data lead.
   box(-.401,.122,0,2.666,3.993,.553,nickel,.149)
   signal_frame(-.401,.561,.132,2.314,2.409,graphite)
   stamp(-.406,.681,.569,'PX',1.257,honey)
   for j in range(3):disc(-.992+j*.609,-1.123,.353,.21,.121,black)
   wire([(-.399,-1.854,0),(-.399,-2.166,0),(1.589,-2.166,0),(1.959,-1.711,0),(1.959,.073,0)],.096,black)
   box(1.96,.368,0,.714,.918,.482,graphite)
   box(1.96,1.107,0,.566,.624,.285,silver)
   for d in [-1,1]:box(1.96+.137*d,1.161,.149,.121,.141,.023,graphite)
   for j,t in enumerate(['−','○','+']):stamp(-.992+j*.609,-1.123,.422,t,.28,cream)
  elif k=='terminal':
   sub(0,-.258,-.296,.12)
   signal_frame(0,0,0,3.917,3.426,indigo);pop()
   sub(.059,.237,.298,-.107)
   signal_frame(0,0,0,3.91,3.285,graphite)
   stamp(-.277,.145,.433,'$_',1.639,cream)
  else:
   root.rotation_euler=(.258,-.409,.011)
   x=k=='xterm'
   case=buff if x else navy
   box(0,.277,-.281,3.772,3.051,2.269,case,.137)
   signal_frame(0,.41,.864,3.461,2.536,graphite)
   stamp(0,.523,1.316,'X' if x else 'λ',1.975,green if x else ice)
   stamp(0,-.282,1.315,'xterm' if x else 'UTF-8',.31,cream)
   box(0,-1.415,-.104,3.786,.511,2.528,case)
   box(.699,-1.361,1.179,1.716,.121,.064,black)
   disc(-1.367,-1.41,1.201,.09,.068,green)
   for j in range(6):box(-1.216+j*.176,-.996,.866,.086,.226,.068,steel)
   for d in [-1,1]:
    for q in [-1,1]:box(d*1.433,-1.719,q*.792,.438,.121,.283,graphite)
   for j in range(7):box(1.9,.186,-1.096+j*.177,.018,1.279,.087,graphite)
 elif k=='net.minetest.minetest':
  root.rotation_euler=(-.752,-.386,-.334)
  for i in range(5):
   for j in range(5):
    z=.31*((i+j)%2)+(.571 if i<2 else 0)
    for a,c in enumerate([steel,walnut,emerald if j!=1 else azure]):
     box(.654*(i-2),.654*(j-2),z+a*.477-.997,.651,.651,.481,c,.016)
  sub(.384,-.276,1.475,-.584)
  box(0,0,0,.25,3.339,.229,oak)
  for i in range(7):box((i-3)*.357,1.126-.058*(i-3)**2,.117,.374,.408,.339,nickel)

@register('java')
def coffee(k):
 root.rotation_euler=(.372,-.24,.049)
 disc(0,-1.493,0,1.977,.193,cream).rotation_euler.x=pi/2
 ring(0,-1.372,0,1.813,.082,nickel).rotation_euler.x=pi/2
 ring(1.236,-.371,0,.689,.174,ruby)
 disc(-.249,-.383,0,1.284,2.09,ruby,.114).rotation_euler.x=pi/2
 disc(-.249,.673,0,1.199,.056,leather).rotation_euler.x=pi/2
 ring(-.249,.67,0,1.253,.083,cream).rotation_euler.x=pi/2
 for i in range(3):wire([(-.881+.621*i+.111*sin(j*.24),.74+j*.047,.284) for j in range(27)],.059,silver)
 stamp(-.218,-.397,1.317,'JVM',.546,cream)
