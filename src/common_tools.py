"""Security, transfer and system utility objects."""
def rackbox(x,y,z,r,c):
 sub(x,y,z,0,r)
 box(0,0,0,4.116,2.72,1.751,c)
 for d in [-1,1]:
  box(1.811*d,0,.883,.288,2.587,.153,nickel)
  for q in [-1,1]:pin(1.813*d,q*1.137,.985)
 for j in range(3):
  yy=.817-j*.801
  box(0,yy,.916,3.201,.648,.191,graphite)
  for i in range(7):box(-1.35+.241*i,yy,1.022,.106,.411,.062,black)
  disc(1.303,yy,1.042,.108,.097,mint if j!=1 else orange)
  box(.641,yy,1.034,.819,.322,.061,aluminium)
  stamp(.641,yy,1.069,f'0{j+1}',.231,ink)
 pop()
def container_box(x,y,z,r,c):
 sub(x,y,z,0,r)
 box(0,0,0,4.013,1.871,1.731,c)
 for d in [-1,1]:
  box(d*1.929,0,.872,.156,1.884,.176,nickel)
  for q in [-1,1]:pin(1.937*d,.811*q,.978)
  box(0,d*.888,.872,3.839,.118,.188,c)
 for i in range(11):box(-1.573+i*.314,0,.907,.172,1.584,.194,c)
 for d in [-1,1]:
  box(.294*d,0,1.024,.057,1.624,.067,nickel)
  hinge(.438*d,-.211,1.074,.061,.327,graphite)
  for q in [-1,1]:box(.294*d,q*.711,1.047,.187,.141,.094,steel)
 pop()

@register('keycabinet vaultwall masterkey tunnelpath sealdrive piecebank parcelcross virtualframe cargoqueue splitdisk rewindunit linkdesk packetlens')
def sys_tools(k):
 root.rotation_euler=(.312,-.333,.044)
 if k=='keycabinet':
  box(0,0,0,3.511,3.944,.826,emerald,.175)
  box(0,0,.466,3.196,3.651,.213,steel)
  for j in range(4):
   box(0,1.312-.876*j,.591,2.964,.772,.143,navy)
   box(-.657,1.312-.876*j,.681,1.276,.33,.081,cream)
   hinge(.73,1.312-.876*j,.774,.114,.966,nickel)
  key(.289,.116,1.081,1.046,-.623,brass)
 elif k=='vaultwall':
  shape=[(-1.911,1.963),(1.911,1.963),(1.83,-.459),(1.25,-1.369),(0,-2.063),(-1.25,-1.369),(-1.83,-.459)]
  for s1,z,c in [(1,0,nickel),(.893,.326,blue),(.701,.456,navy)]:plate([(x*s1,y*s1)for x,y in shape],z,.353,c)
  for j in range(3):
   y=.692-.563*j
   hinge(0,y,.789,.134,2.076-.267*j,aluminium)
   disc(-.491+j*.528,y,.926,.229,.143,honey)
 elif k=='masterkey':
  passkey(-.344,.084,0,1.054)
  key(.953,-.264,.721,.904,-.289,nickel)
 elif k=='tunnelpath':
  for j,c in enumerate([indigo,lilac,mint]):
   sub(.191*j,-.237*j,.569*j,0,1-j*.104)
   arc(0,0,0,1.861,0,pi,.298,c)
   for d in [-1,1]:box(d*1.86,-.658,0,.595,1.371,.591,c)
   pop()
  dart(.303,-.491,1.871,-pi/2,.659,porcelain)
 elif k=='sealdrive':
  box(0,0,0,3.578,4.087,.698,graphite,.127)
  box(0,.213,.357,3.323,3.341,.141,aluminium)
  for d in [-1,1]:
   for q in [-1,1]:pin(1.476*d,.22+q*1.451,.448)
  for i in range(14):
   if i!=8:box(-1.37+i*.206,-1.805,.342,.148,.362,.104,brass)
  latch(0,.227,.708,1.383)
 elif k=='piecebank':
  rackbox(0,-.746,0,1,navy)
  for i in range(5):
   for j in range([1,2,1,3,2][i]):
    box((i-2)*.759,.91+j*.612,0,.681,.56,1.232,[azure,teal,mint][j])
  dart(.527,-.694,1.543,pi/2,.752,cyan)
 elif k=='parcelcross':
  for i in [-1,1]:
   bundle(i*1.191,-i*.733,0,.53,ruby if i<0 else buff)
   dart(i*.77,i*1.206,1.088,pi if i>0 else 0,.636,ruby if i>0 else nickel)
 elif k=='virtualframe':
  root.rotation_euler=(.441,-.514,.074)
  for d in [-1,1]:
   for q in [-1,1]:
    box(d*1.722,q*1.722,0,.186,.186,3.622,nickel)
    box(d*1.722,0,q*1.722,.186,3.628,.186,azure)
    box(0,d*1.722,q*1.722,3.622,.186,.186,blue)
  display(0,0,0,.742,'day')
 elif k=='cargoqueue':
  for j,c in enumerate([navy,blue,cyan]):container_box((j%2)*.326,-1.488+1.543*j,0,.783,c)
  for i in [-1,1]:box(1.413*i,-2.356,0,.349,.359,1.807,oak)
 elif k=='splitdisk':
  root.rotation_euler=(.242,-.377,.179)
  for j,c in enumerate([emerald,orange,navy]):
   x=-1.322+1.324*j
   box(x,0,0,1.158,3.237,.613,c)
   for i in range(5):box(x-.446+i*.222,-1.651,.099,.126,.381,.244,brass)
   for i in range(2):box(x,-.559+i*1.246,.379,.887,1.028,.188,graphite)
  ruler(0,.177,.74,.083,1.077)
 elif k=='rewindunit':
  server_unit(0,-1.253,0,steel)
  vintage_clock(0,.712,0,.815)
  arc(-.174,.592,.632,1.718,-.224,3.114,.197,emerald)
  dart(-1.866,.337,.621,pi/2,.433,mint)
 elif k=='linkdesk':
  display(-.704,.511,0,.759,'night')
  display(.758,-.479,.822,.696,'day')
  dart(-.941,-.944,1.418,0,.474,brass)
  dart(.817,1.204,1.366,pi,.474,azure)
 else:
  matrixpanel(0,.422,0,4.076,2.864)
  graph(0,.472,.525,3.537,2.811,ice)
  for i,c in enumerate([emerald,honey,blue,ruby]):
   box(-1.489+.983*i,-1.423,.057,.889,.623,.69,c)
   for j in range(5):box(-1.727+.983*i+j*.118,-1.336,.433,.067,.27,.063,brass)
  locator(.698,-.007,.774,.722)
 frame_object()
