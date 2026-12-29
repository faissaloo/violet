"""The annotation palette, dialogs and file-manager commands."""
def note_symbol(x,y,z,scale,c,mark):
 sub(x,y,z,0,scale)
 if mark=='!':
  plate([(-2.239,-1.741),(2.239,-1.741),(0,2.189)],0,.391,nickel)
  plate([(-2.061,-1.621),(2.061,-1.621),(0,1.959)],.201,.131,ink)
  plate([(-1.773,-1.466),(1.773,-1.466),(0,1.613)],.289,.124,c)
  box(0,.193,.393,.369,1.431,.117,ink)
  disc(0,-.971,.387,.232,.127,ink)
  for x,y in [(0,1.187),(-1.416,-1.258),(1.416,-1.258)]:pin(x,y,.359)
 else:
  for j,(r,material) in enumerate([(2.088,nickel),(1.956,c)]):plate([(r*cos(pi/8+i*pi/4),r*sin(pi/8+i*pi/4)) for i in range(8)],.216*j,.24,material)
  if mark=='x':crossing(0,0,.374,1.745,white)
  else:text(0,.028,.369,mark,3.652,white,'Serif-Bold').data.extrude=.063
 pop()
def pinboard(x,y,z,c,size=1):
 sub(x,y,z,.541,size)
 for lo,hi,r,col in [(-2.037,-.401,.087,silver),(-.456,-.196,1.089,c),(-.19,1.022,.731,c),(1.023,1.367,.941,c)]:
  disc(0,(lo+hi)*.5,0,r,hi-lo,col).rotation_euler.x=pi/2
 for y in [-.092,1.049]:ring(0,y,0,.744,.059,nickel).rotation_euler.x=pi/2
 pop()

def print_mount(x,y,z,sc=1,a=.112):
 sub(x,y,z,a,sc)
 box(0,0,0,4.219,3.732,.174,cream)
 print_photo(0,.183,.097,3.917,3.043,photograph('Clouds_by_Tibor_Mokanszki.jpg'))
 pop()

@register('markoval picktool panwheel')
def annotation_controls(k):
 root.rotation_euler=(-.175,-.189,.051)
 if k=='markoval':
  # Rolled red enamel rail, with adjustment blocks at its control points.
  for z,t,c in [(0,.202,nickel),(.103,.179,ruby)]:
   wire([(1.974*cos(i*pi/48),1.505*sin(i*pi/48),z) for i in range(96)],t,c,True)
  for x,y in [(1.974,0),(-1.974,0),(0,1.505),(0,-1.505)]:
   box(x,y,.178,.558,.558,.366,nickel,.046)
   box(x,y,.367,.383,.383,.054,navy,.029)
   pin(x,y,.41)
 elif k=='picktool':
  # An aluminium pointer catching a corner of a stitched selection outline.
  for j in range(5):
   for sign in [-1,1]:
    box(-1.626+j*.667,.604+1.426*sign,0,.445,.173,.142,honey,.023)
    box(-.292+1.553*sign,-.592+j*.598,0,.173,.392,.142,honey,.023)
  pointer(.926,-.672,.385,.828,porcelain)
 else:
  # Four-way pan control with a textured trackball in its bearing.
  for i in range(4):
   sub(a=i*pi/2)
   box(0,1.108,0,.674,1.484,.323,nickel,.04)
   plate([(-.866,1.386),(.866,1.386),(0,2.322)],.016,.363,nickel)
   plate([(-.534,1.513),(.534,1.513),(0,2.114)],.216,.063,indigo)
   pop()
  disc(0,0,.132,1.061,.41,graphite)
  ring(0,0,.321,.907,.112,brass)
  ball(0,0,.228,.807,grain('8751cb',(57,69,25),.31,.286))
 frame_object()

@register('warning error question sharelink sketchpen highlighter markarrow markrect marktext marker pixelate softblur cliplink emptyhistory editphoto moremenu thumbtack unpin wineruntime speedlimit detached disconnectusb dialogbox filepreview handshake')
def desktop_art(k):
 if k in ['warning','error','question']:
  note_symbol(0,0,0,1,{'warning':honey,'error':ruby,'question':azure}[k],{'warning':'!','error':'x','question':'?'}[k])
 elif k=='sharelink':
  for y in [-1.58,1.58]:line(-1.377,0,1.326,y,0,.447,nickel)
  for x,y,c in [(-1.377,0,emerald),(1.326,1.58,indigo),(1.326,-1.58,azure)]:
   ball(x,y,0,.802,c);ring(x,y,0,.778,.081,silver)
 elif k in ['sketchpen','highlighter']:
  sub(0,0,0,-.718)
  for lo,hi,r,c in [(-1.512,1.389,.427,orange if k=='sketchpen' else honey),(1.389,2.202,.496,graphite),(-1.782,-1.514,.347,nickel)]:
   disc(0,(lo+hi)/2,0,r,hi-lo,c).rotation_euler.x=pi/2
  for y in [1.338,-1.338]:ring(0,y,0,.428,.041,nickel).rotation_euler.x=pi/2
  if k=='highlighter':plate([(-.306,-1.697),(.306,-1.697),(.306,-2.117),(-.306,-2.482)],0,.317,gold)
  else:
   plate([(-.281,-1.717),(.281,-1.717),(0,-2.511)],0,.334,graphite)
   box(.489,1.366,0,.114,1.282,.236,aluminium)
  pop()
  wire([(-1.381,-1.781,.082),(-.588,-1.57,.082),(.346,-1.849,.082),(1.936,-1.655,.082)],.079 if k=='sketchpen' else .243,ink if k=='sketchpen' else honey)
 elif k in ['markrect','markarrow']:
  if k=='markrect':
   for q in [-1,1]:
    box(q*1.829,0,0,.341,3.246,.237,ruby)
    box(0,1.459*q,0,3.859,.341,.237,ruby)
  else:dart(0,0,0,-.666,1.148,ruby)
  for x in [-1.829,1.829]:
   for y in [-1.459,1.459]:
    if k=='markarrow' and x*y>0:continue
    box(x,y,.528,.527,.527,.229,nickel)
    box(x,y,.647,.314,.314,.081,navy)
 elif k=='marktext':
  text(0,0,0,'T',5.266,navy,'Serif-Bold').data.extrude=.386
  box(1.871,0,0,.159,4.076,.341,honey)
  for i in [-1,1]:box(1.865,1.973*i,0,.729,.136,.296,brass)
 elif k=='marker':
  for i in range(3):
   x=1.492*i-1.473;y=.919-i*.991
   disc(x,y,.316*i,1.083,.341,nickel)
   disc(x,y,.316*i+.19,.954,.118,[ruby,azure,indigo][i])
   stamp(x,y,.316*i+.262,str(i+1),1.664,white)
 elif k in ['pixelate','softblur']:
  print_mount(0,0,0,1,.041)
  if k=='pixelate':
   for j in range(20):
    x=j%5;y=j//5
    box(-.548+x*.636,.415-y*.63,.294+(x+y)*.044,.624,.598,.306,[navy,ice,emerald,azure,lilac,teal][(x*23+y*13)%6])
  else:
   for j in range(14):
    a=j*.64
    ball(.719+(.23+j*.067)*cos(a),-.42+(.23+j*.067)*sin(a),.466+.029*j,.572,[silver,ice,white][j%3]).scale.z=.451
 elif k=='cliplink':
  checksheet()
  for i in [-1,1]:
   sub(.716*i,-.462+.492*i,.563+.139*i,.561)
   ring(0,0,0,.827,.218,nickel if i==-1 else brass).scale.x=1.431;pop()
 elif k=='emptyhistory':
  bind_calendar(0,.033,0,.947)
  sub(.737,-.87,.887,.267)
  box(0,0,0,3.417,1.354,.68,navy,.117)
  box(.542,0,0,2.414,1.394,.711,cream,.105)
  for i in range(3):box(-1.482+i*.221,0,.37,.094,1.096,.045,aluminium)
  pop()
 elif k in ['editphoto','filepreview']:
  print_mount(0,0,0)
  if k=='editphoto':paintbrush(.984,.011,-.649)
  else:locator(.412,-.387,.481,1.034)
 elif k=='moremenu':
  for i in range(3):
   x=1.556*(i-1)
   ring(x,0,0,.562,.091,nickel)
   ball(x,0,0,.502,cream)
 elif k in ['thumbtack','unpin']:
  root.rotation_euler=(.476,-.464,-.148)
  pinboard(0,0,0,ruby if k=='thumbtack' else steel,1.168)
  if k=='unpin':crossing(.898,-.453,1.225,1.193)
 elif k=='wineruntime':
  # An open compatibility window with four independently tilted panes.
  for j,col in enumerate([azure,indigo,ruby,honey]):
   x=(j%2-.5)*1.912;y=(j//2-.5)*1.923
   sub(x,y,0)
   g.rotation_euler.y=.426 if x>0 else -.426
   box(0,0,0,2.047,1.855,.285,nickel)
   box(0,0,.163,1.831,1.656,.109,col);pop()
  spanner(.118,-.031,1.022,-.698,1.203)
 elif k=='speedlimit':
  dial(2.038,graphite)
  for i,c in enumerate([mint,honey,ruby]):arc(0,0,.163,1.54,.253+i*.85,1.024+i*.85,.123,c)
  line(0,0,1.1,1.012,.308,.168,white)
  disc(0,0,.329,.298,.219,nickel)
  stamp(0,-.791,.254,'KiB/s',.572,cream)
 elif k in ['detached','disconnectusb']:
  usb_shell(graphite)
  if k=='detached':dart(.968,.318,.812,pi/2,.566,orange)
  else:crossing(.834,-.883,.703,1.213)
 elif k=='dialogbox':
  sash(0,0,0,1.141,navy)
  for j in range(3):box(-.159,.364-.276*j,.284,2.974-.497*j,.092,.129,steel)
  for i in [-1,1]:pad(i*.919,-.977,.349,1.219,.598,indigo if i>0 else steel,'OK' if i>0 else 'ESC')
 elif k=='handshake':
  for i in [-1,1]:
   sub(i*1.133,0,.143*i,-i*pi/2)
   connector(0,.41,0)
   box(0,-.669,0,1.821,1.198,.817,navy if i>0 else indigo)
   for j in range(3):box(0,-.438-.26*j,.408,1.447,.124,.134,silver)
   pop()
