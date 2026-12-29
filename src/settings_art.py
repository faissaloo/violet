"""Display calibration, window management and System Settings."""
def frame_object():
 # Fit from projected geometry, including angled trim and relief, in the same camera as the dock mesh.
 b.context.view_layer.update()
 bounds=[]
 for obj in root.children_recursive:
  if obj.type not in ('CURVE','MESH','FONT','SURFACE'):continue
  bounds.extend(obj.matrix_world@Vector(v) for v in obj.bound_box)
 x,y,*_=zip(*bounds)
 factor=4.62/max(max(x)-min(x),max(y)-min(y))
 root.scale*=factor
 root.location=(-(min(x)+max(x))*factor/2,-(min(y)+max(y))*factor/2,0)

def display(x,y,z,sc,mode='day',angle=0):
 sub(x,y,z,angle,sc)
 box(0,-1.563,-.272,.556,.957,.271,steel)
 box(0,-2.019,-.041,2.313,.158,.746,nickel)
 box(0,.218,0,4.404,3.061,.398,graphite,.092)
 box(0,.266,.189,4.235,2.859,.075,black)
 box(0,.285,.229,4.022,2.618,.041,navy)
 if mode in ['day','night']:print_photo(0,.285,.255,3.996,2.575,photograph('Clouds_by_Tibor_Mokanszki.jpg' if mode=='day' else 'Northan_lights_by_mizuno.webp'))
 if mode=='calibrate':
  for j,c in enumerate([white,honey,cyan,mint,lilac,ruby,blue]):box(-1.678+j*.56,.522,.274,.553,2.077,.038,c)
  for j,c in enumerate([black,steel,nickel,white]):box(-1.462+j*.976,-.763,.266,.969,.384,.046,c)
 disc(1.827,-1.194,.212,.06,.053,mint)
 for j in range(5):box(.927+.15*j,-1.194,.219,.086,.041,.051,nickel,.006)
 for j in range(9):box(-.652+j*.163,1.75,-.027,.085,.016,.193,black,.005)
 box(0,-1.909,-.23,.612,.106,.463,graphite)
 pop()

def sash(x,y,z,sc,col,a=0,kind=''):
 sub(x,y,z,a,sc)
 box(0,0,0,3.664,2.849,.268,aluminium,.048)
 box(0,-.241,.131,3.463,2.201,.071,cream)
 box(0,1.088,.144,3.513,.511,.146,col)
 for i in range(3):box(.761+i*.38,1.09,.239,.278,.285,.078,red if i==2 else nickel)
 line(.686,1.029,.836,1.029,.282,.026,ink)
 for j in [-1,1]:
  line(1.141+j*.069,1.02,1.141+j*.069,1.158,.282,.022,ink)
  line(1.072,1.09+j*.069,1.21,1.09+j*.069,.282,.022,ink)
  line(1.455,1.09+j*.066,1.587,1.09-j*.066,.282,.027,cream)
 if kind=='photo':print_photo(0,-.241,.178,3.436,2.164,photograph('Clouds_by_Tibor_Mokanszki.jpg'))
 elif kind=='list':
  for j,c in enumerate([ruby,honey,azure,emerald]):
   box(-1.308,.492-.475*j,.201,.304,.31,.082,c)
   box(-.958+.241*j,.492-.475*j,.2,.311+.487*j,.093,.06,steel)
 elif kind=='code':
  box(0,-.241,.173,3.391,2.147,.068,ink)
  for i,v in enumerate(['#!/bin/sh','if [ -f "$1" ]','then','  echo "$1"','fi']):
   typography(-1.491,.514-.365*i,.214,v,.307,mint if i%2==0 else cream,'SansMono-Bold','LEFT')
 pop()

def ruler(x,y,z,a,size=1):
 sub(x,y,z,a,size)
 box(0,0,0,4.468,.908,.192,honey)
 for j in range(41):
  h=.506 if j%10==0 else .341 if j%5==0 else .195
  box(-1.972+j*.0986,.427-h/2,.105,.028,h,.015,ink,.004)
  if j%10==0:stamp(-1.972+j*.0986,-.253,.113,str(j//10),.313)
 pop()

def pointer(x,y,z,size,c):
 sub(x,y,z,-.129,size)
 pts=[(-1.361,2.116),(1.509,-.192),(.389,-.326),(1.026,-1.781),(.108,-2.184),(-.503,-.621),(-1.4,.171)]
 for j,(r,matl) in enumerate([(1.057,black),(1,aluminium),(.867,c)]):plate([(u*r,v*r) for u,v in pts],.163*j,.187,matl)
 pop()

def sun(x,y,z,size,c=honey):
 sub(x,y,z,0,size)
 for j in range(12):
  a=pi*j/6
  box(1.292*cos(a),1.292*sin(a),0,.721,.259,.272,c,.057,a)
 disc(0,0,0,.781,.264,brass)
 ball(0,0,.152,.736,c).scale.z=.44
 pop()

def moon(x,y,z,size):
 sub(x,y,z,.425,size)
 # Recess along the sunlit edge of a crescent.
 plate([(cos(t*pi/60),sin(t*pi/60)) for t in range(29,92)]+[(.031-.482*sin(pi*t/60),-cos(pi*t/60)) for t in range(1,60)],0,.243,cream)
 pop()

def knob(x,y,z,r,c,angle=.62):
 sub(x,y,z,angle,r)
 for j,(radius,h,t,material) in enumerate([(1,0,.188,black),(.953,.111,.151,nickel),(.767,.325,.352,c)]):
  disc(0,0,h,radius,t,material)
 for i in range(24):
  a=i*pi/12
  box(.764*cos(a),.764*sin(a),.33,.063,.047,.263,steel,.012,a)
 box(0,.452,.52,.117,.535,.029,white)
 pop()

def fader(x,y,z,p,c,h=2.8):
 box(x,y,z,.126,h,.111,black)
 for j in range(11):box(x-.229,y+h*(j/10-.5),z,.239 if j%5==0 else .138,.052,.043,cream)
 box(x,y+p,z+.088,.719,.492,.236,c,.071)
 box(x,y+p,z+.214,.616,.059,.04,ink)
 for d in [-1,1]:
  for i in range(2):box(x,y+p+d*(.09+.059*i),z+.21,.482,.022,.032,steel,.004)

@register('calibration nightlight brightness desktops switcher windowrules winbuttons wintasks winscript winoptions windecor winfx xbridge composition quicksetup workspace splash cursor appstyle wallpaper screensaver multitask workspacegrid')
def display_settings(k):
 if k in ['calibration','nightlight','brightness','splash','screensaver','quicksetup','xbridge']:
  display(0,0,0,1,{'calibration':'calibrate','nightlight':'night','brightness':'day','quicksetup':'day','screensaver':'night'}.get(k,'dark'))
  if k=='nightlight':
   moon(1.415,.91,.519,1.381)
   for x,y in [(-1,.92),(-.43,.321),(.141,1.191)]:star(x,y,.389,.241,white)
  if k=='brightness':sun(1.38,-.912,.723,1.014)
  if k=='splash':
   for j in range(12):
    a=pi*j/6
    box(.741*cos(a),.421+.741*sin(a),.377,.358,.214,.215,[indigo,lilac,silver,mint][j//3],.031,a)
   box(0,-.746,.344,3.243,.239,.134,steel)
   box(-.591,-.746,.43,1.953,.159,.064,lilac)
  if k=='screensaver':
   for i in range(6):
    sub(.534*i-1.428,.807-.233*i,.37+.033*i,i*.221,.274)
    box(0,0,0,2.56,2.56,.243,[azure,cyan,mint,honey,ruby,lilac][i]);pop()
  if k=='quicksetup':
   gear(1.07,-.687,.519,1.304,nickel)
   spanner(1.293,-.867,.974,-.576,.809,brass)
  if k=='xbridge':
   for a in [-.846,.846]:box(0,.274,.327,3.079,.321,.131,silver,.04,a)
   dart(1.566,-1.262,.723,pi,.56,mint)
 elif k in ['desktops','workspacegrid']:
  for i in range(4):
   x,y=(i%2-.5)*2.295,(.5-i//2)*1.835
   if k=='desktops':display(x,y,-.214*i,.489,'day' if i==1 else 'night')
   else:
    box(x,y,0,2.134,1.647,.263,indigo if i==1 else aluminium)
    for j in range(i%3+1):sash(x-.203*j,y-.129*j,.223+j*.107,.33,[cyan,ruby,honey][j])
  if k=='workspacegrid':pointer(1.32,-1.056,.796,.52,white)
 elif k in ['multitask','switcher']:
  for i,c in enumerate([indigo,azure,emerald]):
   sash((i-1)*1.173,(i-1)*-.532,i*.371,.813,c,(i-1)*-.197 if k=='switcher' else 0,['list','photo','code'][i])
  if k=='switcher':
   dart(-.996,-1.206,1.217,0,.379,honey);dart(1.008,-1.206,1.217,pi,.379,silver)
 elif k in ['windowrules','wintasks','winscript','winoptions','windecor','winfx','appstyle','winbuttons']:
  sash(0,0,0,1.12,{'winscript':emerald,'appstyle':ruby,'windowrules':navy}.get(k,indigo),0,'code' if k=='winscript' else 'list' if k in ['wintasks','appstyle','winoptions'] else 'photo')
  if k=='windowrules':ruler(.259,-.813,.427,.408);pencil(.874,-.643,.706,-.57,ruby)
  if k=='wintasks':swipe(.909,-.672,.47,.73,mint)
  if k=='winscript':gear(1.343,-.958,.523,1.121,brass)
  if k=='winoptions':pointer(.391,-.486,.542,.882,graphite)
  if k=='windecor':
   for i in range(3):pad(-1.527+i*1.519,-.918,.551,1.412,1.366,[steel,graphite,ruby][i],['−','□','×'][i])
  if k=='winbuttons':
   sub(.1,-.407,.426,.149)
   for i in [-1,0,1]:knob(i*1.438,0,0,.69,[ruby,honey,emerald][i+1],i*.92)
   pop()
  if k=='winfx':
   line(-.984,-2.063,.82,.288,.418,.289,black)
   line(.399,-.264,.82,.288,.433,.302,cream)
   for x,y,r in [(1.213,.693,.755),(.036,.813,.364),(1.574,-.342,.343)]:star(x,y,.644,r,honey)
  if k=='appstyle':paintbrush(1.04,-.496,-.479)
 elif k=='composition':
  for j,c in enumerate([azure,indigo,mint]):
   sub(0,.751*j-.754,.414*j,0)
   g.rotation_euler.x=1.1
   box(0,0,0,3.867,2.812,.147,c)
   for x in [-1.73,1.73]:
    for y in [-1.211,1.211]:pin(x,y,.081)
   pop()
 elif k=='workspace':
  root.rotation_euler=(.481,-.342,.032)
  box(0,-.951,0,4.73,.305,2.471,oak)
  for i in [-1,1]:box(1.842*i,-1.747,0,.267,1.63,2.106,steel)
  display(-.541,.612,-.409,.697)
  for j in range(4):box(1.501,-.684+j*.224,.091,.977,.211,1.356,[ruby,cream,emerald,indigo][j])
 elif k=='wallpaper':
  box(0,0,0,3.887,3.317,.243,oak)
  print_photo(0,0,.131,3.513,3.001,photograph('Northan_lights_by_mizuno.webp'))
  hinge(0,1.643,.208,.379,4.076,buff)
  hinge(0,-1.593,.322,.48,4.071,cream)
  for y in [-1.593,1.643]:hinge(-2.049,y,.278,.273,.08,ink)
 else:pointer(0,0,0,1,porcelain)
