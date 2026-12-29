"""Communications hardware, players, and desk stationery."""
def chatpiece(x,y,z,a,r,c):
 sub(x,y,z,a,r)
 box(0,.183,0,3.831,2.596,.463,c,.22)
 plate([(-1.299,-.735),(-1.412,-1.916),(.235,-.798)],0,.444,c)
 for j in range(3):disc((j-1)*.883,.138,.27,.259,.114,porcelain)
 pop()
def handset(x,y,z,a,r,c):
 sub(x,y,z,a,r)
 arc(1.707,0,0,2.446,pi-.82,pi+.82,.319,c)
 for d in [-1,1]:
  sub(.111,d*1.736,0,d*.581)
  box(0,0,0,1.303,.893,.844,c,.19)
  box(.531,0,0,.333,.931,.866,graphite,.107)
  for j in range(4):box(-.289+j*.163,0,.434,.046,.422,.066,steel)
  pop()
 pop()
def barbank(x,y,z,c):
 for j,h in enumerate([.689,1.62,2.38,1.61,1.024,1.876,1.368]):
  box(x+(j-3)*.424,y,z,.282,h,.15,c,.093)
def binder(x,y,z,r,c):
 sub(x,y,z,.107,r)
 box(0,0,0,3.167,4.337,.454,c,.124)
 for j in range(7):ring(-1.553,1.713-j*.556,.111,.302,.073,nickel).rotation_euler.x=1.32
 box(.188,.548,.241,2.216,1.629,.051,cream)
 for d in [-1,1]:
  pin(.188+d*.939,1.203,.28,brass)
  box(1.393*d,-1.981,.239,.363,.231,.056,brass)
 for i in range(4):box(.188,.98-i*.271,.277,1.797,.059,.024,steel)
 pop()

@register('securechat relaylinks conferenceeye meetingroom greenphone fieldradio greenplayer berryamp radiotuner multitrack scorestand stepbank glassnotes linkjournal blocknotes officetray shelfbooks flashcards')
def workroom(k):
 if k=='securechat':
  chatpiece(-.291,.333,0,.096,1,blue)
  latch(1.008,-.788,.602,1.222)
 elif k=='relaylinks':
  root.rotation_euler=(.318,-.399,.132)
  for i in range(3):
   a=i*2*pi/3
   sub(.901*cos(a),.901*sin(a),0,a+.474)
   g.rotation_euler.x=.647
   ob=ring(0,0,0,1.297,.277,[mint,teal,cyan][i]);ob.scale.x=.681
   pop()
  ball(0,0,.416,.552,porcelain)
 elif k=='conferenceeye':
  box(0,-.951,0,2.814,.677,1.376,graphite)
  box(0,.312,0,4.678,2.056,1.421,blue,.338)
  lens(-.409,.331,.732,1.013)
  for j in range(4):box(1.038+j*.217,.199,.737,.11,.728,.073,navy)
  disc(1.637,.853,.746,.122,.117,mint)
 elif k=='meetingroom':
  for i in [-1,1]:sash(1.077*i,.743,0,.637,indigo,-.119*i,'list')
  root.rotation_euler=(.323,-.243,.077)
  disc(0,-1.018,.317,1.896,.478,indigo).rotation_euler.x=pi/2
  for i in [-1,0,1]:
   line(.639*i,-1.021,1.251*i,-.213 if i else .113,1.14,.133,nickel)
   ball(1.251*i,-.213 if i else .113,1.14,.298,graphite)
 elif k=='greenphone':
  chatpiece(0,.078,0,0,1.135,emerald)
  box(0,.256,.317,3.521,2.173,.187,emerald,.182)
  handset(.148,.32,.88,.798,.712,porcelain)
 elif k=='fieldradio':
  box(0,-.389,0,2.641,3.693,1.297,navy,.182)
  box(-.897,1.972,0,.256,1.891,.464,graphite)
  for i in range(6):box(0,-.94-i*.167,.681,1.99,.093,.122,steel)
  signal_frame(0,.411,.453,2.337,1.42,graphite)
  graph(0,.439,.908,1.887,1.481,cyan)
  knob(.662,1.38,.126,.433,nickel)
  for j in range(3):box(-.646+j*.652,-.59,.681,.473,.283,.137,[orange,azure,mint][j])
 elif k=='greenplayer':
  box(0,0,0,3.239,4.117,.669,graphite,.191)
  signal_frame(0,.831,.292,2.887,1.981,black)
  sub(0,.809,.782,0,.557);barbank(0,0,0,mint);pop()
  ring(0,-.928,.398,.768,.17,emerald)
  plate([(-.253,-1.347),(.387,-.929),(-.253,-.494)],.497,.142,mint)
  for d in [-1,1]:
   x=1.191*d
   plate([(x+d*.131,-.923),(x-d*.106,-.739),(x-d*.106,-1.105)],.378,.077,aluminium)
   box(x+d*.156,-.923,.389,.056,.393,.077,aluminium)
  box(1.621,.827,0,.072,.561,.211,nickel)
 elif k=='berryamp':
  cabinet_speaker(0,0,0,1)
  for i in [-1,1]:
   box(i*1.079,.113,.762,.189,3.781,.132,ruby)
  ring(0,-.597,.984,.807,.089,red)
  for j in range(3):arc(1.011,.003,.597,.619+j*.389,-.714,.732,.104,ruby)
 elif k=='radiotuner':
  root.rotation_euler=(.278,-.292,.079)
  box(0,0,0,4.48,2.82,1.866,oak,.167)
  driver(-.792,.001,.944,1.214,graphite)
  signal_frame(1.244,.683,.909,1.574,1.099,steel)
  for i in range(9):box(.751+.124*i,.732,1.367,.037,.279 if i%2 else .469,.062,honey)
  knob(1.253,-.571,.941,.637,nickel)
  line(-1.859,1.377,.853,2.697,0,.111,silver)
  ball(.853,2.697,0,.123,nickel)
  for d in [-1,1]:
   box(1.647*d,-1.461,0,.497,.169,1.12,black)
   for q in [-1,1]:pin(d*2.038,q*1.183,.961)
  box(1.302,.709,1.398,.046,.578,.037,ruby)
  stamp(1.232,.473,1.416,'FM',.149,cream)
 elif k=='multitrack':
  root.rotation_euler=(-.32,-.269,.084)
  box(0,0,0,4.344,3.872,.771,graphite)
  for j,c in enumerate([orange,ruby,mint,ice,lilac]):
   x=(j-2)*.821
   fader(x,-.349,.421,[.45,-.66,.167,.773,-.213][j],c,2.298)
   knob(x,1.207,.428,.326,steel)
   box(x,-1.708,.442,.386,.192,.116,c)
   stamp(x,-1.708,.507,str(j+1),.169,ink)
 elif k=='scorestand':
  # Conductor's baton and two blank staves on a concert stand.
  box(0,-1.417,0,.187,2.028,.218,nickel)
  for i in [-1,1]:line(0,-1.628,i*1.212,-2.209,0,.158,graphite)
  box(0,.457,0,4.268,2.816,.267,black)
  box(0,.602,.159,3.868,2.544,.083,cream)
  for y in [.027,1.12]:
   for j in range(5):box(0,y+(j-2)*.136,.215,3.389,.033,.028,ink)
  line(-1.633,-1.522,1.872,1.928,.392,.096,silver)
  line(-1.662,-1.562,-.667,-.571,.402,.284,oak)
 elif k=='stepbank':
  root.rotation_euler=(-.396,-.246,.107)
  box(0,0,0,4.314,3.263,.702,steel)
  for j in range(4):
   for i in range(4):pad(-1.604+i*.744,.971-.676*j,.449,.633,.562,[mint,emerald,black,graphite][(i+j*j)%4])
   knob(1.511,1.037-j*.672,.416,.295,graphite)
 elif k=='glassnotes':
  folio(0,0,0,.896,indigo,.095)
  sub(.413,-.314,.863,-.412)
  b.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1.571)
  ob=finish(mat('54208c',.624,.21),.038);ob.scale=(.753,1.297,.626)
  pop()
 elif k=='linkjournal':
  binder(-.083,0,0,1,navy)
  for i in range(2):
   ob=ring(.019+i*.759,-1.094+i*.454,.49+i*.173,.835,.156,[brass,nickel][i])
   ob.rotation_euler.z=.575;ob.scale.y=.517
 elif k=='blocknotes':
  box(0,-.276,0,3.414,3.667,.966,cream)
  for i in range(7):hinge(-1.254+i*.414,1.574,.219,.164,.283,graphite)
  for j,c in enumerate([graphite,steel,navy]):
   box(-.801,.697-j*.846,.57,.676,.601,.178,c)
   for i in range(2):box(.614,.809-j*.846-i*.222,.532,1.602,.115,.079,c)
 elif k=='officetray':
  root.rotation_euler=(.496,-.24,.013)
  for i,c in enumerate([orange,emerald,azure]):
   y=-1.316+i*1.209
   box(0,y,0,3.889,.189,3.282,c)
   box(0,y+.174,.162,3.436,.173,3.09,cream)
   for d in [-1,1]:box(1.892*d,y+.404,0,.179,.897,3.316,c)
  pencil(.089,1.593,1.307,-1.421,orange)
 elif k=='shelfbooks':
  root.rotation_euler=(.32,-.391,.04)
  box(0,-1.579,0,4.677,.371,2.141,oak)
  for j,c in enumerate([leather,emerald,navy,honey,ruby]):
   h=[2.931,3.49,3.242,2.742,2.891][j]
   sub(-1.719+.724*j+(.516 if j==4 else 0),h/2-1.414,0,-.363 if j==4 else 0)
   box(0,0,0,.689,h,1.779,c,.068)
   box(0,h/2,0,.531,.075,1.524,buff)
   stamp(0,.381,.913,['I','II','III','IV','V'][j],.317,cream if j!=3 else ink)
   for q in range(4):box(0,-.033-q*.119,.902,.488-.04*q,.035,.028,brass)
   for d in [-1,1]:box(0,d*(h/2-.346),.9,.638,.116,.061,brass)
   pop()
 else:
  for i,c in enumerate([emerald,orange,azure]):
   sub(-.394+.391*i,.353-i*.361,.211*i,.417-i*.248)
   box(0,0,0,3.357,2.411,.171,c)
   box(0,0,.109,3.119,2.196,.091,cream)
   if i==2:stamp(0,0,.165,'7 × 8',.987,navy)
   pop()
 frame_object()
