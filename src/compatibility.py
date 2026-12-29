"""Installation media, a program cartridge and the print queue."""
@register('wineinstall winerun spooler')
def winehandler(k):
 root.rotation_euler=(.411,-.361,.041)
 if k=='wineinstall':
  bundle(-.527,.297,-.746,1.117,oak)
  sub(.665,-.397,1.044,.068,.893)
  disc(0,0,0,1.857,.204,nickel,.054)
  for j,c in enumerate([ice,lilac,mint,cream,silver,white]):
   ring(0,0,.114,.627+j*.189,.027,c)
  disc(0,0,.119,.526,.096,navy)
  ring(0,0,.166,.436,.063,brass)
  pop()
  spanner(1.127,.138,1.793,-.532,1.041,aluminium)
 elif k=='winerun':
  box(0,0,0,3.643,3.981,.958,graphite,.144)
  box(0,.367,.463,3.373,3.044,.219,navy,.092)
  for i,c in enumerate([blue,mint,honey,ruby]):
   box((i%2-.5)*1.379,(i//2-.5)*1.234+.399,.593,1.291,1.147,.138,c,.073)
  for i in range(15):
   if i!=4:box(-1.347+i*.192,-1.646,.462,.155,.583,.151,brass)
  plate([(-.684,-.771),(-.684,1.49),(1.304,.343)],.841,.337,ink)
  plate([(-.568,-.591),(-.568,1.291),(1.042,.331)],1.063,.231,cream)
 else:
  for j in range(3):
   sub(j*.123,j*.241,.178*j,.207-.121*j)
   box(0,0,0,3.314,3.491,.119,cream)
   for i in range(9):box(0,1.199-i*.317,.077,2.638,.073,.038,steel)
   pop()
  hinge(.062,-1.283,1.01,.633,3.764,aluminium)
  for d in [-1,1]:
   for j in range(3):ring(.062+d*(1.347+j*.121),-1.283,1.01,.636,.044,graphite).rotation_euler.y=pi/2
  for x in [-1.651,1.65]:
   hinge(x,-1.279,1.011,.724,.177,graphite)
   hinge(x*1.166,-1.279,1.011,.337,.394,nickel)
 frame_object()
