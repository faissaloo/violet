exec(Path(__file__).with_name('cottage.py').read_text())
exec(Path(__file__).with_name('flowers.py').read_text())
exec(Path(__file__).with_name('jewel.py').read_text())
@register('dolphin kate kmail kmix konsole spectacle kcalc kclock partitionmanager home elisa')
def signature(k):
 global g
 s.render.resolution_x=s.render.resolution_y=512
 if k=='dolphin':
  # Violet accordion file with a thumb clasp, metal label and index tabs.
  root.rotation_euler=(.292,-.407,-.118)
  linen=surface(stock('692cb3'),'linen')
  box(0,0,-.908,3.841,3.366,.218,indigo)
  for i in range(6):
   z=-.681+.248*i
   paper_part=box(0,0,z,3.741,3.171,.074,cream)
   paper_part["live_tab"]=i
   paper_part["live_paper"]=True
   box(-1.439+.577*i,1.667,z,.587,.343,.072,[ruby,orange,honey,emerald,azure,indigo][i])["live_tab"]=i
   stamp(-1.439+.577*i,1.69,z+.049,'AFKPUZ'[i],.17,white)
  for i in range(12):
   for sign in [-1,1]:
    o=box(sign*1.941,-.196,-.821+.144*i,.069,2.967,.248,indigo if i%2 else lilac,.014)
    o.rotation_euler.y=(.791 if i%2 else -.791)
  box(0,-.301,.936,3.972,2.872,.165,linen)
  box(0,.116,1.061,2.644,.928,.133,brass)
  box(0,.116,1.149,2.173,.661,.064,cream)
  text(0,.127,1.19,'Dolphin',.451,ink)
  # Crimped label frame, with the card sliding in from above.
  for d in [-1,1]:
   box(d*1.08,.116,1.183,.046,.689,.051,brass,.009)
   box(0,.116+.336*d,1.174,2.182,.043,.049,brass,.007)
   for i in range(3):disc(1.633*d,.043+.186*i,1.111,.039,.017,ink,.004)
  for sign in [-1,1]:
   pin(1.198*sign,.109,1.14)
   box(1.636*sign,-.302,1.042,.232,2.847,.131,leather)
   box(1.633*sign,-.557,1.159,.433,.484,.101,brass)
   box(1.633*sign,-.548,1.218,.276,.322,.04,leather)
  handle(0,-1.008,1.132,1.333)
  # Double stitched straps with buckle tongues and brass corner guards.
  for d in [-1,1]:
   for offset in [-.078,.078]:
    for j in range(18):
     box(1.636*d+offset,1.022-.148*j,1.113,.012,.079,.014,buff,.003)
   box(1.633*d,-.479,1.251,.041,.243,.032,brass)
   for y in [-1.401,.863]:pin(1.636*d,y,1.126,brass)
   box(1.867*d,-1.611,1.043,.261,.253,.103,brass)
   box(1.942*d,-1.626,-.044,.127,.228,2.031,brass)
 elif k=='kate':
  # Open typescript, turned corner, writing pen with a gold nib.
  root.rotation_euler=(-.372,-.25,.114)
  for sign in [-1,1]:
   sub()
   g.rotation_euler.y=sign*.179
   box(sign*1.093,0,0,2.183,3.773,.262,leather)
   for i in range(5):box(sign*1.063,0,.137+i*.041,2.102-i*.029,3.588,.039,buff if i%2 else cream)
   sheet(sign*1.036,0,.361,1.979,3.487)
   pop()
  box(.11,-.964,.536,.107,2.143,.037,ruby,.007,.067)
  sub(.496,-.222,.728,-.583)
  for a,d,l,r,c in [(-1.808,-1.077,.011,.173,brass),(-1.08,1.756,.177,.171,black),(1.731,1.91,.181,.041,brass)]:
   b.ops.mesh.primitive_cone_add(vertices=36,radius1=l,radius2=r,depth=d-a,location=(0,(d+a)/2,0))
   finish(c,.009).rotation_euler.x=-pi/2
  for y in [-1.074,-.919,1.612]:ring(0,y,0,.177,.024,brass).rotation_euler.x=pi/2
  box(.069,.997,.182,.081,1.293,.046,brass)
 elif k=='kmail':
  root.rotation_euler=(-.268,-.247,-.042)
  box(0,-.519,0,4.092,2.479,.192,navy)
  plate([(-2.039,.648),(0,2.19),(2.039,.648)],0,.163,azure)
  sheet(.12,.512,.116,3.221,2.796,.096)
  for j in [-1,1]:facet([(2.028*j,.728,.259),(2.028*j,-1.749,.269),(-.526*j,-.659,.374)],buff)
  facet([(-2.052,-1.761,.287),(2.052,-1.761,.287),(0,-.146,.511)],cream)
  for j in range(16):box(-1.892+j*.251,-1.626,.352,.158,.182,.024,ruby if j%2 else navy,.003,-.33)
  disc(0,-.688,.557,.488,.16,ruby)
  ring(0,-.688,.649,.418,.031,brass)
  text(0,-.694,.666,'@',.711,cream)
  for d in [-1,1]:
   wire([(1.998*d,-1.694,.299),(.421*d,-.49,.487)],.016,buff)
 elif k=='kmix':
  root.rotation_euler=(-.546,-.357,.135)
  box(0,0,0,3.917,3.974,.68,graphite)
  for x in [-2,2]:
   box(x,0,.105,.318,4.146,.952,oak)
   for y in [-1.89,1.89]:pin(x,y,.586,brass)
   box(.872*x,-2.062,0,.299,.161,.53,black)
  for i in range(5):
   x=(i-2)*.738
   for j,c in enumerate([ruby,blue,nickel]):
    y=1.646-j*.473
    disc(x,y,.447,.185,.275,black)
    disc(x,y,.602,.16,.093,c)
    box(x,y+.066,.662,.041,.123,.023,cream)
   box(x,-.643,.353,.139,2.296,.071,black)
   for j in range(10):box(x-.231,-1.655+j*.219,.364,.121,.026,.019,cream)
   stamp(x,-1.889,.359,str(i+1),.175,cream)
   y=[.047,-.682,-1.075,.14,-.527][i]
   box(x,y,.565,.492,.47,.315,cream if i!=4 else ruby)
   box(x,y,.738,.482,.063,.041,black)
 elif k=='konsole':
  # Hinged workstation with a recessed Programmer Dvorak deck.
  root.rotation_euler=(.157,-.353,-.064)
  root.scale=(.882,)*3;root.location.x=.336
  signal_frame(0,.564,0,4.341,3.186,graphite)
  for i,t in enumerate(['$ uname -s','Linux','>_']):
   typography(-1.682,1.411-.523*i,.437,t,.352 if i<2 else 1.199,mint if i==2 else cream,'SansMono-Bold','LEFT').data.font=b.data.fonts.load(str(Path.home()/'.local/share/fonts/Hack-Regular.ttf'),check_existing=True)
  sub(0,-1.357,1.133)
  g.rotation_euler.x=-1.274
  box(0,-.297,-.158,4.322,2.575,.318,nickel)
  programmer_dvorak()
  for d in [-1,1]:
   for j in range(8):
    box(d*(.981+.117*j),-1.083,.009,.048,.247,.034,black,.007)
  box(0,-1.111,.022,1.593,.724,.037,graphite)
  # Mount ports in the tilted chassis so the sockets stay flush with its wall.
  for d in [-1,1]:
   for j in range(3):
    box(d*2.162,.558-.452*j,-.161,.027,.324,.127,steel,.011)
    box(d*2.177,.558-.452*j,-.161,.018,.269,.084,black,.009)
  box(1.671,-1.586,-.149,.214,.023,.048,mint)
  pop()
  hinge(0,-.933,.146,.166,4.154,steel)
  disc(0,2.026,.372,.069,.035,black)
  disc(0,2.026,.394,.037,.012,azure)
  for d in [-1,1]:
   hinge(1.536*d,-.933,.146,.189,.611,nickel)
 elif k=='spectacle':
  # Rangefinder body with a raised viewfinder, knurled top dial and coated lens.
  root.rotation_euler=(.302,-.456,.064)
  box(0,0,0,3.931,2.586,1.22,leather,.124)
  box(0,1.032,0,3.994,.585,1.249,nickel,.074)
  box(0,-1.197,0,3.921,.266,1.238,silver)
  box(-1.651,-.23,.518,.714,1.775,.746,black,.143)
  box(.311,1.389,.016,1.347,.505,1.047,graphite,.091)
  box(.311,1.394,.572,.827,.334,.114,glass)
  for x in [-1.385,1.373]:
   disc(x,1.393,0,.413,.222,steel).rotation_euler.x=pi/2
   disc(x,1.534,0,.317,.091,black).rotation_euler.x=pi/2
  lens(.336,-.134,.859,1.093)
  for j in range(3):box(1.621,.628-j*.125,.64,.361,.042,.049,nickel)
  disc(-1.131,.622,.65,.115,.119,ruby)
  for j in range(16):
   a=j*pi/8
   for x in [-1.385,1.373]:
    box(x+.41*cos(a),1.398,.41*sin(a),.043,.151,.044,nickel,.009)
   box(.336+1.098*cos(a),-.134+1.098*sin(a),1.021,.087,.049,.297,steel,.009,a)
  for d in [-1,1]:
   pin(1.783*d,1.04,.653)
   ring(2.012*d,.587,0,.147,.036,nickel)
  box(-.724,1.037,.648,.537,.274,.099,black)
  for i in range(6):box(-.935+i*.084,1.038,.708,.041,.216,.041,cream)
 elif k=='kcalc':
  # Landscape scientific calculator with a full-width solar collector and graph display.
  root.rotation_euler=(-.397,-.256,.123)
  box(0,0,0,4.336,3.766,.536,graphite,.141)
  box(0,0,.251,4.205,3.607,.167,navy)
  box(0,1.022,.348,3.957,1.392,.102,black)
  for i in range(8):box(.148+i*.226,1.459,.425,.207,.316,.042,mat('612f1a',.32,.194))
  stamp(-.987,1.461,.431,'SOLAR SCIENTIFIC',.165,cream)
  for j in range(8):
   box(.148+j*.226,1.459,.449,.012,.302,.008,copper,.002)
  for j in range(2):box(-1.668+.191*j,1.129,.466,.108,.019,.008,ink,.003)
  for d in [-1,1]:
   for j in range(8):box(2.153*d,-1.321+j*.179,0,.038,.081,.257,steel,.009)
   for y in [-1.714,1.714]:pin(d*2.011,y,.338)
  box(0,.841,.423,3.734,.782,.074,mat('c1cdac'))
  stamp(-1.388,.83,.469,'τ =',.427)
  stamp(.589,.829,.471,f'{m.tau:.9f}',.351)
  for i,row in enumerate(['sin cos tan log ln ( )','π √ x² 7 8 9 ÷','e ^ % 4 5 6 ×','± M+ MR 1 2 3 −','AC DEL . 0 EXP = +']):
   for j,keycap in enumerate(row.split()):
    pad(-1.737+j*.578,.072-.406*i,.418,.515,.332,orange if keycap in ['AC','='] else cream if keycap.isdigit() else graphite,keycap)
 elif k=='kclock':
  root.rotation_euler=(.352,-.271,.028)
  box(0,0,0,4.313,2.641,1.423,oak,.111)
  for x in [-1.827,1.827]:box(x,0,0,.174,2.653,1.487,silver)
  box(0,.059,.704,3.461,2.282,.127,black)
  for i,digit in enumerate('2214'):
   dx=-1.223+.767*i+.136*(i>1)
   box(dx,.173,.799,.727,1.6,.081,graphite)
   for j in range(7):
    if j not in {'2':[0,1,6,4,3],'1':[1,2],'4':[1,2,5,6]}[digit]:continue
    x,y,a=[(0,.643,0),(.261,.326,1),(.261,-.326,1),(0,-.643,0),(-.261,-.326,1),(-.261,.326,1),(0,0,0)][j]
    box(x+dx,y+.173,.852,.526 if a else .453,.089,.034,mat('ff972b',0,.218,1.52),.018,a*pi/2)
  for y in [-.151,.538]:disc(0,y,.853,.051,.037,honey)
  stamp(0,-.84,.789,'24H   •   ALARM',.142,buff)
  box(0,1.379,0,1.812,.189,.636,steel)
  for d in [-1,1]:
   for y in [-1.171,1.171]:pin(d*1.829,y,.748)
   box(d*1.593,-1.381,0,.452,.153,1.017,black)
   for j in range(2):disc(d*(1.24+j*.361),1.364,0,.147,.123,graphite).rotation_euler.x=pi/2
  for j in range(9):box(2.155,0,-.538+j*.132,.028,1.302,.044,graphite)
  for i in range(9):box(-.726+i*.174,1.482,0,.049,.027,.492,black)
 elif k=='partitionmanager':
  root.rotation_euler=(-.451,-.318,.647)
  # Two banks of NAND on an M.2 board with a stepped copper heat spreader.
  box(0,0,0,4.379,2.018,.128,navy)
  for i in range(23):
   if i!=4:box(2.139,-.904+i*.082,.076,.336,.059,.067,brass)
  for j in range(2):
   x=.23+j*1.125
   box(x,0,.129,1.018,1.487,.194,black)
   for a,t in enumerate(['VIOLET','NAND','512 GB']):stamp(x,.342-.224*a,.232,t,.199,steel)
   for i in range(12):box(x-.334+.06*i,-.474,.244,.029,.201,.017,nickel)
  for i in range(8):box(-1.642+.154*i,0,.217,.113,1.671,.314,copper)
  for i in range(17):
   for sign in [-1,1]:box(-.382+.123*i,.867*sign,.094,.064,.146,.051,brass)
  for j in range(5):
   y=.177*j-.369
   wire([(-.431,y,.083),(-.349,y,.083),(-.29,y+.059,.083),(-.213,y+.059,.083)],.012,copper)
   disc(-.39,-.587+.283*j,.083,.034,.024,brass,.005)
  socket(-1.953,0,.093,.204)
  stamp(-1.906,.58,.101,'M2',.179,white)
 elif k=='home':
  # Half-timbered facade, slate roof and stone steps. Reuse the detailed window joinery.
  root.rotation_euler=(.319,-.549,.014)
  root.scale=(.882,)*3
  plate([(-1.647,-1.752),(1.647,-1.752),(1.647,.391),(0,1.829),(-1.647,.391)],0,2.695,surface(stock('e3caa0'),'stone'))
  cottage()
  for x in [-1.587,-.516,.516,1.587]:
   box(x,-.667,1.371,.109,2.177,.126,oak)
   if abs(x)<1:box(x,.774,1.381,.086,.832,.133,oak)
  for y in [-1.499,.223,.413]:box(0,y,1.382,3.319,.121,.149,oak)
  for z in [-1.287,0,1.29]:box(1.667,-.623,z,.131,2.107,.128,oak)
  for y in [-1.526,.291]:box(1.667,y,0,.139,.169,2.704,oak)
  for sign in [-1,1]:
   sub(sign*.922,1.102,0,-sign*.728)
   box(0,0,0,2.595,.193,3.267,oak)
   for j in range(7):
    for i in range(8):box(sign*(1.115-.36*j),.134+j*.026,-1.388+.398*i,.481,.092,.388,[navy,graphite,steel][(i+2*j)%3],.014)
   box(0,.104,1.609,2.712,.246,.117,cream)
   pop()
  box(1.131,1.551,-.639,.484,1.615,.517,walnut)
  box(1.131,2.322,-.639,.617,.146,.674,buff)
  # Mortar courses, staggered vertical joints and lead flashing.
  for j in range(6):
   y=1.279+.168*j
   box(1.131,y,-.639,.493,.017,.524,buff,.003)
   box(1.131+(-1)**j*.094,y+.079,-.379,.017,.152,.012,buff,.002)
   box(1.376,y+.079,-.639+(-1)**j*.115,.012,.152,.017,buff,.002)
  for d in [-1,1]:
   wire([(1.845*d,.221,-1.549),(1.845*d,.221,1.566)],.068,graphite)
   wire([(1.845*d,.221,1.312),(1.845*d,-.041,1.312),(1.744*d,-.156,1.312),(1.744*d,-1.651,1.312),(1.744*d,-1.711,1.476)],.051,steel)
   for y in [-1.424,-.381]:ring(1.744*d,y,1.312,.056,.017,brass).rotation_euler.x=pi/2
  for x in [-1.051,1.051]:
   box(x,-1.291,1.574,.874,.219,.322,walnut)
   for i in range(6):ball(x-.345+i*.139,-1.114+(i%2)*.067,1.616,.122,emerald if i%2==0 else ruby)
 elif k=='elisa':
  root.rotation_euler=(-.136,-.218,-.051);root.scale=(.951,)*3;root.location.x=-.09
  # Open case showing a rainbow disc behind a printed rose booklet.
  sub(.474,.281,-.417,-.064,.863)
  clear=acrylic('d8edff',.189)
  box(0,0,0,4.131,4.068,.271,black)
  for sign in [-1,1]:
   box(2.043*sign,0,.153,.142,4.103,.473,clear)
   box(0,2.007*sign,.161,4.133,.099,.359,nickel)
  annulus(.231,1.911,.189,surface(mat('c9d9ed',.64,.204),'glass'),True)
  for r,c in [(.256,graphite),(.381,silver),(1.88,nickel)]:ring(0,0,.218,r,.023,c)
  for j in range(12):
   a=j*pi/6
   box(.192*cos(a),.192*sin(a),.219,.17,.072,.107,graphite,.013,a)
  for j in range(4):ring(0,0,.207,1.768+j*.026,.004,nickel)
  pop()
  sub(-.543,-.406,.193,.132,.773)
  box(0,0,0,3.893,3.894,.221,black)
  box(-2.073,0,.068,.269,3.883,.327,steel)
  for j in range(7):box(-2.181+j*.034,0,.231,.011,3.803,.036,black)
  for a,t in enumerate(['MY CHEMICAL ROMANCE','THREE CHEERS FOR SWEET REVENGE']):
   text(0,1.597-a*.326,.129,t,.281 if not a else .181,cream,'Serif-Bold' if not a else 'Sans-Bold')
  sub(0,0,.139)
  g.scale.z=.771
  botanical()
  pop()
  print_photo(0,0,.792,3.942,3.937,acrylic('c2d0e9',.058))
  for x in [-1.91,1.91]:
   box(x,0,.422,.068,3.912,.764,clear)
   for y in [-1.284,1.284]:box(.964*x,y,.777,.176,.388,.072,clear,.026)
