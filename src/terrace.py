"""Stone marquetry for Cherry Terrace. Dimensions in metres."""
from math import ceil, cos, hypot, pi, sin, tau


def mosaic(face, finish):
    # Honed surfaces diffuse the reflected sun. Brass is reserved for thin seams.
    def stone(code, rough=.72):
        return finish(code, 'stone', 0, rough, 3.1, .54, vein=True)

    night = stone('201932')
    ink = stone('332447')
    iris = stone('654393')
    lilac = stone('997bb6')
    plum = stone('492b63')
    lapis = stone('28395b')
    jade = stone('267875')
    mint = stone('72afa6')
    bone = stone('eddbbe')
    pearl = stone('c9bdd6')
    brass = finish('e8af61', 'alloy', .76, .57, 5, .47)
    bronze = finish('ae7346', 'alloy', .65, .58, 5, .49)

    # The coordinate u measures distance along the pool, starting at the
    # middle of the front edge. v is the outward offset from the coping.
    # Follow a quarter circle at each corner so the weave never breaks.
    corner = 1.53
    bend = 1.84 + corner * pi/2
    def court(u, v):
        sign = -1 if u < 0 else 1
        u = abs(u)
        if u <= 1.84:
            return sign*u, -3.575-v
        if u >= bend:
            return sign*(2.46+v), u-bend-2.955
        a = (u-1.84)/corner
        return sign*(1.84+(.62+v)*sin(a)), -2.955-(.62+v)*cos(a)

    # Inlay courses sit within the top 7 mm of the pavement. Use separate
    # heights for overlapping material boundaries and the two plait strands.
    def lay(points, material, level):
        # Trim the design flush with the slab at all four outside edges.
        for axis,sign,limit in ((1,1,24),(1,-1,10),(0,1,28),(0,-1,28)):
            if all(p[axis]*sign<=limit for p in points):
                continue
            clipped = []
            for a,b in zip(points[-1:]+points[:-1],points):
                da,db = limit-a[axis]*sign,limit-b[axis]*sign
                if (da<0<db) or (db<0<da):
                    t = da/(da-db)
                    clipped.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
                if db>=0:
                    clipped.append(b)
            if len(clipped)<3:
                return
            points = clipped
        face([(x,y,.072+level*.00022) for x,y in points], material)

    def band(project, start, end, lo, hi, material, level, steps):
        a = [project(start,lo),project(start,hi)]
        for i in range(1,steps+1):
            t = start+(end-start)*i/steps
            b = [project(t,lo),project(t,hi)]
            lay([a[0],b[0],b[1],a[1]], material, level)
            a = b

    def ribbon(points, width, material, level):
        # Bisect consecutive segments so joins stay flush through tight turns.
        prev = None
        for i,(x,y) in enumerate(points):
            a,b = points[max(0,i-1)],points[min(len(points)-1,i+1)]
            dx,dy = b[0]-a[0],b[1]-a[1]
            r = width*.5/hypot(dx,dy)
            pair = [(x-dy*r,y+dx*r),(x+dy*r,y-dx*r)]
            if prev:
                lay([prev[0],pair[0],pair[1],prev[1]],material,level)
            prev = pair

    # Broad concentric courses run out to the edge of the plaza. Changes of
    # scale keep the carved panels legible where the perspective compresses.
    for lo,hi,step,colours in [
        (0,1.68,.45,[night,ink,night,lapis]),
        (1.68,3.78,.74,[plum,iris,ink,iris]),
        (3.78,6.32,1.06,[lapis,ink,plum,night]),
        (6.32,10.5,1.28,[ink,iris,plum,iris]),
        (10.5,25.54,1.82,[lapis,night,plum,ink])]:
        for i in range(-ceil(31/step),ceil(31/step)):
            a,b = i*step,(i+1)*step
            n = 12 if abs(a)<bend+2 else 2
            band(court,a,b,lo,hi,colours[int(abs(i+.5))%4],0,n)
            if lo:
                band(court,a,b,lo,lo+.052,brass,1,n)
                for j,c in enumerate([bronze,night,colours[2]]):
                    inset = .06+j*.031
                    p = [(a+inset,(lo+hi)/2),((a+b)/2,lo+inset),
                         (b-inset,(lo+hi)/2),((a+b)/2,hi-inset)]
                    lay([court(*q) for q in p],c,2+j)

    # Long sweeping vines thread the gaps between the larger roundels.
    # They turn both corners and return up the opposite side of the terrace.
    for middle,reach,period,weight in [(2.73,.88,2.55,.13),(5.05,1.12,3.4,.19),
                                       (8.38,1.82,4.26,.22),(13.8,3.14,5.1,.25),
                                       (21.06,3.92,6.15,.33)]:
        for side in (-1,1):
            points = [court(t/16,middle+side*reach*cos(pi*t/(16*period)))
                      for t in range(-496,497)]
            for j,(ratio,colour) in enumerate([(1.25,night),(1,brass),(.68,lapis),(.31,pearl if side==1 else jade)]):
                ribbon(points,weight*ratio,colour,5+j+(side+1)*2)
        for i in range(-int(31/period),int(31/period)+1):
            u = i*period
            # Four nested fields of pointed tesserae in every cartouche.
            for half in (-1,1):
                for mirror in (-1,1):
                    for j,(scale,c) in enumerate([(1,bronze),(.89,night),(.69,iris),(.39,mint)]):
                        pts = []
                        for k in range(24):
                            t = k*tau/24
                            a = scale*.133*period*cos(t)
                            b = scale*.18*reach*sin(t)*(1-.6*abs(cos(t)))
                            pts.append(court(u+half*(.133*period+a),
                                             middle+mirror*(.25*reach+b+a*reach/period)))
                        lay(pts,c,5+j)

    def borders(project,start,end,v,width,steps,level):
        for a,b,c in [(0,1,brass),(.1,.9,night),(.24,.76,jade),(.41,.59,bone)]:
            band(project,start,end,v+a*width,v+b*width,c,level,steps)
            level += 1

    for v in [.018,1.505]:
        borders(court,-31,31,v,.15,512,2)

    # An unbroken pair of gold-edged straps weaves around the pool. Each
    # crossing alternates over and under, including the rounded corners.
    pitch = 2.13
    def plait(u,side):
        return court(u,.838+side*.515*cos(pi*u/pitch))
    for i in range(-15,16):
        for side,fill in [(1,pearl),(-1,jade)]:
            p = [plait((i-.5+j/48)*pitch,side) for j in range(49)]
            for j,(w,c) in enumerate([(.204,night),(.173,brass),(.124,fill),(.026,ink)]):
                ribbon(p,w,c,6+j)
        u = (i+.5)*pitch
        side = (-1)**i
        p = [plait(u+j*pitch/48,side) for j in range(-5,6)]
        for j,(w,c) in enumerate([(.204,night),(.173,brass),(.124,pearl if side==1 else jade),(.026,ink)]):
            ribbon(p,w,c,10+j)
        # Split palmettes between the loops, scaled down toward the horizon.
        for flip in (-1,1):
            for j,(scale,c) in enumerate([(1,brass),(.88,plum),(.65,lilac),(.46,iris)]):
                pts = []
                for k in range(32):
                    t = tau*k/32
                    x = .57*cos(t)
                    y = .205*sin(t)*(1-.85*abs(cos(t)))
                    pts.append(court(i*pitch+x*scale,.838+flip*(.18+y*scale)))
                lay(pts,c,2+j)

    def roundel(x,y,r,count):
        # Two layers of overlapping lancets, surrounded by a chain of lozenges.
        def polar(t,d):
            return x+r*d*cos(t), y+r*d*sin(t)
        steps = count*8
        edges = [(1,night),(.982,brass),(.962,ink),(.888,brass),(.872,night),
                 (.842,pearl),(.816,plum),(.30,brass),(.279,lapis),(.221,jade),
                 (.177,brass),(.15,night),(.108,bone),(.074,bronze)]
        for j,((hi,c),lo) in enumerate(zip(edges,[d for d,_ in edges[1:]]+[0])):
            if lo:
                band(polar,0,tau,lo,hi,c,15,steps)
            else:
                lay([polar(k*tau/steps,hi) for k in range(steps)],c,15)
        for i in range(count*2):
            a = i*pi/count
            w = pi/count*.44
            lay([polar(a-w,.926),polar(a,.954),polar(a+w,.926),polar(a,.897)],
                bone if i%2 else jade,16)
        for i in range(count):
            a = i*tau/count
            for tier,(base,tip,fill) in enumerate([(.307,.807,iris if i%2 else lapis),
                                                    (.224,.653,jade if i%2 else lilac)]):
                angle = a+tier*pi/count
                for j,(scale,c) in enumerate([(1,brass),(.89,night),(.74,fill),(.23,bone)]):
                    # Two circular sides meet in a pointed almond.
                    pts = []
                    for k in range(24):
                        t = tau*k/24
                        h = cos(t)
                        d = (tip+base+(tip-base)*scale*h)/2
                        offset = sin(t)*(1-.74*abs(h))*pi/count*.98*scale
                        pts.append(polar(angle+offset,d))
                    lay(pts,c,17+tier*4+j)

    # The central clasp and the paired medallions tie the long sides together.
    roundel(0,-4.45,.851,16)
    for side in (-1,1):
        for x,y,r,n in [(5.02,-1.03,2.27,24),(6.43,4.6,3.26,28),
                        (6.48,12.12,3.87,32),(7.28,20.12,3.78,32)]:
            roundel(side*x,y,r,n)
        # Satellite rosettes link the outer aisle with the central procession.
        for x,y,r in [(4.67,-4.26,.87),(8.63,.62,1.12),(10.96,7.58,1.78),
                      (10.88,15.94,1.63),(13.9,11.9,2.75),(16.88,18.9,3.1),
                      (21.1,12.3,3.43),(23.8,20.16,3.44)]:
            roundel(side*x,y,r,12 if r<1.2 else 20)
