"""Violet application models. Run from the project root with bpy."""
from pathlib import Path
exec(Path(__file__).with_name('studio.py').read_text())
outdir='build/masters'
Path(outdir).mkdir(exist_ok=True,parents=True)
s.render.resolution_x=s.render.resolution_y=384
s.cycles.samples=24
s.render.threads_mode='FIXED'
s.render.threads=6
blue=mat('1553ad',.22)
orange=mat('ff5809',.1)
azure=mat('1880c6',.27)
emerald=mat('11784f',.1)
navy=mat('172b48',.4)
ruby=mat('bf192c',.17)
honey=mat('ffc338',.15)
cream=stock('f3f2e8')
graphite=mat('343948',.78,.35)
nickel=mat('c0cad7',.97,.28)
copper=mat('c26635',.88,.26)
sin,cos=m.sin,m.cos
def text(x,y,z,t,h,c=white,font='Sans-Bold'):
 return typography(x,y,z,t,h,c,font)
def dial(r=2.17,c=navy):
 disc(0,0,-.21,r,.42,steel,.095)
 disc(0,0,.01,r-.04,.12,nickel)
 disc(0,0,.075,r-.14,.06,c)
 ring(0,0,.12,r-.12,.047,silver)
 ring(0,0,.12,r-.33,.012,brass)
 for i in range(60):
  a=i*pi/30
  box((r-.232)*sin(a),(r-.232)*cos(a),.12,.024,.16 if i%5==0 else .075,.019,white if i%5==0 else silver,.003,-a)
def paintbrush(x,y,rot):
 global g
 parent=g;g=group(g,(x,y,.61),(0,0,rot))
 for bottom,top,l,r,c in [(-1.86,.56,.039,.122,walnut),(.56,1.12,.13,.149,silver),(1.12,1.96,.146,.005,ink)]:
  b.ops.mesh.primitive_cone_add(vertices=48,radius1=l,radius2=r,depth=top-bottom,location=(0,(top+bottom)/2,0))
  finish(c,.01).rotation_euler.x=-pi/2
 for j in range(7):
  x=(j-3)*.031
  wire([(x,1.12,.089),(x*.86,1.39,.087),(x*.14,1.874,.016)],.009,walnut)
 for yy in [.59,.66,.95,1.06]:
  ring(0,yy,0,.138,.012,brass).rotation_euler.x=pi/2
 g=parent

def cone():
 global g
 box(0,-1.78,0,3.76,3.53,.31,orange,.14).rotation_euler.x=pi/2
 for i in range(2):
  box(0,-1.931+i*.078,0,3.65,3.49,.05,black if not i else orange).rotation_euler.x=pi/2
 for a,d,c in [(0,.2,orange),(.2,.36,cream),(.36,.55,orange),(.55,.71,cream),(.71,1,orange)]:
  b.ops.mesh.primitive_cone_add(vertices=96,radius1=1.55-a*1.28,radius2=1.55-d*1.28,depth=3.69*(d-a),location=(0,-1.64+(a+d)*1.845,0))
  o=finish(c,.012)
  o.rotation_euler.x=-pi/2
  for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
 for y,r,c in [(2.052,.24,orange),(-1.57,1.54,orange),(-1.52,1.49,orange)]:
  ring(0,y,0,r,.057,c).rotation_euler.x=pi/2
 disc(0,2.055,0,.19,.02,black).rotation_euler.x=pi/2

def mpv():
 disc(0,0,0,2.21,.43,graphite,.087)
 ring(0,0,.21,2.105,.071,silver)
 disc(0,0,.22,1.98,.1,deep)
 for i in range(12):ring(0,0,.274,1.53+i*.035,.009,lilac)
 disc(0,0,.33,1.43,.19,black)
 ring(0,0,.42,1.346,.045,steel)
 slab([(-.5,-.87),(-.5,.87),(.94,0)],.18,silver).location.z=.493

def gear(x,y,z,r,c):
 # Cut teeth and a recessed hub.
 pts=[]
 for i in range(14):
  for j,f in [(0,.848),(.15,.848),(.26,1),(.68,1),(.79,.848)]:
   a=(i+j)*pi/7
   pts.append((x+f*r*cos(a),y+f*r*sin(a)))
 slab(pts,.218,c,.031).location.z=z
 disc(x,y,z+.12,r*.62,.079,graphite)
 ring(x,y,z+.164,r*.62,.031,nickel)
 for j in range(6):
  a=j*pi/3
  box(x+.43*r*cos(a),y+.43*r*sin(a),z+.164,.41*r,.14*r,.084,c,.023,a)
 disc(x,y,z+.189,r*.32,.165,c)
 disc(x,y,z+.278,r*.173,.037,black)
 ring(x,y,z+.294,r*.206,.022*r,brass)
 for j in range(6):
  a=j*pi/3
  disc(x+.744*r*cos(a),y+.744*r*sin(a),z+.113,.045*r,.019,graphite,.004)
exec(Path(__file__).with_name("objects.py").read_text())
def brand(key):
 if key=='torbrowser':return onion()
 if key=="firefox":return firefox()
 if key=="telegram-desktop_telegram-desktop":return telegram()
 if key=="thunderbird":return thunderbird()
 if key in ['google-chrome','chromium_chromium','steam','slack']:mechanics(key)
 elif key=='vlc':
  root.rotation_euler=(.244,-.35,0)
  root.scale=(.93,)*3
  cone()
 elif key=='mpv':mpv()
 elif key=='net.minetest.minetest':
  root.rotation_euler=(-.842,-.541,-.422)
  for j in range(7):
   for i in range(7):
    h=1 if i<3 else .83
    c=mat(['619729','749834','487721'][(i+j*3+i*j)%3]) if i!=3 else azure
    box((i-3)*.43,(j-3)*.43,0,.433,.433,h*2,c,.01)
  for i in range(7):
   for j in range(4):
    box((i-3)*.43,-1.52,-.75+j*.413,.424,.03,.41,walnut if (i+j)%3 else copper,.009)
    box(1.515,(i-3)*.43,-.75+j*.37,.03,.421,.37,walnut if (i+j)%2 else copper,.009)
  box(-.63,.24,1.4,.22,.22,.85,walnut)
  box(-.63,.24,1.93,.87,.87,.83,emerald)
 else:
  artbench(key)

def produce(keys,fn):
 for k in keys:
  if len(sys.argv)>1 and k not in sys.argv:continue
  if len(sys.argv)==1 and Path(outdir,k+'.png').exists():continue
  start(-.18,-.29,.072)
  fn(k)
  save(k)
produce('firefox google-chrome chromium_chromium steam vlc mpv torbrowser slack telegram-desktop_telegram-desktop thunderbird gimp org.inkscape.Inkscape discord_discord freecad_freecad vim pulsar audacity transmission-qt sparrowwallet-Sparrow net.minetest.minetest'.split(),brand)

office={'base':(deep,'DB'),'calc':(emerald,'Σ'),'draw':(honey,'✦'),'impress':(orange,'▶'),'math':(ruby,'∫'),'startcenter':(graphite,'LO'),'writer':(blue,'W'),'pdf':(ruby,'PDF'),'tex':(navy,'TeX'),'prerex':(teal,'TeX'),'vprerex':(blue,'TeX'),'dia':(azure,'D'),'kwrite':(lilac,'K'),'logs':(steel,'LOG'),'textedit':(teal,'Aa'),'font':(walnut,'Aa'),'chars':(deep,'Ω'),'fontforge':(copper,'F'),'help':(navy,'?'),'info':(blue,'i'),'bookmarks':(ruby,'★'),'clipboard':(brass,'✓')}
def page(k):
 if k in ['fontforge','chars','help']:return type_tool(k)
 c,tag=office[k]
 root.rotation_euler=(-.24,-.26,.136)
 cover=k in ['help','info','tex','font','fontforge','bookmarks','chars']
 box(0,0,0,3.38,4.17,.25,c,.055)
 box(.056,0,.166,3.206,4.012,.16,buff,.012)
 for j in range(3):box(.058,0,.25+j*.024,3.162-j*.014,3.976-j*.021,.02,cream,.005,j*.006)
 if cover:
  box(0,0,.362,3.35,4.15,.1,surface(c.copy(),'linen'),.037)
  box(-1.415,0,.212,.374,4.17,.45,c,.08)
  for y in [-1.72,-1.6,1.6,1.72]:box(-1.42,y,.438,.37,.047,.02,brass)
  for x in [-1.04,1.46]:box(x,0,.42,.026,3.73,.01,brass)
  for y in [-1.853,1.853]:box(.21,y,.42,2.5,.026,.01,brass)
  text(.209,.205,.433,tag,2.3 if len(tag)<2 else 1.36,cream,'Serif-Bold')
  text(.21,-1.267,.436,dict(font='SPECIMEN',fontforge='FONTFORGE',chars='UNICODE',tex='REFERENCE',bookmarks='BOOKMARKS',help='HANDBOOK',info='MANUAL')[k],.239,brass)
  if k in ['fontforge','font']:paintbrush(1.35,-.37,-.39)
  return
 box(-1.55,0,.33,.247,4.15,.08,c)
 if k in ['kwrite','textedit','writer','pdf']:
  printed_page(.144,-.08,.334,2.59,3.61)
  if k!='pdf':paintbrush(1.422,-.488,-.327)
 elif k=='calc':
  for i in range(9):box(-1.215+i*.32,0,.328,.018,3.39,.009,steel)
  for i in range(15):box(.064,i*.24-1.68,.33,2.58,.015,.012,steel)
  for j in range(5):
   for i in range(6):text(-.715+i*.32,1.312-.239*j,.35,str((i+3)*(j+5)),.16,ink,'SansMono')
  for i,h in enumerate([.54,1,.78,1.48,1.22,1.69]):
   box(-.876+i*.369,-1.671+h/2,.417,.254,h,.164,c if i!=5 else honey,.013)
 elif k=='math':
  for i,t in enumerate(['∫ x² dx','x³ / 3 + C','Σ  π  √2']):text(.173,.746-i*.65,.334,t,.525,ink,'Serif')
 elif k in ['dia','prerex','vprerex']:
  for x in [-.816,.12,1.056]:
   for y in [-.65,.54]:
    line(.12,y+.56,x,y,.335,.04,graphite)
    line(x,y,.12,y-.53,.335,.04,graphite)
    box(x,y,.4,.696,.355,.118,c,.037)
   disc(.12,-1.225,.391,.237,.113,ruby)
  if k=='vprerex':paintbrush(1.36,-.35,-.3)
 elif k=='impress':
  for j,col in enumerate([orange,blue,honey]):
   pts=[(.09,-.177)]+[(.09+1.153*cos(t*.05+j*2*pi/3),-.177+1.153*sin(t*.05+j*2*pi/3)) for t in range(43)]
   slab(pts,.18,col,.014).location.z=.423
 elif k=='draw':
  box(.223,.24,.361,1.737,1.666,.075,azure,.018,.29)
  disc(-.49,-.61,.458,.687,.137,ruby)
  paintbrush(.92,-.34,-.47)
 elif k=='base':
  for j in range(3):
   o=disc(.169,-.81+.604*j,.65,.796,.53,c)
   o.rotation_euler.x=-1.24
   ring(.169,-.57+.604*j,.732,.771,.043,silver).rotation_euler.x=-1.24
   disc(-.08,-.884+.604*j,1.45,.054,.045,green)
 elif k=='startcenter':
  for i,col in enumerate([blue,emerald,orange,honey,deep,ruby]):box(-.39+i%2,.847-i//2*.98,.361,.82,.841,.066,col)
 else:
  for j in range(13):
   box(.112,1.25-j*.218,.338,2.55,.019,.008,steel)
   if k=='logs':text(.123,1.349-j*.218,.341,f'10:{j+12}   system   {12334+j}',.147,ink,'SansMono')
   elif j%3==1:text(-1,1.407-j*.218,.359,'✓',.358,emerald)
  if k=='clipboard':box(.06,1.908,.404,1.4,.531,.18,silver)
 box(-.879,1.45,.417,1.599,.788,.145,c,.029)
 text(-.88,1.461,.495,tag,.595,white if k!='draw' else ink)
produce(office,page)

def display(k):
 global g
 c={'xterm':cream,'uxterm':navy,'terminal':steel,'htop':graphite,'monitor':nickel,'gnome-monitor':navy,'ghostty':nickel,'praat':buff,'lagrange':steel,'screen':dark,'image':nickel,'eog':graphite,'kdenlive':black,'runner':nickel,'phoenix':steel,'gsconnect':steel}.get(k,nickel)
 root.rotation_euler=(-.117,-.249,.021)
 box(0,.28,0,4.44,3.35,.51,c,.105)
 box(0,.37,.25,4.251,2.908,.069,black)
 box(0,.37,.29,4.029,2.698,.035,antireflective('091928'))
 box(0,-1.596,-.22,1.17,.799,.47,steel)
 box(0,-1.985,.05,2.479,.149,1.29,c)
 disc(1.93,-1.239,.267,.042,.025,green)
 for j in range(5):box(-1.913+.087*j,-1.23,.265,.028,.117,.013,black)
 if k in ['monitor','gnome-monitor','praat','htop']:
  for i in range(13):box(-1.867+.311*i,.355,.318,.013,2.356,.01,steel)
  for i in range(9):box(0,-.816+.291*i,.318,3.741,.013,.01,steel)
  if k=='htop':
   for i in range(8):
    text(-1.58,1.36-i*.284,.34,str(i+1),.26,white,'SansMono')
    for j in range((i*5)%13+3):box(-1.221+j*.187,1.36-i*.284,.348,.139,.192,.033,green if j<8 else honey if j<12 else red)
  else:
   def trace(i):
    return .33+(.92*sin(i*.81)*cos(i*.137) if k=='praat' else .2*sin(i*.324)+.71*sin(i*.13)+.124*cos(i*.92) if k=='gnome-monitor' else [.0,.0,.0,.0,.0,.04,.31,-.28,1.12,-1,.4,.0,.0,.0,.0,.0,.0,.0][i%18])
   for i in range(54):line(i*.068-1.836,trace(i),(i+1)*.068-1.836,trace(i+1),.362,.066,green if k=='monitor' else ice if k=='gnome-monitor' else honey)
 elif k in ['image','eog','screen','kdenlive','gsconnect']:
  print_photo(0,.37,.319,4.02,2.677,photograph('Northan_lights_by_mizuno.webp' if k in ['eog','kdenlive','gsconnect'] else 'Clouds_by_Tibor_Mokanszki.jpg'))
  if k=='image':paintbrush(1.16,-.278,-.503)
  if k=='eog':
   ring(.81,-.352,.52,.858,.114,silver)
   line(1.392,-.986,2.118,-1.901,.52,.287,walnut)
  if k=='kdenlive':
   box(0,-.942,.471,4.29,1.819,.165,black)
   for j in range(2):
    for i in range(15):box(-1.97+i*.28,-1.659+j*1.42,.56,.142,.168,.024,cream,.006)
   for i in range(3):box(-1.39+i*1.39,-.943,.596,1.272,1.051,.081,navy if i!=1 else azure)
   slab([(-.49,-1.319),(-.49,.94),(1.21,-.18)],.157,silver).location.z=.772
  if k=='gsconnect':
   box(1.34,-.794,.475,1.268,2.438,.359,nickel,.082)
   box(1.34,-.754,.659,1.133,2.064,.044,navy)
   print_photo(1.34,-.754,.693,1.054,1.976,photograph('Northan_lights_by_mizuno.webp'))
 elif k=='ghostty':
  disc(0,1.877,.265,.053,.028,graphite)
  disc(.016,1.884,.281,.024,.012,ice)
  for i in range(5):box(1.121+i*.139,-1.231,.278,.087,.034,.027,graphite)
  for i in [-1,1]:box(.997*i,-2.071,.06,.337,.063,.841,black)
  for j in range(24):box(0,-.891+j*.109,.317,3.956,.015,.011,navy)
  text(-.758,.441,.343,'>_',1.693,ice,'SansMono-Bold')
  for j in range(4):box(1.223,.997-j*.458,.339,.595,.099,.028,[lilac,azure,ice,green][j])
 elif k=='lagrange':
  ball(.09,.382,.71,.866,azure)
  ring(.08,.391,.72,1.357,.053,brass).rotation_euler=(1.325,0,.378)
  for i in range(11):disc(1.769*cos(i*8),.361+1.096*sin(i*5),.349,.049,.034,white)
 else:
  text(-.684,.521,.321,{'xterm':'xterm','uxterm':'UTF-8','terminal':'$_','runner':'Run…','phoenix':'PX'}[k],.664,green if k=='xterm' else ice if k=='uxterm' else white,'SansMono-Bold')
  box(-1.508,-.379,.345,.381,.106,.036,green)
produce('xterm uxterm terminal htop monitor gnome-monitor ghostty praat lagrange screen image eog kdenlive runner phoenix gsconnect'.split(),display)

def safe(k):
 if k in ['software','update']:return parcel(k=='update')
 if k=='emoji':return type_tray()
 if k in ['settings','software','tor-settings','gnome-settings','drivers']:
  if k=='tor-settings':onion()
  else:
   c={'settings':graphite,'software':deep,'gnome-settings':navy,'drivers':emerald}[k]
   box(0,0,0,3.982,3.982,.42,nickel,.102)
   box(0,0,.174,3.763,3.763,.183,c)
   for i in range(17):box(0,i*.194-1.552,.273,3.38,.083,.042,black,.013)
   for x in [-1.8,1.8]:
    for y in [-1.8,1.8]:screw(x,y,.27)
   gear(-.524,.457,.435,1.432,silver if k!='drivers' else brass)
  gear(1.036,-.966,.656,1.124,brass if k!='gnome-settings' else silver)
 elif k in ['wallet','id','eid','keys']:
  if k=='keys':
   ring(.888,1.083,.148,.887,.258,brass)
   ring(.888,1.083,.322,.886,.089,gold)
   line(.315,.466,-1.957,-1.852,.178,.518,brass)
   line(.246,.315,-1.825,-1.788,.432,.058,walnut)
   for j in range(3):line(-1.879+j*.378,-1.805+j*.378,-1.354+j*.378,-2.28+j*.378,.175,.273,brass)
   return
  if k=='wallet':
   box(0,0,0,4.32,3.154,.541,surface(stock('683322'),'linen'),.138)
   for i in range(3):box(-.268+i*.276,1.291+i*.166,-.086,2.967,.989,.059,[cream,blue,brass][i],.06,i*.066)
   for i in range(24):
    for y in [-1.417,1.424]:box(-1.911+i*.166,y,.282,.102,.027,.017,buff,.005)
   box(1.515,0,.352,1.491,.891,.197,walnut,.09)
   disc(1.219,0,.465,.278,.111,brass)
   ring(1.219,0,.523,.212,.019,silver)
   text(-.778,.117,.286,'K',1.724,brass,'Serif-Bold')
  else:
   box(0,0,0,4.348,2.854,.181,cream,.097)
   box(0,.99,.103,4.221,.644,.027,blue if k=='id' else navy)
   if k=='eid':
    for i in range(4):
     wire([(.405+(.187+i*.211)*cos(j*.063),-.253+(.187+i*.211)*sin(j*.063),.162) for j in range(-16,17)],.047,blue)
   else:
    for i in range(4):box(.977,.324-i*.224,.151,1.638-i*.153,.057,.041,steel)
    wire([(.114+i*.032,-.794+.261*sin(i*.57)*cos(i*.274),.208) for i in range(51)],.032,blue)
   box(-1.072,-.306,.129,1.124,.915,.067,brass,.062)
   for i in [-1,1]:
    box(-1.072+.209*i,-.306,.167,.024,.876,.013,walnut)
    box(-1.072,-.306+.159*i,.169,1.109,.023,.013,walnut)
   text(-.916,1,.124,'eID' if k=='eid' else 'DigiDoc4',.467)
 elif k in ['chip','firmware','update','bug','deskey']:
  col={'chip':emerald,'firmware':navy,'update':deep,'bug':ruby,'deskey':steel}[k]
  box(0,0,0,3.921,3.883,.263,col,.079)
  for x in [-1.717,1.717]:
   for y in [-1.717,1.717]:screw(x,y,.14)
  for i in range(13):
   for j in [-1,1]:
    v=i*.188-1.128
    box(v,1.472*j,.162,.084,.663,.063,brass)
    box(1.472*j,v,.162,.663,.084,.063,brass)
  box(0,0,.31,2.601,2.601,.336,black,.076)
  disc(-1.031,1.03,.479,.104,.024,steel)
  if k in ['firmware','update']:
   slab([(-.877,.069),(0,.942),(.877,.069),(.328,.069),(.328,-.832),(-.328,-.832),(-.328,.069)],.142,silver).location.z=.57
  elif k=='bug':
   slab([(-1.109,-.891),(1.109,-.891),(0,1.142)],.133,honey,.065).location.z=.571
   text(0,-.193,.649,'!',1.79,black)
  else:text(0,0,.489,'CPU' if k=='chip' else 'DES',.871,silver)
 elif k=='baobab':
  for j,c in enumerate([emerald,azure,honey,ruby]):
   pts=[(0,0)]+[(2.113*cos(i*pi/64),2.113*sin(i*pi/64)) for i in range([0,60,96,115][j],[61,97,116,129][j])]
   slab(pts,.387,c,.053).location.z=j*.112
  ring(0,0,.35,1.149,.034,cream)
  disc(0,0,.441,.797,.449,graphite)
  ring(0,0,.677,.708,.037,silver)
 elif k in ['discover','store']:
  c=azure if k=='discover' else orange
  for z in [-.41,.41]:ring(0,.957,z,.992,.103,brass)
  box(0,-.544,0,3.516,3.116,.907,c,.059)
  for x in [-.992,.992]:disc(x,.754,.478,.161,.067,brass)
  if k=='discover':
   ring(-.232,-.249,.591,.784,.133,silver)
   ball(-.232,-.249,.532,.706,mat('19498c',.219,.152)).scale.z=.244
   line(.309,-.871,1.187,-1.743,.586,.281,walnut)
  else:
   box(0,-.567,.522,1.916,1.594,.115,buff)
   box(0,-.567,.61,.447,1.579,.049,walnut)
   for i in range(9):box(-.818+i*.069,-1.1,.601,.032,.282,.016,ink)
 elif k in ['nautilus','menu']:
  box(0,0,0,3.585,3.922,1.216,steel,.089)
  for i in range(3):
   y=i*1.22-1.22
   box(0,y,.681,3.376,1.143,.231,[ruby,honey,emerald][i] if k=='menu' else blue)
   box(0,y,.839,1.714,.539,.141,nickel)
   box(0,y,.915,1.486,.37,.014,cream)
   text(0,y,.932,['A – F','G – O','P – Z'][2-i] if k=='menu' else ['03','02','01'][i],.307,ink)
   for x in [-1.411,1.411]:screw(x,y,.807)
 elif k=='network':
  for j in [-1,1]:
   line(j*1.613,-1.312,j*1.914,1.997,-.401,.192,graphite)
   box(j*1.606,-.434,-.422,.321,1.517,.434,black,.076)
  box(0,-1.158,0,4.265,1.397,1.476,nickel,.128)
  box(0,-1.208,.742,4.082,.916,.069,navy)
  for i in range(6):disc(-1.64+i*.347,-1.155,.805,.09,.056,green if i<4 else steel)
  text(1.257,-1.16,.786,'LAN',.328)
  for j in range(3):
   r=1.611-.478*j
   pts=[(ri*cos(i*pi/48),ri*sin(i*pi/48)-.103) for ri,ran in [(r,range(11,38)),(r-.235,range(37,10,-1))] for i in ran]
   slab(pts,.181,ice,.029).location.z=.182
  disc(0,-.147,.186,.217,.198,azure)
produce('settings software tor-settings gnome-settings drivers wallet id eid keys chip firmware update bug deskey baobab discover store nautilus menu emoji network'.split(),safe)

produce('waydroid virtual igdm java-editor java-select java-emu java-remove java-update'.split(),handset)

def misc(k):
 if k=='speed':
  dial()
  for j in range(9):
   a=(j-4)*.577
   text(1.519*sin(a),1.519*cos(a),.139,str(40*j),.343,ruby if j>6 else cream)
  line(-.24,-.25,1.286,1.091,.261,.157,red)
  disc(0,0,.362,.237,.168,nickel)
  text(0,-.817,.128,'SA  2',.598,honey,'Sans-Bold')
 elif k=='printer':
  box(0,1.072,-.437,3.07,2.312,.131,cream)
  box(0,0,0,4.326,2.338,1.322,nickel,.128)
  box(0,-.297,.624,3.674,1.122,.224,black)
  disc(1.791,.763,.692,.126,.049,green)
  printed_page(0,-1.242,.854,2.715,1.841)
  box(0,-1.242,.815,2.809,1.93,.072,cream)
 elif k=='mouse':
  o=ball(0,0,0,1.413,graphite)
  o.scale=(1,1.54,.667)
  o=ball(0,0,.209,1.349,silver)
  o.scale=(1,1.548,.655)
  for i in range(17):
   a=i*pi/36
   line(0,2.1*sin(a),0,2.1*sin(a+.09),.216+.897*cos(a),.043,black)
  ball(0,.848,.992,.172,black).scale.y=2.382
  for j in range(7):box(0,.568+j*.086,1.115,.236,.03,.051,steel)
 elif k=='bluetooth':
  disc(0,0,0,1.664,.359,nickel).scale.y=1.351
  disc(0,0,.182,1.56,.109,blue).scale.y=1.356
  pts=[(-.868,.826),(.757,-.779),(0,-1.486),(0,1.486),(.757,.779),(-.868,-.826)]
  for a,d in zip(pts,pts[1:]):line(*a,*d,.335,.189,cream)
 elif k=='power':
  dial(2.147,black)
  for i in range(8,65):
   a=i*pi/36
   line(1.27*sin(a),1.27*cos(a),1.27*sin(a+.093),1.27*cos(a+.093),.209,.233,green)
  line(0,1.536,0,.123,.209,.246,green)
 elif k=='battery':
  box(0,0,.048,3.998,2.482,.596,graphite,.134)
  box(2.045,0,.048,.421,1.137,.463,nickel)
  for j in range(4):box(-1.329+j*.892,0,.361,.817,2.014,.113,emerald if j<3 else steel)
  slab([(-.052,1.824),(-.855,-.153),(-.114,-.153),(-.417,-1.788),(.922,.347),(.123,.347),(.594,1.824)],.136,honey).location.z=.514
 elif k=='remove':
  disc(0,0,0,2.16,.383,nickel)
  disc(0,0,.211,1.99,.128,ruby)
  box(0,0,.33,3.175,.669,.137,white)
 elif k=='sound':
  box(0,0,0,2.966,4.036,1.619,walnut,.083)
  box(0,0,.797,2.835,3.914,.211,black,.044)
  for y,r in [(-.636,1.143),(1.117,.565)]:
   disc(0,y,.927,r,.123,steel)
   ring(0,y,1.008,r*.911,.079,nickel)
   disc(0,y,1.049,.807*r,.121,graphite)
   for i in range(5):ring(0,y,1.115,(.486+.06*i)*r,.022,black)
   ball(0,y,1.094,r*.397,brass).scale.z=.61
  for x in [-1.26,1.26]:
   for y in [-1.795,1.795]:screw(x,y,.916)
 elif k=='java':
  box(0,0,0,3.622,3.943,.438,ruby,.058)
  text(0,0,.223,'Java',1.168,cream,'Serif-Bold')
 elif k=='usb':
  box(0,-.647,0,2.101,3.071,.808,graphite,.126)
  box(0,1.444,0,1.795,1.491,.653,silver)
  for x in [-.464,.464]:box(x,1.625,.334,.321,.307,.029,black)
  disc(0,-1.694,.427,.103,.05,green)
  text(0,-.528,.413,'USB',.686,nickel)
 elif k=='people':
  box(0,0,0,3.126,4.065,.331,teal,.067)
  for j in range(4):
   box(1.598,1.414-j*.884,.019,.559,.676,.189,[ruby,honey,emerald,azure][j])
   text(1.707,1.414-j*.884,.124,'ADMT'[j],.33,cream)
  for j in range(7):ring(-1.431,-1.599+.534*j,.146,.346,.048,silver).rotation_euler.x=1.093
  text(.129,.149,.189,'@',2.235,silver)
produce('speed printer mouse bluetooth power battery remove sound java usb people'.split(),misc)
exec(Path(__file__).with_name('hardware.py').read_text())
def keyboard(k):
 global aluminium
 aluminium=grain('bcc2c9' if k=='keyboard' else '4f515d',(3,170,5),.72,.31)
 root.rotation_euler=(-.49,-.145,.19)
 root.scale=(1.133,)*3
 programmer_dvorak()
 if k!='keyboard':
  disc(.994,-.742,.487,.706,.19,blue if k=='typing' else emerald)
  ring(.994,-.742,.581,.681,.046,silver)
  text(.994,-.742,.591,'A' if k=='typing' else 'α',1.085)
produce(['keyboard','typing','ime'],keyboard)
def extras(k):
 if k=='folder':
  box(0,.09,-.33,4.246,3.253,.122,deep)
  box(-1.295,1.779,-.33,1.627,.486,.106,card)
  for i in range(4):box(0,.111+i*.042,i*.105-.203,4.053,3.037,.081,cream if i%2 else buff,.02,.019*i)
  front=grain('6c32ad',(11,198,3),.09,.63)
  box(0,-.344,.447,4.356,2.888,.164,front)
  for y in [-1.694,-1.612,1.019]:
   box(0,y,.542,4.323,.039,.021,lilac)
  for x in [-2.086,2.086]:
   box(x,-1.515,.548,.149,.526,.052,nickel)
   screw(x,-1.423,.59)
 elif k=='disk':
  box(0,0,0,3.42,4.101,.388,graphite,.098)
  box(0,.152,.217,3.2,3.701,.124,silver)
  for i in range(2):
   for j in range(2):box(i*1.279-.636,j*1.377-.526,.387,1.152,1.273,.157,black)
  for x in [-1.449,1.449]:
   for y in [-1.511,1.851]:screw(x,y,.322)
  for i in range(19):box(-1.363+.148*i,-1.894,.226,.088,.338,.102,brass)
  text(0,-.725,.473,'SSD',.693,nickel)
  gear(1.157,1.128,.615,1.103,brass)
 elif k=='python':
  box(0,0,0,4.122,3.517,.398,graphite,.077)
  box(0,0,.209,3.856,3.236,.091,navy)
  text(-.067,.492,.269,'>>>',1.349,honey,'SansMono-Bold')
  text(-.04,-.863,.27,'Python 3',.672,cream,'SansMono')
produce(['folder','disk','python'],extras)
