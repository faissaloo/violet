"""Secondary control centre and desktop program objects."""
@register('insidecase carousel radiolink inkpots datebook mirrorpanel keyset mousetrack nettool chime identitybook ecopower paperfeed worldatlas indexdrawer taskswitch bluetoothshare mixingdesk hardwaretray shellpanel braillepad cardfile drawingpad wifiscanner homeswitch firstsession wingfx drawtest photoeye')
def secondary(k):
 s.render.resolution_x=s.render.resolution_y=320
 root.rotation_euler=(.251,-.343,.048)
 if k in ['insidecase','hardwaretray']:
  box(0,0,0,3.719,4.237,1.124,aluminium,.132)
  box(0,0,.554,3.484,4.019,.136,graphite)
  for i in [-1,1]:
   for j in [-1,1]:pin(i*1.576,j*1.796,.653)
  for j in range(8):
   box(.214+j*.17,.919,.666,.083,1.138,.094,nickel)
  for j in range(4):
   socket(-1.281+.336*j,1.441,.667,.138)
   stamp(-1.281+.336*j,1.071,.641,str(j+1),.166,cream)
   box(-1.281+.336*j,.764,.647,.127,.068,.052,mint if j<2 else steel,.008)
  if k=='insidecase':
   box(-.164,-.739,.698,2.641,1.376,.137,steel)
   stamp(-.162,-.429,.782,'SYSTEM',.536,white)
   for j in range(17):box(-1.217+.131*j,-1.054,.789,.073 if j%3 else .114,.383,.074,black)
  else:
   gear(-.683,-.601,.847,1.107,brass);gear(.824,-.499,.838,.625,nickel)
 elif k=='carousel':
  root.rotation_euler=(.384,-.323,.065)
  for j in range(4):
   sub((j-1.5)*.698,.421*j-.681,-.397*j,-.037*j)
   g.rotation_euler.y=-.616
   sash(0,0,0,.714,[azure,emerald,indigo,ruby][j],0,['list','photo','code','list'][j]);pop()
 elif k=='radiolink':
  sub(-.746,0,0,.218,.891);bluekey();pop()
  for j in range(3):arc(-.462,-.212,.266,1.652+.487*j,-.776,.87,.105,[ice,azure,blue][j])
 elif k=='inkpots':
  for i,c in enumerate([azure,ruby,honey]):
   sub((i-1)*1.445,.673*(i%2),i*.237)
   for y,r,h,matl in [(0,.782,1.932,c),(1.079,.563,.311,black),(1.352,.617,.353,nickel)]:disc(0,y,0,r,h,matl).rotation_euler.x=pi/2
   for j in range(7):box((j-3)*.15,1.353,.628-abs(j-3)*.061,.047,.312,.061,graphite)
   box(0,0,.758,.867,1.133,.13,cream)
   disc(0,0,.837,.278,.074,c)
   pop()
  paintbrush(.384,-.376,-1.171)
 elif k=='datebook':
  vintage_clock(.041,-.627,.531,.98)
  bind_calendar(-.46,.82,-.433,.724)
 elif k=='mirrorpanel':
  display(-1.341,0,.133,.719,'day',.049);display(1.288,-.267,.891,.734,'night',-.093)
  sub(0,-1.263,1.586,.067,.756)
  for i in [-1,1]:dart(i*.83,.268*i,0,pi if i>0 else 0,.44,brass)
  pop()
 elif k=='keyset':
  sub(0,0,0,-.237);programmer_dvorak();pop()
  keycover(-.611,-1.031,.598,'D',.911,indigo)
  keycover(.831,-1.198,.683,'V',.841,navy)
 elif k=='mousetrack':
  box(0,0,0,3.317,4.121,.689,graphite,.16)
  ball(.132,-.157,.569,1.231,ruby)
  ring(.132,-.157,.839,1.247,.127,aluminium)
  for i in [-1,1]:box(.742*i,1.49,.461,1.289,.614,.293,steel,.12)
  for j in range(6):box(.305*j-.804,-1.719,.352,.19,.119,.127,ice)
 elif k=='nettool':
  box(0,.124,0,3.814,2.894,.731,steel)
  for i in [-1,1]:
   patch(.929*i,.428,.384,.923)
   for j in range(4):box(.919*i+(j-1.5)*.284,-.659,.443,.189,.233,.176,[mint,mint,honey,graphite][j])
  spanner(.416,-.297,1.113,-.994,.997,nickel)
 elif k=='chime':
  box(0,1.734,0,4.312,.473,.717,oak)
  for j in range(5):
   x=-1.569+j*.782;h=1.481+j*.438
   wire([(x,1.734,0),(x,1.157,0)],.043,brass)
   disc(x,1.15-h*.5,0,.264,h,nickel if j%2 else brass).rotation_euler.x=pi/2
   for y in [.944,1.317-h]:ring(x,y,0,.268,.033,steel).rotation_euler.x=pi/2
  for x in [-1.9,1.9]:pin(x,1.732,.377)
 elif k=='identitybook':
  box(0,0,0,3.227,4.213,.62,leather,.145)
  box(.111,.041,.121,3.114,3.929,.476,cream)
  box(0,0,.408,3.237,4.169,.168,emerald)
  for j,c in enumerate([gold,azure,ruby]):box(1.708,1.21-j*.798,.209,.433,.688,.181,c)
  stamp(0,.013,.502,'@',2.924,brass)
  key(1.311,-.686,.944,.783,-.323,nickel)
 elif k=='ecopower':
  sub(-.732,-.017,0,.218,.991);capsule(0,0,0,1.693);pop()
  sun(1.001,.852,.898,.966)
  boltmark(1.233,-1.262,.785,.813)
 elif k=='paperfeed':
  root.rotation_euler=(.329,-.317,.015)
  box(0,-.617,0,4.114,2.239,2.079,graphite,.136)
  for j in range(4):
   box(0,.81+j*.232,-.543,.077+3.381,.181,1.413,steel)
   box(0,.896+j*.231,-.163,3.173,.079,1.749,cream)
  for j in range(3):box(0,-1.288+.539*j,1.046,3.849,.434,.139,aluminium)
  for j in range(3):handle(0,-1.262+.541*j,1.111,1.118)
  disc(1.652,.267,1.069,.109,.062,green)
 elif k=='worldatlas':
  box(0,0,0,3.553,4.103,.597,oak)
  box(.147,0,.249,3.463,3.942,.291,cream)
  box(0,0,.432,3.526,4.113,.178,navy)
  ball(0,.196,.533,1.263,teal).scale.z=.287
  for i in range(3):ring(0,.21,.936,1.236,.071,brass).scale.x=[1,.63,.077][i]
  for j in [-1,0,1]:box(0,.213+.48*j,.936,2.292,.074,.109,brass)
  box(.766,-1.949,.493,.33,.881,.176,ruby)
 elif k=='indexdrawer':
  server_unit(0,.551,0,steel);server_unit(0,-.628,0,navy)
  locator(.669,-.419,1.553,.944)
 elif k=='taskswitch':
  for i in [-1,1]:
   box(1.12*i,0,0,2.207,3.468,.691,steel,.111)
   rocker(1.119*i,0,.457,0,emerald if i>0 else ruby)
  for x in [-1.982,1.982]:
   for y in [-1.437,1.437]:pin(x,y,.373)
 elif k=='bluetoothshare':
  mobile_case(-.827,.051,0,.951,.166)
  for j in range(3):arc(-.424,.059,.162,1.366+j*.479,-.696,.781,.113,[silver,cyan,azure][j])
  dart(.689,-.862,.837,pi,.631,mint)
 elif k=='mixingdesk':
  root.rotation_euler=(-.344,-.211,.044)
  box(0,0,0,4.489,3.414,.764,aluminium,.117)
  for j in range(5):
   x=(j-2)*.812
   knob(x,1.106,.392,.354,[azure,red,navy,emerald,graphite][j])
   fader(x,-.423,.415,.484*sin(j*1.39),ruby if j==4 else graphite,1.967)
 elif k=='shellpanel':
  display(0,0,0,1,'night')
  box(-1.727,.173,.348,.517,2.463,.193,black)
  for j,c in enumerate([azure,emerald,honey,ruby,indigo]):box(-1.732,1.143-.471*j,.457,.356,.347,.122,c)
  ubuntu(g,(.394,.223,.31),.449)
 elif k=='braillepad':
  box(0,0,0,4.324,3.626,.544,navy)
  for i in range(2):
   box((i-.5)*2.047,0,.253,1.911,3.263,.287,cream)
   for j in range(6):ball((i-.5)*2.047+(j//3-.5)*.874,.984-j%3*.986,.419,.316,indigo if j in [[0,1,4],[0,2,3]][i] else aluminium)
 elif k=='cardfile':
  box(0,-.627,0,3.981,2.482,2.334,oak)
  for j,c in enumerate([azure,indigo,emerald]):passcard(0,1.063-.353*j,.162+j*.295,.146-j*.115,.952,c,'ID')
  handle(0,-.746,1.186,1.979)
 elif k=='drawingpad':
  box(0,0,0,4.34,3.147,.37,graphite)
  box(.275,0,.198,3.531,2.869,.113,steel)
  for j in range(6):box(-1.832,1.115-j*.441,.206,.362,.324,.181,black)
  pencil(.736,-.043,.404,-.741,cream,4.441)
 elif k=='wifiscanner':
  matrixpanel(0,0,0,4.349,3.476)
  for j in range(4):
   pts=[(-1.789+i*.178,.286*sin(i*.831+j)+.425*j-.766,.486+j*.067) for i in range(21)]
   wire(pts,.058,[ice,mint,honey,ruby][j])
  locator(.616,-.288,1.038,.734)
 elif k=='homeswitch':
  display(0,.11,0,1,'day');rocker(1.302,-.931,.764,0,emerald)
 elif k=='firstsession':
  display(0,0,0,1,'day');gear(1.007,-.416,.847,1.071,brass);swipe(-.432,-1.31,1.118,.653,mint)
 elif k=='wingfx':
  sash(0,0,0,1.137,blue,0,'photo')
  plate([(-.997,-.337),(1.028,-.337),(0,1.471)],.548,.171,emerald)
  ruler(0,-1.101,.711,.317,.94)
 elif k=='drawtest':
  gridlines(0,0,0,4.251,3.641,aluminium)
  for j,c in enumerate([azure,ruby,emerald]):
   box(.509*j-.927,.881-.612*j,.215*j+.111,2.489,1.584,.143,c,.03,.374*j)
  pencil(.936,-.169,.987,-.297,cream)
 elif k=='photoeye':
  print_mount(-.133,.153,0,.968)
  lens(1.172,-.777,.437,1.049)
 frame_object()
