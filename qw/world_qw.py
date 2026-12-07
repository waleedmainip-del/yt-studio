# Worlds for "Karachi family vs Quetta, minus 8" (project qw). All new sets:
#   lounge_q()  the family's Karachi lounge on a sunny December day: teal sofa, ceiling fan ON, TV, wall thermometer at 22
#   tarmac_q()  Quetta airport apron in snow: the plane door + air stairs, terminal, mountains all round
#   ghar_q()    Agha Jaan's house: snowy courtyard (frozen washing line, charpai, hand pump), kitchen with the fridge, baithak with a bukhari, bathroom tap
#   shaadi_q()  the outdoor wedding at night: qanat walls, string lights, stage, round tables, the sajji fire, mountains under the moon
#   exit_q()    Karachi airport arrivals kerb in bright sun: canopy, palms, the anda cart, the 22-degree board
MOODS['qw_khi']=dict(sun=(48,-32),e=2.6,col=(1,.95,.84),top='#3E8CE0',bot='#D8ECFF',sky=.75,mist='#E4ECF2',cloud='#FFFFFF',cov=.42,cstr=.85)
MOODS['qw_lounge']=dict(sun=(48,-32),e=1.0,col=(1,.95,.84),top='#3E8CE0',bot='#D8ECFF',sky=.42,mist='#E4ECF2',cloud='#FFFFFF',cov=.42,cstr=.85)
MOODS['qw_snow']=dict(sun=(54,-38),e=2.6,col=(1,.97,.93),top='#2F6FCC',bot='#A6C9EE',sky=.95,mist='#E3ECF7',cloud='#FFFFFF',cov=.6,cstr=.75)
MOODS['qw_grey']=dict(sun=(56,-40),e=1.5,col=(.94,.96,1.0),top='#9FB2CC',bot='#E6EBF2',sky=1.05,mist='#DDE5EF',cloud='#F4F6FA',cov=.25,cstr=.5)
MOODS['qw_in']=dict(sun=(46,-50),e=1.2,col=(1,.95,.88),top='#8FB0D8',bot='#EEF2F8',sky=.5,mist='#E6EAF0',cloud='#FFFFFF',cov=.4,cstr=.6)
MOODS['qw_night']=dict(sun=(48,-38),e=.6,col=(.62,.74,1.0),top='#040A20',bot='#1C2A54',sky=.95,mist='#121A38',cloud='#202A50',cov=.38,cstr=.5)
MOODS['qw_hot']=dict(sun=(42,-28),e=3.1,col=(1,.94,.8),top='#2F86E0',bot='#A9D0F0',sky=.95,mist='#E6ECF0',cloud='#FFFFFF',cov=.6,cstr=.7)
SNOWM=M('#F4F8FD',.6,kind='wall',sc=.6); SNOW2=M('#E6EEF8',.55); MUD=M('#C9AE8A',.9,kind='wall',sc=.5); MUD2=M('#B89A76',.9,kind='wall',sc=.5)
def mountains_q(cy=95,n=7,span=260,h=1.0,seed=3,night=False,ring=False):
    """Quetta's bare brown ranges with snow on top, far behind the set (and all round if ring)"""
    r=random.Random(seed); rk=M('#8E7A68' if not night else '#2A3048',.9,kind='wall',sc=.08); rk2=M('#A08A74' if not night else '#343C58',.9); sn=M('#F4F7FC' if not night else '#8E9CC8',.6)
    def peak(x,y,s):
        hh=r.uniform(26,40)*h*s; w=r.uniform(26,40)*s
        rz_=r.uniform(0,1); B.cyl((x,y,hh/2-4),w,hh,rk if r.random()<.6 else rk2,seg=7,r2=w*.12,rot=(0,0,rz_))
        B.cyl((x,y,hh*.79-4),w*.36,hh*.44,sn,seg=7,r2=w*.125,rot=(0,0,rz_))
    for k in range(n):
        x=-span/2+span*k/(n-1)+r.uniform(-8,8); peak(x,cy+r.uniform(-6,10),1.0); peak(x+r.uniform(-18,18),cy+38,1.35)
    if ring:
        for sx in (-1,1):
            for k in range(5): peak(sx*(span/2+r.uniform(-6,16)),cy-30-k*42,1.1)
        for k in range(n): peak(-span/2+span*k/(n-1)+r.uniform(-8,8),cy-230,1.2)
def snow_q(n=240,box=(9,10,8),seed=4,size=(.022,.048),emit=.5):
    """falling snow as small bright spheres; move with snow_upd"""
    r=random.Random(seed); sm=M('#FFFFFF',.5,emit=emit); F=[]
    for k in range(n): F.append((oico((0,0,-50),r.uniform(*size),sm,sub=1),r.uniform(-box[0],box[0]),r.uniform(-box[1],box[1]),r.uniform(0,box[2]),r.uniform(.55,1.05),r.uniform(0,6)))
    return dict(F=F,h=box[2])
def snow_upd(SN,t,c=(0,0),k=1.0,wind=(0,0),zmin=0.0):
    """k 0..1 = how many flakes are falling (the first k of them)"""
    F=SN['F']; n=int(len(F)*max(0,min(1,k))); hh=SN['h']
    for i,(o,x,y,z0,v,ph) in enumerate(F):
        if i>=n: o.location=(0,0,-50); continue
        z=(z0-v*t)%hh; o.location=(c[0]+x+.22*math.sin(t*1.3+ph)+wind[0]*(hh-z),c[1]+y+wind[1]*(hh-z),zmin+z)
def bare_tree(x,y,s=1.0,seed=0,snow=True):
    r=random.Random(seed); bk=M('#4A3A2E',.9,kind='wood',sc=.6); B.cyl((x,y,1.2*s),.16*s,2.4*s,bk,seg=7,r2=.11*s)
    for k in range(7):
        a=r.uniform(0,6.28); tl_=r.uniform(.9,1.6)*s; z=(1.9+.25*k)*s; inc=r.uniform(35,60)
        dx=math.cos(a)*math.sin(R(inc)); dy=math.sin(a)*math.sin(R(inc)); dz=math.cos(R(inc))
        B.cyl((x+dx*tl_/2,y+dy*tl_/2,z+dz*tl_/2),.05*s,tl_,bk,seg=5,r2=.02*s,rot=(0,R(inc),a))
        if snow: B.ico((x+dx*tl_*.6,y+dy*tl_*.6,z+dz*tl_*.6+.06*s),.11*s,SNOW2,sc=(1.6,1.6,.5),sub=1)
def snow_pile(x,y,s=1.0,seed=0):
    r=random.Random(seed)
    for k in range(3): B.ico((x+r.uniform(-.5,.5)*s,y+r.uniform(-.4,.4)*s,-.05),r.uniform(.45,.8)*s,SNOWM,sc=(1.5,1.2,.45),sub=2)
# ================================================================ KARACHI LOUNGE (sunny December, fan on)
LQ=dict(SEAT=((-1.25,3.4),(-.42,3.4),(.42,3.4),(1.25,3.4)),TABLE=(0,1.75,.46),TV=(-3.6,4.42,2.05),THERMO=(3.55,4.46,2.2),FAN=(0,1.4,3.5),CASE=(2.9,.2))
def lounge_q(card=True):
    NIGHT[0]=0.0; S=setup_world('qw_lounge',shadow=30); wl=M('#CFE3DA',.9,kind='wall',sc=.5); wl2=M('#EAD9BE',.9,kind='wall',sc=.5); wd=M('#7A5230',.5,kind='wood',sc=.5); wh=M('#F6F4EE',.7)
    B.box((0,0,-.1),(7,7,.1),M('#E6DCC6',.5,spec=.3,kind='tile',sc=1.4,h2='#D6C8AA'),0)
    for (x0,x1) in ((-5.2,-2.1),(2.1,5.2)): B.box(((x0+x1)/2,4.6,1.95),((x1-x0)/2,.1,1.95),wl,0)
    B.box((0,4.6,.5),(2.1,.1,.5),wl,0); B.box((0,4.6,3.45),(2.1,.1,.45),wl,0); B.box((0,4.5,.18),(5.2,.03,.18),wh,0)
    B.box((0,4.78,2.0),(2.1,.02,1.0),M('#BFE4FF',.4,emit=1.25),0)                                   # bright sky outside
    B.box((0,4.76,1.25),(2.1,.02,.25),M('#F2E6C8',.5,emit=.6),0)                                   # the neighbour's sunny wall
    for k,(px,ph_) in enumerate(((-1.2,1.9),(1.35,2.2))):                                          # palms outside
        B.box((px,4.74,1.0+ph_/2),(.07,.02,ph_/2),M('#6A5238',.8,emit=.2),0)
        for a in (-65,-35,-10,15,40,68): B.box((px+.55*math.sin(R(a)),4.73,1.0+ph_+.3*math.cos(R(a))),(.5,.02,.06),M('#2E7A3A',.7,emit=.35),0,rot=(0,R(90-a*1.0)*-1+R(90),0))
    for q in (-1,0,1): B.box((q*2.1 if q else 0,4.52,2.0),(.06,.06,1.02),wh,0)
    B.box((0,4.52,3.02),(2.16,.07,.06),wh,0); B.box((0,4.5,.98),(2.25,.12,.05),wh,.01)
    for q in (-1,1): B.box((q*2.55,4.42,2.0),(.42,.05,1.45),M('#E8742A',.85,kind='fabric',sc=.4),.04)
    B.box((0,4.42,3.4),(3.1,.05,.05),M('#8A6A4A',.4,metal=.5),0)
    B.box((-5.2,0,1.95),(.1,4.7,1.95),wl2,0); B.box((5.2,0,1.95),(.1,4.7,1.95),wl2,0); B.box((0,0,3.95),(5.3,4.8,.08),wh,0)
    # teal sofa (seat top .58) against the window wall
    sf=M('#1F7F8C',.85,kind='fabric',sc=.4); sf2=M('#17656F',.85,kind='fabric',sc=.4)
    B.box((0,3.55,.29),(2.2,.62,.29),sf,.06); B.box((0,4.18,.9),(2.2,.16,.55),sf,.1)
    for q in (-1,1): B.box((q*2.32,3.55,.5),(.2,.66,.5),sf2,.1)
    for k in range(4): B.box((-1.25+k*.83,3.45,.6),(.4,.5,.05),sf2,.04)
    for q,c in ((-1,'#F2C14E'),(1,'#E8742A')): B.box((q*1.85,3.95,.86),(.26,.1,.26),M(c,.9,kind='fabric',sc=.3),.1,rot=(R(-12),0,R(q*14)))
    # rug + coffee table, side table with a plant, wall clock, framed photos, shoe rack by the door
    B.box((0,1.7,.012),(2.4,1.5,.012),M('#B8443A',.95,kind='fabric',sc=.25),.01); B.box((0,1.7,.02),(2.1,1.2,.012),M('#E6C98A',.95,kind='fabric',sc=.25),.01)
    tx,ty,tz=LQ['TABLE']; B.box((tx,ty,tz-.03),(.85,.45,.03),wd,.02)
    for sx in (-.75,.75):
        for sy in (-.36,.36): B.box((tx+sx,ty+sy,(tz-.06)/2),(.04,.04,(tz-.06)/2),wd,0)
    B.cyl((-.55,ty+.1,tz+.06),.11,.12,M('#F4F1EA',.4),seg=14); B.box((.5,ty+.15,tz+.02),(.2,.14,.02),M('#2B58C9',.6),.01)
    B.box((3.2,3.7,.36),(.34,.34,.36),wd,.03); B.cyl((3.2,3.7,.86),.2,.28,M('#B4552E',.7),seg=12,r2=.15)
    for a in range(7): B.ico((3.2+.22*math.cos(a*.9),3.7+.22*math.sin(a*.9),1.25+.1*(a%3)),.2,M('#2E7A3A',.8,kind='leaves'),sc=(1,1,1.5),sub=1)
    B.cyl((-1.2,4.47,3.05),.24,.04,wh,rot=(R(90),0,0),seg=20); B.cyl((-1.2,4.44,3.05),.2,.02,M('#16171C',.5),rot=(R(90),0,0),seg=20)
    for k,(fx_,fz_,c) in enumerate(((4.4,2.9,'#2B58C9'),(4.45,1.95,'#E6B93A'))): B.box((fx_,4.47,fz_),(.3,.02,.36),wd,.01); B.box((fx_,4.45,fz_),(.24,.01,.3),M(c,.6),0)
    B.box((-4.75,-1.6,.3),(.28,.7,.3),wd,.02)
    for k,c in enumerate(('#16171C','#C8372D','#F4F1EA')): B.box((-4.75,-2.1+k*.45,.66),(.12,.16,.06),M(c,.5),.03)
    B.box((-5.08,-3.2,1.2),(.04,.6,1.2),M('#5A3A22',.5,kind='wood',sc=.5),.01)
    # TV console under the wall TV, thermometer on the wall
    vx,vy,vz=LQ['TV']; B.box((vx,4.2,.42),(1.1,.28,.42),wd,.03); B.box((vx-.5,4.0,.9),(.14,.1,.07),M('#16171C',.4),.02)
    hx,hy,hz=LQ['THERMO']; B.box((hx,hy,hz),(.2,.03,.62),wh,.03); B.box((hx,hy-.035,hz+.02),(.035,.006,.42),M('#DDE6EA',.2,spec=1.0),0); B.box((hx,hy-.04,hz-.14),(.03,.006,.26),M('#E8362A',.4,emit=.8),0)
    B.ico((hx,hy-.04,hz-.46),.07,M('#E8362A',.4,emit=.8),sub=2)
    for k in range(5): B.box((hx+.1,hy-.035,hz-.38+k*.17),(.04,.004,.006),M('#16171C',.5),0)
    B.done('lounge_q')
    stext('22°C',(hx,hy-.05,hz+.86),.24,'#C8372D'); TV=tv_news(vx,vy,vz,lines=(('WEATHER ALERT','#FFFFFF',.2,.34),('KARACHI: 22°C','#F2C14E',.33,.02),('COLD WAVE CONTINUES','#FFFFFF',.14,-.3)))
    # ceiling fan (spinning: it is still warm enough for the fan)
    fx_,fy_,fz_=LQ['FAN']; fan=empty((fx_,fy_,fz_)); ocyl((0,0,.22),.03,.44,M('#C9CED8',.3,metal=.8),fan,rot=(0,0,0),seg=8); ocyl((0,0,0),.17,.1,wh,fan,rot=(0,0,0),seg=16)
    for k in range(3): obox((.72*math.cos(k*2.094),.72*math.sin(k*2.094),-.02),(.58,.085,.012),M('#6B4A2E',.5,kind='wood',sc=.5),.01,fan,rot=(0,R(6),k*2.094))
    cd=None
    if card: cd=empty((tx,ty-.05,tz+.012)); wedding_card(cd,1.0)
    for (x,y,z,e_) in ((0,1.2,2.9,95),(-3,2.2,2.9,45),(3,2.2,2.9,45),(0,-2.4,2.9,50)): point((x,y,z),e_,(1,.95,.86),r=.6,shadow=False)
    point((0,3.9,2.4),70,(.85,.93,1.0),r=1.2,shadow=False)
    return dict(S=S,fan=fan,card=cd,tv=TV)
# ================================================================ QUETTA AIRPORT APRON (snow)
TQ=dict(TOP=(0,-2.25,2.9),DOORY=-1.35,FOOT=(0,-8.6),ZK=(.9,-10.6),WEL=(-34,-34))
def tarmac_q(grey=False,flakes=110):
    NIGHT[0]=0.0; S=setup_world('qw_grey' if grey else 'qw_snow',shadow=70); r=random.Random(31); wh=M('#F4F6F8',.3,spec=.7); st=M('#C9CED8',.3,metal=.8)
    B.box((0,-10,-.1),(120,70,.1),SNOWM,0); B.box((0,-9,-.04),(9,12,.05),M('#5A5E66',.85,kind='asphalt',sc=.5),0); B.box((14,-26,-.04),(40,3.2,.05),M('#5A5E66',.85,kind='asphalt',sc=.5),0)
    for k in range(60):
        x=r.uniform(-40,40); y=r.uniform(-40,6)
        if abs(x)<2.2 and -12<y<-1: continue
        B.ico((x,y,-.06),r.uniform(.5,1.6),SNOWM,sc=(1.7,1.3,.16),sub=2)
    for k in range(9): snow_pile(-26+k*6.5+r.uniform(-1,1),-22+r.uniform(-2,2),s=r.uniform(1.2,2.2),seed=k)
    for q in (-1,1): B.box((q*3.2,-9,.006),(.08,9,.006),M('#F2C14E',.6),0)
    # the aircraft: fuselage along x, door on the -y side at x=0, floor at z=2.9
    fz=3.9; B.cyl((0,.75,fz),2.1,44,wh,rot=(0,R(90),0),seg=28)
    for k in range(-14,15):
        if abs(k)<=1: continue
        B.box((k*1.25,-1.325,fz+.55),(.2,.03,.26),M('#1A2433',.08,spec=1.0),.05)
    B.box((0,-1.3,fz-.35),(22,.03,.09),M('#1E6A3A',.4),0)
    B.box((0,-1.0,3.9),(.7,.35,1.0),M('#2A2C34',.6),0)                                           # dark doorway
    B.box((0,-1.34,4.96),(.82,.04,.06),st,0)
    for q in (-1,1): B.box((q*.8,-1.34,3.9),(.05,.04,1.05),st,0)
    B.box((-13,-3.4,2.6),(4.6,5.2,.22),wh,.1,rot=(R(4),0,R(18))); B.cyl((-11.5,-4.6,1.75),.95,3.6,M('#D8DCE2',.3,metal=.5),rot=(0,R(90),0),seg=18); B.cyl((-9.72,-4.6,1.75),.8,.1,M('#2A2C34',.4),rot=(0,R(90),0),seg=18)
    for (gx,gy) in ((6,.2),(6,1.3),(-14,-1.2),(-14,2.7)): B.cyl((gx,gy,.5),.5,.4,M('#16171C',.7),rot=(R(90),0,0),seg=14); B.cyl((gx,gy,1.2),.12,1.4,st,seg=8)
    # air stairs: platform at the door then 14 steps down toward -y
    tx,ty,tz=TQ['TOP']; B.box((0,ty,tz-.08),(.95,.9,.08),st,.02)
    n=14
    for k in range(n):
        z=tz-(k+1)*tz/(n+.5); y=ty-.9-.42*k-.21; B.box((0,y,z-.05),(.9,.21,.05),M('#8A9096',.4,metal=.6),.01); B.box((0,y+.2,z-.1),(.9,.02,.1),M('#5A5E66',.5),0)
    yb=ty-.9-.42*n
    for q in (-1,1):
        B.box((q*.95,(ty+.9+yb)/2,tz/2+.55),(.04,(ty+.9-yb)/2+.1,.04),st,0,rot=(R(math.degrees(math.atan2(tz,(ty-.9-yb)))),0,0))
        for k in range(0,n+1,2): B.cyl((q*.95,ty-.9-.42*k,tz-(k)*tz/(n+.5)+.02),.03,1.05,st,seg=6)
        B.box((q*.95,ty,tz+1.05),(.04,.9,.04),st,0)
        for yy in (ty-.85,ty+.85): B.cyl((q*.95,yy,tz+.5),.03,1.1,st,seg=6)
        B.box((q*.97,(ty-.9+yb)/2,tz/2-.2),(.03,(ty-.9-yb)/2,tz/2),M('#1E6A3A',.45),0,rot=(0,0,0)) if False else None
    B.box((0,yb+3.0,.9),(.85,3.0,.05),M('#6A6E76',.5),0,rot=(R(-math.degrees(math.atan2(tz,(ty-.9-yb)))+0),0,0)) if False else None
    for q in (-1,1): B.cyl((q*.8,yb+.3,.22),.22,.16,M('#16171C',.7),rot=(0,R(90),0),seg=12); B.cyl((q*.8,ty-.3,.22),.22,.16,M('#16171C',.7),rot=(0,R(90),0),seg=12)
    for q in (-1,1): B.box((q*.8,(ty+yb)/2,1.15),(.05,.05,1.0),st,0,rot=(R(58),0,0))
    # terminal, tower, service vehicles, cones
    B.box((34,-30,4.2),(16,7,4.2),M('#E2DCCB',.8,kind='wall',sc=.3),0); B.box((34,-37.1,3.2),(15,.1,2.2),M('#9CC2DC',.1,spec=1.0,emit=.25),0); B.box((34,-30,8.55),(16.6,7.6,.2),SNOWM,.1)
    B.cyl((54,-26,9),1.6,18,M('#D8D2C2',.8),seg=10); B.cyl((54,-26,19.2),3.0,2.4,M('#9CC2DC',.15,spec=1.0),seg=10,r2=2.6); B.cyl((54,-26,20.7),3.2,.5,SNOWM,seg=10)
    B.box((9.5,-7.5,.85),(1.9,.95,.6),M('#F2C14E',.5),.08); B.box((10.6,-7.5,1.7),(.75,.9,.5),M('#F2C14E',.5),.08); B.box((10.65,-7.5,1.74),(.77,.86,.34),M('#1A2433',.1,spec=1.0),.05)
    for (wx_,wy_) in ((8.4,-8.4),(8.4,-6.6),(10.8,-8.4),(10.8,-6.6)): B.cyl((wx_,wy_,.38),.38,.26,M('#16171C',.7),rot=(R(90),0,0),seg=12)
    for k in range(3):
        B.box((5.6-k*2.0,-7.5,.55),(.85,.6,.06),M('#5A5E66',.5),.02); B.box((5.25-k*2.0,-7.5,.85),(.38,.28,.24),M(['#2B58C9','#C8372D','#3A3D47'][k],.6,kind='fabric'),.06); B.box((6.0-k*2.0,-7.45,.8),(.3,.24,.19),M(['#E8742A','#2E8A4A','#7A3A8A'][k],.6,kind='fabric'),.06)
        for q in (-1,1): B.cyl((5.6-k*2.0+q*.6,-7.5,.24),.22,.14,M('#16171C',.7),rot=(R(90),0,0),seg=10)
    for k in range(5): B.cyl((-3.4-k*.2,-12.5+k*1.6,.3),.2,.6,M('#E8742A',.5),seg=10,r2=.04); B.cyl((-3.4-k*.2,-12.5+k*1.6,.32),.15,.1,wh,seg=10,r2=.12)
    mountains_q(cy=-150,n=8,span=300,seed=5,ring=False)
    B.done('tarmac_q')
    sign('QUETTA INTERNATIONAL AIRPORT',(34,-37.3,6.9),.95,'#FFFFFF','#1E6A3A',n=(0,-1,0),e=1.2)
    stext('MARKHOR AIR',(5.2,-1.37,4.9),.5,'#1E6A3A')
    wx,wy=TQ['WEL']; e=empty((wx,wy,0))
    for q in (-1,1): ocyl((q*2.6,0,1.6),.09,3.2,st,e,rot=(0,0,0),seg=8)
    obox((0,0,3.3),(3.3,.08,.85),M('#1E6A3A',.5),.03,e); obox((0,.0,4.2),(3.4,.2,.1),SNOWM,.08,e)
    t1=text('WELCOME TO',(0,.1,3.68),(0,1,0),.36,M('#FFFFFF',.5,emit=.5),ex=.01,parent=e); t2=text('QUETTA',(0,.1,3.05),(0,1,0),.8,M('#FFFFFF',.5,emit=.6),ex=.01,parent=e)
    for k in range(9): ic=empty((-2.9+k*.72,.0,2.45),e); icicle(ic,1.0+.6*((k*7)%3)/2)
    TB=temp_board(wx+5.2,wy+.4,'-8°C',rz=180,h=2.6)
    door=empty((-.74,-1.38,2.9)); obox((.74,0,1.0),(.72,.05,1.0),wh,.03,door); obox((.74,-.055,1.45),(.25,.01,.22),M('#1A2433',.08,spec=1.0),.05,door); obox((1.25,-.06,.95),(.05,.03,.18),st,.01,door)
    SN=snow_q(flakes,box=(8,9,9),seed=6)
    return dict(S=S,door=door,snow=SN)

# ================================================================ AGHA JAAN'S HOUSE (courtyard + kitchen + baithak + bathroom)
GQ=dict(DOOR=(0,0),FRIDGE=(-5.9,4.42),COUNTER=(-3.3,4.55,.92),BUKH=(4.9,2.0),TAP=(8.8,3.42,1.2),LINE=((-5.6,-5.2),(-1.4,-5.2)),CHARPAI=(4.4,-3.6),PUMP=(5.9,-6.6),GATE=(3.0,-9.0))
def ghar_q(mood='qw_snow',flakes=0,sunny_family=False):
    NIGHT[0]=0.0; S=setup_world(mood,shadow=45); r=random.Random(41); wd=M('#6B4A2E',.55,kind='wood',sc=.5); wh=M('#F4F2EC',.7); tl_=M('#DCEBF2',.25,spec=.7,kind='tile',sc=3.0,h2='#8FB8D8')
    B.box((0,-8,-.1),(40,30,.1),SNOWM,0)
    for k in range(26): B.ico((r.uniform(-6.5,6.5),r.uniform(-8.6,-1.0),-.08),r.uniform(.5,1.1),SNOW2,sc=(1.5,1.2,.2),sub=2)
    # boundary walls (mud plaster) with snow caps, wooden gate
    def wall(x0,y0,x1,y1,h=2.5):
        cx=(x0+x1)/2; cy=(y0+y1)/2; hx=abs(x1-x0)/2+.18; hy=abs(y1-y0)/2+.18; B.box((cx,cy,h/2),(hx,hy,h/2),MUD,.03); B.box((cx,cy,h+.08),(hx+.05,hy+.05,.1),SNOWM,.08)
    wall(-7.2,-9,-7.2,0); wall(7.2,-9,7.2,0); wall(-7.2,-9,1.9,-9); wall(4.1,-9,7.2,-9)
    gx,gy=GQ['GATE']; B.box((gx,gy,1.15),(1.0,.06,1.15),M('#3A5A6A',.5,kind='wood',sc=.5),.02); B.box((gx,gy,2.42),(1.2,.2,.12),MUD2,.02); B.box((gx,gy,2.58),(1.25,.24,.08),SNOWM,.06)
    for q in (-1,1): B.box((gx+q*.5,gy-.07,1.15),(.03,.02,1.0),M('#C9A24A',.3,metal=.8),0)
    # house facade at y=0: door opening x -.65..65, windows glowing warm
    for (x0,x1) in ((-7.2,-.65),(.65,10.5)): B.box(((x0+x1)/2,.0,1.8),((x1-x0)/2,.15,1.8),MUD2,0)
    B.box((0,0,3.0),(.65,.15,.6),MUD2,0); B.box((0,-.02,2.42),(.8,.2,.08),wd,.02)
    for wx_ in (-4.0,3.8):
        B.box((wx_,-.16,1.9),(.85,.03,.62),M('#FFD9A0',.4,emit=1.6),0); B.box((wx_,-.19,1.9),(.92,.03,.06),wd,0); B.box((wx_,-.19,1.9),(.05,.03,.66),wd,0)
        B.box((wx_,-.2,2.58),(1.0,.1,.06),wd,.01); B.box((wx_,-.24,1.22),(1.0,.14,.05),wd,.01); B.box((wx_,-.26,1.3),(1.0,.14,.05),SNOWM,.04)
    B.box((1.6,-.9,3.3),(8.9,1.1,.1),wd,.02); B.box((1.6,-.9,3.47),(9.0,1.2,.1),SNOWM,.09)
    for px in (-6.6,-2.4,2.2,6.4,10.2): B.box((px,-1.8,1.6),(.09,.09,1.6),wd,.02)
    B.box((1.6,5.6,1.9),(8.9,.15,1.9),MUD2,0); B.box((1.6,2.8,3.85),(8.9,2.95,.1),MUD,0); B.box((1.6,2.8,4.0),(9.0,3.05,.1),SNOWM,.09)
    B.box((-7.2,2.8,1.9),(.15,2.8,1.9),MUD2,0)
    # frozen washing line, charpai under snow, hand pump, bare trees, snow piles, a ladder
    (ax,ay),(bx,by)=GQ['LINE']
    for (px,py) in ((ax,ay),(bx,by)): B.cyl((px,py,1.05),.05,2.1,wd,seg=8); B.ico((px,py,2.14),.09,SNOW2,sub=1)
    B.cyl(((ax+bx)/2,ay,1.95),.012,bx-ax,M('#3A3A3A',.6),rot=(0,R(90),0),seg=5)
    cx,cy=GQ['CHARPAI']; B.box((cx,cy,.42),(1.0,.5,.04),M('#C9A27A',.8,kind='fabric',sc=2),.01); B.box((cx,cy,.5),(.98,.48,.06),SNOWM,.05)
    for sx in (-.95,.95):
        for sy in (-.45,.45): B.cyl((cx+sx,cy+sy,.24),.04,.48,wd,seg=8)
    px,py=GQ['PUMP']; B.cyl((px,py,.55),.07,1.1,M('#2E6B4F',.5,metal=.4),seg=8); B.box((px,py-.2,1.0),(.04,.22,.04),M('#2E6B4F',.5,metal=.4),.01); B.box((px+.02,py+.3,1.2),(.03,.34,.03),M('#2E6B4F',.5,metal=.4),.01,rot=(R(25),0,0))
    B.cyl((px,py-.6,.18),.26,.34,M('#8A9096',.4,metal=.6),seg=12,r2=.3); B.cyl((px,py-.6,.34),.25,.03,M('#D6EEFF',.08,spec=1.0,emit=.2),seg=12)
    bare_tree(-5.2,-7.4,1.5,seed=3); bare_tree(6.1,-1.9,1.1,seed=8)
    for k,(sx,sy) in enumerate(((-6.4,-1.2),(6.5,-8.3),(-6.3,-8.3),(0.4,-8.5),(-2.6,-.9))): snow_pile(sx,sy,s=1.0+.3*(k%2),seed=k+10)
    B.box((-6.7,-3.6,1.2),(.04,.3,1.25),wd,.01,rot=(0,R(-14),0))
    # ---- kitchen (x -7..-1)
    B.box((-4.1,2.85,.006),(3.0,2.75,.006),M('#E9E3D5',.4,spec=.5,kind='tile',sc=2.0,h2='#C9BFA8'),0); B.box((-1.05,2.9,1.9),(.1,2.7,1.9),M('#E8DCC0',.9,kind='wall',sc=.5),0)
    B.box((-4.1,5.44,1.9),(3.0,.02,1.9),M('#E8DCC0',.9,kind='wall',sc=.5),0); B.box((-4.1,5.42,1.45),(3.0,.02,.5),tl_,0)
    kx,ky,kz=GQ['COUNTER']; B.box((kx,ky+.3,kz/2),(1.75,.42,kz/2),M('#7A5A3A',.5,kind='wood',sc=.5),.02); B.box((kx,ky+.3,kz+.02),(1.8,.46,.03),M('#D8D4CC',.3,spec=.7),.01)
    B.box((kx-.9,ky+.3,kz+.09),(.42,.3,.05),M('#2A2C30',.4,metal=.5),.01)
    for q in (-1,1): B.cyl((kx-.9+q*.2,ky+.3,kz+.15),.1,.02,M('#16171C',.5),seg=12)
    B.cyl((kx-1.1,ky+.3,kz+.3),.14,.24,M('#C9CED8',.25,metal=.85),seg=14,r2=.1); B.cyl((kx-.95,ky+.3,kz+.36),.02,.16,M('#C9CED8',.25,metal=.85),rot=(0,R(60),0),seg=6)
    for k,c in enumerate(('#C8372D','#E6B93A','#2E8A4A','#8A5A3A')): B.cyl((kx+.4+k*.3,ky+.5,kz+.17),.09,.26,M(c,.4,alpha=1.0),seg=10); B.cyl((kx+.4+k*.3,ky+.5,kz+.32),.095,.04,M('#C9CED8',.3,metal=.8),seg=10)
    B.box((kx,5.4,2.45),(1.0,.02,.55),M('#E2EEF6',.5,emit=1.0),0); B.box((kx,5.38,2.45),(1.06,.03,.05),wd,0); B.box((kx,5.38,2.45),(.04,.03,.6),wd,0)
    B.box((-2.0,5.3,2.2),(.6,.14,.03),wd,.01)
    for k in range(4): B.cyl((-2.4+k*.27,5.28,2.33),.07,.2,M(['#F2C14E','#B8232E','#F4F1EA','#2B58C9'][k],.5),seg=10)
    # ---- baithak (x -1..7): carpets, floor cushions, low table; the bukhari is separate (returned)
    B.box((3.0,2.85,.01),(3.9,2.7,.01),M('#8A1F2E',.95,kind='fabric',sc=.3),0); B.box((3.0,2.85,.02),(3.3,2.1,.01),M('#B8443A',.95,kind='fabric',sc=.3),0)
    for k in range(7): B.box((0.2+k*.93,2.85,.03),(.12,.12,.004),M('#E6B93A',.8),0,rot=(0,0,R(45)))
    B.box((3.0,5.44,1.9),(4.0,.02,1.9),M('#EADFC8',.9,kind='wall',sc=.5),0); B.box((7.05,2.9,1.9),(.1,2.7,1.9),M('#EADFC8',.9,kind='wall',sc=.5),0)
    tk=M('#1E5A6A',.9,kind='fabric',sc=.4); tk2=M('#B8232E',.9,kind='fabric',sc=.4)
    B.box((3.0,4.95,.12),(3.7,.45,.12),tk,.06); B.box((6.5,2.4,.12),(.45,2.0,.12),tk,.06)
    for k in range(6): B.box((0.2+k*1.15,5.28,.5),(.5,.12,.28),tk2 if k%2 else M('#E6B93A',.9,kind='fabric',sc=.4),.1)
    for k in range(3): B.box((6.86,.9+k*1.3,.5),(.12,.5,.28),tk2 if k%2==0 else M('#E6B93A',.9,kind='fabric',sc=.4),.1)
    B.box((3.0,5.4,2.5),(1.5,.02,.9),M('#7A1F2E',.95,kind='fabric',sc=.3),.01); B.box((3.0,5.38,2.5),(1.2,.02,.65),M('#1E5A6A',.95,kind='fabric',sc=.3),0)
    for k in range(5): B.box((1.9+k*.55,5.36,2.5),(.14,.01,.14),M('#E6B93A',.8),0,rot=(0,R(45),0))
    B.box((6.98,2.6,2.3),(.02,.7,.6),M('#E2EEF6',.5,emit=1.0),0)
    # ---- bathroom (x 7.3..10.3, y .15..3.6)
    B.box((8.8,1.9,.006),(1.6,1.75,.006),M('#B8C8D0',.35,spec=.6,kind='tile',sc=3.0,h2='#8FA8B4'),0)
    B.box((8.8,3.62,1.9),(1.6,.1,1.9),M('#F1F4F6',.3,spec=.6,kind='tile',sc=3.0,h2='#BFDDE8'),0); B.box((7.22,1.9,1.9),(.1,1.8,1.9),M('#F1F4F6',.3,spec=.6,kind='tile',sc=3.0,h2='#BFDDE8'),0)
    tx,ty,tz=GQ['TAP']; B.cyl((tx,ty+.05,tz),.03,.24,M('#C9CED8',.2,metal=.9),rot=(R(90),0,0),seg=8); B.box((tx,ty-.07,tz-.04),(.03,.03,.07),M('#C9CED8',.2,metal=.9),.01); B.box((tx,ty-.02,tz+.08),(.09,.02,.02),M('#2B58C9',.4),.01)
    B.cyl((tx,ty-.35,.24),.24,.46,M('#2B58C9',.5),seg=14,r2=.3); B.cyl((tx,ty-.35,.44),.27,.03,M('#D6EEFF',.08,spec=1.0,emit=.25),seg=14)
    B.box((tx+.95,3.5,2.0),(.36,.02,.46),M('#BFD8E8',.08,spec=1.0),.01); B.box((tx+.95,3.46,1.42),(.4,.1,.02),wh,.01)
    for k,c in enumerate(('#E86A9A','#2E8A4A','#F2C14E')): B.cyl((tx+.75+k*.2,3.44,1.54),.05,.2,M(c,.5),seg=8)
    B.box((tx-1.0,3.5,2.1),(.02,.02,.5),wh,0); B.box((tx-1.0,3.42,1.75),(.3,.04,.5),M('#E8742A',.95,kind='fabric',sc=.5),.03)
    mountains_q(cy=-120,n=7,span=240,seed=9,ring=False); mountains_q(cy=100,n=6,span=220,seed=12)
    B.done('ghar_q')
    # frozen clothes on the line (stiff as boards), icicles along the verandah edge, pump icicle
    FR=[]
    for k,(c,w,h_) in enumerate((('#F1ECDD',.42,.55),('#8FA8B8',.4,.62),('#B8232E',.3,.36),('#F1ECDD',.5,.5))):
        e=empty((ax+.7+k*1.0,ay,1.93),rot=(R(12-8*k),R(6*(k%2)),R(4*k-6))); obox((0,0,-h_),(w,.03,h_),M(c,.85,kind='fabric',sc=.5),.01,e); obox((0,-.035,-h_*1.6),(w*.9,.004,h_*.25),M('#EAF6FF',.3,emit=.25),0,e)
        if k in (0,3):
            for q in (-1,1): obox((q*w*.5,0,-2*h_-.34),(w*.42,.03,.36),M(c,.85,kind='fabric',sc=.5),.01,e)
        for q in (-1,1): ic=empty((q*w*.6,0,-2*h_-(.7 if k in (0,3) else 0)),e); icicle(ic,.5)
        FR.append(e)
    for k in range(22): ic=empty((-6.8+k*.8,-1.98,3.22)); icicle(ic,.7+.5*((k*5)%4)/3)
    ic=empty((px,py-.42,1.0)); icicle(ic,1.2)
    BK=bukhari(*GQ['BUKH'])
    FRG=fridge_q(*GQ['FRIDGE'])
    for (x,y,z,e_,c) in ((-4.0,2.4,3.0,85,(1,.95,.86)),(3.0,2.2,3.0,95,(1,.86,.7)),(8.8,1.6,3.0,75,(.92,.97,1.0)),(1.6,-1.0,2.9,40,(1,.88,.7))): point((x,y,z),e_,c,r=.6,shadow=False)
    SN=snow_q(flakes,box=(8,6,7),seed=14) if flakes else None
    return dict(S=S,frozen=FR,bukhari=BK,fridge=FRG,snow=SN)
def bukhari(x,y):
    """iron wood-stove with a chimney pipe to the ceiling, glowing door"""
    e=empty((x,y,0)); ir=M('#2A2C30',.5,metal=.6)
    ocyl((0,0,.5),.34,.7,ir,e,rot=(0,0,0),seg=16); ocyl((0,0,.88),.37,.06,ir,e,rot=(0,0,0),seg=16); ocyl((0,0,2.3),.08,2.8,M('#3A3C42',.5,metal=.6),e,rot=(0,0,0),seg=10)
    for a in (0,2.09,4.19): obox((.28*math.cos(a),.28*math.sin(a),.08),(.03,.03,.08),ir,.01,e)
    gl=obox((0,-.345,.5),(.14,.01,.14),M('#FF7A2A',.4,emit=5.0),.02,e); obox((0,-.35,.5),(.17,.008,.02),ir,0,e); obox((0,-.35,.5),(.02,.008,.17),ir,0,e)
    kt=empty((0,0,.92),e); ocyl((0,0,.11),.15,.2,M('#C9A24A',.3,metal=.8),kt,rot=(0,0,0),seg=14,r2=.11); ocyl((.17,0,.14),.02,.16,M('#C9A24A',.3,metal=.8),kt,rot=(0,R(55),0),seg=6); ocyl((0,0,.24),.05,.06,M('#2A2C30',.4),kt,rot=(0,0,0),seg=8)
    lt=point((x,y-.8,.6),55,(1,.55,.25),r=.4,shadow=False)
    return dict(root=e,glow=gl,light=lt)
def fridge_q(x,y):
    """white fridge facing -y; door hinged on its left edge (rotate door z negative to open). Warm light inside."""
    e=empty((x,y,0)); wh=M('#F2F3F5',.3,spec=.7)
    obox((0,.02,.95),(.42,.36,.95),wh,.04,e); obox((0,-.3,.95),(.37,.03,.9),M('#FFD9A0',.5,emit=.55),0,e)
    for z_ in (.55,1.0,1.45): obox((0,-.18,z_),(.37,.14,.012),M('#DDE6EA',.2,spec=1.0),0,e)
    for k,(c,z_) in enumerate((('#C8372D',.63),('#2E8A4A',.63),('#F2C14E',1.08),('#E8742A',1.53))): ocyl((-.2+k*.13,-.2,z_),.05,.14,M(c,.5),e,rot=(0,0,0),seg=8)
    dr=empty((-.42,-.36,0),e); obox((.42,-.03,1.28),(.42,.03,.6),wh,.03,dr); obox((.42,-.03,.33),(.42,.03,.32),wh,.03,dr); obox((.76,-.075,1.15),(.02,.02,.2),M('#C9CED8',.3,metal=.8),.005,dr)
    for k,c in enumerate(('#C8372D','#F2C14E','#2B58C9')): obox((.2+k*.16,-.065,1.55-.06*k),(.04,.004,.04),M(c,.5),0,dr)
    lt=point((x,y-.5,1.1),0,(1,.8,.5),r=.3,shadow=False)
    return dict(root=e,door=dr,light=lt)
# ================================================================ THE WEDDING (outdoor, night)
SQ=dict(STAGE=(0,10.5),ARCH=(0,-9.0),PIT=(9.2,-3.2),BUFFET=(-9.6,-4.6),TABLES=((-5.2,3.4),(-5.4,-1.6),(5.2,3.6),(-9.8,1.0),(9.8,3.2),(4.6,-7.4)))
def shaadi_q(flakes=260,seed=17):
    NIGHT[0]=1.0; S=setup_world('qw_night',shadow=45); r=random.Random(seed); wh=M('#F6F4EE',.7,kind='fabric',sc=.4); gd=M('#E6B93A',.3,metal=.8); wd=M('#5A3A22',.55,kind='wood',sc=.5)
    B.box((0,0,-.1),(60,50,.1),M('#6E7690',.6,kind='concrete',sc=.25),0)                         # moonlit snow all round
    B.box((0,1,-.02),(15.2,12.2,.03),M('#7A6850',.9,kind='asphalt',sc=.4),0)                      # swept earth inside the qanat
    B.box((0,-.5,.012),(1.1,9.0,.012),M('#A81E2A',.95,kind='fabric',sc=.3),0)
    for q in (-1,1): B.box((q*1.02,-.5,.02),(.06,9.0,.012),gd,0)
    for k in range(60):
        x=r.uniform(-26,26); y=r.uniform(-22,24)
        if abs(x)<16.5 and -12.5<y<14.5: continue
        B.ico((x,y,-.07),r.uniform(.6,1.4),M('#8088A8',.6),sc=(1.6,1.3,.25),sub=2)
    # qanat (cloth walls) with diamond patches; gap for the entrance arch on the -y side
    PC=['#B8232E','#F2C14E','#1E6A5A','#2B58C9']
    def panel(x,y,rz,k):
        c=PC[k%4]; B.box((x,y,1.6),(.75,.03,1.6),M(c,.9,kind='fabric',sc=.4),0,rot=(0,0,R(rz))); n=(math.sin(R(rz)),-math.cos(R(rz)))
        B.box((x+n[0]*.04,y+n[1]*.04,1.7),(.34,.01,.34),M('#F6F4EE',.9),0,rot=(0,R(45),R(rz))); B.box((x+n[0]*.05,y+n[1]*.05,1.7),(.16,.01,.16),M(PC[(k+2)%4],.9),0,rot=(0,R(45),R(rz)))
        B.box((x,y,3.22),(.76,.04,.05),gd,0,rot=(0,0,R(rz)))
    for k in range(20):
        panel(-14.25+k*1.5,13.2,0,k)
        if abs(-14.25+k*1.5)>2.0: panel(-14.25+k*1.5,-11.2,180,k+1)
    for k in range(16): panel(-15.0,-10.45+k*1.5,-90,k+2); panel(15.0,-10.45+k*1.5,90,k+3)
    # entrance arch with flowers and two torches
    ax,ay=SQ['ARCH']
    for q in (-1,1): B.cyl((ax+q*1.6,ay-2.2,1.7),.14,3.4,wh,seg=10)
    B.box((ax,ay-2.2,3.5),(1.9,.16,.22),wh,.05)
    for k in range(15):
        a=k/14*pi; B.ico((ax-1.6*math.cos(a),ay-2.3,3.4+.55*math.sin(a)),.2,M(['#C8324A','#F6F4EE','#F2A0B8'][k%3],.7),sub=1)
    for q in (-1,1):
        for k in range(6): B.ico((ax+q*1.6,ay-2.36,.5+k*.5),.17,M(['#C8324A','#F6F4EE'][k%2],.7),sub=1)
    # stage: platform, flower wall with a fairy-light curtain, the sofa
    sx,sy=SQ['STAGE']; B.box((sx,sy,.22),(4.4,1.8,.22),M('#7A1F2E',.9,kind='fabric',sc=.3),.03); B.box((sx,sy-1.83,.22),(4.4,.03,.22),gd,0)
    B.box((sx,sy+1.9,2.5),(4.6,.12,2.5),M('#F4EAD8',.9,kind='fabric',sc=.3),0)
    for i in range(23):
        for j in range(9):
            if (i+j)%2==0: B.ico((sx-4.3+i*.39,sy+1.74,.9+j*.47),.12,M(['#C8324A','#F6F4EE','#F2A0B8','#E6B93A'][(i*3+j)%4],.7),sub=1)
    for i in range(16):
        for j in range(11): B.ico((sx-4.2+i*.56,sy+1.6,.5+j*.42),.03,M('#FFE2A0',.3,emit=7.0),sub=1)
    B.box((sx,sy+.5,.82),(1.5,.5,.3),M('#A81E2A',.85,kind='fabric',sc=.4),.1); B.box((sx,sy+.98,1.4),(1.5,.14,.62),M('#A81E2A',.85,kind='fabric',sc=.4),.12); B.box((sx,sy+1.0,2.06),(1.56,.1,.06),gd,.03)
    for q in (-1,1): B.box((sx+q*1.62,sy+.5,.98),(.16,.52,.45),gd,.08); B.cyl((sx+q*3.4,sy-.9,1.2),.2,1.6,wh,seg=12); B.ico((sx+q*3.4,sy-.9,2.3),.5,M('#C8324A',.7),sub=2)
    # round tables + chairs
    for (tx,ty) in SQ['TABLES']:
        B.cyl((tx,ty,.74),.8,.04,wh,seg=24); B.cyl((tx,ty,.37),.78,.74,wh,seg=24,r2=.8); B.cyl((tx,ty,.84),.07,.16,gd,seg=10); B.ico((tx,ty,1.0),.07,M('#FFD27A',.3,emit=6.0),sub=1)
        for k in range(3): B.cyl((tx+.4*math.cos(k*2.1),ty+.4*math.sin(k*2.1),.79),.1,.02,M('#F4F1EA',.3),seg=12)
        for (dx,dy) in ((1.45,0),(-1.45,0),(0,1.45),(0,-1.45)):
            B.box((tx+dx,ty+dy,.46),(.24,.24,.04),wh,.03); B.box((tx+dx*1.19,ty+dy*1.19,.84),(.24 if dy else .04,.04 if dy else .24,.4),wh,.03); B.box((tx+dx*1.21,ty+dy*1.21,.9),(.25 if dy else .02,.02 if dy else .25,.07),gd,0)
            for (lx,ly) in ((.2,.2),(-.2,.2),(.2,-.2),(-.2,-.2)): B.cyl((tx+dx+lx,ty+dy+ly,.22),.025,.44,gd,seg=6)
    # buffet / dessert table with a samovar
    bx,by=SQ['BUFFET']; B.box((bx,by,.45),(2.2,.6,.45),wh,.03); B.box((bx,by,.92),(2.25,.65,.02),M('#A81E2A',.9,kind='fabric',sc=.3),.01)
    B.cyl((bx-1.5,by,1.3),.24,.6,M('#C9A24A',.3,metal=.85),seg=14,r2=.18); B.cyl((bx-1.5,by,1.66),.1,.12,M('#C9A24A',.3,metal=.85),seg=10); B.cyl((bx-1.5,by-.26,1.12),.02,.12,M('#C9A24A',.3,metal=.85),rot=(R(90),0,0),seg=6)
    for k in range(6): B.cyl((bx-.6+k*.4,by+.2,.98),.16,.03,M('#C9CED8',.25,metal=.85),seg=14)
    # poles + string lights (sagging lines of warm bulbs)
    PL=[(-15,-11.2),(15,-11.2),(-15,13.2),(15,13.2),(-15,1),(15,1),(0,13.2)]
    for (px,py) in PL: B.cyl((px,py,2.9),.07,5.8,wd,seg=8); B.ico((px,py,5.85),.14,M('#C8D0E8',.6),sub=1)
    bulb=M('#FFD890',.3,emit=9.0)
    def string(a,b,n=26,sag=1.2):
        for k in range(n+1):
            f=k/n; x=L(a[0],b[0],f); y=L(a[1],b[1],f); z=5.7-sag*4*f*(1-f); B.ico((x,y,z),.055,bulb,sub=1)
            if k<n: f2=(k+.5)/n; B.box((L(a[0],b[0],f2),L(a[1],b[1],f2),5.7-sag*4*f2*(1-f2)+.03),(.012,.012,.012),M('#16171C',.6),0)
    for a,b in ((PL[0],PL[3]),(PL[1],PL[2]),(PL[4],PL[5]),(PL[0],PL[1]),(PL[2],PL[3]),(PL[4],PL[6]),(PL[5],PL[6]),(PL[0],PL[4]),(PL[1],PL[5])): string(a,b,n=30 if abs(a[0]-b[0])>20 else 20)
    # sajji pit: stone ring + coals
    qx,qy=SQ['PIT']
    for k in range(14): a=k/14*2*pi; B.box((qx+.72*math.cos(a),qy+.72*math.sin(a),.1),(.16,.11,.1),M('#6A6E76',.9,kind='wall',sc=.3),.04,rot=(0,0,a+pi/2))
    B.cyl((qx,qy,.06),.62,.1,M('#2A1A14',.9),seg=16)
    for k in range(18): B.ico((qx+r.uniform(-.45,.45),qy+r.uniform(-.45,.45),.13),r.uniform(.06,.11),M('#FF5A1A',.5,emit=r.uniform(4,9)),sub=1)
    mountains_q(cy=110,n=7,span=260,seed=21,night=True); mountains_q(cy=-120,n=7,span=260,seed=23,night=True)
    for q in (-1,1): B.cyl((ax+q*2.3,ay-1.4,.8),.06,1.6,wd,seg=8); B.cyl((ax+q*2.3,ay-1.4,1.66),.12,.14,M('#2A2C30',.5),seg=10)
    B.done('shaadi_q')
    # sajji skewers: 8 stakes leaning toward the coals, each with a golden roast; they spin about their own axis
    SK=[]
    for k in range(8):
        a=k/8*2*pi+.39; e=empty((qx+1.02*math.cos(a),qy+1.02*math.sin(a),0),rot=(0,0,a)); tilt=empty((0,0,0),e,rot=(0,R(-20),0)); sp=empty((0,0,0),tilt)
        ocyl((0,0,.85),.022,1.7,M('#8A8E96',.3,metal=.8),sp,rot=(0,0,0),seg=6); obox((0,0,1.05),(.17,.13,.3),M('#C97A2A',.5,spec=.6,kind='fabric',sc=2),.1,sp); obox((0,0,1.42),(.1,.09,.1),M('#B8641E',.5,spec=.6),.05,sp)
        for q in (-1,1): obox((q*.19,0,.9),(.05,.06,.14),M('#B8641E',.5,spec=.6),.03,sp,rot=(0,R(q*25),0))
        SK.append(sp)
    FL=[]
    for k in range(7):
        o=oico((qx+.3*math.cos(k*.9),qy+.3*math.sin(k*.9),.3),.14,M('#FFB23A' if k%2 else '#FF6A1A',.4,emit=5.0),sub=1,smooth=False); FL.append(o)
    FLt=point((qx,qy,1.0),520,(1,.55,.22),r=.5,shadow=False)
    TF=[]
    for q in (-1,1):
        o=oico((ax+q*2.3,ay-1.4,1.9),.16,M('#FFB23A',.4,emit=9.0),sub=1,smooth=False); TF.append(o); point((ax+q*2.3,ay-1.4,2.2),260,(1,.6,.3),r=.4,shadow=False)
    for (x,y,e_) in ((-8,-4,560),(8,4,560),(-8,5,560),(0,0,640),(0,8.5,900),(4,-7,420),(-10,-5,420),(0,-7,520),(-5,-7,420)): point((x,y,4.6),e_,(1,.8,.55),r=1.4,shadow=False)
    moon=oico((70,170,95),7.5,M('#F4F6FF',.5,emit=4.5),sub=3)
    SN=snow_q(flakes,box=(9,9,7.5),seed=seed+3,emit=.9)
    return dict(S=S,skewers=SK,flames=FL,flight=FLt,torch=TF,snow=SN)
def fire_upd(D,t):
    for k,o in enumerate(D['flames']):
        g=.75+.45*math.sin(t*(9+k*1.7)+k*2.1); o.scale=(g,g,g*1.5); o.location[2]=.3+.1*math.sin(t*(7+k)+k)
    for k,o in enumerate(D['torch']): g=.8+.3*math.sin(t*11+k*2); o.scale=(g,g,g*1.6)
    D['flight'].data.energy=520*(1+.12*math.sin(t*13)+.06*math.sin(t*29))
    for k,sp in enumerate(D['skewers']): sp.rotation_euler[2]=t*1.25+k*.8
# ================================================================ KARACHI AIRPORT, ARRIVALS KERB (hot sun)
EQ=dict(DOOR=(0,6.3),CART=(-6.6,1.6),BOARD=(-3.3,4.9))
def exit_q():
    NIGHT[0]=0.0; S=setup_world('qw_hot',shadow=60); r=random.Random(51); wl=M('#EFE6D0',.8,kind='wall',sc=.4); st=M('#C9CED8',.25,metal=.85); gl=M('#7FB6DC',.08,spec=1.0,emit=.18)
    B.box((0,-20,-.1),(70,40,.1),M('#4A4C52',.9,kind='asphalt',sc=.5),0); B.box((0,2.4,.04),(30,5.0,.06),M('#E2D8C2',.5,spec=.4,kind='tile',sc=1.2,h2='#CFC2A6'),0); B.box((0,-2.62,.05),(30,.1,.07),M('#F2C14E',.6),0)
    for k in range(-6,7): B.box((k*5.0,-7.2,.006),(1.2,.07,.006),M('#F4F4F4',.6),0)
    # terminal facade with glass, the sliding-door opening, sign band, canopy on columns
    for (x0,x1) in ((-30,-1.7),(1.7,30)): B.box(((x0+x1)/2,6.6,3.4),((x1-x0)/2,.25,3.4),wl,0)
    B.box((0,6.6,5.2),(1.7,.25,1.6),wl,0); B.box((0,7.4,1.8),(1.7,.6,1.8),M('#20242E',.6),0)
    for k in range(-5,6):
        if k==0: continue
        B.box((k*4.6,6.33,2.3),(1.7,.03,1.7),gl,0); B.box((k*4.6,6.31,2.3),(1.76,.03,.05),st,0); B.box((k*4.6,6.31,2.3),(.05,.03,1.72),st,0)
    B.box((0,6.25,5.35),(6.4,.12,.62),M('#1F4E79',.4),.03); B.box((0,3.2,6.3),(30,3.6,.14),M('#B9C6D4',.7),0); B.box((0,-.38,6.12),(30,.06,.3),M('#1F4E79',.4),0)
    for cx_ in (-22,-15,-8.5,8.5,15,22): B.cyl((cx_,.2,3.1),.28,6.2,M('#E8E8EC',.5),seg=14)
    # steel barriers either side of the exit lane, benches, bins, planters, trolleys
    for q in (-1,1):
        for k in range(5): B.cyl((q*(2.6+k*1.9),2.1,.52),.04,1.04,st,seg=8)
        B.cyl((q*6.4,2.1,1.04),.045,7.8,st,rot=(0,R(90),0),seg=8); B.cyl((q*6.4,2.1,.55),.03,7.8,st,rot=(0,R(90),0),seg=6)
        B.box((q*12.5,5.4,.45),(1.5,.3,.05),M('#2A3040',.5),.02); B.box((q*12.5,5.72,.85),(1.5,.05,.38),M('#2A3040',.5),.02)
        B.cyl((q*10.2,5.6,.5),.26,1.0,M('#2E6B4F',.5),seg=12); B.box((q*17,4.6,.4),(.9,.5,.4),M('#C9B48A',.8,kind='wall',sc=.5),.04)
        for a in range(6): B.ico((q*17+.5*math.cos(a),4.6+.25*math.sin(a),1.15),.42,M('#D8287A' if a%2 else '#2E7A3A',.8,kind='leaves'),sub=1)
    for k in range(3): B.box((3.4+k*.75,5.3,.55),(.33,.55,.28),st,.02); B.box((3.4+k*.75,5.8,1.1),(.33,.04,.25),st,.01)
    # far side of the road: wall, billboards, buildings
    B.box((0,-13.5,1.2),(40,.2,1.2),M('#D8CFB8',.8,kind='wall',sc=.4),0)
    for k,(bx_,c) in enumerate(((-18,'#E8742A'),(-4,'#2B58C9'),(12,'#2E8A4A'),(26,'#C8372D'))): B.box((bx_,-16,6.2),(3.2,.2,1.5),M(c,.6),.03); B.cyl((bx_,-16,2.4),.16,4.8,st,seg=8)
    for k in range(8): hh=r.uniform(6,14); B.box((-33+k*9.5,-30,hh/2),(3.6,3,hh/2),M(r.choice(['#D8D2C4','#C8D4DC','#E4D8C0','#BFC8D0']),.8,kind='wall',sc=.2),0)
    B.done('exit_q')
    for (x,y) in ((-13.5,-1.6),(13.5,-1.6),(-21,-11.5),(-9,-11.8),(3,-11.5),(15,-11.8),(26,-11.5)): palm(x,y,s=1.25,seed=int(x*3+60))
    sign('KARACHI AIRPORT',(0,6.12,5.35),.52,'#FFFFFF','#1F4E79',n=(0,-1,0),e=.8,pad=.2); stext('ARRIVALS',(-9.2,6.3,5.0),.5,'#1F4E79'); stext('WELCOME HOME',(9.6,6.3,5.0),.42,'#1F4E79')
    for k,(nm,bx_,c) in enumerate((('CHAI',-18,'#FFFFFF'),('MOBILE',-4,'#FFFFFF'),('BISCUIT',12,'#FFFFFF'),('COLA',26,'#FFFFFF'))): stext(nm,(bx_,-15.86,6.2),.9,c,n=(0,1,0))
    car((-9.5,-5.0,0),90,'#F2C14E',seed=3); car((7.5,-5.2,0),90,'#F4F1EA',seed=5); car((19,-9.6,0),-90,'#16171C',seed=7)
    CT=cart_kw(EQ['CART'][0],EQ['CART'][1],0); CT['sign'].rotation_euler[2]=pi; steam((EQ['CART'][0]-.55,EQ['CART'][1],1.95),0,30,n=24,seed=3)
    TB=temp_board(EQ['BOARD'][0],EQ['BOARD'][1],'22°C',rz=0,h=3.2)
    DR={}
    for q in (-1,1): DR[q]=obox((q*.84,6.36,1.8),(.82,.03,1.78),M('#BFD8E8',.06,spec=1.0,alpha=.45),0)
    return dict(S=S,doors=DR,cart=CT,board=TB)
