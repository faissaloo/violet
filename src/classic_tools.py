"""Standalone X11, Mesa, document and Wine utilities."""
def pixelgrid(x,y,z,pattern,sc,col,base):
 sub(x,y,z,0,sc)
 n=len(pattern)
 box(0,0,0,n+.351,n+.351,.489,steel)
 for j,row in enumerate(pattern):
  for i,v in enumerate(row):box(i-(n-1)/2,(n-1)/2-j,.268,.953,.953,.211 if v!='.' else .137,col if v!='.' else base,.064)
 pop()
def sample_font(x,y,z,sc,c):
 sub(x,y,z,.061,sc)
 box(0,0,0,3.823,3.961,.346,c)
 box(.086,0,.166,3.346,3.706,.126,paper)
 for i in [-1,1]:
  box(.088,i*.591,.238,3.021,.017,.009,steel,.002)
  pin(-1.748,i*1.626,.191,brass)
 for j,(txt,font) in enumerate([('Ag','Serif-Bold'),('Aeø','Sans-Bold'),('aBcD','SansMono-Bold')]):
  text(.066,1.124-1.168*j,.247,txt,1.341-.137*j,ink,font)
 pop()
def matrixpanel(x,y,z,w,h):
 signal_frame(x,y,z,w,h,graphite)
 gridlines(x,y,z+.437,w-.532,h-.565,steel)
def vintage_clock(x,y,z,sc):
 sub(x,y,z,0,sc)
 signal_frame(0,.096,0,4.447,2.493,aluminium)
 for j,n in enumerate([1,2,4,5]):
  x=-1.59+j*.994+(.174 if j>1 else 0)
  for u,(dx,dy,w,h) in enumerate([(0,.793,.551,.12),(.351,.414,.124,.632),(.351,-.421,.124,.638),(0,-.813,.543,.12),(-.35,-.424,.124,.628),(-.35,.413,.124,.626),(0,0,.556,.123)]):
   box(x+dx,.069+dy,.438,w,h,.089,red if str(u) in ['12','01643','5612','05623'][j] else graphite,.019)
 for y in [-.231,.441]:disc(0,y,.484,.098,.093,red)
 for x in [-1.569,1.569]:box(x,-1.209,0,.474,.166,.618,black)
 pop()

@register('bmptools resourceprobe xresources mesalab gearsbench triangles meshcube meshball cubeheads keyplate oxygenlab graphdesk metabook xmail testcalc xclipbox xtime xlogbook xeditpad pointertrack glyphs fontpick displaycurve testcard keylights xgraph rotateblock inspectpixel manualcards xprompt xsession winsetup wineshell wineprobe wineexplorer minesgame wineword wineplayer winbrowser wintask winmemo')
def heritage(k):
 s.render.resolution_x=s.render.resolution_y=320
 if k=='bmptools':
  pixelgrid(0,0,0,['##....','####..','######','####..','##..#.','.....#'],.671,navy,aluminium)
  pencil(1.026,-.354,.603,-.576,honey)
 elif k in ['resourceprobe','xresources','graphdesk']:
  if k=='resourceprobe':sash(0,.043,0,1.053,steel,.035,'list')
  if k=='xresources':display(0,.032,.004,1.046,'none')
  if k=='graphdesk':
   box(0,0,.022,4.051,3.566,.228,buff)
   gridlines(0,0,.143,3.832,3.256,silver)
  for x,y in [(0,1.126),(-1.121,-1.073),(1.191,-1.036)]:
   if y<0:line(x,y,0,1.126,.523,.13,navy if k=='graphdesk' else silver)
   disc(x,y,.577,.51,.317,azure if y>0 else indigo)
   ring(x,y,.722,.476,.051,nickel)
  if k=='resourceprobe':locator(.489,-.461,1.014,.791)
  if k=='graphdesk':pencil(1.311,.074,1.122,-.389,emerald)
 elif k=='mesalab':
  bench_meter(0,0,0,navy,1)
  gear(.898,-.568,1.511,1.142,brass)
 elif k=='gearsbench':
  root.rotation_euler=(-.442,-.438,.139)
  for x,y,r,c in [(-.947,-.57,1.633,ruby),(.051,1.623,.896,azure),(1.395,-.387,.922,emerald)]:
   gear(x,y,.015,r,c)
   disc(x,y,.382,r*.141,.422,aluminium)
 elif k=='triangles':
  for j,c in enumerate([navy,ruby,honey]):
   sub(.292*j,.091*j,.217*j,-.377+.416*j)
   plate([(-1.914,-1.459),(1.883,-1.464),(0,1.969)],0,.218,c)
   for x,y in [(-1.495,-1.237),(1.496,-1.239),(0,1.447)]:pin(x,y,.137)
   pop()
 elif k in ['meshcube','cubeheads','rotateblock']:
  root.rotation_euler=(.583,-.668,.207)
  for i,j in enumerate([-1,1] if k=='cubeheads' else [0]):
   sub(j*1.293,j*.733,0,j*.333,.628 if j else 1)
   box(0,0,0,3.342,3.342,3.342,navy if k=='meshcube' else indigo)
   for side in [-1,1]:
    for y in [-1,1]:
     box(side*1.685,y*1.685,0,.139,.139,3.583,nickel)
     box(0,side*1.685,y*1.685,3.583,.14,.14,nickel)
     box(side*1.685,0,y*1.685,.14,3.581,.14,nickel)
   for d in range(-2,3):
    box(d*.546,0,1.691,.073,3.384,.073,azure)
    box(0,d*.546,1.691,3.384,.073,.073,azure)
   pop()
  if k=='rotateblock':arc(0,0,2.203,1.331,-.8,pi,.191,brass);dart(-1.314,.014,2.252,pi/2,.412,honey)
 elif k=='meshball':
  b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=2,location=(0,0,0))
  o=finish(azure,.016)
  for i in range(3):ring(0,0,0,2.149,.047,brass).rotation_euler.x=i*pi/3
 elif k=='keyplate':
  sub(0,0,0,.21);programmer_dvorak();pop()
  locator(.476,-.141,.784,.61)
 elif k=='oxygenlab':
  for i,c in enumerate([azure,white,cyan]):ball(i*1.153-1.153,.687*(i%2),i*.489,.998,c)
  spanner(.039,-.257,1.813,-.546,.885,nickel)
 elif k in ['metabook','glyphs','fontpick','xeditpad','manualcards']:
  sample_font(-.197,0,0,1,{'metabook':ruby,'glyphs':navy,'xeditpad':steel,'manualcards':leather}.get(k,indigo))
  if k=='metabook':
   wire([(-1.364,-1.167,.536),(-.657,-.944,.536),(.41,.038,.536),(1.182,1.574,.536)],.096,azure)
   for x,y in [(-1.364,-1.167),(.41,.038),(1.182,1.574)]:box(x,y,.534,.342,.342,.246,brass)
  if k=='fontpick':pointer(1.093,-.816,.679,.734,ink)
  if k=='xeditpad':pencil(1.137,-.231,.706,-.398,azure)
  if k=='manualcards':
   for j,c in enumerate([ruby,indigo,emerald]):box(1.591,.991-.849*j,.241,.679,.701,.257,c)
   locator(.371,-.411,.685,.801)
 elif k=='xmail':
  root.rotation_euler=(.317,-.487,.051)
  box(0,-.46,0,3.811,2.234,2.276,navy,.156)
  box(0,-.461,1.157,3.637,2.08,.167,aluminium)
  box(0,.027,1.243,2.924,.416,.169,black)
  box(.056,-.433,1.527,2.377,.817,.087,cream).rotation_euler.x=-.795
  box(1.642,.938,1.356,.18,2.807,.184,ruby)
  box(1.136,2.014,1.362,1.138,.773,.151,ruby)
  pin(1.639,-.252,1.46)
 elif k=='testcalc':
  box(0,0,0,2.861,4.281,.487,navy)
  box(-.703,1.83,.263,1.209,.318,.056,leather)
  for j in range(5):box(-1.164+.238*j,1.838,.302,.016,.301,.017,nickel)
  box(0,1.152,.251,2.537,.851,.119,cream)
  stamp(0,1.162,.328,'6.283185307',.345)
  for i,t in enumerate(['sin','cos','tan','ln','7','8','9','/','4','5','6','×','1','2','3','−','0','.','=','+']):
   pad(-.964+i%4*.635,.392-i//4*.534,.311,.581,.432,orange if t=='=' else graphite if i<4 or i%4==3 else cream,t)
 elif k=='xclipbox':
  checksheet()
  for j in range(2):
   sub(.491*j,.093,.518+j*.133,-.237+j*.643)
   wire([(-.671,1.876,.021),(-.668,-1.261,.028),(-.23,-1.611,.029),(.316,-1.605,.029),(.693,-1.225,.029),(.687,1.389,.029),(.36,1.762,.029),(-.026,1.759,.029),(-.37,1.401,.029),(-.362,-.874,.029)],.096,[brass,nickel][j]);pop()
 elif k=='xtime':vintage_clock(0,0,0,1)
 elif k=='xlogbook':
  signal_frame(0,0,0,4.294,3.314,navy)
  for i in range(6):stamp(0,1.167-i*.452,.429,'[%02d] device %d'%(i+1,i*2),.385,mint if i!=2 else honey)
  hinge(0,-1.488,.781,.359,4.138,cream)
 elif k in ['pointertrack','inspectpixel']:
  matrixpanel(0,0,0,4.114,3.574)
  if k=='pointertrack':
   ring(.431,.267,.49,1.057,.167,ice)
   for i in range(4):
    a=i*pi/2
    box(.431+1.091*cos(a),.267+1.091*sin(a),.599,.863,.111,.117,honey,.03,a)
   pointer(.993,-.728,.881,.592,cream)
  else:
   for i in range(4):box(.426*(i%2),-.557*(i//2),.549,.418,.536,.081,[ruby,emerald,honey,azure][i])
   locator(.441,-.34,.771,.977)
 elif k in ['displaycurve','testcard']:
  display(0,0,0,1,'calibrate' if k=='testcard' else 'none')
  if k=='displaycurve':
   for j,c in enumerate([ruby,mint,ice]):
    wire([(-1.902+i*.192,-.874+2.253*((i/20)**(.381+j*.954)),.413) for i in range(21)],.068,c)
  else:knob(.927,-.979,.616,1.011,navy)
 elif k=='keylights':
  for j,t in enumerate(['Caps','Num','Alt']):
   keycover(-1.68+j*1.68,0,0,t,.88,graphite)
   disc(-1.641+j*1.68,.949,.057,.164,.142,green if j!=1 else ruby)
 elif k=='xgraph':
  matrixpanel(0,0,0,4.38,3.274)
  for i in range(16):
   h=.391+abs(sin(i*.421)*cos(i*.164))*2.092
   box(-1.716+i*.227,-1.27+h/2,.49,.202,h,.126,mint if i<11 else honey)
 elif k=='xprompt':
  sash(0,0,0,1,azure,0,'list');note_symbol(1.021,-.439,.55,.659,honey,'!')
 elif k=='xsession':
  display(-.494,.448,0,.949,'day')
  passcard(.865,-.863,.685,-.189,.779,navy,'X11')
 elif k in ['winsetup','wineshell','wineprobe','wineexplorer','winbrowser','wintask','winmemo','wineword','wineplayer']:
  if k=='wineexplorer':cabinet(navy)
  else:sash(.013,.066,0,1.176,blue,0,'code' if k in ['wineshell','wineprobe'] else 'list' if k in ['wintask','winsetup'] else 'photo' if k in ['winbrowser','wineplayer'] else '')
  if k=='winsetup':gear(.938,-.539,.516,1.228,aluminium);spanner(1.1,-.711,1.022,-.511,.726,brass)
  if k=='wineshell':stamp(0,-.622,.495,'C:'+chr(92)+'>_',1.18,honey)
  if k=='wineprobe':locator(.541,-.657,.668,.814)
  if k=='wineexplorer':sash(.472,-.616,1.277,.656,azure,0,'list')
  if k=='winbrowser':dart(-.191,-1.132,.466,.039,.702,azure)
  if k=='wintask':sub(.844,-.887,.721,-.047,.657);matrixpanel(0,0,0,4.436,2.771);graph(0,.041,.561,3.942,2.079,green);pop()
  if k=='winmemo':
   for j in range(7):box(-.246,.527-j*.29,.253,3.304,.062,.037,azure)
   pencil(1.196,-.477,.487,-.402,honey)
  if k=='wineword':sheet(.042,-.687,.386,2.334,2.961,-.119);paintbrush(1.19,-.366,-.322)
  if k=='wineplayer':reel(.981,-.586,.599,.916,ice);plate([(-.641,-1.141),(-.641,.674),(.88,-.264)],1.108,.198,honey)
 elif k=='minesgame':
  pixelgrid(0,0,0,['#..##','##..#','..##.','.#...','..###'],.912,steel,aluminium)
  box(.381,.241,.578,.153,2.693,.214,black)
  plate([(.337,1.708),(-1.367,.879),(.337,.276)],.61,.192,ruby)
 frame_object()
