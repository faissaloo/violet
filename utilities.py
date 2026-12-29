"""File handlers, desktop services, diagnostics and install tools."""
@register('debianbox winepatch regkeys monitorcast displaylink remoteconsole shellprefs telepresence certificate keyprompt browserbridge location mapper maproute mapsearch mapaccess appaddons livepatching opticalread opticalwrite xmlfilter servicestore storelink packageload snapservice gsoptions extensiontable portal linuxportal handler mapguide mediatype secureauth smartstatus screenedge giftype compressed worldbrowser')
def utilities(k):
 s.render.resolution_x=s.render.resolution_y=320
 if k=='debianbox':
  # Coiled red ribbon and a shipping carton.
  root.rotation_euler=(.348,-.311,.054)
  bundle(0,0,0,1,buff)
  pts=[]
  for j in range(106):
   a=-1.17+j*.087
   r=1.719-j*.015
   pts.append((.127+r*cos(a),.302+r*sin(a),1.285))
  wire(pts,.163,ruby)
 elif k in ['winepatch','livepatching']:
  if k=='winepatch':bundle(0,0,0,1,navy)
  else:
   signal_frame(0,0,0,4.445,3.259,graphite)
   graph(0,.163,.488,3.947,2.259,mint)
  sub(.454,-.491,1.374 if k=='winepatch' else .915,-.871)
  box(0,0,0,1.348,4.004,.31,buff,.136)
  box(0,0,.154,1.099,1.416,.161,cream,.066)
  for j in range(4):
   for i in [-1,1]:
    for x in [-.384,0,.384]:disc(x,i*(.973+.249*j),.163,.078,.057,oak)
  pop()
 elif k=='regkeys':
  for i in range(8):
   if i!=6:blocks((i%2-.5)*1.206,(i//2%2-.5)*1.188,(i//4-.5)*1.321,[azure,navy,indigo,teal][i%4],False)
  key(.916,-.259,1.157,.873,-.717,brass)
 elif k in ['monitorcast','displaylink','remoteconsole','shellprefs','telepresence','browserbridge','screenedge']:
  display(-.07,0,0,1,'day' if k in ['displaylink','browserbridge','screenedge'] else 'none')
  if k=='monitorcast':
   plate([(-.48,-.616),(-.48,1.15),(.884,.186)],.317,.122,cream)
   for r in [.51,.99,1.462]:arc(-1.975,-1.028,.624,r,0,pi/2,.107,mint)
  if k=='displaylink':
   display(.918,-.756,.721,.654,'night')
   dart(-.279,.388,1.183,pi,.641,honey)
  if k=='browserbridge':
   for j in range(2):
    sub(.108+(j-.5)*1.566,-.391+j*.471,.769+.132*j,.541)
    ring(0,0,0,.936,.232,[brass,aluminium][j]).scale.x=1.372;pop()
  if k in ['remoteconsole','shellprefs']:
   stamp(-.781,.741,.309,'>_',1.197,mint)
   for j in range(3):box(-1.068+j*.315,-.071-j*.306,.286,1.059+j*.541,.047,.061,white)
   if k=='remoteconsole':patch(1.236,-.919,.754,1.379)
   else:gear(1.013,-.49,.811,1.35,aluminium)
  if k=='telepresence':
   lens(.05,.189,.404,1.275)
   disc(1.81,1.207,.297,.136,.092,red)
  if k=='screenedge':
   for i in [-1,1]:
    for j in [-1,1]:
     box(i*1.663,j*1.193+.303,.316,.723,.168,.171,honey)
     box(i*1.937,j*.944+.303,.316,.167,.669,.174,honey)
   pointer(1.491,-.596,.926,.597,cream)
 elif k in ['certificate','keyprompt','secureauth']:
  if k=='certificate':
   sheet(0,0,0,3.277,4.136)
   for i in [-1,1]:box(.932+.286*i,-1.819,.146,.472,1.512,.157,ruby,.023,i*.184)
   gear(.924,-1.001,.346,.942,brass)
   disc(.931,-1.001,.657,.639,.09,honey)
   star(.931,-1.001,.726,.577,silver)
  elif k=='keyprompt':
   signal_frame(0,0,0,4.297,1.694,navy)
   stamp(0,0,.441,'•••••',1.451,cream)
   key(.689,-.647,.848,.827,-1.16,brass)
  else:
   key(-.721,0,0,1,.312,nickel)
   key(.815,0,.473,1.044,-.317,brass)
   swipe(.351,-1.044,1.179,.691,emerald)
 elif k in ['location','mapper','maproute','mapsearch','mapaccess']:
  if k!='location':
   for j in range(3):
    sub((j-1)*1.564,0,0)
    g.rotation_euler.y=.471*(-1)**j
    box(0,0,0,1.764,3.511,.133,cream)
    for i in range(4):box(.298*(-1)**i,1.254-.826*i,.085,.927,.623,.059,[mint,emerald,honey,ice][(i+j)%4])
    for i in [-1,1]:box(.493*i,0,.123,.097,3.492,.049,buff)
    line(-.886,-.872*(-1)**j,.886,.872*(-1)**j,.159,.165,azure)
    pop()
  if k in ['location','mapper']:
   sub(.05,.336,.705,0,1.217 if k=='location' else .806)
   plate([(-1.093,.068),(1.093,.068),(0,-2.171)],0,.282,ruby)
   disc(0,.751,0,1.341,.306,ruby)
   ring(0,.817,.216,.718,.082,aluminium)
   disc(0,.817,.166,.684,.123,navy)
   pop()
   if k=='location':ring(.081,-2.213,0,1.113,.14,nickel).scale.y=.371
  if k=='maproute':
   for i in [-1,1]:ball(i*1.689,.713*i,.594,.343,ruby)
   wire([(-1.669,-.713,.584),(-.43,-.715,.584),(-.372,.728,.584),(1.641,.713,.584)],.137,ruby)
  if k=='mapsearch':locator(.611,-.556,.977,.887)
  if k=='mapaccess':
   for j in range(3):box(.219+j*.711,-1.311+.556*j,.956,.739,1.139,.583,steel)
   dart(.357,-.16,1.591,-2.443,.617,honey)
 elif k in ['appaddons','gsoptions','extensiontable','handler']:
  if k=='appaddons':
   for j in range(3):
    sub((j-1)*1.291,-.273*j,.418*j,.192*(1-j),.613)
    usb_shell([ruby,emerald,indigo][j]);pop()
  elif k=='gsoptions':
   finishing('phonestatus')
   gear(1.257,-.927,1.184,1.338,aluminium)
  elif k=='extensiontable':
   sub(0,-.789,.442,.065);programmer_dvorak();pop()
   for j,ch in enumerate(['Æ','ß','Œ']):
    sub((j-1)*1.173,1.059,.107*j,(1-j)*.18,.911)
    box(0,0,0,1.297,1.541,.273,[indigo,emerald,navy][j])
    text(0,0,.148,ch,1.195,cream,'Serif-Bold');pop()
  else:
   bundle(0,0,0,.946,emerald)
   plate([(-.434,-1.327),(-.434,1.165),(1.617,-.065)],1.376,.362,nickel)
 elif k in ['opticalread','opticalwrite','mediatype']:
  disc(0,.341,0,1.981,.187,nickel)
  for j,c in enumerate([lilac,ice,cream,mint,azure,white,indigo]):
   ring(0,.341,.1,.724+.188*j,.044,c)
  disc(0,.341,.112,.563,.063,graphite)
  ring(0,.341,.155,.503,.051,silver)
  if k=='opticalread':dart(.781,-1.086,.642,-pi/2,.72,emerald)
  if k=='opticalwrite':pencil(.963,-.294,.581,-.584,ruby)
  if k=='mediatype':film(0,-1.42,.536,.138,3)
 elif k=='xmlfilter':
  sheet(0,.281,0,3.152,3.824)
  plate([(-1.982,.853),(1.981,.853),(.415,-.917),(.413,-1.961),(-.416,-2.337),(-.418,-.917)],.433,.309,aluminium)
  stamp(0,.234,.615,'</>',.899,navy)
 elif k in ['servicestore','storelink','packageload','snapservice','compressed']:
  root.rotation_euler=(.35,-.224,.054)
  bundle(0,0,0,1,{'storelink':indigo,'packageload':emerald,'servicestore':ruby,'compressed':azure,'snapservice':navy}[k])
  if k=='servicestore':gear(.811,-.468,1.236,1.333,silver)
  if k=='storelink':
   for j in [-1,1]:ring(.512+j*.703,.139+j*.349,1.366+j*.149,.806,.216,nickel if j==1 else brass).scale.x=1.287
  if k=='packageload':dart(.622,-.672,1.347,-pi/2,.731,gold)
  if k=='snapservice':spanner(.652,-.226,1.455,-.533,1.047,brass)
  if k=='compressed':
   for i in range(10):box(.656*(-1)**i*.211,.979-.226*i,1.122,.579,.181,.24,nickel)
   ring(.015,-1.327,1.134,.53,.157,brass)
 elif k in ['portal','linuxportal']:
  if k=='portal':
   sash(0,0,0,1,indigo,.118,'photo')
   dart(.817,-.524,.416,-2.493,.852,gold)
  else:
   display(0,0,0,1,'night')
   sash(1.242,-.689,.712,.711,emerald,-.089,'list')
 elif k=='mapguide':
  cabinet(emerald)
  note_symbol(.761,-.466,1.379,.694,azure,'?')
 elif k=='smartstatus':
  server_unit(.072,-.971,0,steel)
  signal_frame(0,.651,0,3.781,1.823,black)
  graph(0,.639,.461,3.184,1.472,mint)
  swipe(1.229,-.619,1.167,.609,emerald)
 elif k=='giftype':
  film(-.347,.389,0,.243,3);film(.441,-.779,.292,-.107,3)
 elif k=='worldbrowser':
  sash(0,0,0,1.2,azure,0,'photo')
  for j in range(3):ring(.772,-.693,.689,1.243,.096,brass).scale.x=[.299,.699,1][j]
  for j in [-1,0,1]:line(-.316,-.695+.558*j,1.847,-.695+.558*j,.686,.128,brass)
