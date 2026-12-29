"""Per-program models for launchers that previously inherited a shared action."""
def errortape(x,y,z,sc):
 sub(x,y,z,.145,sc)
 box(0,0,0,3.438,4.027,.209,cream)
 for j in range(11):
  yy=1.621-j*.322
  stamp(0,yy,.121,('%05d   %04X'%(j+12,j*134)) if j!=5 else 'FAULT  016',.336,ruby if j==5 else ink)
  for i in [-1,1]:disc(1.507*i,yy,.114,.081,.024,graphite)
 for d in [-1,1]:
  for j in range(12):box(d*1.284,1.546-j*.294,.113,.016,.203,.015,steel,.003)
 hinge(0,1.906,.026,.416,3.563,buff)
 pop()
def passkey(x,y,z,sc):
 sub(x,y,z,-.227,sc)
 box(0,0,0,2.248,3.961,.673,graphite,.147)
 signal_frame(0,.594,.151,2.008,1.267,steel)
 stamp(0,.561,.601,'492 081',.404,mint)
 knob(0,-.731,.441,.691,navy)
 ring(0,1.769,0,.611,.111,brass)
 for d in [-1,1]:pin(d*.863,-1.678,.351)
 for j in range(6):box(-.406+.163*j,-1.668,.347,.119,.068,.037,mint if j<4 else steel,.009)
 pop()

@register('livesession winmanual winlegacy fontbook wintrust vbscript presentationhost crashreceipt faultmeter printerfirmware blueparcel breezetuner keyviewer welcomepack translator imeditor apptecla opensctoken fontlens editrules xnest compositor walletsentry typepicker typeinput wayinput stuffbox gdialog oauthkey discoverping activitymeter lxdrivers lxpackages qtpackages otherportal colorset networkindicator netattach')
def integrator(k):
 s.render.resolution_x=s.render.resolution_y=320
 if k=='livesession':
  display(-.909,.344,0,.828,'night')
  sash(.644,-.394,.544,.94,azure,-.071,'code')
  for i in [-1,1]:ring(.041+i*.543,-.727+i*.335,.935+i*.116,.742,.181,nickel if i==1 else brass).scale.x=1.264
 elif k in ['winmanual','winlegacy','fontbook']:
  if k=='fontbook':
   sample_font(.015,.066,0,1.089,ruby)
   for j in range(4):box(-1.786,1.286-.827*j,.327,.527,.506,.209,[honey,azure,mint,lilac][j])
  else:
   for i in [-1,1]:
    sub(i*1.079,0,0,0)
    g.rotation_euler.y=-i*.234
    box(0,0,-.218,2.191,3.741,.41,navy if k=='winmanual' else leather)
    sheet(0,0,.063,1.946,3.487)
    pop()
   if k=='winmanual':note_symbol(.911,-.571,.826,.651,azure,'?')
   else:
    box(-.633,.502,.544,.369,3.154,.041,ruby)
    locator(.617,-.728,1.012,.766)
 elif k=='wintrust':
  checksheet()
  key(.412,-.491,.778,.965,-.714,brass)
 elif k=='vbscript':
  checksheet()
  pad(0,.083,.671,3.868,1.437,navy,'VBS')
  pencil(1.292,.021,.912,-.366,azure)
 elif k=='presentationhost':
  root.rotation_euler=(.271,-.373,0)
  for i in [-1,1]:line(0,-.714,1.216*i,-2.239,-.302,.192,steel)
  sash(0,.606,.077,1.172,blue,.023,'photo')
  hinge(0,2.392,0,.168,4.643,nickel)
 elif k=='crashreceipt':
  errortape(-.319,.107,0,1)
  note_symbol(.939,-.938,.556,.671,honey,'!')
 elif k=='faultmeter':
  bench_meter(-.412,.291,0,graphite,.984)
  crossing(1.043,-.697,1.761,1.492)
 elif k=='printerfirmware':
  root.rotation_euler=(.408,-.343,.042)
  box(0,-.242,0,4.162,2.451,2.336,aluminium,.152)
  box(0,-.273,1.092,3.672,1.427,.348,graphite)
  box(0,-.664,1.963,3.266,.118,1.813,cream)
  box(0,1.397,-.561,3.321,1.926,.176,black)
  sheet(0,1.714,-.467,3.114,1.641)
  gear(1.458,-.417,2.216,.984,brass)
 elif k=='blueparcel':
  root.rotation_euler=(.377,-.31,.073)
  bundle(0,0,0,1,azure);sub(.867,-.224,1.297,.38,.69);bluekey();pop()
 elif k=='breezetuner':
  sash(-.255,.073,0,1.097,azure,0,'photo')
  for i,c in enumerate([ice,azure,silver]):fader(i*.938-.127,-.146,.667,.429*(i-1),c,2.729)
 elif k in ['keyviewer','imeditor','apptecla','typeinput','wayinput']:
  if k=='apptecla':display(0,.537,0,.913,'day')
  sub(0,-.895 if k!='keyviewer' else -.384,.731,.129 if k!='apptecla' else -.035,1.131)
  programmer_dvorak()
  pop()
  if k=='keyviewer':keycover(.475,1.127,1.061,'A',1.061,navy)
  if k=='apptecla':locator(1.147,-.191,1.121,.714)
  if k=='imeditor':
   for j,t in enumerate(['À','Ö','ß']):keycover((j-1)*1.421,.951,0,t,.747,[ruby,indigo,emerald][j])
   spanner(1.61,.163,1.32,-.376,.788)
  if k=='typeinput':
   signal_frame(-.133,.979,.014,3.856,1.371,aluminium)
   stamp(0,.977,.439,'U+00C6',.806,mint)
  if k=='wayinput':sash(-.087,.841,0,.804,emerald,.019,'list')
 elif k=='welcomepack':
  root.rotation_euler=(.377,-.324,0)
  toolbox(0,-.238,0,1,azure)
  for i,c in enumerate([ruby,indigo,emerald]):keycover(1.259*(i-1),.86,.215,'123'[i],.733,c)
  swipe(.532,-.92,1.163,.676,cream)
 elif k=='translator':
  for i,(txt,c) in enumerate([('Aa',indigo),('Ωπ',emerald)]):
   sub(i*1.634-.811,.711-i*1.349,.429*i,.223-.331*i)
   box(0,0,0,2.717,2.78,.367,c)
   text(0,0,.192,txt,1.71,cream,'Serif-Bold');pop()
  dart(1.321,1.571,.519,pi,.442,brass);dart(-1.633,-1.223,.419,0,.45,nickel)
 elif k=='opensctoken':
  root.rotation_euler=(.354,-.283,.078)
  passcard(0,1.124,0,.132,.851,navy,'ID')
  box(0,-.807,0,4.093,2.011,1.464,aluminium,.156)
  box(0,-.814,.715,3.88,1.678,.144,graphite)
  latch(.742,-.821,.977,.95)
  disc(-1.366,-.632,.816,.188,.13,mint)
  box(-.899,-1.191,.837,1.413,.139,.056,steel)
 elif k=='fontlens':
  sample_font(.015,.111,0,.998,emerald);locator(.613,-.395,.761,.932)
 elif k=='editrules':
  sash(.117,.43,0,.994,indigo,.072,'list')
  ruler(0,-.741,.467,.201);gear(1.36,-.448,.851,.931,nickel)
 elif k=='xnest':
  display(0,0,0,1,'night');sash(.123,.171,.467,.803,steel,.051,'code')
 elif k=='compositor':
  root.rotation_euler=(.761,-.422,.148)
  for j,c in enumerate([navy,azure,emerald]):
   box(0,j*.756-1,0,4.259,.137,3.341,c)
   for x in [-1.79,1.79]:
    for z in [-1.358,1.358]:disc(x,.027,z,.136,2.502,nickel).rotation_euler.x=pi/2
  gear(.012,-.123,1.833,1.121,brass)
 elif k=='walletsentry':
  passkey(0,0,0,1);key(1.014,-.451,.885,.917,-.419,brass)
 elif k=='typepicker':
  keycover(-.719,.657,0,'Æ',1.543,indigo)
  keycover(.931,-.616,.743,'Ω',1.413,cream)
  pointer(1.726,-.743,1.933,.62,graphite)
 elif k=='stuffbox':
  root.rotation_euler=(.439,-.291,.026)
  toolbox(0,0,0,1.022,indigo)
  for j,c in enumerate([emerald,azure,honey]):gear((j-1)*1.346,.741+(j%2)*.49,.032,.828,c)
  dart(.343,-.619,1.319,pi/2,.595,silver)
 elif k=='gdialog':
  sash(0,0,0,1.138,emerald)
  note_symbol(-.813,-.093,.511,.437,azure,'?')
  pad(.821,-.939,.441,1.374,.71,emerald,'Yes');pad(-.748,-.939,.451,1.374,.71,steel,'No')
 elif k=='oauthkey':
  passcard(-.282,.471,0,.174,1.023,azure,'@')
  passkey(.974,-.512,.872,.844)
 elif k=='discoverping':
  root.rotation_euler=(.267,-.229,.066)
  bundle(-.378,-.412,0,.951,azure)
  sub(.996,.884,1.114,-.132,.682);action('bell');pop()
 elif k=='activitymeter':
  signal_frame(0,0,0,4.251,3.534,steel)
  for j in range(3):graph(0,.915-.874*j,.464,3.439,.964,[mint,red,honey][j],24,.727*j)
  knob(1.341,-1.342,.479,.726,graphite)
 elif k in ['lxdrivers','lxpackages','qtpackages']:
  root.rotation_euler=(.309,-.341,.052)
  toolbox(0,-.132,0,1,{'lxdrivers':navy,'lxpackages':emerald,'qtpackages':ruby}[k])
  if k=='lxdrivers':
   connector(-.657,.983,0);spanner(.922,.787,0,-.368,.796,brass)
  elif k=='lxpackages':
   bundle(-.441,.624,0,.642,buff);pencil(1.346,.474,.223,-.239,honey)
  else:
   gear(.542,.833,0,1.317,silver);gear(-1.091,.561,.221,.873,brass)
 elif k=='otherportal':
  sash(-.361,.249,0,1.105,indigo,.126,'list')
  sash(.694,-.448,.431,.881,azure,-.044,'photo')
  dart(.741,-.459,.869,-2.241,.602,silver)
 elif k=='colorset':
  for j,c in enumerate([azure,emerald,ruby,honey,indigo]):
   sub((j-2)*.767,-.115,.114*j,(2-j)*.183,.771)
   box(0,0,0,1.134,3.276,.374,c,.132)
   box(0,1.642,.009,.792,.737,.357,nickel)
   box(0,-1.171,.178,1.112,.39,.099,cream)
   pop()
  paintbrush(.834,-.711,.73)
 elif k=='networkindicator':
  root.rotation_euler=(.321,-.181,0)
  server_unit(0,-.919,0,navy)
  for j in range(3):arc(0,-.503,0,.953+.779*j,.738,2.401,.164,[cyan,mint,aluminium][j])
  ball(0,-.303,.113,.227,green)
 elif k=='netattach':
  cabinet(blue);patch(.392,-.349,1.364,1.269)
  wire([(.332,-.596,1.671),(.456,-1.731,1.929),(1.456,-2.015,2.014),(2.308,-.841,2.144)],.149,honey)
 frame_object()
