# Circular arcs from /usr/share/pixmaps/ubuntu-logo.svg (Ubuntu Circle of Friends).
def ubuntu(parent,position,scale):
 global g
 previous=g
 g=group(parent,position)
 g.scale=(scale,)*3
 chrome=mat('edf1ff',.94,.19)
 def coord(x,y):return ((x-15.65)*.198,(16.5-y)*.198)
 for x,y in [(7.18,15.82),(21.1,8.48),(20.35,24.45)]:
  o=disc(*coord(x,y),0,.663,.36,chrome)
  o.modifiers[0].width=.105
 for (x,y),arcs in [
  ((14.73,24.42),[(8.08,-5.55,-4.25),(4.83,-2.85,.35),(-10.87,7.85,6.58),(-11,2.37,.25),(4.71,-1,-2.8),(2.89,-.82,-.13)]),
  ((25,23.23),[(-11,.55,-12.83),(4.85,-1.88,2.2),(8.22,.78,5.55),(8.08,-1.05,2.6),(4.58,1.6,2.48)]),
  ((7.15,11),[(4.65,1,.1),(4.84,1.52,.63),(8.12,6.58,-3.52),(6.42,.1,-.75),(4.63,.92,-1.95),(-11,-10.37,5.49)])]:
  pts=[]
  for r,dx,dy in arcs:
   k=m.copysign(m.sqrt(r*r/(dx*dx+dy*dy)-.25),r)
   cx,cy=x+dx/2-k*dy,y+dy/2+k*dx
   a=m.atan2(y-cy,x-cx)
   span=2*m.asin(m.hypot(dx,dy)/(2*r))
   count=max(2,round(abs(span)*28))
   for i in range(count):
    t=a+span*i/count
    pts.append(coord(cx+abs(r)*m.cos(t),cy+abs(r)*m.sin(t)))
   x+=dx
   y+=dy
  pts=[p for i,p in enumerate(pts) if (i==0 or m.dist(p,pts[0])>.145) and (i==0 or m.dist(p,pts[i-1])>.028)]
  n=len(pts)
  mesh=b.data.meshes.new('arc')
  faces=[list(range(n))[::-1],list(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
  mesh.from_pydata([(x,y,z) for z in [-.18,.18] for x,y in pts],[],faces)
  o=b.data.objects.new('arc',mesh)
  s.collection.objects.link(o)
  b.context.view_layer.objects.active=o
  finish(chrome,.04)
  o.modifiers[0].width=.055
  o.modifiers[0].use_clamp_overlap=False
 g=previous
def programmer_dvorak():
 # US ANSI physical keys, XKB us(dvp) base and Shift levels.
 def keys(base,shift):
  assert len(base)==len(shift)
  return [(1,k,h) for k,h in zip(base,shift)]
 rows=[
  keys('$&[{}(=*)+]!#','~%7531902468`')+[(2,'Backspace','')],
  [(1.5,'Tab','')]+keys(';,.PYFGCRL/@',':<>       ?^')+[(1.5,chr(92),'|')],
  [(1.75,'Caps','')]+keys('AOEUIDHTNS-','          _')+[(2.25,'Enter','')],
  [(2.25,'Shift','')]+keys("'QJKXBMWVZ",'"         ')+[(2.75,'Shift','')],
  [(w,k,'') for w,k in [(1.5,'Ctrl'),(1.25,'Meta'),(1.25,'Alt'),(7,''),(1.25,'Alt'),(1.25,'Meta'),(1.5,'Ctrl')]]
 ]
 box(0,0,0,3.92,1.4,.175,aluminium)
 box(0,0,.088,3.8,1.27,.014,dark)
 for i,row in enumerate(rows):
  left=-7.5
  y=(2-i)*.245
  for w,key,shift in row:
   x=(left+w/2)*.25
   left+=w
   special=w>1 and key!=chr(92)
   box(x,y,.15,w*.25-.019,.224,.111,buff if special else paper,.018)
   if shift.strip():
    label(x-.038,y-.039,.206,key,.123,ink)
    label(x+.043,y+.048,.206,shift,.108,ink)
   elif key=="Meta":ubuntu(g,(x,y,.216),.041)
   elif key:label(x,y,.206,key,.101 if special else .147,ink)
  assert left==7.5
