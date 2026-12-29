"""Tray miniatures. Keep the electrical readings visible even at 22px."""
def boltmark(x,y,z,scale):
 sub(x,y,z,0,scale)
 pts=[(.17,1.23),(-.752,-.096),(-.144,-.096),(-.29,-1.18),(.76,.283),(.089,.283),(.517,1.23)]
 plate([(a*1.19,b*1.115) for a,b in pts],0,.155,ink)
 plate(pts,.101,.131,honey)
 pop()

def latch(x,y,z,size=1,opened=False):
 sub(x,y,z,0,size)
 dx=.526 if opened else 0
 arc(dx,.386,0,.487,0,pi,.153,nickel)
 for u in [-.487,.487]:box(dx+u,.211,0,.299,.447,.291,silver,.095)
 box(0,-.395,.045,1.61,1.174,.537,brass,.137)
 box(0,-.39,.307,1.484,.985,.079,honey,.064)
 for x in [-.539,.539]:
  pin(x,-.394,.349)
  box(x,.161,0,.388,.102,.382,graphite)
 disc(0,-.27,.379,.188,.083,ink)
 plate([(-.067,-.289),(.067,-.289),(.15,-.739),(-.15,-.739)],.381,.073,ink)
 pop()

def crossing(x,y,z,scale=1,c=ruby):
 for a in [-pi/4,pi/4]:
  box(x,y,z,1.76*scale,.512*scale,.216,ink,.037,a)
 for a in [-pi/4,pi/4]:box(x,y,z+.123,1.663*scale,.397*scale,.207,c,.031,a)

@register(state_ids('cells'))
def battery_cell(k):
 amount=int(''.join(x for x in k if x.isdigit()))
 root.rotation_euler=(-.19,.20,0)
 box(0,1.97,0,1.31,.523,.78,nickel,.101)
 for j in [-1,1]:
  box(1.215*j,-.092,0,.256,4.064,1.21,aluminium,.09)
  box(1.235*j,-.113,.582,.206,3.861,.123,steel,.054)
 box(0,-.113,0,2.496,4.226,1.166,graphite,.126)
 box(0,-.1,.591,2.299,3.902,.099,black,.04)
 for y in [-2.061,1.846]:
  box(0,y,.101,2.79,.373,1.267,aluminium,.094)
  for x in [-1.085,1.085]:pin(x,y,.746)
 for x in [-.416,0,.416]:box(x,2.124,.399,.239,.179,.027,brass,.012)
 stamp(0,1.844,.747,'+',.39,ink)
 stamp(0,-2.061,.747,'−',.39,ink)
 for j in range(10):
  y=-1.671+.346*j
  c=(ruby if amount<=10 else honey if amount<=30 else mint) if j<amount//10 else graphite
  box(0,y,.671,1.995,.312,.138,c,.043)
  if j<amount//10:box(0,y+.091,.743,1.91,.024,.018,white,.004)
 if k.startswith('charging'):boltmark(.732,-.392,.967,1.3)
@register('acplug nocell')
def charge_overlay(k):
 root.rotation_euler=(-.19,.20,0)
 if k=='acplug':boltmark(.732,-.392,.967,1.3)
 else:crossing(.544,-.949,1.04,1.363)

@register(state_ids('signal'))
def waves(k):
 n=int(''.join(x for x in k if x.isdigit()))//20
 root.rotation_euler=(-.122,-.175,.04)
 if 'wifi' in k:
  disc(0,-1.63,.018,.423,.438,silver)
  disc(0,-1.63,.251,.363,.061,mint if n else steel)
  for j in range(5):
   r=.887+.622*j
   a=pi*.243
   # Raised enamel strips in bent stainless channel.
   pts=[(R*sin(t*a/26),-1.63+R*cos(t*a/26)) for R,seq in [(r+.26,range(-26,27)),(r-.26,range(26,-27,-1))] for t in seq]
   plate(pts,0,.343,aluminium if j<n else black)
   pts=[(R*sin(t*a/26),-1.63+R*cos(t*a/26)) for R,seq in [(r+.181,range(-25,26)),(r-.181,range(25,-26,-1))] for t in seq]
   plate(pts,.195,.115,mint if j<n else dark)
   arc(0,-1.63,.254,r+.129,pi/2-a*.91,pi/2+a*.91,.014,ice if j<n else steel)
 else:
  for j in range(5):
   x=-1.795+.903*j
   h=.91+.767*j
   box(x,-1.93+h*.5,0,.789,h,.6,nickel,.087)
   box(x,-1.93+h*.5,.298,.642,h-.142,.108,mint if j<n else graphite)
   pin(x,-1.673,.367)
  box(0,-2.021,0,4.53,.209,.694,graphite,.06)
 if k.startswith('secure'):latch(1.233,-.996,.662,1.137)
 if k.startswith('limited'):
  plate([(.01,-2.104),(2.271,-2.104),(1.139,.054)],.521,.29,black)
  plate([(.235,-1.95),(2.05,-1.95),(1.139,-.167)],.701,.18,honey)
  box(1.14,-1.069,.816,.218,.717,.063,ink)
  disc(1.14,-1.668,.816,.146,.065,ink)
