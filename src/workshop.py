"""Tools for the settings modules and session controls."""
def passcard(x,y,z,a,sc,col,code=''):
 sub(x,y,z,a,sc)
 box(0,0,0,3.919,2.55,.167,col,.124)
 box(0,.686,.086,3.867,.452,.03,black)
 if code:stamp(0,-.628,.104,code,.626,cream)
 for i in range(3):
  for j in range(3):box(-1.293+.329*i,.078-.234*j,.123,.317,.221,.048,brass,.024)
 for j in range(20):box(.124+j*.071,-.019,.102,.056 if j%3 else .016,.531,.021,cream)
 pop()

def swatch(x,y,z,a,sc,colors):
 sub(x,y,z,a,sc)
 box(0,1.119,0,1.132,3.823,.171,cream)
 for j,c in enumerate(colors):
  box(0,2.471-.857*j,.092,1.016,.79,.049,c)
  for t in range(3):box(-.263+t*.154,2.173-.857*j,.119,.107,.033,.011,white)
 ring(0,-.237,.097,.196,.049,nickel)
 pin(0,-.237,.122)
 pop()
def badges(x,y,z,sc=1):
 for i,c in enumerate([navy,ruby,emerald]):
  passcard(x+.212*i,y+.216*i,z+.223*i,.349-i*.324,sc,c,['KDE','USER','UID'][i])
def checksheet(x=0,y=0,z=0,scale=1):
 sub(x,y,z,.045,scale)
 for i in range(3):sheet(i*.081,i*.092,i*.091,3.212,4.075,.095*i)
 pop()
def wallbricks():
 for j in range(5):
  for i in range(4+j%2):
   end=j%2 and i in (0,4)
   x=(i-1.5-.5*(j%2))*1.09+(.27 if i==0 else -.27)*end
   box(x,(j-2)*.772,.019*i,.505 if end else 1.042,.725,.706,[ruby,oak,copper][(i+j)%3],.052)
def plug(x,y,z,size=1,a=0):
 sub(x,y,z,a,size)
 for i in [-1,1]:
  disc(i*.466,1.336,0,.144,1.416,nickel).rotation_euler.x=pi/2
 box(0,.064,0,1.875,1.647,.786,graphite,.118)
 for j in range(5):box(0,.534-j*.219,.396,1.57,.061,.087,nickel)
 box(0,-.863,0,.756,.398,.66,steel)
 for d in [-1,1]:
  disc(.466*d,1.141,0,.153,.509,black).rotation_euler.x=pi/2
 for j in range(3):ring(0,-1.079-j*.107,0,.207-j*.019,.046,graphite).rotation_euler.x=pi/2
 wire([(0,-1.002,0),(0,-1.392,0),(.252,-1.792,0),(.755,-1.902,0)],.166,ink)
 pop()
def keycover(x,y,z,caption,sc,c=cream):
 sub(x,y,z,0,sc)
 box(0,0,0,1.861,1.715,.721,steel,.118)
 box(0,.042,.361,1.618,1.513,.341,c,.136)
 stamp(0,.058,.534,caption,min(1.327,2.884/len(caption)),ink if c==cream else white)
 pop()
def rocker(x,y,z,a,c):
 sub(x,y,z,a,.981)
 box(0,0,0,1.13,2.148,.361,graphite,.129)
 sub(0,0,.213);g.rotation_euler.x=.319
 box(0,0,0,.984,1.967,.435,c,.136)
 ring(0,-.447,.23,.2,.044,cream)
 box(0,.456,.231,.068,.424,.048,white)
 pop();pop()

@register('accessibility usercards hotkeys virtualkeys touchsurface touchscreen tabletsettings thunderbolt joystick fontcase typographyset proofread firewall privacy profilelogin sessionexit startup settingspaths activities quickcontrols pathslist details fileassociation indexer notificationssetup')
def workshop(k):
 if k=='accessibility':
  # Braille display with a magnifying loupe.
  box(0,0,0,4.298,2.817,.499,graphite,.142)
  for i in range(5):
   x=(i-2)*.795
   box(x,.17,.246,.743,1.822,.094,aluminium)
   for j in range(6):ball(x+(j//3-.5)*.321,.709-j%3*.496,.323,.126,ink if (j+i)%3 else brass)
   box(x,-.981,.281,.46,.228,.131,cyan,.062)
  locator(.498,.047,.73,.92)
 elif k=='usercards':badges(-.268,-.263,0)
 elif k=='hotkeys':
  for i,c in enumerate(['Ctrl','Alt','T']):keycover((i-1)*1.432,.572-i*.537,i*.558,c,1,indigo if i==2 else cream)
 elif k=='virtualkeys':
  display(0,.367,0,1,'night')
  sub(.104,-1.384,.736,-.083,1.187);programmer_dvorak();pop()
 elif k in ['touchsurface','touchscreen','tabletsettings']:
  if k=='touchsurface':
   box(0,0,0,4.172,3.556,.467,aluminium,.194)
   box(0,.316,.228,3.907,2.641,.063,steel)
   for i in [-1,1]:box(.989*i,-1.336,.209,1.896,.558,.146,graphite)
  else:
   box(0,0,0,3.246,4.289,.389,graphite,.153)
   box(0,.087,.194,2.986,3.703,.085,black)
   print_photo(0,.088,.241,2.832,3.558,photograph('Clouds_by_Tibor_Mokanszki.jpg'))
   pin(0,-1.965,.212)
  if k=='tabletsettings':
   sub(.933,-.199,.502,-.42)
   box(0,.192,0,.313,3.921,.322,cream,.139)
   plate([(-.143,-1.736),(.141,-1.736),(0,-2.171)],0,.132,nickel)
   box(0,1.733,0,.342,.103,.344,steel)
   pop()
  else:
   for j in range(3):ring(.357,.168,.424,.298+.411*j,.091,[white,ice,cyan][j])
   if k=='touchscreen':pointer(1.242,-.965,.651,.556,white)
 elif k=='thunderbolt':
  sub(-.326,.188,0,-.27)
  box(0,-.393,0,2.286,2.526,1.213,aluminium,.144)
  box(0,1.327,0,1.633,1.033,.797,steel,.124)
  box(0,1.76,.321,1.427,.177,.146,black)
  for i in range(12):box(-.603+i*.11,1.762,.408,.071,.122,.029,brass)
  box(0,-1.791,0,.891,.642,.731,graphite)
  boltmark(0,-.307,.719,.879)
  pop()
 elif k=='joystick':
  root.rotation_euler=(.494,-.325,.038)
  box(0,-1.229,0,4.067,1.026,3.417,graphite,.161)
  for i in range(3):disc(-.745,-.761+i*.147,-.071,1.115-.207*i,.202,steel if i==0 else black).rotation_euler.x=pi/2
  line(-.745,-.436,-.328,1.489,0,.391,silver)
  ball(-.324,1.543,0,.802,ruby)
  for j in range(2):disc(1.174,-.582,.83-j*1.404,.484,.354,[honey,azure][j]).rotation_euler.x=pi/2
 elif k in ['fontcase','typographyset','proofread']:
  if k=='fontcase':
   for j,t in enumerate(['A','g','R']):
    sub((j-1)*1.214,[-.862,.772,-.979][j],j*.529,[.164,-.067,-.221][j])
    box(0,0,0,1.842,2.039,.698,oak)
    box(0,0,.349,1.644,1.846,.079,brass)
    text(0,.038,.408,t,1.986,black,'Serif-Bold').data.extrude=.087
    pop()
  if k=='typographyset':
   box(0,0,0,3.628,3.981,.417,emerald)
   box(.093,0,.208,3.141,3.761,.113,cream)
   text(.064,.511,.273,'Aa',2.426,ink,'Serif-Bold')
   ruler(.018,-1.138,.54,.125,.947)
  if k=='proofread':
   checksheet()
   box(0,.216,.368,3.871,1.623,.163,cream)
   stamp(0,.298,.46,'abc',1.67)
   swipe(.991,-1.106,.632,.698,emerald)
 elif k=='firewall':
  wallbricks()
  latch(.83,-.556,.804,1.552)
 elif k=='privacy':
  for j in range(6):box(0,1.558-.6*j,0,3.776,.722,.143,nickel).rotation_euler.x=-.472
  for i in [-1,1]:wire([(1.311*i,1.877,.197),(1.311*i,-1.911,.197)],.047,cream)
  box(0,1.971,0,4.017,.331,.478,graphite)
  key(.142,-.124,.587,.89,-.721,brass)
 elif k=='profilelogin':
  passcard(-.371,.327,0,.219,1,indigo,'••••')
  key(1.061,-.498,.732,1,-.473,brass)
 elif k=='sessionexit':
  box(-.512,0,0,2.944,4.376,.562,oak)
  box(-.512,0,.251,2.493,3.983,.18,ink)
  sub(-1.259,.002,.962);g.rotation_euler.y=-.85
  box(0,0,0,2.33,3.889,.197,oak)
  for y in [-.917,.917]:box(0,y,.127,1.966,1.556,.091,leather)
  ball(.805,-.193,.295,.168,brass);pop()
  dart(1.044,-.062,2.155,pi,.61,mint)
 elif k=='startup':
  root.rotation_euler=(.326,-.364,.009)
  box(0,-.671,0,3.142,2.611,2.651,aluminium,.151)
  for i in [-1,1]:
   for j in [-1,1]:pin(i*1.314,-.695+j*1.019,1.353)
  for j in range(4):box(0,-1.324+.242*j,1.365,1.918,.086,.074,black)
  disc(0,.715,0,1.289,.271,black).rotation_euler.x=pi/2
  disc(0,1.013,0,1.102,.59,emerald,.122).rotation_euler.x=pi/2
  stamp(0,-.127,1.394,'START',.615,ink)
 elif k=='settingspaths':
  box(-.373,-.061,0,.259,4.697,.259,steel)
  for j,col in enumerate([indigo,emerald,azure]):
   sub(-.19,1.336-1.169*j,.174,.079*(-1)**j,.937)
   if j!=1:g.rotation_euler.y=pi
   plate([(-1.696,-.446),(1.371,-.446),(1.947,0),(1.371,.446),(-1.696,.446)],0,.231,col)
   for y in [-.332,.332]:box(-.222,y,0,2.677,.067,.26,white)
   for x in [-.576,-.213]:pin(x,0,.12 if j==1 else -.12)
   pop()
 elif k=='activities':
  for j,col in enumerate([ruby,indigo,emerald]):
   sub((j-1)*1.597,0,.174*j,.176*(1-j),.841)
   box(0,0,0,1.848,3.918,.35,col)
   box(0,-.616,.179,1.604,2.25,.071,cream)
   for y in [.059,-.348,-.791,-1.219]:box(0,y,.218,1.213,.043,.024,steel)
   handle(0,1.527,.201,1.106)
   pop()
 elif k=='quickcontrols':
  box(0,0,0,4.048,3.331,.614,steel)
  for i,c in enumerate([ruby,azure,emerald]):rocker((i-1)*1.211,.011,.448,0,c)
  for x in [-1.814,1.814]:
   for y in [-1.426,1.426]:pin(x,y,.331)
 elif k in ['details','pathslist','fileassociation','indexer']:
  if k=='details':
   box(0,0,0,3.512,4.042,.361,navy)
   box(0,0,.19,3.302,3.833,.087,aluminium)
   ubuntu(g,(0,.534,.273),.471)
   for j in range(15):box(-1.317+.19*j,-1.191,.264,.115 if j%3 else .05,.684,.059,black)
   for x in [-1.46,1.46]:
    for y in [-1.671,1.671]:pin(x,y,.246)
  elif k=='fileassociation':
   sheet(-.931,.313,0,2.817,3.779,.149)
   sheet(.811,-.276,.186,2.794,3.699,-.196)
   for i in [-1,1]:
    ring(i*.721,-.373,.56+.126*i,.788,.198,nickel if i==-1 else brass).scale.y=.67
  else:
   cabinet(azure if k=='pathslist' else emerald)
   if k=='indexer':locator(.557,-.361,1.392,.879)
   else:
    for i in range(3):pad((i-1)*1.18,-.616,1.378,1.101,.871,navy,'ABC'[i])
 elif k=='notificationssetup':
  cabinet_speaker(-.556,0,-.315,1)
  for j in range(3):arc(-.112,.597,.591,1.045+j*.546,-.663,.792,.114,honey)
  gear(1.239,-1.058,.722,1.167,silver)
