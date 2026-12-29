"""Supplemental app, notification and network states found in local application icon directories."""
@register('basicide chartbench telegramquiet telegramalert sharedhost proofdesk modemstick')
def package(k):
 if k=='basicide':
  sash(-.06,.181,0,1.168,emerald,.058,'code')
  for i in range(2):keycover(-.86+i*1.742,-1.292,.643,'F'+str(i+5),.979,[emerald,navy][i])
  gear(1.648,.38,.781,.948,nickel)
 elif k=='chartbench':
  root.rotation_euler=(.631,-.379,.113)
  box(0,-1.14,0,4.171,.256,3.432,aluminium)
  for j in range(4):
   h=1.042+j*.681
   box(-1.533+j*1.01,h/2-.967,0,.805,h,1.668,[azure,emerald,honey,ruby][j])
   for i in range(j+1):box(-1.521+j*1.011,-.588+i*.704,.856,.702,.041,.024,cream)
  wire([(-1.543,.044,1.157),(-.522,.273,1.251),(.494,1.299,1.254),(1.521,2.109,1.191)],.128,brass)
 elif k in ['telegramquiet','telegramalert']:
  telegram()
  if k=='telegramquiet':
   sub(.976,-1.163,1.145,0,.535);soundhorn(0);pop()
  else:
   note_symbol(.911,-1.134,1.124,.576,honey,'!')
 elif k=='sharedhost':
  server_unit(0,-.703,0,steel);server_unit(0,.521,0,navy)
  for x,y,r in [(-.714,1.199,.599),(.148,1.391,.885),(.926,1.073,.661),(.109,.886,.803)]:ball(x,y,1.488,r,aluminium)
  dart(.801,-.874,1.533,pi/2,.614,mint)
 elif k=='proofdesk':
  checksheet()
  for j in range(3):box(-.902+j*.447,.62-j*.554,.421,1.253,.168,.084,honey)
  pencil(1.332,.431,.684,-.427,ruby)
  swipe(.114,-1.332,.93,.668,emerald)
 elif k=='modemstick':
  root.rotation_euler=(.244,-.316,-.326)
  usb_shell(cream)
  for j in range(4):
   h=.327+.286*j
   box(-.517+j*.341,-1.269+h/2,.519,.241,h,.176,green)
  for i in range(2):arc(.035,.743,.479,1.547+.36*i,-.56,.516,.107,azure)
 frame_object()

@register(state_ids('progress'))
def connecting(k):
 # NetworkManager calls these by frame name while acquiring a connection.
 s.render.resolution_x=s.render.resolution_y=224
 s.cycles.samples=16
 root.rotation_euler=(-.123,-.141,.024)
 phase,j=map(int,k[6:].split('-'))
 count=14 if phase==4 else 11
 for i in range(count):
  a=pi/2-i*pi*2/count
  box(1.922*cos(a),1.922*sin(a),0,.753,.437,.431,[mint,ice,azure,steel][min((j-i-1)%count,3)],.089,a)
  box(2.131*cos(a),2.131*sin(a),.222,.051,.255,.032,nickel,.007,a)
 if phase==4:latch(0,0,.222,1.055)
 else:
  for i in range(3):
   h=.636+i*.469
   box(-.649+i*.634,-.661+h/2,.195,.487,h,.417,mint if i<phase else graphite)

@register('radio3g radiocdma1x radioedge radioevdo radiogprs radiohspa radiolte radioumts')
def status_modem(k):
 s.render.resolution_x=s.render.resolution_y=256
 name=k[5:].upper()
 root.rotation_euler=(-.103,-.153,0)
 signal_frame(0,-.634,0,4.318,2.336,graphite)
 stamp(0,-.622,.438,'1X' if name=='CDMA1X' else name,1.253 if len(name)>3 and name!='CDMA1X' else 1.684,mint)
 for i in range(5):box(-1.499+i*.768,.957+.149*i,0,.608,.639+.295*i,.569,nickel,.052)
 frame_object()
