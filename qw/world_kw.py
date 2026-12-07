# Worlds for "Everyone in Karachi is freezing at 22 degrees" (project kw). All new sets:
#   lane()     Gulshan-style Karachi lane: pastel bungalows behind boundary walls, bougainvillea, palms, KE poles, the kulfi/anda cart, a pharmacy with an LED temperature board
#   home()     Waleed's drawing room: mustard sofa, gas heater, the tin winter trunk, TV news, window to the lane
#   bedroom()  everyone sleeping in one room (night / morning): double bed, Dadi's single bed, two floor mattresses, heater, the open window
#   airport()  arrivals hall at night: ARRIVALS sign, sliding doors, steel barrier, flight board, waiting crowd
#   van()      inside the family van at night: 3 rows, dashboard heater, street lights sliding past the windows
#   murree()   snowy hillside in Murree: pines with snow, wooden chalets, snowman, falling snow
MOODS['kw_day']=dict(sun=(48,-32),e=2.7,col=(1,.95,.84),top='#3E8CE0',bot='#D8ECFF',sky=.95,mist='#E4ECF2',cloud='#FFFFFF',cov=.42,cstr=.85)
MOODS['kw_hot']=dict(sun=(66,-25),e=3.1,col=(1,.93,.78),top='#2F86E0',bot='#F2F0E0',sky=1.0,mist='#F0EDE0',cloud='#FFFFFF',cov=.3,cstr=.8)
MOODS['kw_night']=dict(sun=(50,-40),e=.55,col=(.6,.7,1.0),top='#06102A',bot='#22325E',sky=.9,mist='#17203E',cloud='#253056',cov=.35,cstr=.5)
MOODS['kw_in']=dict(sun=(40,-60),e=1.4,col=(1,.94,.84),top='#5A90D0',bot='#E0ECF4',sky=.6,mist='#E4E0D8',cloud='#FFFFFF',cov=.4,cstr=.6)
MOODS['kw_bed']=dict(sun=(55,40),e=.18,col=(.55,.66,1.0),top='#050A1E',bot='#141E3A',sky=.35,mist='#0E1426',cloud='#1A2440',cov=.3,cstr=.4)
MOODS['kw_morn']=dict(sun=(22,-70),e=1.8,col=(1,.9,.74),top='#7AA8D8',bot='#F2E4CC',sky=.7,mist='#EEE2D0',cloud='#FFFFFF',cov=.4,cstr=.6)
MOODS['kw_snow']=dict(sun=(38,-40),e=1.9,col=(.96,.97,1.0),top='#9DB8D8',bot='#EEF2F8',sky=1.0,mist='#E8EEF6',cloud='#FFFFFF',cov=.75,cstr=.75)
PAST=['#F2E2B8','#CFE6DC','#F4D0C0','#E0E8F4','#F6EAD8','#D8E8C8','#F2DCE6','#E8E0CC']
BOUG=['#D8287A','#E8409A','#C81E6A','#F06AAE']
def bougainvillea(x0,x1,y,z,seed=1,d=.35):
    r=random.Random(seed); n=int((x1-x0)*3.2)
    for i in range(n):
        x=r.uniform(x0,x1); zz=z+r.uniform(-.25,.55); B.ico((x,y+r.uniform(-d,d),zz),r.uniform(.22,.42),M(r.choice(BOUG),.8),sub=1,sc=(1,.7,.8))
        if i%3==0: B.ico((x+r.uniform(-.3,.3),y+r.uniform(-d,d),zz-.25),r.uniform(.2,.3),M(r.choice(['#3F7A3A','#4F8A3A']),.8),sub=1)
def bungalow(cx,w,seed,side=1,hero=False,night=0.0,lot=4.5,gate_open=False):
    """Karachi bungalow behind a boundary wall. side=+1: north of the lane (wall at y=+lot, house front y=lot+3.2) facing -y"""
    r=random.Random(seed); s=side; col=PAST[seed%len(PAST)] if not hero else '#F2E2B8'; wm=M(col,.85,kind='wall',sc=.6); trim=M(r.choice(['#F4F1EA','#C9A27A','#E8E2D0']),.7)
    gc=r.choice(['#1F6A7A','#7A2A1A','#2E6B3A','#16171C','#5A3A22']) if not hero else '#1F6A7A'; gm=M(gc,.45,metal=.4)
    wy=s*lot; fy=s*(lot+3.2); H_=r.choice([7.6,8.2,8.8]) if not hero else 8.2
    # boundary wall + gate
    gw=1.9
    for a,b in ((cx-w,cx-gw),(cx+gw,cx+w)):
        B.box(((a+b)/2,wy,1.25),((b-a)/2,.15,1.25),wm,.02); B.box(((a+b)/2,wy,2.55),((b-a)/2+.05,.2,.06),trim,.01)
    for q in (-1,1): B.box((cx+q*gw,wy,1.45),(.25,.25,1.45),wm,.03); B.box((cx+q*gw,wy,2.95),(.3,.3,.06),trim,.02); B.ico((cx+q*gw,wy,3.12),.16,M('#F4F1EA',.3,emit=1.5*night),sub=1)
    if gate_open:
        for q in (-1,1): B.box((cx+q*(gw-.1),wy+s*.9,1.2),(.04,.85,1.1),gm,.01)
    else:
        for k in range(10): B.box((cx-gw+.2+k*.4,wy,1.25),(.025,.025,1.05),gm,0)
        B.box((cx,wy,.25),(gw,.04,.04),gm,0); B.box((cx,wy,2.25),(gw,.04,.04),gm,0); B.box((cx,wy-s*.02,1.25),(gw,.012,.5),M(gc,.5),0)
    bougainvillea(cx-w+.3,cx-gw-.3,wy-s*.1,2.6,seed);
    # house
    hw=w-.6; B.box((cx,fy+s*4.0,H_/2),(hw,4.0,H_/2),wm,0)
    B.box((cx,fy+s*4.0,H_+.25),(hw+.1,4.1,.25),trim,.02); B.box((cx,fy-s*.02,4.1),(hw+.05,.06,.1),trim,0)
    for fl in (0,1):
        for k in range(int(hw*2/3.2)):
            x=cx-hw+1.6+k*3.2; z=1.3+fl*4.1
            if hero and fl==0 and abs(x-cx)<1.7: continue
            B.box((x,fy-s*.03,z+.55),(.75,.04,.75),M('#2A3A4A',.12,spec=1.0,emit=(1.8 if r.random()<.6 else 0)*night),0)
            B.box((x,fy-s*.07,z+.55),(.82,.03,.06),trim,0); B.box((x,fy-s*.07,z+1.33),(.85,.05,.05),trim,0); B.box((x,fy-s*.07,z-.22),(.85,.07,.04),trim,0)
            for q in (-1,1): B.box((x+q*.8,fy-s*.06,z+.55),(.05,.03,.78),trim,0)
            for g in range(4): B.box((x-.6+g*.4,fy-s*.08,z+.55),(.012,.012,.74),M('#3A3A40',.4,metal=.5),0)
    if r.random()<.7 or hero:
        bx=cx+(1.2 if hero else r.uniform(-1,1)); B.box((bx,fy-s*.7,4.35),(2.0,.7,.08),trim,.02)
        for k in range(9): B.box((bx-1.9+k*.475,fy-s*1.35,4.85),(.02,.02,.45),M('#3A3A40',.4,metal=.5),0)
        B.box((bx,fy-s*1.35,5.3),(2.0,.03,.03),M('#3A3A40',.4,metal=.5),0)
    tk=B.cyl((cx+r.uniform(-hw+1,hw-1),fy+s*5,H_+1.1),.75,1.3,M(r.choice(['#16171C','#E8E2D0','#2E6B9A']),.5),seg=16)
    if r.random()<.5: B.box((cx-hw+.8,fy+s*.2,H_+.6),(.5,.3,.35),M('#E8E2D0',.4),.04)
    if hero:     # front door + porch light behind the gate, number plate
        B.box((cx,fy-s*.05,1.55),(.75,.06,1.55),M('#6B4A2E',.5,kind='wood',sc=.5),.02); B.box((cx,fy-s*.12,3.3),(1.0,.25,.06),trim,.02)
        B.box((cx+2.35,wy-s*.17,1.9),(.28,.012,.18),M('#F4F1EA',.5),.01)
        stext('B-14',(cx+2.35,wy-s*.185,1.9),.18,'#1F4E79',n=(0,-s,0))
def ke_pole(x,y,h=8.0):
    B.cyl((x,y,h/2),.13,h,M('#9A9A9A',.7,kind='concrete'),seg=8); B.box((x,y,h-.5),(.9,.06,.06),M('#7A7A7A',.6),0)
    for q in (-1,1): B.cyl((x+q*.7,y,h-.35),.05,.18,M('#E8E2D0',.4),seg=6)
    B.box((x,y-.2,h-1.6),(.3,.2,.35),M('#9AA0A8',.5,metal=.4),.02)
def wires_kw(x0,x1,y,z,n,seed):
    r=random.Random(seed); wm=M('#16171C',.6)
    for k in range(n):
        zz=z+r.uniform(-.4,.3); sag=r.uniform(.4,.9); yy=y+r.uniform(-.4,.4)
        for i in range(16):
            a=x0+(x1-x0)*i/16; b=x0+(x1-x0)*(i+1)/16; f0=i/16; f1=(i+1)/16; z0=zz-sag*4*f0*(1-f0); z1=zz-sag*4*f1*(1-f1)
            B.box(((a+b)/2,yy,(z0+z1)/2),((b-a)/2+.01,.012,.012),wm,0,rot=(0,math.atan2(z0-z1,b-a),0))
def cart_kw(x,y,rz=0):
    """the kulfi / anda cart. returns dict with the two sign objects (KULFI / ANDAY GARAM) and the steam point"""
    e=empty((x,y,0),rot=(0,0,R(rz))); wd=M('#C9A27A',.6,kind='wood',sc=.4); bl=M('#1F6A9A',.45); rd=M('#C8372D',.45)
    obox((0,0,1.05),(1.25,.62,.4),bl,.04,e); obox((0,0,1.47),(1.3,.66,.04),wd,.02,e)
    for sx in (-1,1):
        ocyl((sx*1.05,0,.42),.4,.12,M('#16171C',.6),e,rot=(R(90),0,0),seg=16); ocyl((sx*1.05,0,.42),.12,.14,M('#C9CED8',.3,metal=.8),e,rot=(R(90),0,0),seg=10)
        ocyl((sx*1.15,-.55,2.3),.035,1.6,M('#C9CED8',.3,metal=.8),e,rot=(0,0,0),seg=6); ocyl((sx*1.15,.55,2.3),.035,1.6,M('#C9CED8',.3,metal=.8),e,rot=(0,0,0),seg=6)
    obox((0,0,3.15),(1.45,.85,.06),M('#F2C14E',.6),.03,e); obox((0,-.86,3.0),(1.45,.03,.18),rd,.01,e)
    # the egg tray side (anda) and the kulfi box side
    ocyl((-.55,0,1.62),.42,.25,M('#C9CED8',.3,metal=.8),e,rot=(0,0,0),seg=16);
    eggs=empty((-.55,0,1.78),e)
    for k in range(9):
        a=k*2.39; rr=.08+.27*math.sqrt(k/9); oico((rr*math.cos(a),rr*math.sin(a),0),.075,M('#F2E6D0',.5),eggs,sc=(1,1,1.25),sub=2)
    kb=empty((.6,0,1.5),e); obox((0,0,.12),(.42,.4,.12),M('#F4F1EA',.4),.04,kb);
    for k in range(5): ocyl((-.3+k*.15,-.1,.32),.045,.18,M(['#F2D0A0','#E86A9A','#F4F1EA','#9AD08A','#F2C14E'][k],.5),kb,rot=(0,0,0),seg=8)
    # two-sided sign board on the canopy: rotates 180 to flip KULFI <-> ANDAY GARAM
    sg=empty((0,-.9,2.62),e); obox((0,.0,0),(1.3,.04,.32),M('#F4F1EA',.5),.02,sg)
    t1=text('KULFI',(0,-.05,0),(0,-1,0),.42,M('#1F6A9A',.4),ex=.01,parent=sg); t2=text('ANDAY GARAM',(0,.05,0),(0,1,0),.33,M('#C8372D',.4),ex=.01,parent=sg)
    return dict(root=e,sign=sg,eggs=eggs,kb=kb,t1=t1,t2=t2)
def temp_board(x,y,val='22°C',rz=0,h=4.6,parent=None):
    """pharmacy LED board on a post: big red digits"""
    e=empty((x,y,0),parent,rot=(0,0,R(rz))); ocyl((0,0,h/2),.07,h,M('#5A5A60',.4,metal=.6),e,rot=(0,0,0),seg=8)
    obox((0,0,h+.45),(1.05,.12,.5),M('#16171C',.35),.04,e); obox((0,-.125,h+.45),(.98,.005,.43),M('#0A0A0E',.3),0,e)
    t=text(val,(0,-.14,h+.42),(0,-1,0),.62,M('#FF3A2A',.3,emit=5.0),ex=.01,parent=e); t['keep']=1
    return dict(root=e,txt=t)
def pharmacy(cx,y=4.5):
    """corner pharmacy (north side) with green cross"""
    wm=M('#F4F1EA',.8,kind='wall'); B.box((cx,y+3.5,3.6),(3.6,3.5,3.6),wm,0); B.box((cx,y-.02,2.3),(3.2,.05,1.2),M('#BFD8E8',.08,spec=1.0,emit=.4),0)
    B.box((cx,y-.1,4.4),(3.6,.2,.55),M('#1E7A4A',.5),.03); stext('AL-SHIFA PHARMACY',(cx,y-.32,4.4),.42,'#FFFFFF')
    B.box((cx+3.0,y-.25,5.6),(.5,.08,.5),M('#2EB84A',.3,emit=1.5),.02); B.box((cx+3.0,y-.34,5.6),(.14,.02,.4),M('#FFFFFF',.3,emit=2),0); B.box((cx+3.0,y-.34,5.6),(.4,.02,.14),M('#FFFFFF',.3,emit=2),0)
    for k in range(6): B.box((cx-2.6+k*1.0,y+.3,1.9),(.42,.2,.04),M('#E8E2D0',.5),0); B.box((cx-2.6+k*1.0,y+.3,2.08),(.1,.1,.14),M(['#C8372D','#2B58C9','#F2C14E','#2E8A4A','#F4F1EA','#E86A9A'][k],.4),.02)
def lane(mood='kw_day',night=0.0,summer=False,seed=3,cart_x=7.2,thermo=True,thermo_val='22°C'):
    """lane along x (-40..60). road y -3..3, sidewalks to +-4.5, Waleed's gate at x=0 north side (open). returns dict"""
    NIGHT[0]=night; S=setup_world(mood,shadow=80); r=random.Random(seed)
    B.box((10,0,-.06),(60,40,.06),M('#C9B48A',.95,kind='concrete',sc=.4),0)
    B.box((10,0,.005),(60,3.0,.01),M('#3A3C42',.85,kind='asphalt',sc=.5),0)
    for x in range(-40,60,6): B.box((x,0,.018),(1.4,.08,.005),M('#E8E2D0',.7),0)
    for s in (-1,1):
        B.box((10,s*3.75,.09),(60,.75,.09),M('#B8B0A0',.85,kind='tile',sc=.8),0); B.box((10,s*3.02,.1),(60,.06,.1),M('#E8E2D0',.7),0)
        for x in range(-40,60,2): B.box((x,s*3.02,.1),(.5,.065,.101),M('#2A2C34' if (x//2)%2 else '#F2C14E',.6),0)
    # houses: north row (Waleed's at x=0) and south row
    xs=[(-22,6.0),(-10,5.6),(0,5.2),(11,5.4),(23,5.8),(36,6.0)]
    for i,(cx,w) in enumerate(xs):
        if cx==11: pharmacy(cx); continue
        bungalow(cx,w,seed*7+i,1,hero=(cx==0),night=night,gate_open=(cx==0))
    for i,(cx,w) in enumerate(((-18,6.2),(-5,6.0),(8,6.2),(21,5.8),(34,6.2))): bungalow(cx,w,seed*11+i+40,-1,night=night)
    for x in (-15,-4.5,5.5,17,29): palm(x,4.1+.0,s=1.25,seed=int(x))
    for x in (-27,13.5,26): neem(x,-4.0,s=1.15,seed=int(x)+3)
    for x in (-30,-18,-6,6,18,30,42): ke_pole(x,-3.6)
    for k in range(6): wires_kw(-30+k*12,-18+k*12,-3.6,7.4,3,seed+k)
    for k in range(3): wires_kw(-6+k*12,6+k*12,-1.2,6.8,1,seed+20+k)
    # parked car, motorbike, a rickshaw; chai dhaba at the west corner
    kcar((-27,-2.0,0),180,'#F4F1EA',seed=2); kbike((16,2.2,0),0,'#C8372D'); krick((28,-1.9,0),180,'#2E8A3A',seed=4)
    for k in range(6): B.ico((r.uniform(-30,40),r.uniform(-4.4,-3.2),.2),r.uniform(.12,.2),M(r.choice(['#2E8A4A','#E8E2D0','#C8372D']),.7),sub=1)
    c=cart_kw(cart_x,2.25,0)
    if summer: c['sign'].rotation_euler=(0,0,0)
    else: c['sign'].rotation_euler=(0,0,R(180))
    tb=temp_board(14.2,3.45,thermo_val) if thermo else None
    if night:
        for x in (-30,-18,-6,6,18,30,42): point((x,-2.9,7.4),900,(1,.82,.55),r=.3,shadow=False); B.box((x,-3.0,7.5),(.35,.6,.08),M('#FFE2A0',.3,emit=4.0),.02)
    B.done('lane'); return dict(S=S,cart=c,tb=tb)
def palm(x,y,s=1.0,seed=0):
    r=random.Random(seed); tr=M('#8A6A4A',.9,kind='wood',sc=.5)
    for k in range(7): B.cyl((x+.05*k*math.sin(seed),y,(.6+k*1.1)*s),.22*s*(1-.04*k),1.15*s,tr,seg=8)
    top=(x+.35*math.sin(seed),y,8.0*s)
    for a in range(9):
        an=a*2*pi/9+r.uniform(-.2,.2); d=r.uniform(2.2,3.0)*s
        for j in range(5):
            f=j/5; px=top[0]+math.cos(an)*d*f; py=top[1]+math.sin(an)*d*f; pz=top[2]+.6*s*math.sin(pi*f*.8)-.9*s*f*f
            B.box((px,py,pz),(.35*s*(1-.5*f),.1*s,.02),M(r.choice(['#3F7A3A','#4F8A3A','#2F6A30']),.7),0,rot=(0,R(-30*f),an))
# ================================================================ Waleed's drawing room
HM=dict(SOFA=(.6,3.75),HEAT=(-4.55,2.2),TRUNK=(3.1,1.2),ARM=(-3.2,1.2,60),TV=(.6,-4.45,1.95),WIN=(-5.2,-.2))
def gas_heater(x,y,rz=90,on=True,name='heater'):
    """Pakistani gas heater: cream cabinet, ceramic plaques glowing orange, grille. faces local -y"""
    e=empty((x,y,0),rot=(0,0,R(rz))); e.name=name; cr=M('#EDE6D4',.35,spec=.6); dk=M('#2A2C34',.5)
    obox((0,0,.62),(.55,.22,.62),cr,.05,e); obox((0,-.225,.68),(.44,.01,.42),dk,0,e)
    pl=[]
    for k in range(3):
        o=obox((-.28+k*.28,-.235,.66),(.11,.006,.3),M('#FF7A2A',.4,emit=4.0 if on else 0),0,e); pl.append(o)
    for k in range(9): obox((-.42+k*.105,-.25,.68),(.008,.012,.43),M('#C9CED8',.3,metal=.8),0,e)
    obox((0,-.23,1.15),(.5,.02,.05),M('#C9A24A',.3,metal=.8),.01,e); ocyl((.42,-.23,1.18),.04,.03,dk,e,rot=(R(90),0,0),seg=10)
    for sx in (-.42,.42): obox((sx,0,.03),(.08,.24,.03),dk,.01,e)
    ocyl((.5,.24,.4),.025,.5,M('#E8E2D0',.4),e,rot=(R(90),0,0),seg=6)
    glow=point((0,0,0),0,(1,.55,.25),r=.4,shadow=False); glow.parent=e; glow.location=(0,-.7,.7); glow.data.energy=180 if on else 0
    return dict(root=e,plates=pl,glow=glow)
def heater_set(Hh,k):
    for o in Hh['plates']: o.scale=(1,1,1) if k>.5 else (0,0,0)
    Hh['glow'].data.energy=180*k
def trunk(x,y,rz=0,name='trunk'):
    """the tin winter trunk (peti): painted green with flowers, brass latch. lid hinged at the back"""
    e=empty((x,y,0),rot=(0,0,R(rz))); e.name=name; gm=M('#2E7A4A',.35,metal=.4); br=M('#C9A24A',.3,metal=.85)
    obox((0,0,.42),(.95,.55,.42),gm,.03,e)
    for sx in (-.95,.95): obox((sx,0,.42),(.02,.56,.43),br,.005,e)
    r_=random.Random(3)
    for k in range(7): oico((r_.uniform(-.8,.8),-.56,r_.uniform(.15,.7)),.07,M(r_.choice(['#E8409A','#F2C14E','#F4F1EA']),.6),e,sc=(1,.2,1),sub=1)
    lid=empty((0,.55,.84),e); obox((0,-.55,.06),(.96,.56,.06),gm,.03,lid); obox((0,-1.1,.0),(.12,.02,.1),br,.01,lid)
    # folded sweaters inside
    for k,c in enumerate(('#8A1F2E','#2B58C9','#F2C14E','#5A3A22')): obox((-.55+k*.37,0,.7),(.17,.42,.08),M(c,.95,kind='fabric'),.04,e)
    for k in range(6): oico((-.7+k*.28,.25,.8),.035,M('#F4F1EA',.4),e,sub=1)
    return dict(root=e,lid=lid)
def tv_news(x,y,z,lines=(('BREAKING NEWS','#FFFFFF',.2,.32),('KARACHI: 22°C','#F2C14E',.34,.0),('COLD WAVE ALERT','#FFFFFF',.16,-.3))):
    e=empty((x,y,z)); obox((0,0,0),(1.25,.05,.72),M('#16171C',.3,spec=.7),.03,e); obox((0,-.052,0),(1.17,.004,.64),M('#B8232E',.4,emit=1.6),0,e)
    obox((0,-.056,-.44),(1.17,.004,.16),M('#16171C',.4,emit=.5),0,e)
    for body,col,sz,dz in lines:
        t=text(body,(0,-.07,dz),(0,-1,0),sz,M(col,.4,emit=2.4),ex=.005,parent=e); t['keep']=1
    return e
def home(heater=True):
    """drawing room x -5.2..5.2, back wall y 4.6, open to -y (4th wall at y -4.7 only for reverse angles: HM4)"""
    NIGHT[0]=0.0; S=setup_world('kw_in',shadow=30); r=random.Random(9); wl=M('#E6DCC4',.9,kind='wall',sc=.5); wd=M('#6B4A2E',.5,kind='wood',sc=.5)
    B.box((0,-2,-.1),(8,9,.1),M('#D6CBB8',.6,kind='tile',sc=.7),0)
    B.box((0,4.7,2.25),(5.4,.1,2.25),wl,0); B.box((0,4.58,.5),(5.3,.03,.5),M('#B8D0C8',.8),0); B.box((0,4.56,1.02),(5.3,.04,.03),wd,0)
    for sx in (-1,1): B.box((sx*5.3,-2,2.25),(.1,7,2.25),wl,0)
    B.box((0,-2,4.55),(5.5,7,.1),M('#F4F1EA',.9),0)
    if HM4[0]:
        B.box((0,-4.75,2.25),(5.4,.1,2.25),wl,0); B.box((-2.2,-4.62,2.4),(1.2,.03,1.0),M('#BFE0F4',.2,emit=1.2),0)
        for q in (-1,1): B.box((-2.2+q*1.4,-4.55,2.3),(.32,.08,1.5),M('#C8372D',.85,kind='fabric'),.05)
        B.box((3.6,-4.5,.6),(1.0,.3,.6),wd,.02)
    # rug, mustard 3-seat sofa on the back wall, armchair, tea table
    B.box((0,1.4,.012),(3.6,2.5,.012),M('#3A4A6A',.9,kind='fabric'),0); B.box((0,1.4,.02),(3.2,2.1,.012),M('#C8372D',.9,kind='fabric'),0); B.box((0,1.4,.028),(1.8,1.1,.012),M('#E6B93A',.9,kind='fabric'),0)
    sf=M('#D9A230',.85,kind='fabric'); sx0=HM['SOFA'][0]
    B.box((sx0,3.75,.3),(1.8,.55,.2),sf,.07); B.box((sx0,4.25,.88),(1.8,.15,.6),sf,.08)
    for e_ in (-1,1): B.box((sx0+e_*1.9,3.78,.55),(.13,.56,.3),sf,.06)
    for q in (-1,0,1): B.box((sx0+q*1.17,3.72,.52),(.56,.5,.04),M('#E6B93A',.85,kind='fabric'),.03)
    for e_ in (-1,1): B.box((sx0+e_*1.35,3.95,.8),(.26,.1,.22),M('#2E7A6A',.85,kind='fabric'),.08,rot=(R(-14),0,R(e_*10)))
    ax,ay,arz=HM['ARM']; armchair_kw(ax,ay,arz,'#2E7A6A',wd)
    TX,TY=.6,2.2
    B.box((TX,TY,.44),(.8,.45,.035),wd,.02); B.box((TX,TY,.2),(.72,.38,.02),wd,.01)
    for sx in (-.7,.7):
        for sy in (-.36,.36): B.box((TX+sx,TY+sy,.22),(.035,.035,.22),wd,.01)
    # TV on a console (back wall, left), photos, clock, calendar
    B.box((-2.9,4.32,1.55),(1.25,.3,1.55),wd,.03); B.box((-2.9,4.0,2.0),(1.1,.02,.95),M('#BFD8E8',.06,spec=1.0,alpha=.3),0)
    for z_ in (1.4,2.1,2.75): B.box((-2.9,4.25,z_),(1.12,.24,.025),M('#E8E2D0',.5),0)
    for k in range(5):
        for j,z_ in enumerate((1.43,2.13)): B.cyl((-3.75+k*.42,4.3,z_+.22),.18,.03,M(['#F4F1EA','#2B58C9','#C8372D'][(k+j)%3],.3,spec=.7),rot=(R(78),0,0),seg=18)
    for k in range(4): B.cyl((-3.6+k*.48,4.2,2.9),.07,.25,M(['#C9A24A','#F4F1EA'][k%2],.3,metal=.6),seg=10)
    B.box((-2.9,4.0,.45),(1.2,.03,.4),wd,.02); B.ico((-2.9,3.96,.45),.04,M('#C9A24A',.3,metal=.8),sub=1)
    if HM4[0]:
        B.box((.6,-4.4,.5),(1.4,.25,.5),wd,.02); tv=tv_news(.6,-4.45,1.95); tv.rotation_euler=(0,0,R(180))
    for i,(x,z,w,h,c) in enumerate(((2.6,2.75,.42,.32,'#8FB8D8'),(3.6,2.9,.3,.4,'#E8C9A0'),(4.4,2.7,.3,.3,'#C8E0B8'))): B.box((x,4.6,z),(w+.05,.03,h+.05),wd,.01); B.box((x,4.57,z),(w,.01,h),M(c,.6),0)
    B.cyl((1.4,4.58,3.6),.32,.05,M('#F4F1EA',.5),rot=(R(90),0,0),seg=20); B.box((1.4,4.54,3.7),(.014,.01,.13),M('#16171C',.5),0); B.box((1.5,4.54,3.6),(.1,.01,.014),M('#16171C',.5),0)
    B.box((4.3,4.58,1.6),(.35,.02,.45),M('#F4F1EA',.6),.01); B.box((4.3,4.56,1.95),(.35,.02,.08),M('#C8372D',.6),0)
    # window to the lane (left wall) with curtains; door (right wall)
    B.box((-5.18,-.2,2.4),(.03,1.2,1.05),M('#CFE6F4',.2,emit=1.6),0); B.box((-5.15,-.2,2.4),(.03,.04,1.05),M('#F4F1EA',.5),0); B.box((-5.15,-.2,2.4),(.03,1.2,.04),M('#F4F1EA',.5),0)
    for q in (-1,1): B.box((-5.08,-.2+q*1.15,2.3),(.08,.42,1.65),M('#2E7A6A',.85,kind='fabric'),.05)
    B.box((5.22,1.0,1.65),(.06,.85,1.65),M('#6B4A2E',.5,kind='wood',sc=.5),.02); B.box((5.14,.35,1.6),(.05,.06,.1),M('#C9A24A',.3,metal=.8),.01)
    # ceiling fan (off) and tube light
    B.cyl((0,1.2,4.3),.08,.5,M('#E8E2D0',.4),seg=8); B.cyl((0,1.2,4.05),.22,.14,M('#E8E2D0',.4),seg=12)
    for a in range(3): B.box((math.cos(a*2.094)*.75,1.2+math.sin(a*2.094)*.75,4.03),(.7,.12,.012),M('#E8E2D0',.5),.01,rot=(0,0,a*2.094))
    B.box((0,4.55,3.95),(.9,.04,.05),M('#FFFFFF',.3,emit=4.0),.01)
    # side table with the kettle + cups (right of the sofa)
    B.box((3.6,3.9,.45),(.45,.4,.45),wd,.02); B.cyl((3.5,3.9,1.02),.17,.22,M('#C9CED8',.25,metal=.85),seg=14); B.cyl((3.5,3.9,1.16),.06,.06,M('#16171C',.4),seg=8)
    for k in range(3): B.cyl((3.75+k*.1,3.75,.95),.05,.1,M('#F4F1EA',.4),seg=8)
    B.box((3.2,4.5,3.75),(.75,.2,.22),M('#F4F1EA',.35,spec=.6),.06); B.box((3.2,4.29,3.58),(.68,.02,.03),M('#C9CED8',.4),0); B.box((3.85,4.29,3.82),(.03,.01,.03),M('#2EE85A',.3,emit=3.0*HOME_AC[0]),0)
    if HOME_K2[0]:
        for k,c in enumerate(('#C8372D','#2B58C9','#F2C14E','#2E8A4A')): B.box((TX,TY,.53+k*.11),(.62-.04*k,.36-.02*k,.055),M(c,.95,kind='fabric'),.04)
        B.cyl((TX+.2,TY,1.5),.02,1.1,M('#C9CED8',.3,metal=.8),seg=6)
    B.done('home')
    if HOME_K2[0]:
        fl=empty((TX+.2,TY,1.85)); obox((.3,0,0),(.3,.012,.18),M('#E8742A',.7,kind='fabric'),0,fl); tk=text('K2',(.3,-.02,0),(0,-1,0),.2,M('#FFFFFF',.4),ex=.004,parent=fl); tk['keep']=1
    Hh=gas_heater(HM['HEAT'][0],HM['HEAT'][1],90,on=heater)
    T=trunk(HM['TRUNK'][0],HM['TRUNK'][1],-20)
    for (x,y,z,e_) in ((0,1.0,4.2,220),(-3,2.5,4.2,120),(3,2.5,4.2,120)): point((x,y,z),e_,(1,.93,.82),r=.5,shadow=False)
    return dict(S=S,heater=Hh,trunk=T)
HM4=[False]; HOME_AC=[0.0]; HOME_K2=[False]
def armchair_kw(x,y,rz,col,wd):
    c=M(col,.85,kind='fabric'); a=R(rz); ca=math.cos(a); sa=math.sin(a)
    def P(lx,ly): return (x+lx*ca-ly*sa,y+lx*sa+ly*ca)
    px,py=P(0,0); B.box((px,py,.3),(.6,.55,.2),c,.07,rot=(0,0,a)); px,py=P(0,.5); B.box((px,py,.9),(.62,.13,.55),c,.08,rot=(0,0,a))
    for q in (-1,1): px,py=P(q*.66,0); B.box((px,py,.55),(.12,.56,.28),c,.06,rot=(0,0,a))
    px,py=P(0,-.02); B.box((px,py,.52),(.5,.46,.04),M(shade(col,1.15),.85,kind='fabric'),.03,rot=(0,0,a))
# ================================================================ the bedroom (one room, everyone)
BD=dict(BED=(1.6,3.0),DADI=(4.2,2.4),MW=(-.6,.4),MH=(-3.6,.4),HEAT=(5.0,-.2),WIN=(-5.2,1.2))
def bedroom(morning=False,heater_on=True,window_open=True):
    """x -5.2..5.2, back wall y 4.6. Abbu+Ammi double bed (head at y 4.4), Dadi single bed (right), floor mattresses for Waleed (centre) and Hasnain (left, by the open window)"""
    NIGHT[0]=0.0 if morning else 1.0; S=setup_world('kw_morn' if morning else 'kw_bed',shadow=30); wl=M('#C8D8E8' if not morning else '#D8E4EE',.9,kind='wall',sc=.5); wd=M('#5A3A22',.5,kind='wood',sc=.5)
    B.box((0,-2,-.1),(8,9,.1),M('#C9B8A0',.6,kind='tile',sc=.7),0)
    B.box((0,4.7,2.25),(5.4,.1,2.25),wl,0)
    for sx in (-1,1): B.box((sx*5.3,-2,2.25),(.1,7,2.25),wl,0)
    B.box((0,-2,4.55),(5.5,7,.1),M('#EEF0F2',.9),0)
    bx,by=BD['BED']; B.box((bx,by,.32),(1.9,1.6,.32),wd,.04); B.box((bx,by,.72),(1.85,1.55,.1),M('#F4F1EA',.8,kind='fabric'),.06); B.box((bx,4.5,1.4),(2.0,.12,1.1),wd,.05)
    dx,dy=BD['DADI']; B.box((dx,dy,.32),(.85,1.7,.32),wd,.04); B.box((dx,dy,.7),(.82,1.65,.08),M('#F4F1EA',.8,kind='fabric'),.05)
    for (mx,my),col in ((BD['MW'],'#2B58C9'),(BD['MH'],'#2E8A4A')): B.box((mx,my,.1),(1.0,1.9,.1),M(col,.9,kind='fabric'),.06)
    # window (left wall) — open shutters, curtains; moon/morning light beyond
    wx,wy=BD['WIN']; B.box((wx+.02,wy,2.3),(.02,1.1,1.0),M('#0E1A3A' if not morning else '#F2E4C8',.4,emit=.6 if not morning else 2.2),0)
    for q in (-1,1): B.box((wx-.04,wy+q*1.15,2.3),(.05,.06,1.05),M('#F4F1EA',.5),0)
    B.box((wx-.04,wy,1.27),(.05,1.2,.04),M('#F4F1EA',.5),0); B.box((wx-.04,wy,3.33),(.05,1.2,.04),M('#F4F1EA',.5),0)
    if window_open:
        for q in (-1,1): B.box((wx-.65,wy+q*1.65,2.3),(.6,.03,1.0),M('#BFD8E8',.08,spec=1.0,alpha=.35),0,rot=(0,0,R(q*-35)))
    B.box((3.4,4.58,3.4),(.32,.02,.32),M('#F4F1EA',.5),.01)
    for k in range(4): B.box((-.5+k*.4,4.6,3.2),(.15,.02,.2),M(['#8FB8D8','#E8C9A0','#C8E0B8','#F2D0C0'][k],.6),.01)
    B.done('bed')
    clk=empty((3.4,4.55,3.4)); ocyl((0,0,0),.3,.04,M('#F4F1EA',.5),clk,rot=(R(90),0,0),seg=20)
    for k in range(12): a=k*pi/6; obox((.25*math.sin(a),-.025,.25*math.cos(a)),(.012,.005,.03 if k%3 else .05),M('#16171C',.5),0,clk,rot=(0,a,0))
    hh=empty((0,-.03,0),clk); obox((0,0,.08),(.018,.01,.1),M('#16171C',.5),0,hh); mm=empty((0,-.035,0),clk); obox((0,0,.12),(.012,.01,.15),M('#16171C',.5),0,mm)
    Hh=gas_heater(BD['HEAT'][0],BD['HEAT'][1],-90,on=heater_on)
    if morning: point((-3.5,1.2,3.6),260,(1,.9,.75),r=.8,shadow=False); point((2,1,4.0),160,(1,.93,.85),r=.6,shadow=False)
    else:
        point((-4.2,1.2,2.6),480,(.55,.66,1.0),r=.8,shadow=False); point((0,0,4.0),340,(.5,.6,1.0),r=1.5,shadow=False); point((0,-3,3.5),220,(.45,.55,1.0),r=1.5,shadow=False); point((3.5,3.0,2.6),90,(1,.75,.45),r=.4,shadow=False)
        obox((3.5,4.45,2.6),(.12,.12,.16),M('#FFD08A',.3,emit=5.0),.04)
    curt=[]
    for q in (-1,1): c=obox((wx+.12,wy+q*1.35,2.3),(.06,.38,1.6),M('#E8E2D0',.85,kind='fabric',alpha=.92),.04); curt.append(c)
    return dict(S=S,heater=Hh,curt=curt,clock=(hh,mm))
# ================================================================ airport arrivals (night)
AP=dict(DOOR=(0,6.0),BAR=1.6)
def airport():
    NIGHT[0]=1.0; S=setup_world('kw_night',shadow=40); r=random.Random(21); wl=M('#E8E8EC',.6,kind='wall',sc=.5); st=M('#C9CED8',.25,metal=.85)
    B.box((0,0,-.1),(30,20,.1),M('#D8D8DC',.18,spec=.9,kind='tile',sc=1.2),0)
    # partition wall with the sliding doors + ARRIVALS
    B.box((-8,6.2,3.0),(6.2,.2,3.0),wl,0); B.box((8,6.2,3.0),(6.2,.2,3.0),wl,0); B.box((0,6.2,5.0),(2.0,.2,1.0),wl,0)
    B.box((0,6.3,2.0),(1.8,.05,2.0),M('#2A3040',.4),0)
    B.box((0,6.0,6.35),(5.0,.15,.6),M('#1F4E79',.4,emit=.6),.03); stext('ARRIVALS',(0,5.8,6.35),.75,'#FFFFFF'); stext('DOMESTIC',(4.0,5.84,6.35),.24,'#F2C14E')
    B.box((-7.5,6.0,4.4),(2.6,.1,1.0),M('#16171C',.4),.02)
    for k,(a,b,c) in enumerate((('PK-301','ISLAMABAD','LANDED'),('PK-368','LAHORE','LANDED'),('PA-200','QUETTA','DELAYED'))):
        stext(a,(-9.3,5.88,4.95-k*.5),.24,'#F2C14E'); stext(b,(-7.5,5.88,4.95-k*.5),.24,'#FFFFFF'); stext(c,(-5.6,5.88,4.95-k*.5),.24,'#2EE85A' if c=='LANDED' else '#FF4A3A')
    B.box((0,6.0,0),(30,.01,.01),wl,0); B.box((0,-2,7.4),(30,14,.1),M('#F4F4F6',.6),0)
    for x in range(-12,13,4):
        for y in (-4,0,4): B.box((x,y,7.28),(1.2,.25,.02),M('#FFFFFF',.3,emit=4.0),0)
    # chrome barrier
    for x in range(-10,11,2): B.cyl((x,AP['BAR'],.55),.05,1.1,st,seg=8)
    B.cyl((0,AP['BAR'],1.1),.06,20,st,rot=(0,R(90),0),seg=10); B.cyl((0,AP['BAR'],.6),.04,20,st,rot=(0,R(90),0),seg=8)
    # plants, trolleys, side walls, glass to the night outside
    for x in (-11,11): B.cyl((x,4.5,.4),.4,.8,M('#8A6A4A',.6),seg=12); B.ico((x,4.5,1.4),.8,M('#2E6B3A',.8),sub=2)
    for k in range(3): B.box((7+k*.7,3.5,.6),(.35,.6,.3),st,.02); B.box((7+k*.7,3.9,1.15),(.35,.04,.3),st,.01)
    for sx in (-1,1): B.box((sx*12.5,-2,3.7),(.1,14,3.7),M('#16213A',.1,spec=1.0,emit=.3),0)
    B.box((0,-9.2,3.7),(12.5,.15,3.7),M('#E2E0DA',.6,kind='wall',sc=.5),0)
    for i,(x,nm,c) in enumerate(((-7,'CHAI 2 GO','#C8372D'),(0,'TAXI','#F2C14E'),(7,'BOOKS','#2B58C9'))):
        B.box((x,-9.0,2.0),(2.2,.06,2.0),M('#BFD8E8',.1,spec=1.0,emit=.6),0); B.box((x,-8.9,4.4),(2.4,.1,.4),M(c,.5,emit=.8),.02); stext(nm,(x,-8.78,4.4),.42,'#FFFFFF',n=(0,1,0))
    for x in range(-10,11,4): B.box((x,-5.5,.42),(1.6,.3,.06),M('#2A3040',.5),.02); B.box((x,-5.78,.85),(1.6,.05,.4),M('#2A3040',.5),.02)
    for x in (-6,6): B.cyl((x,-3,3.7),.45,7.4,M('#E8E8EC',.5),seg=16)
    B.done('airport')
    D={}
    for q in (-1,1): o=obox((q*.9,6.12,2.0),(.88,.04,1.95),M('#BFD8E8',.06,spec=1.0,alpha=.4),0); D[q]=o
    for (x,y,e_) in ((0,1,1100),(-6,2,600),(6,2,600),(0,-4,600)): point((x,y,6.8),e_,(1,.96,.9),r=1.2,shadow=False)
    return dict(S=S,doors=D)
def welcome_sign(H,s=1):
    """hand-made sign held up in both hands: WELCOME HASNAIN / STAY WARM"""
    def b(e):
        obox((0,-.05,-.55),(.75,.02,.42),M('#F4F1EA',.6),.02,e)
        t1=text('WELCOME',(0,-.075,-.38),(0,-1,0),.2,M('#C8372D',.4),ex=.005,parent=e); t2=text('HASNAIN',(0,-.075,-.62),(0,-1,0),.22,M('#1F4E79',.4),ex=.005,parent=e)
        t3=text('STAY WARM',(0,-.075,-.85),(0,-1,0),.12,M('#2E8A4A',.4),ex=.004,parent=e)
        for t in (t1,t2,t3): t['keep']=1
    return in_hand(H,s,b)
# ================================================================ inside the family van (night drive)
VN=dict(DRV=(.95,1.55),PAS=(-.95,1.55),M_R=(.95,-.2),M_L=(-.95,-.2),B_R=(.95,-1.95),B_L=(-.95,-1.95),SEATZ=.62)
def van():
    """van interior, nose toward +y. three rows of seats; windows on both sides; dashboard + steering wheel on the right (Pakistan)"""
    NIGHT[0]=1.0; S=setup_world('kw_night',shadow=20); bm=M('#F4F1EA',.35,spec=.6); gr=M('#3A3C44',.7,kind='fabric'); dk=M('#1B1B22',.5)
    obox((0,0,.25),(2.1,3.6,.08),M('#2A2C34',.8),.02); obox((0,0,3.15),(2.1,3.6,.06),M('#7A7468',.85,kind='fabric'),.03)
    for sx in (-1,1):
        obox((sx*2.1,0,.7),(.06,3.6,.45),bm,.02)
        for y0,y1 in ((.6,2.7),(-1.1,.5),(-3.0,-1.2)): obox((sx*2.1,(y0+y1)/2,2.75),(.06,(y1-y0)/2+.05,.4),bm,.02)
        for y_ in (2.75,.55,-1.15,-3.05): obox((sx*2.1,y_,1.9),(.07,.08,.85),bm,.02)
        obox((sx*2.08,0,1.2),(.04,3.6,.05),M('#C9CED8',.3,metal=.6),0)
    obox((0,-3.62,1.9),(2.1,.06,1.6),bm,.02); obox((0,-3.58,2.0),(1.6,.02,.6),M('#0A1020',.08,spec=1.0,emit=.2),0)
    # dashboard, wheel, heater vents, windscreen
    obox((0,3.05,1.15),(2.05,.5,.35),dk,.08); obox((0,2.75,1.48),(2.0,.25,.05),M('#2A2C34',.6),.03)
    ocyl((.95,2.45,1.75),.38,.06,dk,rot=(R(62),0,0),seg=20); ocyl((.95,2.6,1.55),.05,.5,dk,rot=(R(62),0,0),seg=8)
    vents=[]
    for x in (-.6,0,.6): obox((x,2.57,1.35),(.18,.02,.06),M('#16171C',.5),.01); o=obox((x,2.555,1.35),(.16,.012,.045),M('#FF6A2A',.4,emit=6.0),.005); o.scale=(0,0,0); vents.append(o)
    obox((0,3.45,2.3),(2.0,.03,.85),M('#0A1020',.06,spec=1.0,alpha=.25,emit=.05),0,rot=(R(-30),0,0))
    obox((0,3.3,2.95),(.25,.08,.06),dk,.02); oico((0,3.3,2.82),.06,M('#E8409A',.5),sub=1)
    # seats: front two, middle bench (two), back bench
    FRONT=[]
    for (x,y) in (VN['DRV'],VN['PAS']):
        FRONT+=[obox((x,y,.5),(.85,.55,.12),gr,.06),obox((x,y-.55,1.05),(.85,.12,.55),gr,.08,rot=(R(-8),0,0))]
    for yy in (VN['M_R'][1],VN['B_R'][1]):
        obox((0,yy,.5),(1.95,.55,.12),gr,.06); obox((0,yy-.58,1.05),(1.95,.12,.55),gr,.08,rot=(R(-8),0,0))
    # side windows: glass panes; Hasnain's (middle left) is a separate object that slides down
    G={}
    for sx in (-1,1):
        for nm,(y0,y1) in (('f',(.6,2.7)),('m',(-1.1,.5)),('b',(-3.0,-1.2))):
            o=obox((sx*2.1,(y0+y1)/2,1.75),(.012,(y1-y0)/2,.6),M('#9EC2DA',.05,spec=1.0,alpha=.22),0); G[(sx,nm)]=o
    # passing street lights outside (moved in the shot)
    L=[]
    for k in range(10):
        o=oico((0,0,-40),.35,M('#FFD890',.3,emit=9.0),sub=1); L.append(o)
    B.done('van')
    for (x_,y_,e_) in ((0,1.8,55),(0,-.6,75),(0,-2.6,60)): point((x_,y_,2.45),e_,(1,.84,.66),r=1.0,shadow=False)
    obox((0,-.6,3.06),(.25,.12,.03),M('#FFE8C0',.3,emit=4.0),.02)
    hot=point((0,2.3,1.5),0,(1,.55,.2),r=.5,shadow=False)
    return dict(S=S,vents=vents,glass=G,lights=L,front=FRONT,hot=hot)
def van_lights(V,t,speed=14.0):
    for k,o in enumerate(V['lights']):
        sx=-1 if k%2 else 1; y=4.5-((t*speed+k*4.2)%18.0)*1.0
        o.location=(sx*4.6,y,2.0)
# ================================================================ Murree in the snow
MU=dict(HX=0.0,HY=0.0,SNOWMAN=(1.9,.8))
def murree(seed=5,snow=True):
    NIGHT[0]=0.0; S=setup_world('kw_snow',shadow=70); r=random.Random(seed); sn=M('#F6F8FC',.55,kind='concrete',sc=.3); sn2=M('#E8EEF6',.6)
    B.box((0,10,-.1),(60,60,.1),sn,0)
    for k in range(40): B.ico((r.uniform(-25,25),r.uniform(-12,40),-.1),r.uniform(.6,1.6),sn2,sc=(1.6,1.2,.3),sub=2)
    for k in range(5): B.ico((-60+k*30,90,-8),r.uniform(28,38),M('#C8D2E2',.7),sc=(1.4,1.0,1.1),sub=2); B.ico((-60+k*30,89,10),r.uniform(12,16),M('#F4F6FA',.6),sc=(1.4,1.0,.6),sub=2)
    for k in range(34):
        x=r.uniform(-24,24); y=r.uniform(4,40)
        if abs(x)<4 and y<9: continue
        snowpine(x,y,s=r.uniform(.9,1.5),seed=k)
    for i,(cx,cy,col) in enumerate(((-7,11,'#7A3A22'),(8,13,'#5A3A22'),(-15,20,'#8A5A3A'),(17,24,'#6B4A2E'))): chalet(cx,cy,col,seed=i)
    sx,sy=MU['SNOWMAN']; B.ico((sx,sy,.55),.6,M('#FAFCFF',.5),sub=3); B.ico((sx,sy,1.42),.42,M('#FAFCFF',.5),sub=3); B.ico((sx,sy,2.05),.3,M('#FAFCFF',.5),sub=3)
    B.cyl((sx,sy-.32,2.05),.04,.3,M('#E8742A',.5),rot=(R(90),0,0),seg=8,r2=.005)
    for q in (-1,1): B.ico((sx+q*.11,sy-.27,2.15),.035,M('#16171C',.4),sub=1)
    for k in range(3): B.ico((sx,sy-.4,1.2+k*.22),.04,M('#16171C',.4),sub=1)
    B.box((sx,sy,1.78),(.32,.32,.06),M('#C8372D',.9,kind='fabric'),.04)
    B.done('murree')
    F=[]
    if snow:
        sm=M('#FFFFFF',.5,emit=.4)
        for k in range(260): F.append((oico((0,0,-50),r.uniform(.025,.05),sm,sub=1),r.uniform(-9,9),r.uniform(-6,14),r.uniform(0,8),r.uniform(.6,1.1),r.uniform(0,6)))
    return dict(S=S,flakes=F)
def snow_fall(MW,t,cx=0,cy=0):
    for o,x,y,z0,v,ph in MW['flakes']:
        z=(z0-v*t)%8.0; o.location=(cx+x+.25*math.sin(t*1.3+ph),cy+y,z)
def snowpine(x,y,s=1.0,seed=0):
    B.cyl((x,y,.8*s),.2*s,1.6*s,M('#5A4030',.85),seg=6)
    for k in range(5):
        rr=(2.0-.36*k)*s; z=(1.4+k*1.35)*s
        B.cyl((x,y,z),rr,1.5*s,M('#2A5A3A',.8),seg=9,r2=.05); B.cyl((x,y,z+.18*s),rr*.85,.45*s,M('#F4F8FC',.6),seg=9,r2=rr*.35)
def chalet(cx,cy,col,seed=0):
    wd=M(col,.7,kind='wood',sc=.4); B.box((cx,cy,2.2),(3.2,2.6,2.2),wd,.02)
    for q in (-1,1): B.box((cx+q*1.9,cy,5.2),(1.9,2.8,.12),M('#F6F8FC',.55),.04,rot=(0,R(q*-32),0)); B.box((cx+q*1.75,cy,5.05),(1.8,2.75,.08),M('#7A2A1A',.6),.02,rot=(0,R(q*-32),0))
    for q in (-1,1): B.box((cx+q*1.6,cy-2.62,2.4),(.55,.04,.6),M('#FFD890',.3,emit=1.2),0)
    B.box((cx,cy-2.62,1.1),(.55,.05,1.1),M('#3A2414',.6),0)
