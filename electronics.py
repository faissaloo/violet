"""Digital desk clock, photovoltaic scientific calculator and an M.2 solid state drive."""
def digital_clock():
 global g
 start(.257,-.316,-.017)
 casing=grain('717681',(2,98,4),.79,.34)
 box(0,0,-.194,4.442,2.687,1.592,casing,.145)
 box(0,0,.549,4.401,2.662,.272,black,.091)
 box(0,0,.679,4.298,2.566,.099,aluminium,.041)
 box(0,0,.716,4.185,2.452,.094,mat('09091a',.19,.193),.038)
 for x in [-1.649,1.649]:box(x,-1.388,-.071,.593,.194,.994,dark,.054)
 for x in [-1.414,0,1.414]:
  box(x,1.377,-.127,1.477 if x==0 else .819,.124,.486,dark,.032)
  for j in range(9):box(x-.29+.072*j,1.442,-.127,.023,.013,.359,steel,.003)
 led=mat('d3baff',0,.217,2.53)
 off=mat('251c38',0,.52)
 pale=mat('9671fc',0,.28,1.133)
 for x,digit in zip([-1.405,-.582,.59,1.406],'2214'):
  for i,(dx,dy,rot) in enumerate([(0,.59,0),(.302,.293,1),(.302,-.293,1),(0,-.59,0),(-.302,-.293,1),(-.302,.293,1),(0,0,0)]):
   active=i in [[1,2],[0,1,6,4,3],[],[1,2,5,6]][int(digit)-1]
   g=group(root,(x+dx+.061*dy,.153+dy,.784),(0,0,pi/2-.061 if rot else 0))
   slab([(-.279,0),(-.211,.068),(.211,.068),(.279,0),(.211,-.068),(-.211,-.068)],.019,led if active else off,.005)
 g=root
 for y in [-.138,.442]:disc(0,y,.785,.076,.022,led)
 for i,day in enumerate('MO TU WE TH FR SA SU'.split()):
  typography(-1.461+i*.487,-.846,.785,day,.184,led if i==1 else pale,'Sans-Bold')
 box(-.974,-1.011,.782,.264,.026,.012,led)
 typography(-1.462,.997,.785,'24 H',.14,pale,'Sans-Bold')
 typography(1.39,.997,.785,'ALARM  07:00',.131,pale,'Sans')
 save('kclock')

def scientific():
 global g
 start(-.285,.144,.114)
 panel=grain('545964',(3,129,3),.67,.36)
 solar=mat('4f241a',.38,.189)
 pcb=mat('a9bb9a',0,.397)
 key=mat('242531',0,.48)
 porcelain=mat('e2e4e6',.08,.356)
 orange=mat('e4541b',.09,.352)
 box(0,0,-.047,2.893,4.669,.493,black,.153)
 box(0,0,.154,2.811,4.604,.241,panel,.106)
 box(0,1.52,.267,2.627,1.443,.094,black,.047)
 box(.519,1.965,.331,1.436,.402,.043,steel,.019)
 for i in range(5):box(-.047+i*.284,1.965,.367,.268,.356,.039,solar,.011)
 typography(-.767,2.034,.329,'SCIENTIFIC',.147,white,'Sans-Bold')
 typography(-.777,1.876,.329,'SOLAR   /   FX',.099,buff,'Sans')
 box(0,1.277,.332,2.381,.794,.066,pcb,.023)
 typography(-1.074,1.523,.379,'RAD   MATH',.092,ink,'Sans-Bold','LEFT')
 typography(-1.074,1.341,.379,'τ = 2π',.172,black,'SansMono','LEFT')
 typography(1.087,1.073,.379,f"{m.tau:.9f}",.282,black,'SansMono-Bold','RIGHT')
 for x,t in [(-1.067,'SHIFT'),(-.641,'ALPHA'),(.641,'MODE'),(1.067,'ON')]:
  disc(x,.533,.33,.176,.113,orange if t=='SHIFT' else key)
  typography(x,.533,.39,t,.087,white,'Sans-Bold')
 disc(0,.529,.326,.319,.091,key)
 ring(0,.529,.398,.219,.084,silver)
 disc(0,.529,.401,.133,.037,dark)
 for i in range(4):
  a=i*pi/2
  g=group(root,(.235*m.sin(a),.529+.235*m.cos(a),.485),(0,0,-a))
  slab([(-.047,-.026),(0,.035),(.047,-.026)],.006,black,.002)
 g=root
 function_keys=['x⁻¹','x²','√','xʸ','log','ln','(−)','hyp','sin','cos','tan','π','RCL','ENG','(',')','S⇔D','M+']
 number_keys=['7','8','9','DEL','AC','4','5','6','×','÷','1','2','3','+','−','0','.','EXP','Ans','=']
 for row,keys in enumerate([function_keys,number_keys]):
  columns=6 if row==0 else 5
  pitch=2.574/columns
  for i,t in enumerate(keys):
   x=(i%columns-(columns-1)*.5)*pitch
   y=(.033-.293*(i//columns)) if not row else (-.947-.355*(i//columns))
   color=key if not row else orange if i in [3,4] else porcelain
   box(x,y,.286,pitch-.018,.254 if not row else .332,.067,black,.026)
   box(x,y,.356,pitch-.064,.214 if not row else .284,.151,color,.036)
   size=.142 if not row else .234 if len(t)==1 else .137
   typography(x,y,.436,t,size,black if color==porcelain else white,'Sans-Bold')
 s.render.resolution_x=s.render.resolution_y=768
 save('kcalc')
 s.render.resolution_x=s.render.resolution_y=512

def solid_state():
 global g
 start(-.375,-.242,.533)
 board=surface(mat('134638',.23,.48),'enamel')
 trace=mat('45866b',.33,.42)
 pin=mat('f7c362',.71,.275)
 package=surface(mat('18191c',.05,.593),'enamel')
 # 2242 module with an edge screw cutout and a keyed connector.
 shape=[(-2.263,1.102),(1.921,1.102),(1.921,1.014),(2.252,1.014),(2.252,-.553),(1.883,-.553),(1.883,-.672),(2.252,-.672),(2.252,-1.031),(1.921,-1.031),(1.921,-1.102),(-2.263,-1.102)]
 shape+=[(-2.263+.188*m.cos(i*pi/32),.188*m.sin(i*pi/32)) for i in range(-16,17)]
 slab(shape,.104,board,.009)
 for i in range(-11,12):
  a=i*pi/24
  box(-2.263+.242*m.cos(a),.242*m.sin(a),.056,.094,.037,.009,pin,.001,a)
 for j in range(32):
  y=-.978+j*.063
  if -.725<y<-.531:continue
  box(2.087,y,.058,.332,.046,.011,pin,.003)
  box(1.765,y,.054,.285,.013,.003,trace,.001)
 for y in [-.979,.969]:
  for i in range(26):
   x=-2.119+i*.151
   disc(x,y,.056,.032,.008,brass,.003)
   disc(x,y,.062,.016,.006,black,.002)
 for x in [-1.783,-.403,.933,1.565]:
  for j in range(7):
   y=-.756+j*.24
   line(x-.18,y-.093,x+.018,y+.106,.056,.014,trace)
   box(x+.087,y+.106,.057,.135,.014,.006,trace,.002)
 for x in [-1.115,.306]:
  box(x,0,.128,1.273,1.582,.147,package,.039)
  disc(x-.487,.652,.204,.039,.006,steel)
  for i,t in enumerate(['VIOLET','3D NAND','V8  512 GB']):
   typography(x,.224-i*.223,.207,t,.173 if not i else .14,buff if not i else silver,'Sans-Bold')
  for i in range(18):box(x-.368+i*.042,-.479,.209,.012+i%3*.005,.159,.005,steel,.001)
 box(1.339,.312,.132,.635,.893,.141,dark,.031)
 typography(1.339,.314,.212,'NVMe',.143,white,'Sans-Bold')
 for i in range(6):
  for x in [-1.884,-.403,1.209,1.494]:
   y=(-.755+i*.233 if x<0 else -.756+i*.107)
   box(x,y,.092,.127,.071,.059,silver,.006)
   box(x,y,.104,.079,.074,.051,walnut,.005)
 box(-.421,-.743,.218,2.607,.271,.032,black,.007)
 typography(-.421,-.741,.237,'NVMe   •   1 TB SSD   •   M.2',.124,paper,'Sans-Bold')
 s.render.resolution_x=s.render.resolution_y=768
 save('partitionmanager')
 s.render.resolution_x=s.render.resolution_y=512
