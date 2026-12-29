"""Local software distributions that do not export a desktop entry."""
def processor_board(x,y,z,sc,a,substrate):
 sub(x,y,z,a,sc)
 box(0,0,0,3.982,3.471,.205,substrate)
 for i in [-1,1]:
  for j in [-1,1]:
   ring(i*1.728,j*1.517,.107,.124,.055,brass)
   pin(i*1.728,j*1.517,.132)
  for j in range(9):
   v=(j-4)*.219
   box(i*1.276,v,.126,.611,.037,.018,brass)
   box(i*1.133,v,.218,.424,.127,.132,nickel)
   box(v,i*1.138,.207,.13,.404,.117,nickel)
  for j in range(3):
   box(i*1.724,.712*(j-1),.239,.291,.519,.247,graphite)
   for q in [-1,1]:box(i*1.724,.712*(j-1)+.219*q,.242,.315,.126,.265,steel)
 box(0,0,.262,2.142,2.081,.304,black)
 box(0,0,.448,1.789,1.765,.174,graphite)
 disc(-.743,.721,.54,.08,.031,nickel)
 for d in [-1,1]:
  for j in range(5):
   u=d*(1.016+j*.111)
   wire([(u,d*1.132,.116),(u,d*1.263,.116),(u-.168*d,d*1.431,.116)],.011,brass)
   disc(u-.168*d,d*1.431,.123,.029,.019,copper,.003)
 pop()

@register('dosstation siliconlens privatesafe jvmpanel jvmdiagnostic usbdebug cloudterminal tensorstack runningpatch browsertest codefob')
def portable_tool(k):
 root.rotation_euler=(.279,-.353,.038)
 if k=='dosstation':
  # A beige desktop chassis and the green phosphor DOS prompt.
  box(0,-1.399,0,4.127,1.124,2.644,buff,.082)
  for i in range(10):box(-1.817+i*.138,-1.371,1.33,.066,.616,.052,graphite)
  box(.798,-1.268,1.363,1.951,.438,.123,steel)
  box(.708,-1.248,1.435,1.586,.099,.048,black)
  disc(1.617,-1.676,1.346,.097,.073,mint)
  box(0,-.737,0,2.687,.312,1.724,steel)
  box(0,.818,-.226,3.161,2.534,1.846,buff,.21)
  box(0,.787,.486,3.707,2.815,1.224,cream,.173)
  signal_frame(0,.857,.952,3.263,2.283,graphite)
  stamp(-.201,1.167,1.382,'C:'+chr(92)+'>_',.889,mint)
  for i in range(6):box(-1.379+i*.144,-.33,1.129,.066,.153,.047,steel)
  disc(1.42,-.324,1.138,.104,.092,green)
 elif k=='siliconlens':
  root.rotation_euler=(-.271,-.284,.237)
  processor_board(-.175,.114,0,1.056,-.051,ruby)
  for i in range(3):
   box(-.178,.596-i*.434,.599,1.229,.18,.113,[honey,red,azure][i])
  locator(.149,.114,.867,1.04)
 elif k=='privatesafe':
  # Two-tone hardware wallet with a recessed tamper seal and a shutter.
  box(0,0,0,3.863,3.079,1.746,graphite,.183)
  box(0,0,.864,3.671,2.941,.193,nickel,.096)
  box(0,0,1.001,3.376,2.663,.286,orange,.126)
  for i in [-1,1]:
   box(-1.723,i*.789,1.161,.303,.723,.326,steel,.11)
   pin(1.455,i*1.113,1.157)
  knob(-.396,0,1.164,1.059,graphite)
  box(1.016,0,1.204,.463,1.716,.211,black)
  box(1.02,.239,1.344,.553,1.042,.251,aluminium)
  for i in range(5):box(1.026,-.047+i*.142,1.473,.378,.044,.042,steel)
 elif k=='jvmpanel':
  matrixpanel(0,.326,0,4.24,2.945)
  for j,c in enumerate([mint,orange,ice]):graph(0,.819-j*.581,.511,3.529,1.024,c,32,j*1.648)
  box(0,-1.333,0,4.184,.852,.697,steel)
  for i in range(3):knob(-1.51+i*.829,-1.339,.392,.374,navy,.981*i)
  for i in range(5):box(1.013+.185*i,-1.369,.374,.124,.331,.176,mint if i<4 else honey)
 elif k=='jvmdiagnostic':
  for i,c in enumerate([navy,azure,aluminium,orange]):
   sub(-.413,-1.197+i*.754,0,.014*i)
   box(0,0,0,3.119,.616,1.841,c)
   for j in range(3):disc(-1.238+j*.324,0,.944,.089,.071,mint)
   box(.414,0,.95,1.637,.158,.085,ink)
   pop()
  spanner(1.06,-.117,1.388,-.431,1.103,nickel)
 elif k=='usbdebug':
  mobile_case(.734,.161,0,.926,-.117,emerald)
  wire([(-1.38,-.435,.665),(-1.38,-1.59,.665),(-.858,-2.159,.665),(.089,-2.159,.665),(.496,-1.838,.665)],.133,black)
  sub(-1.363,.526,.692,.028,.666)
  usb_shell(nickel)
  stamp(0,-.485,.519,'>_',.989,mint)
  pop()
  box(.572,-1.816,.321,.479,.536,.868,graphite)
 elif k=='cloudterminal':
  server_unit(0,-1.312,0,navy)
  for x,y,r in [(-1.193,.57,.901),(-.167,1.121,1.231),(1.039,.609,.948),(.072,.35,.863)]:
   ball(x,y,.132,r,aluminium)
  signal_frame(0,.573,1.082,2.87,1.619,graphite)
  stamp(0,.607,1.536,'>_',1.553,orange)
 elif k=='tensorstack':
  root.rotation_euler=(-.278,-.37,-.091)
  processor_board(0,0,0,1.028,0,navy)
  for i,ny in enumerate([2,3,2]):
   for j in range(ny):
    x=(i-1)*1.324;y=(j-(ny-1)/2)*1.322
    if i:
     for k2 in range(5-ny):line(x,y,x-1.324,(k2-(4-ny)/2)*1.322,.711,.071,nickel)
    ball(x,y,.773,.373,[mint,porcelain,lilac][i])
 elif k=='runningpatch':
  processor_board(.071,0,0,1.049,.071,emerald)
  sub(0,0,.696,.585)
  box(0,0,0,1.393,4.377,.303,buff,.149)
  box(0,0,.157,1.208,1.939,.126,cream)
  for i in [-1,1]:
   for j in range(3):
    for h in range(2):disc(-.385+j*.385,i*(1.379+.356*h),.16,.064,.019,oak)
  graph(0,0,.247,1.081,1.566,ruby,15)
  pop()
 elif k=='browsertest':
  sash(0,.317,0,1.094,azure,.053,'photo')
  ring(.227,-.577,.646,1.583,.215,black)
  for i in range(3):
   a=-pi/2+i*2*pi/3
   line(.229,-.577,.229+1.471*cos(a),-.577+1.471*sin(a),.65,.348,nickel)
  knob(.229,-.577,.718,.646,navy)
 else:
  box(0,0,0,4.111,2.638,.788,orange,.312)
  signal_frame(0,.201,.298,3.676,1.574,ink)
  stamp(0,.239,.749,'284 193',.653,mint)
  for j in range(3):box(-.533+j*.541,-.876,.446,.416,.276,.171,steel)
  ring(2.116,.155,0,.614,.083,nickel)
 frame_object()

@register('wineclock directtest oleinspector cabextract imageviewer removerkit webhost voicecheck offlinepatch')
def builtin_application(k):
 root.rotation_euler=(.233,-.322,.033)
 if k=='wineclock':
  # Four digits on two modules with independent tilt stands.
  vintage_clock(0,.244,0,1.046)
  box(0,-1.323,.148,4.69,.337,1.918,navy)
  for i in range(3):box(-1.183+.394*i,1.655,0,.305,.205,.677,steel)
  disc(1.827,-1.29,1.108,.097,.082,green)
 elif k=='directtest':
  # Graphics test pattern and a pair of meter probes.
  display(-.406,.344,-.025,.917,'calibrate')
  box(.963,-.65,.598,1.91,2.983,.613,honey,.129)
  signal_frame(.963,.216,.885,1.754,1.071,graphite)
  stamp(.963,.216,1.337,'60',.842,mint)
  knob(.963,-.841,.921,.633,graphite,.938)
  for i in [-1,1]:
   disc(.962+.519*i,-1.721,.982,.181,.178,red if i>0 else black)
 elif k=='oleinspector':
  root.rotation_euler=(-.241,-.299,.036)
  for i,x in enumerate([-1.12,.512]):
   for j,y in enumerate([-.859,.831]):
    box(x,y,0,1.521,1.529,.683,[azure,mint,orange,ruby][i*2+j])
    for a in [-1,1]:
     for d in [-1,1]:disc(x+a*.333,y+d*.333,.394,.198,.217,nickel)
  locator(.235,-.055,.982,.934)
 elif k=='cabextract':
  box(0,.208,-.333,3.897,3.288,2.331,teal,.113)
  for i in range(2):
   box(0,1.313-.896*i,.917,3.672,.774,.352,steel)
   box(0,1.313-.896*i,1.132,.944,.236,.141,black)
   box(0,1.396-.896*i,1.205,1.012,.139,.171,aluminium)
  box(0,-.991,1.032,3.57,.181,2.739,steel)
  for i in range(5):box(-1.22+i*.604,-.701,1.46,.541,.437,1.479,[lilac,buff,mint,orange,cream][i])
  box(0,-.666,2.244,3.721,.881,.22,aluminium)
  dart(0,-.268,2.727,pi/2,.684,indigo)
 elif k=='imageviewer':
  print_mount(-.066,.254,0,.942,.149)
  sub(.309,-.614,.492,-.118,.87)
  box(0,0,0,4.15,3.352,.21,black)
  print_photo(0,.142,.157,3.954,2.817,photograph('Northan_lights_by_mizuno.webp'))
  for i in range(16):box(-1.789+.239*i,-1.532,.116,.116,.176,.069,nickel)
  pop()
 elif k=='removerkit':
  toolbox(-.243,.477,-.431,.94,ruby)
  spanner(-.638,-.355,1.299,.752,1.087,nickel)
  spanner(.637,-.358,1.613,-.751,1.087,nickel)
  disc(.122,-.906,1.935,.304,.203,brass)
  pin(.113,-.901,2.043)
 elif k=='webhost':
  sash(-.247,.302,0,1.094,emerald,.028,'code')
  gear(.989,-.763,.675,1.271,brass)
  disc(.989,-.763,.866,.593,.261,graphite)
  stamp(1.002,-.759,1.017,'<>',.747,mint)
 elif k=='voicecheck':
  cabinet_speaker(-.991,.265,0,.943)
  fader(1.001,.094,.373,.422,orange)
  box(1.004,.154,.059,1.731,3.435,.51,graphite)
  for i in range(7):box(1.584,-1.026+.352*i,.341,.228,.268,.111,(mint if i<4 else honey if i<6 else red))
 else:
  bundle(-.313,.028,-.397,1.132,buff)
  gear(.632,.441,1.45,1.409,steel)
  dart(.806,-.455,1.961,pi/2,.762,emerald)
 frame_object()
