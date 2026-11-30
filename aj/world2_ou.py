# ================================================================ OUII sample — rooftop eatery (old Lahore skyline) + family dining room
STEEL=M('#C9CED6',.28,metal=.9); WOODM=M('#7A4E2C',.6,kind='wood'); WOODD=M('#5A3620',.55,kind='wood')
def plate_stack(x,y,z,n,seed=1,r_=.2,parent=None):
    """tower of empty steel plates; returns top z"""
    r=random.Random(seed)
    for i in range(n):
        ox=r.uniform(-.012,.012); oy=r.uniform(-.012,.012)
        if parent is None: B.cyl((x+ox,y+oy,z+.008+i*.024),r_,.012,STEEL,seg=18); B.cyl((x+ox,y+oy,z+.017+i*.024),r_*.82,.008,M('#AEB4BC',.3,metal=.9),seg=16)
        else: ocyl((x+ox,y+oy,z+.008+i*.024),r_,.014,STEEL,parent,rot=(0,0,0),seg=18)
    return z+n*.024
SEAT_H=.52; TBL_H=1.06          # furniture is sized to the avatars (2.25 tall): seat .52, table top 1.06
def dchair(x,y,rz,z=0.0,col=None,seatc=None,sh=SEAT_H,cush=0.0):
    """dining chair, the sitter faces rz (0 = -y); optional booster cushion of thickness cush"""
    a=R(rz); c=math.cos(a); s=math.sin(a); col=col or WOODD
    def P(lx,ly): return (x+lx*c-ly*s,y+lx*s+ly*c)
    px,py=P(0,-.02); B.box((px,py,z+sh-.025),(.36,.32,.025),seatc or M('#8E2A3A',.8,kind='fabric'),.015,rot=(0,0,a))
    if cush>0: B.box((px,py,z+sh+cush/2),(.33,.29,cush/2),M('#E2B24A',.85,kind='fabric'),.03,rot=(0,0,a))
    px,py=P(0,.36); B.box((px,py,z+sh+.55),(.36,.03,.5),col,.02,rot=(0,0,a))
    for lx,ly in ((-.31,-.29),(.31,-.29),(-.31,.33),(.31,.33)): px,py=P(lx,ly); B.box((px,py,z+(sh-.05)/2),(.028,.028,(sh-.05)/2),col,.005,rot=(0,0,a))
def wtable(x,y,w,d,z=0.0,h=TBL_H,col=None,legy=None):
    col=col or WOODM; B.box((x,y,z+h-.03),(w,d,.03),col,.015); B.box((x,y,z+h-.075),(w-.08,d-.08,.02),col,.01)
    ly=legy if legy is not None else d-.08
    for sx in (-1,1):
        for sy in (-1,1): B.box((x+sx*(w-.12),y+sy*ly,z+(h-.06)/2),(.045,.045,(h-.06)/2),col,.008)
def desi_bowl(x,y,z,col='#C2591E',seed=1):
    r=random.Random(seed); B.cyl((x,y,z+.035),.13,.07,STEEL,seg=16,r2=.16); B.cyl((x,y,z+.072),.145,.012,M(col,.6),seg=16)
    for i in range(4): B.ico((x+r.uniform(-.07,.07),y+r.uniform(-.07,.07),z+.085),.035,M(shade(col,.8),.7),sub=1)
MOSQ={}
def mosque(cx,cy,z0=-9.0,s=1.0):
    """Badshahi Mosque silhouette for the skyline: sandstone hall, three marble domes, four minarets"""
    SAND=M('#A9553C',.85,kind='wall'); SAND2=M('#93452F',.85,kind='wall'); MARB=M('#F2EEE5',.6,emit=.001); GOLD=M('#D9B24A',.3,metal=.8); DARK=M('#3A2018',.8); MOSQ['marb']=MARB
    B.box((cx,cy,z0+6*s),(30*s,5*s,6*s),SAND,.0); B.box((cx,cy-5.05*s,z0+11.6*s),(30.4*s,.3*s,.5*s),MARB,.0)
    B.box((cx,cy-5.2*s,z0+9*s),(6.5*s,.5*s,9*s),SAND,.0); B.box((cx,cy-5.75*s,z0+7.4*s),(3.6*s,.12*s,6.2*s),DARK,.0); B.cyl((cx,cy-5.76*s,z0+13.6*s),3.6*s,.24*s,DARK,rot=(R(90),0,0),seg=20)
    B.box((cx,cy-5.8*s,z0+18.3*s),(6.8*s,.2*s,.35*s),MARB,.0)
    for k in (-2,-1,1,2): B.box((cx+k*9.5*s if abs(k)==1 else cx+k*11.5*s,cy-5.1*s,z0+6.2*s),(1.6*s,.1*s,4.2*s),DARK,.0)
    for dx,rr,zc in ((0,7.2,19.5),(-17,5.4,15.6),(17,5.4,15.6)):
        B.cyl((cx+dx*s,cy,z0+(zc-3.4)*s),rr*.86*s,3.2*s,MARB,seg=20); B.ico((cx+dx*s,cy,z0+zc*s),rr*s,MARB,sc=(1,1,1.08),sub=3); B.cyl((cx+dx*s,cy,z0+(zc+rr*1.12)*s),.22*s,2.2*s,GOLD,seg=8); B.ico((cx+dx*s,cy,z0+(zc+rr*1.12+1.2)*s),.5*s,GOLD,sub=1)
    for sx in (-1,1):
        for sy in (-1,1):
            mx=cx+sx*33*s; my=cy+sy*5*s
            B.cyl((mx,my,z0+13*s),2.0*s,26*s,SAND2,seg=8); B.cyl((mx,my,z0+26.3*s),2.6*s,.7*s,MARB,seg=8); B.cyl((mx,my,z0+28.3*s),1.5*s,3.4*s,MARB,seg=8); B.ico((mx,my,z0+30.6*s),1.9*s,MARB,sc=(1,1,1.05),sub=2); B.cyl((mx,my,z0+33.2*s),.14*s,1.6*s,GOLD,seg=6)
def rooftop(towers=True):
    r=random.Random(8)
    TERR=M('#B4694A',.8,kind='tile',h2='#A65E42',sc=2.4); PLAS=M('#E6D8BC',.85,kind='wall'); BRK=M('#A6533A',.85,kind='wall'); CLAY=M('#9A4A2E',.8); WICK=M('#B8905A',.8,kind='fabric')
    B.box((0,2,-.1),(9.5,8,.1),TERR,0)
    for (cx,cy,hx,hy) in ((0,9.75,9.5,.14),(-9.4,2,.14,8),(9.4,2,.14,8)): B.box((cx,cy,.5),(hx,hy,.5),PLAS,.02); B.box((cx,cy,1.04),(hx+.05,hy+.05,.05),BRK,.02)
    # pergola + string lights
    BULB=M('#FFD98A',.4,emit=.02); POST=M('#5A3620',.6,kind='wood')
    for px,py in ((-5.2,7.2),(5.2,7.2),(-5.2,-2.6),(5.2,-2.6)): B.box((px,py,1.75),(.09,.09,1.75),POST,.02)
    for py in (7.2,-2.6): B.box((0,py,3.5),(5.4,.08,.08),POST,.02)
    for px in (-5.2,5.2): B.box((px,2.3,3.5),(.08,5.0,.08),POST,.02)
    for k,(a,b) in enumerate((((-5.2,7.2),(5.2,-2.6)),((5.2,7.2),(-5.2,-2.6)),((-5.2,2.3),(5.2,2.3)),((-5.2,7.2),(5.2,7.2)))):
        n=13
        for q in range(n+1):
            f=q/n; x=L(a[0],b[0],f); y=L(a[1],b[1],f); z=3.42-.55*4*f*(1-f)
            if q<n: f2=(q+1)/n; seg((x,y,z),(L(a[0],b[0],f2),L(a[1],b[1],f2),3.42-.55*4*f2*(1-f2)),.008,M('#1A1A1E',.6),sides=4)
            if 0<q<n: B.ico((x,y,z-.07),.065,BULB,sub=1)
    # hero table + chair, the wall of plates (towers of empties stand on crates right beside him and behind him)
    T=TBL_H
    CLOTH=M('#EFE6D2',.85,kind='fabric'); BAND=M('#1F5A4A',.85,kind='fabric')
    def drape(tx,ty,hw,hd):
        """table cover hanging on the front + sides (open on the sitter's side)"""
        B.box((tx,ty,T+.004),(hw+.02,hd+.02,.004),CLOTH,.0); B.box((tx,ty-hd-.022,T-.42),(hw+.02,.008,.43),CLOTH,.0); B.box((tx,ty-hd-.032,.3),(hw+.02,.004,.05),BAND,.0)
        for sx in (-1,1): B.box((tx+sx*(hw+.022),ty,T-.42),(.008,hd+.02,.43),CLOTH,.0); B.box((tx+sx*(hw+.032),ty,.3),(.004,hd+.02,.05),BAND,.0)
    wtable(0,0,.9,.46); dchair(0,.84,0); drape(0,0,.9,.46)
    TOPZ=T
    if towers:
        CR=M('#6A4A2E',.7,kind='wood')
        B.box((-1.3,.9,.2),(.3,.3,.2),CR,.02); TOPZ=plate_stack(-1.3,.9,.4,84,seed=2)
        for (cx,cy,ch,n_,sd) in ((1.27,1.36,.2,66,3),(-1.75,2.3,.235,74,5),(.55,2.5,.2,90,6),(2.05,2.75,.22,58,8),(-.75,2.7,.2,52,9)):
            B.box((cx,cy,ch),(.3,.3,ch),CR,.02); plate_stack(cx,cy,2*ch,n_,seed=sd)
        B.ico((.5,-.2,T+.11),.12,CLAY,sc=(1,1,.8),sub=2); B.cyl((.5,-.2,T+.2),.085,.03,CLAY,seg=12); B.cyl((.5,-.2,T+.225),.095,.02,M('#7A3A22',.8),seg=12)
        B.cyl((-.5,-.2,T+.03),.15,.06,WICK,seg=14)
        for i in range(3): B.cyl((-.5+.02*i,-.2,T+.07+.012*i),.135,.01,M('#E2C28A',.8),seg=12,rot=(0,0,i))
    # background tables with diners' food
    for tx,ty in ((-4.7,4.4),(4.5,4.8)):
        wtable(tx,ty,1.55,.46); dchair(tx-.95,ty+.84,0); dchair(tx+.95,ty+.84,0); drape(tx,ty,1.55,.46)
        desi_bowl(tx-.93,ty+.16,T,'#C2591E',seed=int(tx)); desi_bowl(tx+.97,ty+.16,T,'#D9A82E',seed=int(ty)); B.cyl((tx,ty-.12,T+.03),.17,.06,WICK,seg=14); B.cyl((tx,ty-.12,T+.065),.15,.012,M('#E2C28A',.8),seg=12)
    # tandoor corner, planters, lantern posts
    B.cyl((-7.2,7.6,.55),.62,1.1,CLAY,seg=16,r2=.5); B.cyl((-7.2,7.6,1.11),.4,.02,M('#FF8A3A',.4,emit=2.0),seg=14); B.box((-6.0,7.9,.4),(.45,.4,.4),PLAS,.03)
    for i in range(6): B.cyl((-6.0,7.9,.82+.015*i),.2,.012,M('#E2C28A',.8),seg=12)
    for px,py,s_ in ((-8.3,-1.5,1.0),(8.3,-.5,1.1),(8.2,8.3,1.0),(-8.4,4.0,.9),(6.6,8.6,.8)):
        B.cyl((px,py,.3),.34,.6,M('#B4694A',.8),seg=12,r2=.4); B.ico((px,py,1.0),.55*s_,LEAF,sc=(1,1,1.2),sub=1); B.ico((px+.2,py-.1,1.35),.4*s_,LEAF2,sub=1)
    # old-city rooftops below + the mosque + far haze plane
    B.box((0,60,-9.6),(160,90,.2),M('#CDB89A',.9),0)
    OC=['#C9A27A','#D9C9A8','#B0603C','#E2D2B4','#C86A4A','#D8B890','#BFA98A','#E6D8BC']
    for i in range(46):
        hx=r.uniform(2.2,4.6); hy=r.uniform(2.2,4.2); x=-44+i*2.0+r.uniform(-1,1) if i<44 else r.uniform(-40,40); y=r.uniform(14,46); top=r.uniform(-5.5,.3) if y<30 else r.uniform(-6,2.5); col=r.choice(OC)
        B.box((x,y,(top-9.6)/2),(hx,hy,(top+9.6)/2),M(col,.85,kind='wall'),.0)
        if r.random()<.6: B.box((x+r.uniform(-1,1),y+r.uniform(-1,1),top+.7),(.8,.8,.7),M(shade(col,.92),.85),.02)
        if r.random()<.45: B.cyl((x+r.uniform(-1.4,1.4),y+r.uniform(-1,1),top+.55),.45,1.1,M(r.choice(['#2E5E8A','#1E1E22','#D8D4CA']),.6),seg=10)
        for k in range(int(hx)):
            for fz in (1.4,3.4): B.box((x-hx+1.1+k*1.7,y-hy-.03,top-fz),(.4,.03,.55),M('#3A2A20',.6),.0)
    mosque(-11.0,74.0,z0=-9.6,s=.95)
    for i in range(7): tree(-36+i*12+r.uniform(-3,3),52+r.uniform(-4,4),-9.6,3.2,i*5)
    KC=['#C9302C','#2E8B6E','#F2C12E','#2B58C9','#E07A2E','#D98AA8']
    for i in range(7):
        kx=r.uniform(-26,26); ky=r.uniform(24,50); kz=r.uniform(7,17); B.box((kx,ky,kz),(.75,.02,.75),M(KC[i%6],.5,emit=.2),.0,rot=(0,R(45),r.uniform(-.4,.4))); B.box((kx,ky,kz-1.1),(.04,.02,.5),M('#F4F1EA',.5),.0)
    B.done('roof')
    return dict(bulb=BULB,topz=TOPZ,marb=MOSQ.get('marb'))
def set_emit(mat,k): mat.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=k
def tinday_dish(parent=None):
    """steel serving dish of tinday (round green gourds in masala)"""
    e=empty((0,0,0),parent); Bb=Batch(); r=random.Random(9)
    Bb.cyl((0,0,.045),.2,.09,STEEL,seg=20,r2=.25); Bb.cyl((0,0,.092),.235,.012,M('#B8862E',.5),seg=20)
    for i in range(6):
        a=2*pi*i/6+.3; d_=.11 if i<5 else 0; x=d_*math.cos(a); y=d_*math.sin(a)
        Bb.ico((x,y,.13),.075,M('#9DBF5A',.6),sc=(1,1,.82),sub=2); Bb.cyl((x,y,.195),.014,.03,M('#5E7A30',.7),seg=6)
    return adopt(Bb.done('tinday'),e)
DIN=dict(TZ=TBL_H+.002,
         seat={'hamza':(0,2.164,0),'dadi':(-1.063,.895,72),'zoya':(-1.0035,-.62,72),'abbu':(1.153,.918,-72),'ammi':(1.097,-.596,-72)},
         sh={'hamza':.52,'dadi':.6,'zoya':.72,'abbu':.52,'ammi':.58})
def dining(ceil=True,chairs=None):
    r=random.Random(3)
    FLOOR=M('#D9CDB8',.35,kind='tile',h2='#CFC2AC',sc=1.6,spec=.5); WALL=M('#D8C6A4',.9,kind='wall'); DADO=M('#B99F78',.85,kind='wall'); WHT=M('#F2EEE6',.8)
    B.box((0,-1,-.05),(6.5,6,.05),FLOOR,0); B.box((0,3.5,1.75),(6.5,.1,1.75),WALL,0); B.box((0,3.38,.5),(6.5,.03,.5),DADO,.01); B.box((0,3.36,1.02),(6.5,.04,.03),M('#8A6A44',.6,kind='wood'),.01)
    B.box((-6.4,-1,1.75),(.1,6,1.75),WALL,0); B.box((6.4,-1,1.75),(.1,6,1.75),WALL,0); B.box((0,-7.0,1.75),(6.5,.1,1.75),WALL,0)
    if ceil: B.box((0,-1,3.55),(6.5,6,.05),WHT,0)
    B.box((0,.25,.006),(2.15,2.95,.006),M('#8E2A3A',.9,kind='fabric'),.0); B.box((0,.25,.009),(1.95,2.75,.006),M('#C9A24A',.9,kind='fabric'),.0); B.box((0,.25,.012),(1.82,2.62,.006),M('#7A2233',.9,kind='fabric'),.0)
    # long dining table (toward the camera) with a runner; Hamza's chair at the head, two chairs on each side angled a little to the room
    T=TBL_H
    TY=DIN.get('ty',.075); TH=DIN.get('th',1.675)
    wtable(0,TY,.8,TH,col=WOODD); B.box((0,TY,T+.002),(.2,TH+.015,.003),M('#F1E7D2',.8,kind='fabric'),.0); B.box((0,TY,T+.004),(.14,TH+.015,.003),M('#B5542E',.8,kind='fabric'),.0)
    for k,(x,y,rz) in DIN['seat'].items():
        if chairs is None or k in chairs: dchair(x,y,rz,cush=DIN['sh'][k]-SEAT_H)
    # things on the table that are NOT loaded fries (ignored now): covered handi, roti hot-pot, water jug
    HY=DIN.get('handi',-1.2); PY=DIN.get('pot',-.2); EY=TY-TH
    B.cyl((0,HY,T+.075),.16,.14,STEEL,seg=18); B.cyl((0,HY,T+.155),.17,.025,STEEL,seg=18); B.ico((0,HY,T+.18),.03,M('#1E1E22',.5),sub=1)
    B.cyl((0,PY,T+.055),.18,.1,M('#C8372D',.5),seg=18); B.cyl((0,PY,T+.115),.19,.03,M('#A82A22',.5),seg=18); B.ico((0,PY,T+.14),.035,M('#F4F1EA',.5),sub=1)
    B.box((0,EY-.022,T-.3),(.82,.008,.31),M('#F1E7D2',.85,kind='fabric'),.0); B.box((0,EY-.032,T-.52),(.82,.004,.04),M('#B5542E',.85,kind='fabric'),.0)      # cloth hanging over the near end
    B.cyl((0,-.7,T+.115),.07,.22,M('#BFE3F2',.1,spec=1.0,alpha=.45),seg=12)
    # back wall: sideboard with crockery, frames either side of the head chair, clock, lamp table; left wall window; ceiling fan
    sx=-2.35
    B.box((sx,3.05,.5),(1.15,.32,.5),WOODM,.03); B.box((sx,3.05,1.02),(1.2,.36,.03),WOODD,.02)
    for k in range(3): B.box((sx-.74+k*.74,2.72,.5),(.32,.012,.36),WOODD,.01); B.ico((sx-.74+k*.74,2.7,.5),.03,M('#C9A24A',.3,metal=.8),sub=1)
    for k,c in enumerate(('#2E7D8A','#F4F1EA','#C9A24A')): B.cyl((sx-.6+k*.46,3.08,1.2),.17,.02,M(c,.4),rot=(R(78),0,0),seg=16)
    B.cyl((sx+.85,3.05,1.2),.1,.3,M('#3E6FA8',.4),seg=12,r2=.06)
    for i in range(5): a=i*1.25; B.ico((sx+.85+.1*math.cos(a),3.05+.06*math.sin(a),1.48+.03*(i%2)),.07,M(['#E8556A','#F2C14E','#F4F1EA'][i%3],.6),sub=1)
    for fx_,fz,fw,fh,c1,c2 in ((-.98,2.2,.32,.42,'#2E5E6A','#E8C25A'),(.98,2.2,.32,.42,'#7A2233','#F1E7D2'),(-2.35,2.3,.52,.36,'#3E5A3A','#E2C28A')):
        B.box((fx_,3.37,fz),(fw+.05,.03,fh+.05),M('#3A2A1E',.5,kind='wood'),.01); B.box((fx_,3.34,fz),(fw,.01,fh),M('#F4EFE2',.8),.0); B.box((fx_,3.33,fz),(fw*.7,.01,fh*.7),M(c1,.7),.0); B.cyl((fx_,3.325,fz),min(fw,fh)*.38,.012,M(c2,.6),rot=(R(90),0,0),seg=20)
    cx_=2.0
    B.cyl((cx_,3.36,2.6),.36,.05,M('#2A2420',.5),rot=(R(90),0,0),seg=28); B.cyl((cx_,3.33,2.6),.31,.02,M('#F4F1EA',.6),rot=(R(90),0,0),seg=28)
    for k in range(12): a=k*pi/6; B.box((cx_+.26*math.sin(a),3.315,2.6+.26*math.cos(a)),(.012,.006,.03),M('#2A2420',.5),.0,rot=(0,a,0))
    B.box((cx_,3.312,2.685),(.012,.006,.09),M('#2A2420',.5),.0); B.box((cx_+.065,3.312,2.6),(.07,.006,.012),M('#2A2420',.5),.0)
    B.box((2.95,3.1,.5),(.45,.3,.5),WOODM,.03); B.cyl((2.95,3.1,1.5),.2,.4,M('#F2D9A0',.5,emit=1.6),seg=14,r2=.12); B.cyl((2.95,3.1,1.15),.04,.3,M('#C9A24A',.3,metal=.8),seg=8)
    B.box((-6.3,.4,1.9),(.03,1.3,1.0),M('#BFE0F2',.2,emit=1.4),.0)
    for s_ in (-1,1): B.box((-6.22,.4+s_*1.5,1.8),(.05,.34,1.35),M('#B5542E',.85,kind='fabric'),.03)
    B.box((-6.22,.4,3.12),(.06,1.95,.06),M('#5A3620',.6,kind='wood'),.01)
    # potted plants in the corners (seen in the wide shot)
    for px,py,s_ in ((-4.6,2.9,1.0),(4.6,2.8,1.1)):
        B.cyl((px,py,.3),.3,.6,M('#B4694A',.8),seg=12,r2=.36); B.ico((px,py,1.05),.5*s_,LEAF,sc=(1,1,1.3),sub=1); B.ico((px+.18,py-.1,1.5),.36*s_,LEAF2,sub=1)
    B.done('dining')
    # ceiling fan (spins)
    fan=empty((0,.2,3.2)); ocyl((0,0,.18),.03,.36,M('#C9CED6',.4,metal=.7),fan,rot=(0,0,0),seg=8); ocyl((0,0,0),.16,.1,M('#F4F1EA',.5),fan,rot=(0,0,0),seg=16)
    for k in range(3): b=empty((0,0,0),fan,rot=(0,0,k*2*pi/3)); obox((.72,0,-.01),(.58,.1,.012),M('#E8E2D2',.5),.01,b,rot=(R(8),0,0))
    return dict(fan=fan)
