# ================================================================ THE NEIGHBOUR'S SON — world: two desi houses that share one wall, the street, the rooms
WTOP=2.08          # dividing wall (x=0) top
FWT=1.72           # front boundary wall (y=-4.6) top
FL1=.3; FL2=4.1; RZ=7.9
PEACH=M('#EDC9A2',.9,kind='wall'); PEACH2=M('#DDB085',.9,kind='wall'); MINT=M('#BFE0CF',.9,kind='wall'); MINT2=M('#9FCDB6',.9,kind='wall')
WHT=M('#F4F1EA',.7); CONC=M('#B9B4AA',.9,kind='concrete'); CONC2=M('#9C978E',.9,kind='concrete'); DKG=M('#2A2C30',.6)
GLASS=M('#2A3E52',.06,spec=1.0); STEELG=M('#C9CED6',.3,metal=.85); IRON=M('#26282C',.45,metal=.5)
TEAL=M('#2E8B8B',.45,metal=.4); MAROON=M('#7A1E2E',.45,metal=.4); WOOD=M('#7A4E2C',.6,kind='wood'); WOODL=M('#B98A5A',.6,kind='wood')
def wall_holes(axis,c,t,a0,a1,z0,z1,holes,mat):
    """wall in the plane x=c (axis 'x', spans y a0..a1) or y=c (axis 'y', spans x a0..a1), thickness t, with rectangular holes (a0,a1,z0,z1)"""
    As=sorted(set([a0,a1]+[h[0] for h in holes]+[h[1] for h in holes])); Zs=sorted(set([z0,z1]+[h[2] for h in holes]+[h[3] for h in holes]))
    for i in range(len(As)-1):
        for j in range(len(Zs)-1):
            am=(As[i]+As[i+1])/2; zm=(Zs[j]+Zs[j+1])/2
            if any(h[0]<am<h[1] and h[2]<zm<h[3] for h in holes): continue
            ha=(As[i+1]-As[i])/2; hz=(Zs[j+1]-Zs[j])/2
            if axis=='x': B.box((c,am,zm),(t/2,ha,hz),mat,0)
            else: B.box((am,c,zm),(ha,t/2,hz),mat,0)
def frame(axis,c,side,a0,a1,z0,z1,mat=WHT,t=.25,sill=True):
    """white frame round an opening; side = which way the outer face looks (+1/-1 along the wall normal)"""
    d=t/2+.035; am=(a0+a1)/2; zm=(z0+z1)/2; ha=(a1-a0)/2; hz=(z1-z0)/2
    P=(lambda a,z,off=0.0:(c+side*off,a,z)) if axis=='x' else (lambda a,z,off=0.0:(a,c+side*off,z))
    S=(lambda sa,sz,sn:(sn,sa,sz)) if axis=='x' else (lambda sa,sz,sn:(sa,sn,sz))
    B.box(P(a0-.05,zm),S(.05,hz+.1,d),mat,.01); B.box(P(a1+.05,zm),S(.05,hz+.1,d),mat,.01); B.box(P(am,z1+.05),S(ha+.1,.05,d),mat,.01)
    if sill: B.box(P(am,z0-.045,.06),S(ha+.16,.045,d+.06),mat,.01)
    else: B.box(P(am,z0-.05),S(ha+.1,.05,d),mat,.01)
def deco_window(axis,c,side,a0,a1,z0,z1,cur='#E8D8B8',grill=True,glow=0.0):
    """closed window drawn ON the wall (glass + curtain + frame + grill) — no hole, so no hollow house behind it"""
    am=(a0+a1)/2; zm=(z0+z1)/2; ha=(a1-a0)/2; hz=(z1-z0)/2; off=.125
    P=(lambda a,z,o:(c+side*o,a,z)) if axis=='x' else (lambda a,z,o:(a,c+side*o,z))
    S=(lambda sa,sz,sn:(sn,sa,sz)) if axis=='x' else (lambda sa,sz,sn:(sa,sn,sz))
    cm=M(cur,.9,kind='fabric',emit=glow) if glow else M(cur,.9,kind='fabric')
    B.box(P(am,zm,off+.004),S(ha,hz,.004),cm,0)
    B.box(P(am,zm,off+.012),S(ha,hz,.002),M('#9DB4C8',.05,spec=1.0,alpha=.35) if not glow else cm,0)
    frame(axis,c,side,a0,a1,z0,z1)
    if grill:
        for k in range(1,6): B.box(P(a0+(a1-a0)*k/6,zm,off+.05),S(.012,hz,.012),IRON,0)
        for zz in (z0+hz*.66,z0+hz*1.33): B.box(P(am,zz,off+.05),S(ha,.012,.012),IRON,0)
def ceiling_fan(loc,col='#F4F1EA',speed=7.0):
    e=empty(loc); ocyl((0,0,-.18),.025,.36,STEELG,e,rot=(0,0,0),seg=8); ocyl((0,0,-.4),.13,.1,M(col,.4),e,rot=(0,0,0),seg=16)
    rot=empty((0,0,-.42),e)
    for k in range(3): obox((.46*math.cos(2*pi*k/3),.46*math.sin(2*pi*k/3),0),(.38,.07,.008),M(col,.4),.01,rot,rot=(0,R(4),2*pi*k/3))
    fx.add(rot,lambda o,t:setattr(o,'rotation_euler',(0,0,speed*t)))
    return e
def plastic_chair(x,y,rz,col):
    a=R(rz); c=math.cos(a); s=math.sin(a); m=M(col,.35,spec=.4)
    def P(lx,ly): return (x+lx*c-ly*s,y+lx*s+ly*c)
    px,py=P(0,0); B.box((px,py,.5),(.3,.3,.025),m,.02,rot=(0,0,a))
    px,py=P(0,.3); B.box((px,py,.85),(.3,.03,.32),m,.03,rot=(R(-8),0,a))
    for lx,ly in ((-.26,-.26),(.26,-.26),(-.26,.26),(.26,.26)): px,py=P(lx,ly); B.box((px,py,.24),(.035,.035,.24),m,.01,rot=(0,0,a))
    for sx in (-1,1): px,py=P(sx*.3,-.02); B.box((px,py,.66),(.025,.25,.025),m,.01,rot=(0,0,a))
def water_tank(x,y,z,col='#1C1D21'):
    B.cyl((x,y,z+.62),.62,1.24,M(col,.6),seg=20); B.cyl((x,y,z+1.29),.3,.1,M(col,.6),seg=14); B.box((x,y,z+.03),(.75,.75,.03),CONC2,0)
def pot_plant(x,y,s=1.0,seed=1,flower=None):
    r=random.Random(seed); B.cyl((x,y,.22*s),.24*s,.44*s,M('#B4694A',.85),seg=12,r2=.3*s)
    for i in range(4): B.ico((x+r.uniform(-.15,.15)*s,y+r.uniform(-.15,.15)*s,(.6+r.uniform(0,.35))*s),(.22+r.uniform(0,.1))*s,LEAF if i%2 else LEAF2,sc=(1,1,1.2),sub=1)
    if flower:
        for i in range(5): B.ico((x+r.uniform(-.25,.25)*s,y+r.uniform(-.25,.25)*s,(.75+r.uniform(0,.35))*s),.06*s,M(flower,.6),sub=1)
def bougainvillea(x0,x1,y,z,seed=3):
    r=random.Random(seed); FL=[M('#E0409A',.7),M('#C8307E',.7),M('#F06AB8',.7)]
    x=x0
    while x<x1:
        B.ico((x,y+r.uniform(-.12,.12),z+r.uniform(-.15,.3)),r.uniform(.28,.42),LEAF if r.random()<.5 else LEAF2,sc=(1,.7,.8),sub=1)
        for k in range(3): B.ico((x+r.uniform(-.3,.3),y+r.uniform(-.25,.25),z+r.uniform(-.1,.4)),r.uniform(.1,.17),FL[k],sub=1)
        x+=r.uniform(.35,.55)
def pole(x,y,h=7.6):
    B.cyl((x,y,h/2),.12,h,CONC2,seg=8); B.box((x,y,h-.5),(.9,.06,.06),CONC2,0)
    for sx in (-.7,-.25,.25,.7): B.cyl((x+sx,y,h-.38),.03,.1,WHT,seg=6)
def street_lamp(x,y,face=1,on=False):
    B.cyl((x,y,3.0),.07,6.0,STEELG,seg=8); B.box((x,y+face*.55,5.95),(.05,.6,.04),STEELG,0); B.box((x,y+face*1.1,5.88),(.14,.24,.05),M('#2A2C30',.5),.01)
    B.box((x,y+face*1.1,5.82),(.11,.2,.012),M('#FFE2A8',.3,emit=6.0 if on else 0.0),0)
    if on: point((x,y+face*1.1,5.6),900,(1,.78,.5),r=.3)
def gate(x0,x1,y,col,z1=1.75):
    m=M(col,.45,metal=.4); w=x1-x0; n=int(w/.14)
    B.box(((x0+x1)/2,y,.06),(w/2,.04,.06),m,.01); B.box(((x0+x1)/2,y,z1),(w/2,.04,.04),m,.01); B.box(((x0+x1)/2,y,z1*.55),(w/2,.03,.03),m,.01)
    for k in range(n+1): B.box((x0+w*k/n,y,z1/2),(.018,.018,z1/2),m,0)
    for k in range(4): B.ico((x0+w*(k+.5)/4,y,z1*.55+.18),.09,m,sc=(1,.3,1),sub=1)
def mini_house(x0,x1,y0,y1,col,face=-1,floors=2,seed=1,tank=True):
    """background row house: block with drawn windows, parapet, tank"""
    r=random.Random(seed); m=M(col,.9,kind='wall'); h=FL1+floors*3.8
    B.box(((x0+x1)/2,(y0+y1)/2,h/2),((x1-x0)/2,(y1-y0)/2,h/2),m,0); B.box(((x0+x1)/2,(y0+y1)/2,h+.4),((x1-x0)/2,(y1-y0)/2,.04),m,0)
    yf=y0 if face==-1 else y1
    for (xa,xb) in ((x0,x0+.15),(x1-.15,x1)): B.box(((xa+xb)/2,(y0+y1)/2,h+.4),((xb-xa)/2,(y1-y0)/2,.4),m,0)
    B.box(((x0+x1)/2,yf,h+.4),((x1-x0)/2,.08,.4),m,0)
    for f in range(floors):
        zb=FL1+f*3.8+1.0; n=max(1,int((x1-x0)/3.2))
        for k in range(n):
            xc=x0+(x1-x0)*(k+.5)/n
            deco_window('y',yf,face,xc-.7,xc+.7,zb,zb+1.5,cur=r.choice(['#E8D8B8','#D9C2A0','#C9D8E8','#E8C9C9','#D8E8C9']),grill=(f==0))
        B.box(((x0+x1)/2,yf+face*.3,FL1+f*3.8+3.7),((x1-x0)/2,.3,.06),M(shade(col,.85),.8),0)
    if tank: water_tank(x0+1.2,(y0+y1)/2,h,r.choice(['#1C1D21','#2E5E8A','#1C1D21']))
def house(side,body,body2,cur_cols):
    """side=-1: Bunty's house x -12..-3 (passage wall at x=-3); side=+1: the neighbour's x 3..12 (passage wall at x=3). Front facade y=0, back y=10."""
    xp=3.0*side; xo=12.0*side; x0=min(xp,xo); x1=max(xp,xo); t=.25
    B.box(((x0+x1)/2,5.0,FL1/2),((x1-x0)/2+.15,5.15,FL1/2),CONC,0)                         # plinth
    for zz in (FL2-.15,RZ-.125): B.box(((x0+x1)/2,5.0,zz),((x1-x0)/2,5.0,.13),WHT if zz<5 else body2,0)
    B.box(((x0+x1)/2,-.12,FL2),((x1-x0)/2+.05,.16,.12),WHT,0)                              # floor band on the facade
    # passage wall (with the one real opening for this house)
    holes=[(2.4,4.0,5.15,6.75)] if side==-1 else [(2.4,4.0,1.35,2.95)]
    wall_holes('x',xp,t,0,10,FL1,RZ,holes,body)
    for (a0,a1,z0,z1) in holes: frame('x',xp,-side,a0,a1,z0,z1)
    # outer, back walls and parapet
    wall_holes('x',xo,t,0,10,FL1,RZ,[],body); wall_holes('y',10,t,x0,x1,FL1,RZ,[],body)
    # facade y=0: door + window on the ground floor, balcony door + window above
    xd=xp+side*-6.6 if side==-1 else xp+6.6; xw=xp+side*2.4
    xd=(x0+x1)/2+side*-2.6; xw=(x0+x1)/2+side*1.8
    wall_holes('y',0,t,x0,x1,FL1,RZ,[(xd-.75,xd+.75,FL1,3.0)],body)
    B.box((xd,.06,(FL1+3.0)/2),(.75,.04,(3.0-FL1)/2),WOOD,.02); B.box((xd+.52,-.02,1.6),(.03,.04,.12),M('#C9A24A',.3,metal=.9),.01)
    frame('y',0,-1,xd-.75,xd+.75,FL1,3.0,sill=False)
    B.box((xd,-.75,FL1/2+.05),(1.0,.75,(FL1+.1)/2),CONC2,0)                                   # door step
    deco_window('y',0,-1,xw-.9,xw+.9,1.3,2.9,cur=cur_cols[0])
    deco_window('y',0,-1,xw-.9,xw+.9,5.1,6.7,cur=cur_cols[1],grill=False)
    xb=xd; deco_window('y',0,-1,xb-.7,xb+.7,FL2+.05,FL2+2.6,cur=cur_cols[2],grill=False)    # balcony door
    B.box((xb,-.75,FL2-.06),(1.5,.75,.08),WHT,.01)                                            # balcony slab + railing
    for k in range(13): B.box((xb-1.45+k*.2417,-1.45,FL2+.5),(.02,.02,.5),IRON,0)
    B.box((xb,-1.45,FL2+1.0),(1.5,.035,.035),IRON,0)
    for sx in (-1,1): B.box((xb+sx*1.45,-.75,FL2+.5),(.02,.7,.02),IRON,0); B.box((xb+sx*1.45,-.75,FL2+1.0),(.03,.7,.03),IRON,0)
    # side (passage) wall details: drawn windows, AC unit, drain pipe, meter box, wall lamp
    deco_window('x',xp,-side,6.2,7.4,1.4,2.6,cur=cur_cols[3])
    deco_window('x',xp,-side,6.2,7.4,5.15,6.35,cur=cur_cols[3],grill=False)
    if side==-1: deco_window('x',xp,-side,8.3,9.3,1.6,2.6,cur='#E8E0C8')
    else: deco_window('x',xp,-side,2.4,4.0,5.15,6.75,cur='#F2D6A0',grill=False)   # (the neighbour's "legend" window is drawn separately when it glows)
    B.box((xp-side*.36,5.0,3.4),(.22,.45,.32),M('#E8E8E2',.5),.02); B.box((xp-side*.585,5.0,3.4),(.01,.3,.22),IRON,0)      # AC outdoor unit
    B.cyl((xp-side*.2,9.7,RZ/2),.06,RZ,M('#5A5F66',.6),seg=8)                                  # drain pipe
    B.box((xp-side*.16,-.0+1.2,1.6),(.05,.25,.3),M('#8A8F96',.5,metal=.4),.01)                # meter box
    # roof: parapet + water tank + stair room
    for (cx,cy,hx,hy) in (((x0+x1)/2,.1,(x1-x0)/2,.1),((x0+x1)/2,9.9,(x1-x0)/2,.1),(x0+.1,5.0,.1,5.0),(x1-.1,5.0,.1,5.0)): B.box((cx,cy,RZ+.4),(hx,hy,.4),body2,0)
    water_tank((x0+x1)/2+side*2.2,7.5,RZ,'#1C1D21' if side==-1 else '#2E5E8A')
    B.box((xo-side*1.6,8.2,RZ+1.4),(1.4,1.6,1.4),body2,0)
def wall_divide():
    """the boundary wall the whole story is about: x=0, from the front wall to the back; Bunty's face peach, the neighbour's mint"""
    B.box((-.0625,2.7,1.0),(.0625,7.3,1.0),PEACH,0); B.box((.0625,2.7,1.0),(.0625,7.3,1.0),MINT,0)
    B.box((0,2.7,2.04),(.155,7.32,.04),CONC,.005)
    for y in (-4.6,1.0,6.0,10.0): B.box((0,y,1.08),(.2,.2,1.08),CONC2,.01)
def front_wall():
    t=.125
    segs=[(-14.0,-6.2),(-3.8,0.0),(0.0,3.8),(6.2,14.0)]
    for (a,b) in segs:
        m=PEACH if b<=0 else MINT
        B.box(((a+b)/2,-4.6,FWT/2-.04),((b-a)/2,t,FWT/2-.04),m,0); B.box(((a+b)/2,-4.6,FWT-.035),((b-a)/2,t+.03,.035),CONC,.005)
    for x in (-6.2,-3.8,3.8,6.2,-14.0,14.0): B.box((x,-4.6,FWT/2+.15),(.22,.22,FWT/2+.15),CONC2,.01); B.box((x,-4.6,FWT+.34),(.26,.26,.04),WHT,.01)
    gate(-6.0,-4.0,-4.6,'#2E8B8B'); gate(4.0,6.0,-4.6,'#8E2A3A')
def street_set(night=False,across=True):
    B.box((0,-7.9,-.02),(60,2.7,.02),M('#3C3E42',.85,kind='asphalt'),0)
    for y in (-5.25,-10.55): B.box((0,y,.07),(60,.12,.07),CONC,0)
    B.box((0,-4.9,.035),(60,.3,.035),M('#B4ADA2',.8,kind='tile',h2='#A89F92',sc=3),0); B.box((0,-10.9,.035),(60,.3,.035),M('#B4ADA2',.8,kind='tile',h2='#A89F92',sc=3),0)
    B.box((0,8,-.02),(60,13,.02),M('#8A8270',.9,kind='concrete'),0)                           # yards / lanes behind
    B.box((0,-25,-.03),(60,14,.02),M('#8A8270',.9,kind='concrete'),0)
    for x in (-18,-2,14): pole(x,-5.0)
    for x in (-10,6,22): pole(x,-10.8)
    wires(-30,30,-5.0,-10.8,7.2,8,11)
    street_lamp(-9.0,-5.0,face=-1,on=night); street_lamp(10.5,-10.8,face=1,on=night)
    # our row continues left/right; houses across the street (the new neighbours' house is the one at x -6..4)
    mini_house(-26,-12.4,0,10,'#D9C7A8',seed=3); mini_house(12.4,26,0,10,'#C9B8D8',seed=4)
    if across:
        mini_house(-24,-7,-26,-15.5,'#E8D2B4',face=1,seed=5); mini_house(5,22,-26,-15.5,'#BFD3E0',face=1,seed=6)
        new_house()
        for x in (-20,-14,14,20): B.box((x,-11.25,.8),(2.6,.12,.8),M('#CBBFA8',.9,kind='wall'),0)
    tree(-10.6,-2.6,0,1.15,7); tree(10.8,-2.4,0,1.05,8); tree(-16,-12.6,0,1.2,9); tree(17,-12.8,0,1.1,10)
def new_house():
    """across the street: the new neighbours' house (pale yellow, fresh paint), gate in the middle"""
    m=M('#F2E2A0',.9,kind='wall'); m2=M('#E6D08A',.9,kind='wall')
    B.box((-1,-21,FL1/2),(5.15,5.2,FL1/2),CONC,0)
    B.box((-1,-21,(FL1+RZ)/2),(5,5,(RZ-FL1)/2),m,0)
    for (cx,cy,hx,hy) in ((-1,-16.1,5,.1),(-1,-25.9,5,.1),(-5.9,-21,.1,5),(3.9,-21,.1,5)): B.box((cx,cy,RZ+.4),(hx,hy,.4),m2,0)
    deco_window('y',-16.0,1,-4.6,-3.0,1.3,2.9,cur='#F4F1EA'); deco_window('y',-16.0,1,1.0,2.6,1.3,2.9,cur='#F4F1EA')
    deco_window('y',-16.0,1,-4.6,-3.0,5.1,6.7,cur='#F4F1EA',grill=False); deco_window('y',-16.0,1,1.0,2.6,5.1,6.7,cur='#F4F1EA',grill=False)
    B.box((-1,-15.96,1.65),(.8,.04,1.35),WOOD,.02); frame('y',-16.0,1,-1.8,-.2,FL1,3.0,sill=False)
    B.box((-1,-21,FL2-.13),(5,5,.13),WHT,0)
    for (a,b) in ((-8,-2.0),(0.0,6)): B.box(((a+b)/2,-11.25,.8),((b-a)/2,.12,.8),m,0); B.box(((a+b)/2,-11.25,1.64),((b-a)/2,.16,.04),CONC,0)
    gate(-2.0,0.0,-11.25,'#3A6EA8')
    water_tank(1.5,-23,RZ,'#E8E8E2')
    for sx in (-1,1): B.box((-1+sx*.8,-11.6,2.6),(.04,.04,.9),IRON,0)
def legend_window(x,y,z0,z1,glow=2.4):
    """the glowing curtain with a perfect boy's silhouette — every desi kid's enemy"""
    e=empty((x,y,(z0+z1)/2))
    obox((0,0,0),(.008,.8,(z1-z0)/2),M('#FFE2A8',.6,emit=glow),0,e)
    FR=M('#F4F1EA',.6)
    for sy in (-1,1): obox((-.035,sy*.85,0),(.03,.05,(z1-z0)/2+.05),FR,.01,e)
    for sz in (-1,1): obox((-.035,0,sz*((z1-z0)/2+.04)),(.03,.9,.04),FR,.01,e)
    obox((-.07,0,-(z1-z0)/2-.1),(.07,.98,.03),CONC,.005,e)
    for k in range(1,6): obox((-.05,-.8+1.6*k/6,0),(.008,.008,(z1-z0)/2),IRON,0,e)
    SIL=M('#4A2E1E',.8)
    obox((-.012,0,.32),(.004,.2,.2),SIL,0,e); obox((-.012,0,-.12),(.004,.32,.3),SIL,0,e); obox((-.012,-.42,-.12),(.004,.11,.3),SIL,0,e,rot=(R(-12),0,0)); obox((-.012,.42,-.12),(.004,.11,.3),SIL,0,e,rot=(R(12),0,0))
    return e
# ---------------------------------------------------------------- rooms (built inside the two houses so windows look in and out for real)
def lining(x0,x1,y0,y1,z0,z1,mat,holes):
    """inner wall faces of a room: holes = dict(side->[(a0,a1,z0,z1)]) for 'W','E','S','N'"""
    t=.04
    wall_holes('x',x0+t/2,t,y0,y1,z0,z1,holes.get('W',[]),mat); wall_holes('x',x1-t/2,t,y0,y1,z0,z1,holes.get('E',[]),mat)
    wall_holes('y',y0+t/2,t,x0,x1,z0,z1,holes.get('S',[]),mat); wall_holes('y',y1-t/2,t,x0,x1,z0,z1,holes.get('N',[]),mat)
def poster(axis,c,side,a,z,w,h,c1,c2,shape='rocket'):
    P=(lambda aa,zz,o:(c+side*o,aa,zz)) if axis=='x' else (lambda aa,zz,o:(aa,c+side*o,zz))
    S=(lambda sa,sz,sn:(sn,sa,sz)) if axis=='x' else (lambda sa,sz,sn:(sa,sn,sz))
    B.box(P(a,z,.01),S(w/2,h/2,.006),M(c1,.7),0)
    if shape=='rocket':
        B.box(P(a,z,.016),S(w*.08,h*.26,.004),M('#F4F1EA',.6),0); B.box(P(a,z+h*.3,.017),S(w*.06,h*.06,.004),M('#E8473A',.6),0)
        for sa in (-1,1): B.box(P(a+sa*w*.1,z-h*.22,.017),S(w*.05,h*.07,.004),M('#E8473A',.6),0)
        B.box(P(a,z-h*.33,.017),S(w*.05,h*.05,.004),M('#F2C14E',.4,emit=1.0),0)
        for k in range(6): B.box(P(a+(k-2.5)*w*.14,z+h*(.38-(k%2)*.7),.016),S(.012,.012,.003),M('#FFFFFF',.4,emit=1),0)
    else:
        B.cyl(P(a,z,.017),min(w,h)*.3,.006,M('#F4F1EA',.6),rot=((0,R(90),0) if axis=='x' else (R(90),0,0)),seg=20)
        for k in range(5): B.box(P(a+(k-2)*min(w,h)*.11,z+(.05 if k%2 else -.05)*h,.021),S(min(w,h)*.04,min(w,h)*.04,.003),M(c2,.6),0)
def board(axis,c,side,a,z,label=None,glowsil=False):
    """corkboard detective wall: silhouette with a big ?, empty photo frame, a name card, sticky notes, red string"""
    e=empty((c,a,z) if axis=='x' else (a,c,z),rot=((0,0,R(90*side)) if axis=='x' else ((0,0,0) if side==-1 else (0,0,R(180)))))
    obox((0,.01,0),(.78,.03,.58),M('#B88A55',.9,kind='fabric'),.01,e); obox((0,-.015,0),(.82,.01,.62),WOOD,.005,e)
    obox((0,-.03,.05),(.2,.004,.27),M('#F4F1EA',.7),0,e)                                          # the silhouette paper
    SIL=M('#2A2C34',.8); obox((0,-.036,.2),(.07,.003,.07),SIL,0,e); obox((0,-.036,-.02),(.11,.003,.13),SIL,0,e)
    q=text('?',(0,-.045,.0),(0,-1,0),.32,M('#D9302C',.5,emit=.3),.01,e); q['keep']=1
    obox((-.5,-.03,.25),(.16,.004,.2),M('#F4F1EA',.7),0,e); obox((-.5,-.033,.25),(.13,.003,.16),M('#9AA6B2',.7),0,e)   # empty photo
    q2=text('?',(-.5,-.042,.2),(0,-1,0),.18,M('#2A2C34',.6),.01,e); q2['keep']=1
    obox((-.5,-.03,-.27),(.2,.004,.09),M('#F4F1EA',.7),0,e)
    q3=text(label or '???',(-.5,-.04,-.3),(0,-1,0),.09 if label else .1,M('#2A2C34',.6),.008,e); q3['keep']=1
    for (px,pz,col) in ((.5,.32,'#F2D64E'),(.52,-.05,'#9CE07A'),(.46,-.36,'#F2A6C8')): obox((px,-.03,pz),(.12,.004,.1),M(col,.7),0,e)
    for (ax,az,bx,bz) in ((-.5,.25,0,.15),(-.5,-.27,0,-.05),(.5,.32,0,.15),(.52,-.05,0,-.05)):
        dx=bx-ax; dz=bz-az; Lr=math.hypot(dx,dz); obox(((ax+bx)/2,-.05,(az+bz)/2),(Lr/2,.003,.006),M('#C8202A',.5),0,e,rot=(0,-math.atan2(dz,dx),0))
    for (px,pz) in ((-.5,.25),(-.5,-.27),(.5,.32),(.52,-.05),(0,.15),(0,-.05)): oico((px,-.055,pz),.022,M('#D9302C',.4),e,sub=1)
    if glowsil: obox((0,-.028,.05),(.22,.002,.29),M('#FFE2A8',.5,emit=1.2),0,e)
    return e
def bunty_room(evening=False,curtain_open=True,board_on=False):
    """Bunty's bedroom: first floor of the peach house, x -7..-3, y 1..5.6; the window (x=-3) looks across at the neighbour's house"""
    x0,x1,y0,y1,z0,z1=-7.0,-3.125,1.0,5.6,FL2,RZ-.25
    WL=M('#BFD7EA',.9,kind='wall'); FLR=M('#C9B89A',.6,kind='tile',h2='#BDAA8A',sc=1.5)
    B.box(((x0+x1)/2,(y0+y1)/2,z0+.005),((x1-x0)/2,(y1-y0)/2,.005),FLR,0); B.box(((x0+x1)/2,(y0+y1)/2,z1-.01),((x1-x0)/2,(y1-y0)/2,.01),WHT,0)
    lining(x0,x1,y0,y1,z0,z1,WL,dict(E=[(2.4,4.0,5.15,6.75)],S=[(-6.6,-5.6,z0,6.8)]))
    B.box((-6.1,.9,5.45),(.5,.02,1.35),WOOD,.01)                                                # door (open edge)
    B.box((-6.1,.4,(z0+z1)/2),(1.0,.5,(z1-z0)/2),M('#E6DCC8',.9,kind='wall'),0)                # hallway beyond the door
    # bed
    B.box((-6.2,4.475,z0+.25),(.75,1.075,.25),WOOD,.02); B.box((-6.2,4.475,z0+.56),(.72,1.05,.08),M('#F4F1EA',.8,kind='fabric'),.03)
    B.box((-6.2,5.52,z0+.75),(.78,.05,.75),WOOD,.02); B.box((-6.2,5.25,z0+.7),(.5,.2,.08),M('#FFFFFF',.8,kind='fabric'),.06)
    B.box((-5.1,5.25,z0+.31),(.25,.25,.31),WOODL,.02)                                         # nightstand
    # desk, chair, school bag, cricket bat
    B.box((-3.65,1.55,z0+.85),(.45,.45,.03),WOODL,.01)
    for sx in (-1,1):
        for sy in (-1,1): B.box((-3.65+sx*.4,1.55+sy*.4,z0+.42),(.03,.03,.42),WOODL,0)
    B.box((-3.65,1.55,z0+.92),(.15,.2,.05),M('#3E6FA8',.6),.01); B.box((-3.5,1.3,z0+.98),(.12,.08,.1),M('#E8473A',.6),.01)
    B.box((-4.4,1.55,z0+.52),(.28,.28,.03),M('#3A4A5A',.5),.01); B.box((-4.4,1.82,z0+.85),(.28,.03,.33),M('#3A4A5A',.5),.01)
    for sx in (-1,1):
        for sy in (-1,1): B.box((-4.4+sx*.24,1.55+sy*.24,z0+.25),(.025,.025,.25),STEELG,0)
    B.box((-4.4,1.75,z0+.92),(.24,.13,.32),M('#E0A030',.7,kind='fabric'),.05)
    B.box((-6.86,2.0,z0+.6),(.05,.1,.6),WOODL,.02,rot=(R(-6),0,0)); B.box((-6.86,2.0,z0+1.28),(.02,.03,.12),M('#1E1E24',.6),0,rot=(R(-6),0,0))
    # steel almirah, posters, rug, curtains
    B.box((-5.0,1.35,z0+1.0),(.5,.3,1.0),M('#8A9096',.35,metal=.6),.02); B.box((-5.0,1.04,z0+1.0),(.004,.004,.9),DKG,0)
    poster('x',x0+.04,1,2.4,z0+1.9,.8,1.1,'#2E3E6A','#F2C14E','rocket'); poster('x',x0+.04,1,3.6,z0+1.95,.7,.7,'#3E8E4A','#1E1E24','ball')
    B.cyl((-4.6,3.4,z0+.012),.9,.012,M('#E8B84A',.9,kind='fabric'),seg=28); B.cyl((-4.6,3.4,z0+.02),.6,.008,M('#D9443A',.9,kind='fabric'),seg=28)
    CU=M('#F2C14E',.9,kind='fabric')
    if curtain_open in (True,'open'):
        for (ya,yb) in ((2.12,2.38),(4.02,4.28)): B.box((-3.2,(ya+yb)/2,6.0),(.04,(yb-ya)/2,.85),CU,.02)
    elif curtain_open=='closed':
        for (ya,yb) in ((2.2,3.22),(3.18,4.2)): B.box((-3.2,(ya+yb)/2,6.0),(.04,(yb-ya)/2,.85),CU,.02)
    B.box((-3.2,3.2,6.92),(.03,1.2,.025),STEELG,0)
    if board_on: board('y',y1-.06,-1,-4.25,z0+1.65)
    # wall clock (north wall over the bed) + digital alarm clock on the nightstand
    B.cyl((-6.2,5.55,z0+2.2),.25,.04,M('#F4F1EA',.5),rot=(R(90),0,0),seg=24); B.cyl((-6.2,5.565,z0+2.2),.27,.02,M('#E8473A',.5),rot=(R(90),0,0),seg=24)
    for k in range(12): a=2*pi*k/12; B.box((-6.2+.2*math.sin(a),5.525,z0+2.2+.2*math.cos(a)),(.012,.004,.03 if k%3==0 else .015),DKG,0,rot=(0,a,0))
    fan=ceiling_fan((-5.0,3.3,z1),'#F4F1EA',speed=9.0)
    return dict(fan=fan)
def alarm_clock(x,y,z,label='11:00'):
    e=empty((x,y,z)); obox((0,0,.1),(.16,.08,.1),M('#1E1E24',.4),.02,e)
    t=text(label,(0,-.085,.1),(0,-1,0),.1,M('#FF3A2A',.4,emit=4.0),.004,e); t['keep']=1; return e
def clock_hands(hour,minute,x=-6.2,y=5.51,z=FL2+2.2):
    """hands on the wall clock"""
    e=empty((x,y,z)); ah=-2*pi*((hour%12)+minute/60)/12; am=-2*pi*minute/60
    h=empty((0,0,0),e,rot=(0,ah,0)); obox((0,-.01,.07),(.014,.004,.08),DKG,0,h)
    m=empty((0,0,0),e,rot=(0,am,0)); obox((0,-.012,.1),(.01,.004,.12),DKG,0,m)
    return e
def study_room(door_open=0.0):
    """the neighbour's son's room: ground floor of the mint house, x 3..7, y 1..5.6; window (x=3) faces Bunty's house"""
    x0,x1,y0,y1,z0,z1=3.125,7.0,1.0,5.6,FL1,FL2-.28
    WL=M('#F2E8D6',.9,kind='wall'); FLR=M('#A88A66',.55,kind='wood',sc=.5)
    B.box(((x0+x1)/2,(y0+y1)/2,z0+.005),((x1-x0)/2,(y1-y0)/2,.005),FLR,0); B.box(((x0+x1)/2,(y0+y1)/2,z1-.01),((x1-x0)/2,(y1-y0)/2,.01),WHT,0)
    lining(x0,x1,y0,y1,z0,z1,WL,dict(W=[(2.4,4.0,1.35,2.95)],S=[(4.9,6.5,z0,3.0)]))
    B.box((5.7,.1,(z0+z1)/2),(1.25,.06,(z1-z0)/2),M('#E6DCC8',.9,kind='wall'),0); B.box((5.7,.58,z0+.005),(1.25,.42,.005),FLR,0)
    B.box((5.7,.58,z1-.01),(1.25,.42,.01),WHT,0); B.box((4.5,.58,(z0+z1)/2),(.04,.42,(z1-z0)/2),M('#E6DCC8',.9,kind='wall'),0); B.box((6.9,.58,(z0+z1)/2),(.04,.42,(z1-z0)/2),M('#E6DCC8',.9,kind='wall'),0)
    B.box((5.0,.17,z0+1.6),(.3,.01,.22),WOOD,.005); B.box((5.0,.165,z0+1.6),(.26,.005,.18),M('#C98F62',.7),0)
    # desk on the north wall, lamp, books, chair
    DZ=.17
    B.box((4.8,5.18,z0+.85+DZ),(.8,.38,.03),WOODL,.01)
    for sx in (-1,1): B.box((4.8+sx*.74,5.18,z0+.42+DZ/2),(.04,.34,.42+DZ/2),WOODL,0)
    for k,(bx,col) in enumerate(((4.3,'#3E6FA8'),(4.45,'#C8302A'),(4.58,'#2E7D5A'),(4.7,'#F2C14E'))): B.box((bx,5.4,z0+1.03+DZ),(.05,.15,.15+.02*(k%2)),M(col,.6),.005)
    B.box((5.0,5.0,z0+.89+DZ),(.22,.16,.012),M('#F4F1EA',.7),0); B.box((5.25,5.0,z0+.89+DZ),(.012,.14,.006),M('#1E1E24',.5),0)
    B.box((5.55,5.38,z0+.9+DZ),(.08,.08,.02),DKG,0); B.cyl((5.55,5.38,z0+1.15+DZ),.012,.48,DKG,seg=6); B.cyl((5.45,5.2,z0+1.36+DZ),.11,.14,M('#2E7D5A',.4),rot=(R(35),0,0),seg=14,r2=.06)
    B.box((5.45,5.15,z0+1.3+DZ),(.06,.06,.01),M('#FFF2C8',.3,emit=8.0),0)
    B.box((4.8,4.4,z0+.5),(.26,.26,.03),M('#3A4A5A',.5),.01); B.cyl((4.8,4.4,z0+.535),.24,.012,M('#C8302A',.8,kind='fabric'),seg=20)
    for sx in (-1,1):
        for sy in (-1,1): B.box((4.8+sx*.22,4.4+sy*.22,z0+.24),(.022,.022,.24),STEELG,0)
    # trophies on shelves (east wall), medals (south-east), certificates (east + north)
    GOLD=M('#D9B24A',.25,metal=.9); SILV=M('#D0D4DA',.25,metal=.9)
    for k,zz in enumerate((1.25,1.85,2.45)):
        B.box((6.88,3.3,zz),(.12,1.4,.025),WOODL,.005)
        for j in range(5):
            yy=2.1+j*.6; s=.8+.2*((j+k)%3); m=GOLD if (j+k)%3 else SILV
            B.cyl((6.86,yy,zz+.04),.05*s,.05,WOODL,seg=10); B.cyl((6.86,yy,zz+.1*s),.018*s,.1*s,m,seg=8); B.cyl((6.86,yy,zz+.2*s),.075*s,.14*s,m,seg=14,r2=.04*s)
            for sy in (-1,1): B.box((6.86,yy+sy*.085*s,zz+.21*s),(.01,.025*s,.035*s),m,0)
    for j in range(5):
        yy=1.4+j*.25; B.box((6.94,yy,3.1),(.005,.035,.18),M(('#C8302A','#3E6FA8','#2E7D5A','#F2C14E','#7A4FA8')[j],.6),0,rot=(R(8*(j%2*2-1)),0,0)); B.cyl((6.93,yy,2.86),.05,.012,GOLD if j%2 else SILV,rot=(0,R(90),0),seg=12)
    for (yy,zz) in ((2.4,3.1),(3.3,3.1),(4.2,3.1)):
        B.box((6.95,yy,zz),(.01,.36,.27),WOOD,.005); B.box((6.94,yy,zz),(.005,.32,.23),M('#F4EAD0',.7),0); B.cyl((6.935,yy+.18,zz-.1),.05,.006,GOLD,rot=(0,R(90),0),seg=12)
        for li in range(3): B.box((6.935,yy-.05,zz+.1-li*.06),(.003,.2-.04*li,.008),M('#7A6A50',.7),0)
    for (xx,zz) in ((3.7,3.15),(6.3,3.2)):
        B.box((xx,5.56,zz),(.36,.01,.27),WOOD,.005); B.box((xx,5.55,zz),(.32,.005,.23),M('#F4EAD0',.7),0); B.cyl((xx+.18,5.545,zz-.1),.05,.006,GOLD,rot=(R(90),0,0),seg=12)
        for li in range(3): B.box((xx-.05,5.545,zz+.1-li*.06),(.2-.04*li,.003,.008),M('#7A6A50',.7),0)
    # bookshelf + globe near the door
    B.box((6.3,5.4,z0+1.0),(.45,.18,1.0),WOODL,.01)
    for zz in (.45,.95,1.45):
        for j in range(8): B.box((5.95+j*.1,5.4,z0+zz+.17),(.04,.12,.15),M(('#3E6FA8','#C8302A','#2E7D5A','#F2C14E','#7A4FA8','#E8E0C8','#1E1E24','#E07A2A')[(j+int(zz*3))%8],.6),.005)
    B.cyl((3.6,1.35,z0+.4),.04,.8,DKG,seg=6); B.ico((3.6,1.35,z0+1.0),.2,M('#3E8EC8',.5),sub=3)
    B.box((3.6,1.35,z0+.02),(.15,.15,.02),DKG,0)
    # curtains (open) + rod
    CU=M('#9CC3E6',.9,kind='fabric')
    for (ya,yb) in ((2.12,2.38),(4.02,4.28)): B.box((3.2,(ya+yb)/2,2.15),(.04,(yb-ya)/2,.85),CU,.02)
    B.box((3.2,3.2,3.08),(.03,1.2,.025),STEELG,0)
    fan=ceiling_fan((5.0,3.3,z1),'#E8E0C8',speed=9.0)
    # the door leaf (hinge at x 6.2), opens into the room
    DW=M('#7A4E2C',.55,kind='wood'); BR=M('#C9A24A',.3,metal=.9)
    dr=empty((6.5,1.0,z0)); obox((-.4,0,1.35),(.4,.03,1.35),DW,.015,dr); obox((-.72,-.05,1.3),(.03,.03,.06),BR,.01,dr)
    dl=empty((4.9,1.0,z0)); obox((.4,0,1.35),(.4,.03,1.35),DW,.015,dl); obox((.72,-.05,1.3),(.03,.03,.06),BR,.01,dl)
    for d_,sg in ((dr,-1),(dl,1)):
        for zz in (.7,2.0): obox((sg*.4,-.035,zz),(.3,.006,.4),M('#6A4226',.6,kind='wood'),.01,d_)
    dr.rotation_euler[2]=R(-100*door_open); dl.rotation_euler[2]=R(100*door_open)
    return dict(fan=fan,door=dr,door2=dl)
def exterior(mood='night',room=None,study=False,legend=0.0,across=True,door_open=0.0,board=False,curtains='open'):
    """the whole block: both houses, the boundary walls, the street; room='bunty' builds Bunty's bedroom inside, study=True the neighbour's study"""
    night=mood in ('night','dusk')
    house(-1,PEACH,PEACH2,['#E8D8B8','#F2C9C9','#D9E8F2','#E8E0C8']); house(1,MINT,MINT2,['#F2E8D6','#E8D8F2','#F2E2C8','#D6E8F2'])
    wall_divide(); front_wall(); street_set(night=night,across=across)
    # side passages: paving, plants, drum, clothesline (Bunty's side), a bicycle on the neighbour's side
    B.box((-1.5,2.7,.012),(1.45,7.25,.012),M('#C2B8A4',.85,kind='tile',h2='#B4A994',sc=2.5),0); B.box((1.5,2.7,.012),(1.45,7.25,.012),M('#B9C2B0',.85,kind='tile',h2='#AAB4A0',sc=2.5),0)
    for (x,y,s,sd,fl) in ((-2.6,-3.6,1.0,1,'#F2C14E'),(-2.6,8.6,1.1,2,None),(2.6,-3.6,1.0,3,'#E0409A'),(2.6,8.8,1.0,4,None),(-.45,7.5,.9,5,None)): pot_plant(x,y,s,sd,fl)
    B.cyl((-2.55,-1.2,.45),.3,.9,M('#2E6FB8',.5),seg=16); B.cyl((-2.55,-1.2,.92),.31,.04,M('#2A5EA0',.5),seg=16)
    for (y0_,y1_) in ((5.6,9.4),): B.box((-1.6,(y0_+y1_)/2,2.9),(.006,(y1_-y0_)/2,.006),M('#E8E8E2',.6),0)
    for (yy,col) in ((6.2,'#E8473A'),(6.9,'#3E6FA8'),(7.8,'#F2C14E'),(8.6,'#2E7D5A')): B.box((-1.6,yy,2.62),(.02,.24,.28),M(col,.85,kind='fabric'),.01)
    B.cyl((-1.6,5.6,1.45),.03,2.9,STEELG,seg=6); B.cyl((-1.6,9.4,1.45),.03,2.9,STEELG,seg=6)
    # porches: Bunty's motorbike, the neighbour's car; trees; bougainvillea over the front wall
    mbike(-8.6,-2.2,rz=0,col='#B8232E'); sedan(7.6,-2.3,90,'#E8E8EA')
    bougainvillea(-13.6,-7.0,-4.45,FWT+.15,seed=3); bougainvillea(7.0,13.6,-4.45,FWT+.15,seed=5)
    # wall lamps on the passage walls
    for (x,y,on) in ((-3.15,-.6,night),(3.15,8.5,night)):
        B.box((x,y,3.3),(.05,.05,.05),DKG,0); B.cyl((x-.18*(1 if x<0 else -1)*-1,y,3.3),.07,.12,M('#FFE2A8',.3,emit=5.0 if on else 0),seg=10)
        if on: point((x+(.3 if x<0 else -.3),y,3.2),70,(1,.8,.55),r=.2)
    out={}
    if room=='bunty': out.update(bunty_room(evening=(mood!='morning'),curtain_open=curtains,board_on=board))
    if study: out.update(study_room(door_open))
    if legend>0: out['legend']=legend_window(2.86,3.2,5.15,6.75,glow=legend)
    B.done('block')
    return out
# ---------------------------------------------------------------- kitchen (standalone set)
def kitchen():
    x0,x1,y0,y1,z0,z1=-3.2,3.2,-2.0,4.2,0.0,3.6
    WL=M('#F6E7B8',.9,kind='wall'); TI=M('#F4F4F2',.4,kind='tile',h2='#BFD8EC',sc=7); FLR=M('#D8CBB2',.6,kind='tile',h2='#CBBDA2',sc=1.2)
    B.box((0,(y0+y1)/2,z0-.01),((x1-x0)/2,(y1-y0)/2,.01),FLR,0); B.box((0,(y0+y1)/2,z1+.01),((x1-x0)/2,(y1-y0)/2,.01),WHT,0)
    wall_holes('y',y1+.05,.1,x0,x1,z0,z1,[(-.7,.9,1.45,2.65)],WL); wall_holes('x',x0-.05,.1,y0,y1,z0,z1,[],WL); wall_holes('x',x1+.05,.1,y0,y1,z0,z1,[(.2,1.4,0,2.75)],WL); wall_holes('y',y0-.05,.1,x0,x1,z0,z1,[],WL)
    B.box((0,y1+.6,2.05),(1.2,.05,1.0),M('#CFE6F2',.6,emit=1.4),0)                            # bright yard outside the window
    for k in range(1,5): B.box((-.7+1.6*k/5,y1+.02,2.05),(.012,.012,.6),IRON,0)
    frame('y',y1+.05,1,-.7,.9,1.45,2.65,t=.1)
    B.box((x1+.6,.8,1.4),(.05,.8,1.4),M('#E6DCC8',.9,kind='wall'),0)                         # living room beyond the door
    # counter with tiles, stove + tawa, chakla-belan, steel rack, spice tin, fridge
    B.box((-1.0,y1-.33,.47),(2.1,.33,.47),M('#8A6A4A',.6,kind='wood'),.01); B.box((-1.0,y1-.35,.955),(2.14,.36,.025),M('#2A2C30',.25,spec=.8),.005)
    B.box((-1.0,y1-.005,1.55),(2.14,.005,.58),TI,0)
    B.box((-1.9,y1-.35,1.01),(.42,.24,.035),M('#C9CED6',.3,metal=.8),.01)
    for sx in (-1,1): B.cyl((-1.9+sx*.22,y1-.35,1.05),.08,.012,DKG,seg=12)
    B.cyl((-1.68,y1-.35,1.07),.2,.012,M('#18191C',.4),seg=24); B.box((-1.42,y1-.35,1.075),(.08,.015,.008),M('#18191C',.4),0)   # tawa + handle
    B.cyl((-.55,y1-.38,.99),.22,.04,WOODL,seg=24); B.cyl((-.55,y1-.38,1.04),.03,.42,WOODL,rot=(0,R(90),R(20)),seg=8)            # chakla + belan
    B.cyl((-2.6,y1-.3,1.08),.14,.2,M('#C9CED6',.3,metal=.8),seg=14)
    B.box((-1.0,y1-.12,2.35),(1.0,.12,.02),STEELG,0)
    for k in range(9): B.cyl((-1.8+k*.2,y1-.14,2.48),.08,.012,STEELG,rot=(R(80),0,0),seg=16)
    for k in range(5): B.cyl((-.2+k*.16,y1-.1,2.43),.045,.14,STEELG,seg=10)
    B.box((2.25,y1-.38,.95),(.42,.36,.95),M('#E8ECEF',.3,spec=.6),.03); B.box((1.86,y1-.75,1.3),(.012,.012,.3),STEELG,0)
    for k,(mz,col) in enumerate(((1.6,'#E8473A'),(1.45,'#F2C14E'),(1.2,'#3E8EC8'))): B.box((2.1+k*.12,y1-.745,mz),(.04,.006,.04),M(col,.5),0)
    # table with an oilcloth, four steel-and-wood chairs
    KT=1.15; wtable(.2,.9,.85,.6,h=KT,col=WOOD); B.box((.2,.9,KT+.004),(.9,.65,.005),M('#F4F4F2',.7,kind='tile',h2='#E86A5A',sc=5),0)
    OC=M('#E86A5A',.7)
    for sy in (-1,1): B.box((.2,.9+sy*.652,KT-.05),(.9,.004,.055),OC,0)
    for sx in (-1,1): B.box((.2+sx*.902,.9,KT-.05),(.004,.65,.055),OC,0)
    dchair(-1.0,.9,90); dchair(1.4,.9,-90); dchair(.2,-.12,180); dchair(.2,1.95,0)
    # wall clock (round, wood), a framed picture, a ceiling fan
    B.cyl((-3.15,1.5,2.6),.24,.04,WOOD,rot=(0,R(90),0),seg=24); B.cyl((-3.12,1.5,2.6),.2,.01,M('#F4F1EA',.5),rot=(0,R(90),0),seg=24)
    B.box((-3.13,1.5,2.66),(.005,.012,.12),DKG,0); B.box((-3.13,1.56,2.6),(.005,.09,.01),DKG,0)
    B.box((-3.14,-.6,2.2),(.01,.5,.36),WOOD,.005); B.box((-3.13,-.6,2.2),(.005,.44,.3),M('#7FB0D8',.7),0); B.box((-3.125,-.6,2.08),(.004,.44,.12),M('#4E8E4A',.7),0)
    ceiling_fan((0,1.0,z1),'#F4F1EA',speed=8.0)
    B.done('kitchen')
def roti(parent,loc,round_=True,burnt=0.0,seed=1):
    """round_: the neighbour's perfect roti; else Bunty's 'accident'"""
    r=random.Random(seed); e=empty(loc,parent)
    if round_:
        ocyl((0,0,0),.17,.012,M('#E8C98A',.7),e,rot=(0,0,0),seg=32)
        for k in range(6): a=r.uniform(0,6.28); d=r.uniform(.03,.13); ocyl((d*math.cos(a),d*math.sin(a),.007),.02,.003,M('#B8823A',.7),e,rot=(0,0,0),seg=8)
    else:
        for k in range(7):
            a=k*.9+r.uniform(-.3,.3); d=r.uniform(.02,.13); obox((d*math.cos(a),d*math.sin(a),0),(r.uniform(.06,.11),r.uniform(.04,.08),.006),M('#E2BF7E',.7),.004,e,rot=(0,0,r.uniform(0,3)))
        for k in range(5): a=r.uniform(0,6.28); d=r.uniform(0,.12); ocyl((d*math.cos(a),d*math.sin(a),.009),r.uniform(.02,.04),.004,M('#2A1A12',.7),e,rot=(0,0,0),seg=8)
    return e
def report_card(parent,loc,rot=(0,0,0),marks='62'):
    e=empty(loc,parent,rot=rot)
    obox((0,0,0),(.21,.004,.15),M('#F4F1EA',.7),0,e); obox((0,-.005,.11),(.21,.002,.035),M('#3E6FA8',.6),0,e)
    t=text('REPORT CARD',(0,-.008,.098),(0,-1,0),.035,M('#FFFFFF',.5),.002,e); t['keep']=1
    for li in range(3): obox((-.08,-.006,.04-li*.045),(.1,.002,.006),M('#9AA0A8',.6),0,e)
    m=text(marks,(.1,-.01,-.03),(0,-1,0),.11,M('#D9302C',.5),.004,e); m['keep']=1
    obox((0,.006,0),(.21,.002,.15),M('#2E5A9A',.6),0,e); obox((0,.0085,-.1),(.17,.0015,.012),M('#F2C14E',.5),0,e)
    tb=text('REPORT\nCARD',(0,.012,.03),(0,1,0),.06,M('#FFFFFF',.5),.002,e); tb['keep']=1
    ring=empty((.1,-.009,-.005),e);
    for k in range(14): a=2*pi*k/14; obox((.085*math.cos(a),0,.07*math.sin(a)),(.012,.002,.004),M('#D9302C',.5),0,ring,rot=(0,-a-pi/2,0))
    return e
# ---------------------------------------------------------------- the dream set: how the neighbour's son is described
def dream_stage(tint=('#FFD6E8','#FFF0D2')):
    w=bpy.context.scene.world; nt=w.node_tree
    B.box((0,0,-.02),(30,30,.02),M('#F4B8D2',.6,emit=.06),0); B.cyl((0,0,-.004),1.9,.01,M('#FFE2EE',.5,emit=.15),seg=40)
    r=random.Random(5)
    for i in range(70):
        a=r.uniform(0,6.28); d=r.uniform(4.0,16.0); x=d*math.cos(a); y=abs(d*math.sin(a))+r.uniform(0,6)
        B.ico((x,y,r.uniform(-.2,.4)),r.uniform(.7,1.6),M('#FFF2F8',.8,emit=.12),sc=(1,1,.55),sub=2)
    for (x,z,s) in ((-3.4,3.6,1.1),(3.6,4.1,1.0),(-4.6,1.2,1.4),(4.4,1.0,1.3),(0,6.2,1.6)):
        for k in range(5): B.ico((x+r.uniform(-.7,.7)*s,6.5+r.uniform(-.5,.5),z+r.uniform(-.3,.3)*s),r.uniform(.5,.9)*s,M('#FFF2F8',.8,emit=.18),sc=(1,.6,.7),sub=2)
    B.done('dream')
GLOWM=None
def glowify(H,col='#FFDFA0',e=.9):
    """the legend himself: a perfect boy made of light (no face, nobody has ever seen him)"""
    m=M(col,.3,emit=e)
    st=[H['root']]
    while st:
        o=st.pop(); st+=list(o.children)
        if o.type=='MESH':
            if len(o.material_slots)==0: o.data.materials.append(m)
            for sl in o.material_slots: sl.link='OBJECT'; sl.material=m
    return m
def halo(H,col='#FFE08A'):
    u=H['u']; e=empty((0,0,1.45*u),H['head']);
    for k in range(18): a=2*pi*k/18; obox((.5*u*math.cos(a),.5*u*math.sin(a),0),(.06*u,.03*u,.025*u),M(col,.3,emit=6),0,e,rot=(0,0,a))
    return e
# ---------------------------------------------------------------- moving truck (the new neighbours)
def truck(col='#2E6FB8'):
    e=empty((0,0,0)); BODY=M(col,.3,metal=.3); GL=M('#22303E',.06,spec=1.0); TI=M('#121316',.85); RIM=M('#D0D4DA',.3,metal=.8)
    obox((1.9,0,1.25),(.75,.95,.75),BODY,.08,e); obox((2.55,0,1.55),(.12,.85,.35),GL,.02,e); obox((1.95,-.96,1.6),(.45,.01,.25),GL,.01,e); obox((1.95,.96,1.6),(.45,.01,.25),GL,.01,e)
    obox((2.66,0,.85),(.04,.8,.2),M('#C9CED6',.3,metal=.8),.02,e)
    for sy in (-1,1): obox((2.67,sy*.62,1.02),(.02,.12,.08),M('#FFF2C8',.3,emit=2.0),.01,e)
    obox((-.6,0,.72),(1.85,1.0,.1),M('#3A3C40',.6),.02,e)
    PAN=[M('#E8407A',.5),M('#F2C14E',.5),M('#2E9E8A',.5),M('#F06A22',.5)]
    for sy in (-1,1):
        for k in range(6): obox((-2.25+k*.66,sy*1.0,1.1),(.33,.03,.28),PAN[k%4],.01,e)
        for k in range(12): obox((-2.4+k*.33,sy*1.035,1.38),(.06,.005,.06),M('#FFFFFF',.5),0,e,rot=(R(45),0,0))
    obox((-2.43,0,1.1),(.03,1.0,.28),PAN[2],.01,e)
    # cargo: boxes, rolled mattress, a sofa, a ceiling-fan box
    for (bx,by,bz,sx,sy,sz) in ((-1.9,-.45,1.02,.3,.3,.2),(-1.9,.3,1.06,.28,.32,.24),(-1.3,-.5,1.0,.25,.25,.18),(-1.25,.4,1.12,.3,.25,.3)): obox((bx,by,bz+.0),(sx,sy,sz),M('#C9A070',.85),.02,e)
    ocyl((-.3,0,1.05),.22,1.6,M('#E8E0F2',.8,kind='fabric'),e,rot=(R(90),0,0),seg=14)
    obox((-.5,0,1.45),(.5,.9,.18),M('#8E2A3A',.8,kind='fabric'),.05,e); obox((-.85,0,1.75),(.15,.9,.32),M('#8E2A3A',.8,kind='fabric'),.05,e)
    W=[]
    for (wx,wy) in ((1.9,-.95),(1.9,.95),(-1.3,-.95),(-1.3,.95),(-2.0,-.95),(-2.0,.95)):
        wh=empty((wx,wy,.42),e); ocyl((0,0,0),.42,.26,TI,wh,rot=(R(90),0,0),seg=18); ocyl((0,(.14 if wy>0 else -.14),0),.22,.02,RIM,wh,rot=(R(90),0,0),seg=12); W.append(wh)
    return e,W
