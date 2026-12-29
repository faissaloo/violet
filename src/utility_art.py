"""Audio hardware for PulseAudio, the tray and GTK file dialogs."""
def driver(x,y,z,r,c):
 sub(x,y,z,0,r)
 for j,(rad,matl) in enumerate([(1,nickel),(.919,black),(.792,c),(.512,graphite)]):
  disc(0,0,j*.06,rad,.163,matl)
 ring(0,0,.233,.789,.068,graphite)
 for j in range(3):ring(0,0,.218,.547+j*.063,.016,steel)
 ball(0,0,.261,.413,graphite).scale.z=.535
 for i in range(4):
  a=pi*(.25+i*.5)
  pin(.932*cos(a),.932*sin(a),.116)
 pop()

def cabinet_speaker(x,y,z,size,angle=0):
 sub(x,y,z,angle,size)
 box(0,0,0,2.342,3.944,1.197,oak,.107)
 box(0,0,.572,2.173,3.787,.228,dark,.093)
 driver(0,-.643,.72,.99,aluminium)
 driver(0,1.015,.719,.594,honey)
 disc(.863,-1.593,.744,.068,.055,green)
 box(0,-1.784,.69,1.106,.13,.051,black,.031)
 box(0,-1.804,.717,.981,.023,.014,steel,.004)
 for d in [-1,1]:
  box(.814*d,-2.011,0,.347,.128,.787,black)
  for q in [-1,1]:pin(.957*d,1.767*q,.699)
 pop()

@register('audiopcb dac hifi headset earbuds audiojack broadcast unlatched enabled flatline volumeup')
def audio_hardware(k):
 if k=='audiopcb':
  root.rotation_euler=(-.34,-.376,-.101)
  # Half-height PCIe board. Gold fingers, analogue sockets and capacitor cans.
  box(.112,.298,0,4.027,2.824,.184,emerald)
  box(-.59,-1.335,0,1.834,.556,.17,emerald)
  for j in range(15):
   if j!=4:box(-1.395+.115*j,-1.402,.098,.094,.381,.051,brass,.011)
  for j in range(6):
   y=-.92+j*.123
   wire([(-1.32,y,.107),(.114+j*.092,y,.107),(.573+j*.092,y+.458,.107),(1.686,y+.458,.107)],.016,brass)
  box(-1.934,.158,0,.197,4.263,.754,aluminium)
  box(-1.64,2.17,0,.742,.149,.765,silver)
  for j,c in enumerate([mint,lilac,honey,red]):
   y=1.365-.691*j
   box(-1.593,y,.197,.751,.622,.596,graphite)
   hinge(-2.138,y,.111,.279,.386,c)
   hinge(-2.334,y,.111,.153,.043,black)
  for j in range(3):
   for i in range(2):
    x=.931+i*.661;y=1.275-.623*j
    disc(x,y,.419,.276,.62,navy)
    disc(x,y,.736,.241,.058,aluminium)
    for a in [-.785,.785]:box(x,y,.77,.368,.029,.016,steel,.003,a)
  for i in range(11):
   for side in [-1,1]:
    box(-.337+i*.105-.516,.68+side*.728,.16,.061,.284,.058,silver)
  box(-.317,.678,.261,1.398,1.397,.299,graphite)
  stamp(-.33,.732,.426,'DSP',.502,cream)
  graph(-.31,.361,.419,.953,.34,cyan,18)
  for j in range(7):socket(.05+j*.28,1.552,.091,.093,brass)
 elif k=='dac':
  root.rotation_euler=(.474,-.265,.043)
  box(0,0,0,4.237,1.959,2.644,aluminium,.138)
  box(0,0,1.292,4.186,1.857,.168,navy)
  for x in [-1.426,-.398]:
   socket(x,0,1.393,.434)
   for i in [-1,1]:pin(x,i*.652,1.396)
  for j in range(5):box(.437,.477-.217*j,1.386,.306,.111,.061,[red,honey,mint,mint,mint][j])
  disc(1.33,0,1.507,.56,.518,steel)
  disc(1.33,0,1.776,.509,.08,nickel)
  line(1.41,.129,1.553,.399,1.834,.073,ink)
  for j in range(8):box(-.881,.989,-.936+j*.216,1.634,.021,.071,ink)
 elif k=='hifi':
  for d in [-1,1]:cabinet_speaker(1.11*d,0,0,.906)
 elif k=='headset':
  for r,c,h in [(1.82,steel,.155),(1.636,leather,.17),(1.975,nickel,.06)]:
   arc(0,.07,0,r,-.32,pi+.32,h,c)
  for i in [-1,1]:
   sub(1.541*i,-.892,0,i*-.344)
   for x,r,w,c in [(.456,.801,.209,indigo),(.24,1.088,.282,aluminium),(0,1.098,.229,graphite),(-.293,1.017,.487,leather)]:
    hinge(i*x,0,0,r,w,c)
   pin(.221*i,.38,.989)
   pop()
 elif k in ['earbuds','audiojack']:
  for sign in [-1,1]:
   sub(sign*.864,0,.101*sign,-sign*.316)
   if k=='earbuds':
    ball(0,.944,0,.873,porcelain)
    driver(0,.944,.729,.599,dark)
    box(0,-.61,0,.517,2.515,.523,porcelain,.153)
    box(0,-1.886,0,.511,.197,.514,steel)
    box(0,-1.876,.274,.241,.089,.023,ink)
    stamp(0,-1.287,.269,'L' if sign<0 else 'R',.343,steel)
   else:
    for lo,hi,r,c in [(-2.175,-1.38,.194,black),(-1.375,.358,.482,ruby if sign==1 else graphite),(.359,.511,.451,aluminium),(.515,2.133,.215,brass)]:
     disc(0,(lo+hi)/2,0,r,hi-lo,c).rotation_euler.x=pi/2
    for j in range(8):ring(0,-1.152+j*.16,0,.482,.039,steel).rotation_euler.x=pi/2
    for y in [1.225,1.75]:ring(0,y,0,.221,.052,ink).rotation_euler.x=pi/2
   pop()
 elif k=='broadcast':
  sub(0,.382,0,0,.862)
  for i in [-1,1]:
   for j in [1.647,2.376]:arc(0,0,0,j,(-.837 if i==1 else pi-.837),(.837 if i==1 else pi+.837),.176,silver)
  ball(0,0,0,.799,red)
  for i in [-1,1]:line(.114*i,-.397,1.254*i,-2.861,0,.269,aluminium)
  for j in range(3):line(-.387-j*.247,-1.114-j*.563,.387+j*.247,-1.114-j*.563,0,.141,steel)
  pop()
 elif k=='unlatched':latch(-.244,0,0,2.165,True)
 elif k=='enabled':
  ring(0,0,0,1.914,.198,aluminium)
  swipe(.036,-.021,.293,1.097,mint)
 elif k=='flatline':
  graph(0,0,.015,4.478,3.861,mint,31)
  for i in range(23):
   x=i*.196-2.156
   box(x,0,-.123,.114,.28+abs(sin(i*.683)*cos(i*.178))*3.737,.307,azure)
 else:
  cabinet_speaker(-1,.028,0,1)
  for j in range(3):arc(-.823,-.102,.61,1.404+j*.791,-.64,.64,.14,[ice,mint,silver][j])
