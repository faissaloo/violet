"""Development tools, graphics and video."""
def sourcepanel(x,y,z,r,c,a=0):
 sub(x,y,z,a,r)
 signal_frame(0,0,0,4.061,3.442,c)
 box(-1.414,0,.446,.019,2.74,.019,steel,.003)
 box(1.692,0,.446,.041,2.763,.026,graphite,.006)
 box(1.692,.791,.465,.041,.675,.026,nickel,.006)
 for i in range(7):
  y=1.172-i*.388
  stamp(-1.564,y,.459,str(i+1),.213,nickel)
  for j in range(2):
   w=[.691,1.234,.504,.897][(i+j)%4]
   box(-1.286+.348*(i%3)+.917*j+w*.5,y,.478,w,.156,.064,([mint,orange,lilac][i%3] if not j else aluminium))
 pop()
def bracket_pair(x,y,z,r,c):
 sub(x,y,z,0,r)
 for d in [-1,1]:
  for v in [-1,1]:line(d*1.852,0,d*.62,v*1.223,0,.433,c)
 line(-.329,-1.508,.329,1.508,.054,.302,nickel)
 pop()
def trackball(x,y,z,r,c):
 sub(x,y,z,0,r)
 disc(0,0,0,1,.37,graphite)
 ring(0,0,.226,.869,.083,nickel)
 ball(0,0,.234,.744,c)
 pop()
def blade(x,y,z,a):
 sub(x,y,z,a)
 box(0,-.614,0,.456,2.873,.382,aluminium,.088)
 for i in range(8):box(0,-.391+i*.13,.187,.457,.057,.067,graphite)
 plate([(-.206,.82),(.211,.82),(.175,1.246),(-.206,2.39)],0,.106,nickel)
 pin(0,-1.731,.207);pop()

@register('bluebench openforge idebulb pybench androidrig amberpad violetscroll zedblade greenfold meshstudio pigmentdish darklamp rawback streamturret gradingdesk transpress filmknife')
def creative_tools(k):
 if k=='bluebench':
  # Two hinged arms of a blue engineer's square around a code editor.
  sourcepanel(-.239,.224,0,.891,navy,.099)
  for j,d in enumerate([-1,1]):
   line(-1.811,d*1.763,1.537,-d*1.838,.678+j*.283,.498,azure if j else blue)
   for t in range(8):
    u=.051+t*.063
    box(-1.811+3.348*u,d*(1.763-3.601*u),.846+j*.283,.043,.233 if t%2 else .121,.05,ice,.006,-d*.818)
  box(1.637,0,.849,.536,4.002,.414,blue)
  for y in [-1.738,1.738]:pin(1.637,y,1.067)
  disc(-.129,0,1.127,.242,.133,nickel)
 elif k=='openforge':
  root.rotation_euler=(.377,-.312,.091)
  box(0,-1.377,0,3.504,.578,1.799,graphite)
  plate([(-1.683,-1.111),(1.615,-1.111),(.939,-.439),(2.072,.243),(-2.497,.243),(-.938,-.413)],0,1.33,nickel)
  box(-.214,.348,0,4.599,.239,1.494,steel)
  bracket_pair(0,1.394,.192,.677,cyan)
 elif k=='idebulb':
  sourcepanel(.452,.289,-.349,.833,graphite,-.093)
  sub(-.892,-.121,.611,.23)
  ball(0,.523,0,1.287,honey)
  for j in range(4):disc(0,-.931-.178*j,0,.686-.05*j,.193,nickel).rotation_euler.x=pi/2
  disc(0,-1.644,0,.26,.228,graphite).rotation_euler.x=pi/2
  for d in [-1,1]:line(0,.31,d*.511,.819,1.26,.163,cream)
  pop()
 elif k=='pybench':
  box(0,0,0,4.09,3.563,.197,emerald)
  gridlines(0,0,.116,3.989,3.441,mint)
  ruler(-.072,.794,.272,.323,.981)
  bracket_pair(-.481,-.491,.766,.713,honey)
  pencil(1.322,-.161,.943,-.364,azure)
 elif k=='androidrig':
  mobile_case(-.154,.1,0,1,-.113,emerald)
  for d in [-1,1]:
   line(.671,1.659,.671+d*1.441,-1.926,.665,.288,nickel)
   box(.671+d*1.441,-1.926,.665,.298,.353,.299,graphite)
  hinge(.671,-.328,.724,.124,2.038,brass)
  knob(.671,1.581,.769,.588,emerald)
 elif k=='amberpad':
  for i,c in enumerate([orange,steel,graphite]):
   box(-.226+.224*i,.173-.157*i,.229*i,3.821,3.199,.203,c,.056,.292-.16*i)
  for j in range(5):
   y=.843-.458*j
   box(-.07,y,.634,2.457-.304*(j%3),.16,.104,orange if j%2==0 else cream,.033,.229)
  pencil(1.207,-.179,.849,-.425,honey)
 elif k=='violetscroll':
  box(0,0,0,3.104,3.714,.064,cream)
  printed_page(0,0,.049,2.953,3.418)
  for d in [-1,1]:
   hinge(0,d*1.667,.173,.329,3.361,cream)
   for q in [-1,1]:hinge(q*1.786,d*1.667,.186,.405,.218,brass)
  sub(.434,-.318,.622,-.621)
  box(0,.32,0,.523,3.336,.506,indigo,.136)
  plate([(-.258,-1.336),(.258,-1.336),(0,-2.077)],0,.208,brass)
  for y in [-1.17,1.428]:box(0,y,0,.547,.153,.533,nickel)
  pop()
 elif k=='zedblade':
  sourcepanel(-.291,.158,0,.932,steel)
  blade(.661,-.109,.844,-.647)
  for j in range(2):box(-.313,1.383-2.641*j,.677,3.44,.181,.147,cyan)
 elif k=='greenfold':
  for j in range(3):
   sub(-.987+j*.996,0,0)
   g.rotation_euler.y=.714*(-1)**j
   box(0,0,0,1.347,3.69,.156,[emerald,mint,navy][j])
   for h in range(8):box(0,1.467-h*.409,.106,.973-(h%3)*.138,.082,.043,cream)
   pop()
  pencil(1.002,-.284,.887,-.486,emerald)
 elif k=='meshstudio':
  root.rotation_euler=(.476,-.414,.119)
  box(0,0,0,2.826,2.826,2.826,orange)
  for d in [-1,1]:
   for q in [-1,1]:
    for axis in range(3):
     pos=[d*1.439,q*1.439];pos.insert(axis,0)
     dims=[.078,.078];dims.insert(axis,2.924)
     box(*pos,*dims,graphite)
    for w in [-1,1]:ball(1.439*d,1.439*q,1.439*w,.184,nickel)
  ring(0,0,1.523,1.057,.124,cream)
  ball(0,0,1.561,.838,azure)
 elif k=='pigmentdish':
  root.rotation_euler=(.386,-.29,.156)
  disc(-.167,0,0,2.119,.313,porcelain)
  for j,c in enumerate([lilac,indigo,cyan,mint,honey,orange,ruby]):
   a=.5+j*.813
   x=-.167+1.361*cos(a);y=1.361*sin(a)
   ring(x,y,.178,.455,.056,nickel)
   ball(x,y,.197,.418,c).scale.z=.48
  sub(.179,.155,.246,-.799,1.29);paintbrush(0,0,0);pop()
 elif k=='darklamp':
  root.rotation_euler=(.269,-.343,.079)
  box(0,-1.446,0,4.022,.421,2.621,black)
  box(0,-1.211,.296,3.389,.066,1.766,cream)
  box(-1.472,.343,-.771,.288,3.561,.347,nickel)
  box(-.48,1.549,-.743,2.367,.226,.373,steel)
  box(.191,1.311,.057,2.523,1.039,1.913,graphite,.163)
  for j,c in enumerate([steel,black,ruby]):disc(.174,.661-j*.26,.062,.878-j*.111,.313,c).rotation_euler.x=pi/2
  film(.16,-1.011,1.456,-.088,2)
 elif k=='rawback':
  box(0,0,0,4.262,3.188,.883,graphite)
  for i in range(11):box(-1.711,.987-i*.189,.487,.488,.078,.098,steel)
  lens(-.168,.123,.438,1.221)
  for j,c in enumerate([ruby,emerald,azure]):box(1.547,.845-j*.821,.54,.693,.746,.193,c)
  knob(-1.27,1.664,0,.486,nickel)
 elif k=='streamturret':
  root.rotation_euler=(.29,-.267,.053)
  disc(0,-1.38,0,1.921,.523,graphite).rotation_euler.x=pi/2
  for d in [-1,1]:box(1.496*d,-.381,0,.372,1.896,.864,steel)
  ball(0,.496,0,1.603,black)
  lens(0,.491,1.336,.932)
  disc(0,1.889,.427,.184,.344,red)
  for j in range(3):arc(0,.529,2.042,.759,j*2.094,j*2.094+1.51,.077,nickel)
 elif k=='gradingdesk':
  root.rotation_euler=(-.53,-.161,.059)
  box(0,0,0,5.149,3.379,.943,graphite)
  for j,c in enumerate([ruby,emerald,azure]):
   x=-1.607+j*1.607
   trackball(x,-.456,.522,.767,c)
   for t in range(3):knob(x-.455+t*.455,.939,.498,.212,steel)
   box(x,1.424,.49,1.354,.149,.074,c)
 elif k=='transpress':
  film(-.314,.605,0,.097)
  film(0,-.994,.139,-.051,2)
  for d in [-1,1]:dart(1.36,d*1.263,.607,d*pi/2,.501,orange)
  gear(-1.314,-.628,.602,.918,nickel)
 else:
  film(0,.788,0,.293)
  film(-.107,-1.04,.173,-.124)
  blade(.139,.061,.528,-.466)
 frame_object()
