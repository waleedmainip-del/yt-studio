# "Everyone in Karachi is freezing at 22 degrees": shots. Rig note: brow_r POSITIVE = angry slant, NEGATIVE = worried slant.
SEQ=[('HOOK', 0.0), ('TEMP', 3.4), ('APP', 4.933), ('EMERG', 7.867), ('KULFI', 10.4), ('ANDA', 13.633), ('QUETTA', 15.6), ('TRUNK', 18.3), ('SMELL', 19.8), ('SWEATER', 23.133), ('CLASS5', 24.7), ('NAYA', 27.133), ('MONKEY', 28.467), ('SECOND', 30.033), ('BASECAMP', 32.967), ('CHAISOUP', 36.333), ('VICKS', 39.067), ('HALDI', 41.933), ('UNCLE', 45.133), ('UNCLEQ', 47.667), ('SIBERIA', 48.933), ('PHONE', 51.133), ('CALL', 52.667), ('HAYE', 55.067), ('MURREE', 58.0), ('SIXHRS', 60.767), ('AIRPORT', 63.833), ('WALKOUT', 67.9), ('ICECREAM', 71.467), ('DADISHOCK', 72.633), ('GARMI', 74.567), ('CARHEAT', 77.9), ('WINDOWDN', 80.467), ('BANDKARO', 82.4), ('ATHAARA', 83.567), ('PANKHA', 86.4), ('INSULT', 89.9), ('NIGHT', 93.667), ('EIGHTEEN', 97.1), ('ONEROOM', 98.433), ('TWOAM', 101.467), ('GASGAYI', 103.467), ('NOGAS', 104.6), ('MORNING', 109.3), ('DIDNOT', 112.133), ('ACHOO', 114.467), ('NIMONIA', 119.3), ('HALKA', 121.3), ('JACKET', 123.5), ('GARMIAA', 126.3), ('KULFIBACK', 128.3), ('TWODAYS', 131.3), ('MURREEBACK', 136.667), ('BUZZ', 140.333), ('NAHI', 144.5), ('MUFFLER', 145.533), ('CTA', 149.6)]
END=154.6333
WI={'HOOK': 0, 'TEMP': 8, 'APP': 11, 'EMERG': 19, 'KULFI': 25, 'ANDA': 33, 'QUETTA': 37, 'TRUNK': 47, 'SMELL': 52, 'SWEATER': 62, 'CLASS5': 66, 'NAYA': 73, 'MONKEY': 78, 'SECOND': 83, 'BASECAMP': 94, 'CHAISOUP': 106, 'VICKS': 113, 'HALDI': 122, 'UNCLE': 132, 'UNCLEQ': 140, 'SIBERIA': 142, 'PHONE': 149, 'CALL': 153, 'HAYE': 161, 'MURREE': 169, 'SIXHRS': 177, 'AIRPORT': 186, 'WALKOUT': 197, 'ICECREAM': 206, 'DADISHOCK': 210, 'GARMI': 215, 'CARHEAT': 224, 'WINDOWDN': 233, 'BANDKARO': 238, 'ATHAARA': 241, 'PANKHA': 249, 'INSULT': 259, 'NIGHT': 272, 'EIGHTEEN': 282, 'ONEROOM': 284, 'TWOAM': 292, 'GASGAYI': 299, 'NOGAS': 302, 'MORNING': 315, 'DIDNOT': 323, 'ACHOO': 326, 'NIMONIA': 342, 'HALKA': 347, 'JACKET': 355, 'GARMIAA': 364, 'KULFIBACK': 369, 'TWODAYS': 378, 'MURREEBACK': 389, 'BUZZ': 399, 'NAHI': 406, 'MUFFLER': 407, 'CTA': 419}
SHOTS={}
def cam2(t,p0,p1,tg,lens,tg1=None,fs=8):
    q=ease(t/DUR); camset(LV(p0,p1,q),tg if tg1 is None else LV(tg,tg1,q),lens,fs)
def headw(H): return H['root'].matrix_world@Vector((0,0,4.75*H['u']))
def c1(t,H,yaw=12,dist=2.8,lens=36,dz=0.0,tz=-.22,push=.08,ref=None,q=None,sx=0.0):
    h=headw(H); a=(H['root'].rotation_euler[2] if ref is None else R(ref))+R(yaw); f=Vector((math.sin(a),-math.cos(a),0)); d=dist*(1-push*(ease(t/DUR) if q is None else q)); h=h+Vector((-f.y,f.x,0))*sx
    camset(tuple(h+f*d+Vector((0,0,dz))),(h.x,h.y,h.z+tz),lens,8)
def c2(t,Ha,Hb,frm=(0,-1),lens=30,fit=1.0,dz=.1,tz=-.6,push=.07,sh=0.0,pad=1.5,cx=0.0):
    a=headw(Ha); b=headw(Hb); m=(a+b)/2; d=b-a; d.z=0; n=Vector((-d.y,d.x,0)).normalized(); m=m+d.normalized()*cx
    if n.x*frm[0]+n.y*frm[1]<0: n=-n
    dist=(d.length+pad)/(2*10.125/lens)*fit*(1-push*ease(t/DUR))
    camset(tuple(m+n*dist+d.normalized()*sh+Vector((0,0,dz))),(m.x,m.y,m.z+tz),lens,8)
def fc(H,m):
    F=dict(calm=dict(mouth='smile',brow=0,brow_r=0,eyes=1.0),flat=dict(mouth='flat',brow=.01,brow_r=0,eyes=.9),bored=dict(mouth='flat',brow=.02,brow_r=-3,eyes=.78),happy=dict(mouth='grin',brow=.04,brow_r=0,eyes=1.05),
           shock=dict(mouth='O',brow=.07,brow_r=-6,eyes=1.3),worry=dict(mouth='o',brow=.05,brow_r=-12,eyes=1.15),sad=dict(mouth='frown',brow=.03,brow_r=-12,eyes=1.0),firm=dict(mouth='flat',brow=-.02,brow_r=8,eyes=.95),
           smug=dict(mouth='smile',brow=.03,brow_r=6,eyes=.82),dead=dict(mouth='flat',brow=.01,brow_r=0,eyes=.8),wow=dict(mouth='o',brow=.06,brow_r=0,eyes=1.25),laugh=dict(mouth='grin',brow=.05,brow_r=-4,eyes=.6),
           shout=dict(mouth='shout',brow=.05,brow_r=6,eyes=1.15),scream=dict(mouth='shout',brow=.07,brow_r=-10,eyes=1.3),cold=dict(mouth='frown',brow=.05,brow_r=-14,eyes=1.05),sick=dict(mouth='frown',brow=.04,brow_r=-16,eyes=.7))
    face(H,**F[m])
def call(H,s=1,k=1.0,dz=-.5):
    u=H['u']; arm_to(H,s,H['head'].matrix_world@Vector((s*.85*u,-.25*u,dz*u)),k,base=(0,0,0))
def shiver(H,t,k=1.0,hug=True):
    """hugging himself and shaking (the Karachi 'cold')"""
    if hug:
        for s in (1,-1): H['arm'][s].rotation_euler=(R(-62*k),R(-s*46*k),0)
    H['root'].rotation_euler[1]=R(1.6*k*math.sin(t*44+H['seed'])); H['head'].rotation_euler[2]+=R(1.5*k*math.sin(t*39))
def home_of(H,x,y,rz): H['home']=(x,y,rz); return H
def sitx(H,t,x,y,rz,seat=.58,lean=0.0): H['home']=(x,y,rz); sitp(H,t,x,y,rz,seat=seat,lean=lean)
def lie_bed(H,x,y,z,rz,t,ph=0.0,sleep=True):
    """lying on the back, head toward +y for rz=0, on a surface at height z"""
    C=H['C']; d=.21*C.get('h',1.0)*(1+(C.get('wide',1.0)-1)*.45)
    for q in (1,-1): H['leg'][q].rotation_euler=(R(-3*q),0,0); H['leg'][q].location[2]=2.0*H['u']
    H['root'].location=(x,y,z+d+.006*math.sin(t*1.6+ph)); H['root'].rotation_euler=(R(-90),0,R(rz))
    H['arm'][1].rotation_euler=(0,R(-8),0); H['arm'][-1].rotation_euler=(0,R(8),0); H['head'].rotation_euler=(0,0,0)
    if sleep: blink(H,t,force=1); face(H,mouth='o' if math.sin(t*1.6+ph)>0 else 'flat')
def quilt(x,y,z,w,l,col,col2='#F4F1EA',th=.22,rz=0):
    e=empty((x,y,z),rot=(0,0,R(rz))); m=M(col,.95,kind='fabric',sc=.4)
    obox((0,0,th),(w,l,th),m,th*.8,e); obox((0,l-.06,th+.02),(w+.01,.08,th),M(col2,.9,kind='fabric'),th*.5,e); return e
def nose_red(H):
    u=H['u']; oico((0,-.66*u,.5*u),.1*u,M('#E04A3A',.5),H['head'],sc=(1,.6,.8),sub=2)
def tshirt_look(C,top,pants='#3A4A6A'):
    c=dict(C); [c.pop(k,None) for k in ('jacket','scarf','gloves','waistcoat','dupatta','dupatta_trim')]; c['top']=top; c['trim']=shade(top,.8); return c
# ================================================================ THE LANE (day: hook / cart / uncle; night: coldest night; summer: kulfi again; CTA)
LANEPPL=[(-6.5,-1.2,90,0),(-3.2,1.6,-90,1),(3.8,-1.9,90,2),(9.5,1.9,-90,3),(-11,2.2,90,4),(12.5,-1.6,-90,5),(18,1.8,-90,6),(-16,-1.8,90,7)]
def lane_people(summer=False,n=8):
    P=[]
    for i,(x,y,rz,k) in enumerate(LANEPPL[:n]):
        C=street_k(k)
        if summer: C=tshirt_look(C,['#F2C14E','#F4F1EA','#E86A9A','#9AD08A','#8FB8D8','#E8742A','#F4F1EA','#C8372D'][i])
        H=mk(C,x,y,rz,'ln%d'%i)
        if not summer and i%3==0: monkey_cap(H,WINTER[(i*3)%len(WINTER)],name='lc%d'%i)
        if not summer and i%3==1: blanket_on(H,WINTER[(i*5)%len(WINTER)],'#F4F1EA')
        if not summer and i%3==2: muffler_big(H,WINTER[(i*7)%len(WINTER)])
        H['mark']=(x,y,rz); P.append(H)
    return P
def lane_walk(P,t,v=1.0,summer=False):
    for i,H in enumerate(P):
        x,y,rz=H['mark']; d=(t*v*(.8+.1*(i%3))); f=fwd(rz); H['root'].location=(x+f[0]*d,y+f[1]*d,.19 if abs(y)>3 else .008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=H['root'].location[2]-.008
        walk(H,d+H['seed'],step=.5,arm=8 if not summer else 24); blink(H,t)
        if not summer: shiver(H,t,.8); fc(H,'cold')
        else: fc(H,'happy')
def s_HOOK():
    LN=lane(); P=lane_people()
    def upd(t):
        lane_walk(P,t,.9); cam2(t,(-13.0,-1.4,2.0),(-11.4,-1.1,2.3),(6.0,.6,2.6),26)
    return dict(upd=upd)
SHOTS['HOOK']=s_HOOK
def s_TEMP():
    LN=lane(); P=lane_people(); m=mk(street_k(11),12.6,2.6,-20,'tman'); monkey_cap(m,'#2B58C9'); tb=LN['tb']['txt']
    def upd(t):
        lane_walk(P,t+3,.9); standp(m,t,12.6,2.6,-20); shiver(m,t,1.0); fc(m,'cold'); look_at(m,(14.2,3.4,5.0),.8)
        k=ease(t/.35); s_=1+.25*math.sin(min(1,t/.35)*pi)*(1-ease(t/.6)); tb.scale=(s_,s_,s_)
        camset(LV((11.0,-2.6,3.0),(12.9,-.6,4.4),k),LV((13.2,2.6,3.6),(14.2,3.45,4.9),k),L(26,40,k),8)
    return dict(upd=upd)
SHOTS['TEMP']=s_TEMP
def s_KULFI():
    LN=lane(cart_x=7.2); c=LN['cart']; a=mk(ANDA_K,7.2,3.55,0,'anda',z=.18)
    def upd(t):
        k=ease((t-ws(29))/.45); c['sign'].rotation_euler=(0,0,R(180*k)); standp(a,t,7.2,3.55,0); fc(a,'happy' if k>.5 else 'calm')
        c['eggs'].scale=(k,k,k) if k>.01 else (0,0,0); c['kb'].scale=(1-k,1-k,1-k) if k<.99 else (0,0,0)
        cam2(t,(7.2,-3.9,2.2),(7.2,-3.4,2.25),(7.2,2.0,2.4),28)
    return dict(upd=upd)
SHOTS['KULFI']=s_KULFI
def s_ANDA():
    LN=lane(cart_x=7.2); c=LN['cart']; a=mk(ANDA_K,7.2,3.55,0,'anda',z=.18); b=mk(street_k(21),5.2,1.0,-60,'cust1'); d=mk(street_k(22,True),9.3,1.0,55,'cust2')
    monkey_cap(b,'#E8742A'); c['kb'].scale=(0,0,0); steam((6.65,2.25,1.95),0,3,n=10,seed=4)
    def upd(t):
        c['sign'].rotation_euler=(0,0,R(180)); standp(a,t,7.2,3.55,0); fc(a,'shout'); speak(a,t,33,36,s=1,gesture=False); a['arm'][1].rotation_euler=(R(-150+14*math.sin(t*9)),0,R(10)); a['arm'][-1].rotation_euler=(R(-40),0,R(-10))
        for H,(x,y,rz) in ((b,(5.2,1.0,-60)),(d,(9.3,1.0,55))): standp(H,t,x,y,rz); shiver(H,t,1.0); fc(H,'cold'); look_at(H,(7.2,2.3,1.8),.7)
        cam2(t,(7.2,-3.7,2.3),(7.2,-3.2,2.3),(7.2,2.2,2.35),28)
    return dict(upd=upd)
SHOTS['ANDA']=s_ANDA
UNCLE_PATH=[(-12,1.3),(6,1.3)]
def s_UNCLE():
    LN=lane(); un=mk(UNCLE_K,-8,1.3,90,'uncle'); monkey_cap(un,'#C8372D'); w=mk(WALEED,0,3.6,0,'waleed',z=.18); P=lane_people(n=4)
    def upd(t):
        lane_walk(P,t+6,.9); x=-8+2.4*t; un['root'].location=(x,1.3,.008); un['root'].rotation_euler=(0,0,R(90)); run(un,x+8,arm=40); fc(un,'firm'); blink(un,t)
        standp(w,t,0,3.6,-20); fc(w,'wow'); look_at(w,headw(un),.9,maxyaw=80)
        cam2(t,(2.6,-3.9,1.8),(2.9,-3.8,1.85),(x+.5,1.3,2.0),24)
    return dict(upd=upd)
SHOTS['UNCLE']=s_UNCLE
def s_UNCLEQ():
    LN=lane(); un=mk(UNCLE_K,*UNP,'uncle'); monkey_cap(un,'#C8372D'); w=mk(WALEED,*WAP,'waleed',z=.18)
    def upd(t):
        standp(un,t,*UNP); jog_place(un,t); un['arm'][1].rotation_euler=(R(-40-20*math.sin(t*7)),0,0); un['arm'][-1].rotation_euler=(R(-40+20*math.sin(t*7)),0,0); fc(un,'firm')
        standp(w,t,*WAP); fc(w,'wow'); speak(w,t,140,141,gesture=False); look_at(w,headw(un),.9); pointw(w,1,un['arm'][1].matrix_world@Vector(hand_loc(un,1)),.7*ease(t/.3))
        c1(t,w,yaw=-30,dist=3.0,lens=36,tz=-.35)
    return dict(upd=upd)
SHOTS['UNCLEQ']=s_UNCLEQ
def s_SIBERIA():
    LN=lane(); un=mk(UNCLE_K,*UNP,'uncle'); monkey_cap(un,'#C8372D'); w=mk(WALEED,*WAP,'waleed',z=.18)
    def upd(t):
        standp(un,t,*UNP); jog_place(un,t); un['arm'][-1].rotation_euler=(R(-40+20*math.sin(t*7)),0,0); fc(un,'firm'); speak(un,t,142,148,s=1,gesture=False); un['arm'][1].rotation_euler=(R(-155),0,R(-20+8*math.sin(t*6)))
        standp(w,t,*WAP); fc(w,'dead'); look_at(w,headw(un),.9)
        c1(t,un,yaw=28,dist=3.0,lens=34,tz=-.3)
    return dict(upd=upd)
SHOTS['SIBERIA']=s_SIBERIA
def s_NIGHT():
    LN=lane(mood='kw_night',night=1.0,thermo_val='18°C')
    def upd(t):
        cam2(t,(-3.0,-3.9,1.9),(-1.6,-3.6,2.3),(0,6.0,3.6),24,tg1=(.5,6.0,4.4))
    return dict(upd=upd)
SHOTS['NIGHT']=s_NIGHT
def s_EIGHTEEN():
    LN=lane(mood='kw_night',night=1.0,thermo_val='18°C'); tb=LN['tb']['txt']
    def upd(t):
        k=ease(t/.25); SHAKE[0]=.02*(1-ease(t/.5)); s_=1+.12*math.sin(min(1,t/.3)*pi); tb.scale=(s_,s_,s_)
        camset(LV((12.6,-2.2,3.4),(13.2,-1.0,4.1),k),(14.2,3.45,5.0),L(30,36,k),8)
    return dict(upd=upd)
SHOTS['EIGHTEEN']=s_EIGHTEEN
def s_KULFIBACK():
    LN=lane(mood='kw_hot',cart_x=7.2,thermo_val='25°C'); c=LN['cart']; a=mk(tshirt_look(ANDA_K,'#F4F1EA'),7.2,3.55,0,'anda',z=.18)
    cu=[mk(tshirt_look(street_k(21+i),['#F2C14E','#9AD08A','#E86A9A'][i]),x,y,rz,'kc%d'%i) for i,(x,y,rz) in enumerate(((5.0,1.0,-60),(9.4,1.0,55),(10.6,-.4,30)))]
    ks=[in_hand(H,1,lambda e: (ocyl((0,0,.08),.035,.22,M('#F2D0A0',.5),e,rot=(0,0,0),seg=8),ocyl((0,0,-.06),.008,.14,M('#C9A27A',.6),e,rot=(0,0,0),seg=6))) for H in cu]
    def upd(t):
        k=ease((t-ws(373))/.45); c['sign'].rotation_euler=(0,0,R(180*(1-k))); c['eggs'].scale=(1-k,1-k,1-k) if k<.99 else (0,0,0); c['kb'].scale=(k,k,k) if k>.01 else (0,0,0)
        standp(a,t,7.2,3.55,0); fc(a,'happy')
        for i,H in enumerate(cu): x,y,rz=((5.0,1.0,-60),(9.4,1.0,55),(10.6,-.4,30))[i]; standp(H,t,x,y,rz); fc(H,'happy'); H['arm'][1].rotation_euler=(R(-95+10*math.sin(t*4+i)),0,R(12)); upright(ks[i],H,1)
        cam2(t,(7.2,-3.9,2.2),(7.2,-3.4,2.25),(7.2,2.0,2.4),28)
    return dict(upd=upd)
SHOTS['KULFIBACK']=s_KULFIBACK
def s_CTA():
    LN=lane(thermo_val='22°C'); w=mk(WALEED,.4,1.0,0,'waleed'); monkey_cap(w,'#8A1F2E'); monkey_cap(w,'#2B58C9',big=1.12,dz=.2,name='mcap2'); tiny_sweater(w)
    bg=[mk(street_k(90+i),x,y,rz,'bg%d'%i) for i,(x,y,rz) in enumerate(((-5.5,2.4,20),(6.5,-1.6,-30),(-9,-1.0,40)))]
    for i,H in enumerate(bg): monkey_cap(H,WINTER[i*3]); blanket_on(H,WINTER[i*3+1],'#F4F1EA') if i!=1 else None
    def upd(t):
        standp(w,t,.4,1.0,0); fc(w,'smug'); shiver(w,t,.6); look_at(w,(.4,-3,2.4),.6)
        for i,H in enumerate(bg): x,y,rz=((-5.5,2.4,20),(6.5,-1.6,-30),(-9,-1.0,40))[i]; standp(H,t,x,y,rz); shiver(H,t,.9); fc(H,'cold')
        c1(t,w,yaw=0,dist=4.4,lens=30,tz=-.6,push=.1)
    return dict(upd=upd)
SHOTS['CTA']=s_CTA
# ================================================================ WALEED'S DRAWING ROOM
ABP=(-1.4,1.2,15); AMP=(2.2,.5,-20); WLP=(.3,-.2,0); DAP=HM['ARM']
def fam(Waleed_gear=0,ammi_gear=True,hasnain=False,summer=False):
    """Abbu, Ammi, Waleed standing; Dadi in the armchair. Waleed_gear: 0 none, 1 tiny sweater, 2 sweater + cap, 3 sweater + two caps"""
    A=mk(ABBU_K if not summer else tshirt_look(ABBU_K,'#F4F1EA'),*ABP,'abbu'); Am=mk(AMMI_K if not summer else tshirt_look(AMMI_K,'#E86A9A'),*AMP,'ammi'); D=mk(DADI_K,DAP[0],DAP[1],DAP[2],'dadi'); W=mk(WALEED,*WLP,'waleed')
    if not summer: monkey_cap(A,'#3A4A6A')
    if Waleed_gear>=1 and not summer: tiny_sweater(W)
    if Waleed_gear>=2 and not summer: monkey_cap(W,'#8A1F2E')
    if Waleed_gear>=3 and not summer: monkey_cap(W,'#2B58C9',big=1.12,dz=.2,name='mcap2')
    D['home']=(DAP[0],DAP[1],DAP[2]); return A,Am,D,W
def fam_idle(A,Am,D,W,t,look=None,skip=''):
    if 'a' not in skip: standp(A,t,*ABP); fc(A,'firm')
    if 'm' not in skip: standp(Am,t,*AMP); fc(Am,'calm')
    if 'd' not in skip: sitp(D,t,seat=.58); fc(D,'calm')
    if 'w' not in skip: standp(W,t,*WLP); fc(W,'calm')
    if look is not None:
        for H,k in ((A,'a'),(Am,'m'),(D,'d'),(W,'w')):
            if k not in skip: look_at(H,look,.8,maxyaw=75)
def s_EMERG():
    HM4[0]=True; E=home(); HM4[0]=False; A,Am,D,W=fam()
    def upd(t):
        CUT=1.15
        sitx(A,t,-.57,3.6,0); sitx(Am,t,1.77,3.6,0); sitx(W,t,.6,3.6,0); sitp(D,t)
        k=ease((t-CUT-.05)/.25)
        for H in (A,Am,D,W): fc(H,'shock' if k>.5 else 'flat'); look_at(H,(.6,-4.45,1.95),.6,maxyaw=70)
        hands_head(W,k*.9); A['root'].rotation_euler[0]=R(-5*k); headtouch(Am,1,k,dx=.9,dy=-.3,dz=.35)
        if t<CUT: q=ease(t/CUT); camset((.6,L(-.2,-.6,q),2.05),(.6,-4.45,1.95),L(26,28,q),8)
        else: q=ease((t-CUT)/(DUR-CUT)); camset((.4,L(-4.2,-3.9,q),2.4),(.3,2.6,1.4),26,8)
    return dict(upd=upd)
SHOTS['EMERG']=s_EMERG
def s_QUETTA():
    E=home(); A,Am,D,W=fam()
    def upd(t):
        fam_idle(A,Am,D,W,t,look=headw(A),skip='a'); standp(A,t,-1.4,1.2,0); fc(A,'shout'); speak(A,t,37,46,s=1,base=-150)
        k=ease(t/.3); A['arm'][1].rotation_euler=(R(-160*k),0,R(10)); A['root'].rotation_euler[0]=R(-4*k)
        for H in (Am,W): fc(H,'wow')
        c1(t,A,yaw=8,dist=3.4,lens=32,tz=-.4,ref=0,dz=-.6)
    return dict(upd=upd)
SHOTS['QUETTA']=s_QUETTA
def s_TRUNK():
    E=home(); A,Am,D,W=fam(); T=E['trunk']
    def upd(t):
        fam_idle(A,Am,D,W,t,look=(3.1,1.2,.8),skip='m'); standp(Am,t,*AMT); fc(Am,'happy')
        k=ease((t-.25)/.6); T['lid'].rotation_euler=(R(-105*k),0,0)
        arm_to(Am,1,T['lid'].matrix_world@Vector((0,-1.1,.1)),1.0*(1-ease((t-1.0)/.3)),base=(0,0,0)); arm_to(Am,-1,T['lid'].matrix_world@Vector((-.4,-1.1,.1)),1.0*(1-ease((t-1.0)/.3)),base=(0,0,0))
        cam2(t,(.9,-2.9,2.5),(1.1,-2.5,2.4),(2.6,1.3,1.3),28)
    return dict(upd=upd)
SHOTS['TRUNK']=s_TRUNK
def s_SMELL():
    E=home(); A,Am,D,W=fam(); T=E['trunk']; T['lid'].rotation_euler=(R(-105),0,0); puff((3.1,1.1,1.1),0.05,size=.35,n=10,col=M('#E8E2D0',.9,alpha=.8),rise=.9,life=2.2)
    def upd(t):
        fam_idle(A,Am,D,W,t,look=(3.1,1.2,.8),skip='mwa'); standp(Am,t,*AMT); fc(Am,'happy'); Am['arm'][1].rotation_euler=(R(-60),0,R(10))
        standp(W,t,.6,-.4,20); fc(W,'sad'); headtouch(W,1,ease(t/.3),dx=.25,dy=-.7,dz=.45); W['root'].rotation_euler[0]=R(-6*ease(t/.3))
        standp(A,t,-1.0,.9,10); fc(A,'sad'); headtouch(A,-1,ease((t-.3)/.4),dx=.25,dy=-.7,dz=.45)
        cam2(t,(.6,-3.6,2.1),(.9,-3.2,2.1),(1.6,.6,1.6),26)
    return dict(upd=upd)
SHOTS['SMELL']=s_SMELL
def sweater_prop(H,s=1):
    def b(e): obox((0,-.1,-.25),(.32,.05,.28),M('#8A1F2E',.95,kind='fabric'),.05,e); obox((0,-.16,-.25),(.32,.01,.04),M('#F2C14E',.9),0,e)
    return in_hand(H,s,b)
def s_SWEATER():
    E=home(); E['trunk']['lid'].rotation_euler=(R(-105),0,0); A,Am,D,W=fam(); sw=empty((0,0,0)); rm=M('#8A1F2E',.95,kind='fabric',sc=.5)
    obox((0,0,0),(.46,.05,.42),rm,.06,sw); obox((0,-.055,-.3),(.46,.012,.05),M('#F2C14E',.9),0,sw); obox((0,-.055,-.12),(.46,.012,.03),M('#F2C14E',.9),0,sw); obox((0,-.06,.36),(.2,.012,.06),M('#F4E9C8',.9),0,sw)
    for q in (-1,1): obox((q*.62,0,.12),(.2,.05,.3),rm,.05,sw,rot=(0,R(q*-35),0))
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='mw'); standp(Am,t,*SWA); fc(Am,'firm'); speak(Am,t,62,65,s=-1,gesture=False); look_at(Am,headw(W),.8)
        k=ease(t/.35); u=Am['u']; sw.location=root_mat(Am)@Vector((0,-L(.6,1.35,k)*u,L(2.6,3.55,k)*u)); c_=CAM.location; sw.rotation_euler=(0,0,R(face_dir(c_.x-sw.location.x,c_.y-sw.location.y)))
        for q in (1,-1): arm_to(Am,q,sw.matrix_world@Vector((q*.4,0,.35)),k,base=(0,0,0))
        standp(W,t,*SWW); fc(W,'worry'); look_at(W,sw.matrix_world.translation,.8)
        cam2(t,(.1,-5.7,2.6),(.15,-5.3,2.55),(.15,-.15,1.85),28)
    return dict(upd=upd)
SHOTS['SWEATER']=s_SWEATER
def s_CLASS5():
    E=home(); E['trunk']['lid'].rotation_euler=(R(-105),0,0); A,Am,D,W=fam(Waleed_gear=1)
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='mw'); standp(Am,t,*SWA); fc(Am,'calm'); look_at(Am,headw(W),.8)
        standp(W,t,SWW[0],SWW[1],15); fc(W,'sad'); speak(W,t,66,72,gesture=False); what_pose(W,ease(t/.3),t,.5)
        c1(t,W,yaw=8,dist=3.4,lens=32,tz=-.55)
    return dict(upd=upd)
SHOTS['CLASS5']=s_CLASS5
def s_NAYA():
    E=home(); E['trunk']['lid'].rotation_euler=(R(-105),0,0); A,Am,D,W=fam(Waleed_gear=1)
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='mw'); standp(Am,t,*SWA); fc(Am,'firm'); speak(Am,t,73,77,gesture=False); crossed(Am,ease(t/.25)); look_at(Am,headw(W),.8); Am['head'].rotation_euler[1]=R(6*math.sin(t*6))
        standp(W,t,*SWW); fc(W,'dead'); look_at(W,headw(Am),.8)
        c1(t,Am,yaw=50,dist=2.9,lens=34,tz=-.35)
    return dict(upd=upd)
SHOTS['NAYA']=s_NAYA
def s_MONKEY():
    E=home(); A,Am,D,W=fam(Waleed_gear=1); cp=monkey_cap(W,'#8A1F2E')
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='mw'); standp(Am,t,*MKA); fc(Am,'happy'); standp(W,t,*MKW); fc(W,'dead')
        k=ease((t-.15)/.55); cp.location=(0,0,(2.4*(1-k))*W['u'])
        for s in (1,-1): arm_to(Am,s,headw(W)+Vector((0,0,.55+.9*(1-k))),.95*(1-ease((t-.85)/.3)),base=(0,0,0))
        c1(t,W,yaw=-6,dist=2.8,lens=36,tz=-.1)
    return dict(upd=upd)
SHOTS['MONKEY']=s_MONKEY
def s_SECOND():
    E=home(); A,Am,D,W=fam(Waleed_gear=2); cp=monkey_cap(W,'#2B58C9',big=1.12,dz=.2,name='mcap2')
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='mw'); standp(Am,t,*MKA); fc(Am,'happy'); standp(W,t,*MKW); fc(W,'dead')
        k=ease((t-.1)/.55); cp.location=(0,0,(.2+2.6*(1-k))*W['u'])
        for s in (1,-1): arm_to(Am,s,headw(W)+Vector((0,0,.75+.9*(1-k))),.95*(1-ease((t-1.0)/.3)),base=(0,0,0))
        c1(t,W,yaw=-6,dist=3.0,lens=36,tz=0.0,push=.12)
    return dict(upd=upd)
SHOTS['SECOND']=s_SECOND
def s_BASECAMP():
    HOME_K2[0]=True; E=home(); HOME_K2[0]=False; A,Am,D,W=fam(Waleed_gear=3); blanket_on(D,'#C8372D','#F2C14E'); blanket_on(A,'#2B58C9','#F2C14E')
    def upd(t):
        sitx(A,t,-.57,3.6,0); sitx(Am,t,1.77,3.6,0); sitx(W,t,.6,3.6,0); sitp(D,t)
        for H in (A,W,D): shiver(H,t,.7); fc(H,'cold')
        fc(Am,'calm')
        cam2(t,(.4,-5.4,2.7),(.4,-4.4,2.5),(.2,2.6,1.3),24)
    return dict(upd=upd)
SHOTS['BASECAMP']=s_BASECAMP
def s_CHAISOUP():
    E=home(); A,Am,D,W=fam(Waleed_gear=3); bowl=in_hand(A,1,lambda e: soup_bowl(e,1.4))
    CUPS=[]
    for i in range(9):
        e=empty((.6-.55+(i%3)*.55,2.2-.25+(i//3)*.25,.475)); chai_cup(e,1.5); CUPS.append(e); e.scale=(0,0,0)
    steam((.6,2.2,.75),0,3,n=12,seed=7)
    def upd(t):
        CUT=ws(110)-.05; fam_idle(A,Am,D,W,t,skip='amw'); W['root'].location.z=-40
        if t<CUT:
            Am['root'].location.z=-40; A['root'].location.z=-40; D['root'].location.z=-40
            for i,e in enumerate(CUPS): k=pop(t-.05-i*.2); e.scale=(k,k,k)
            cam2(t,(.6,.2,1.75),(.6,.45,1.65),(.6,2.2,.55),34)
        else:
            Am['root'].location.z=-40; sitx(A,t,-.57,3.6,0); fc(A,'happy')
            q=ease((t-CUT)/.4); arm_to(A,1,headw(A)+Vector((.1,-.38,-.5)),.95,base=(0,0,0)); upright(bowl,A,1); A['head'].rotation_euler[0]=R(10*q)
            c1(t,A,yaw=10,dist=2.4,lens=38,tz=-.35,ref=0)
    return dict(upd=upd)
SHOTS['CHAISOUP']=s_CHAISOUP
def s_VICKS():
    E=home(); A,Am,D,W=fam(Waleed_gear=3); vk=in_hand(D,1,lambda e: vicks(e,1.6))
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='dwa'); walk_path(D,[(-2.6,.2),(-1.85,.85)],t,0,1.1,step=.4,arm=10)
        if t>1.1: standp(D,t,-1.85,.85,115)
        fc(D,'happy'); standp(A,t,-.85,1.3,0); fc(A,'dead'); k=ease((t-1.15)/.35)
        arm_to(D,1,headw(A)+Vector((-.05,0,.34+.06*math.sin(t*14))),k,base=(0,0,0)); arm_to(D,-1,headw(A)+Vector((-.2,-.15,.3)),k*.8,base=(0,0,0))
        standp(W,t,1.2+1.3*ease((t-.4)/.8),-.3,-20); fc(W,'shock')
        cam2(t,(-1.0,-2.9,2.3),(-.9,-2.6,2.3),(-1.1,1.0,1.9),28)
    return dict(upd=upd)
SHOTS['VICKS']=s_VICKS
def s_HALDI():
    E=home(); A,Am,D,W=fam(Waleed_gear=3); gl=in_hand(D,1,lambda e: glass_milk(e,1.7))
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='d'); standp(D,t,-1.0,-.4,10); fc(D,'worry'); speak(D,t,122,131,s=-1,base=-80); D['arm'][1].rotation_euler=(R(-82),0,R(10)); upright(gl,D,1); D['arm'][-1].rotation_euler=(R(-110+14*math.sin(t*9)),0,R(-14))
        c1(t,D,yaw=12,dist=2.8,lens=34,tz=-.3)
    return dict(upd=upd)
SHOTS['HALDI']=s_HALDI
def s_PHONE():
    E=home(); A,Am,D,W=fam(Waleed_gear=3)
    pobj=empty((.6,2.1,.5)); obox((0,0,0),(.22,.4,.02),M('#16171C',.2,spec=.9),.03,pobj); obox((0,0,.022),(.2,.37,.002),M('#2EA84A',.3,emit=2.2),0,pobj)
    for body,sz,dy in (('HASNAIN',.085,.13),('calling...',.06,-.05)):
        o=text(body,(0,dy,.026),(0,-1,0),sz,M('#FFFFFF',.4,emit=2.4),ex=.002,parent=pobj); o.rotation_euler=(0,0,0); o['keep']=1
    for q in (-1,1): ocyl((q*.1,-.25,.027),.05,.004,M('#FF3A3A' if q<0 else '#FFFFFF',.4,emit=2),pobj,seg=14)
    def upd(t):
        sitx(A,t,-.57,3.6,0); sitx(Am,t,1.77,3.6,0); sitx(W,t,.6,3.6,0); sitp(D,t)
        for H in (A,Am,W,D): fc(H,'wow'); look_at(H,(.6,2.1,.5),.9,maxpitch=40)
        pobj.location=(.6+.015*math.sin(t*70),2.1,.5)
        cam2(t,(.6,.4,2.3),(.6,.8,2.1),(.6,2.3,.6),30)
    return dict(upd=upd)
SHOTS['PHONE']=s_PHONE
def s_CALL():
    E=home(); A,Am,D,W=fam(Waleed_gear=3); ph=phone_of(A,1)
    def upd(t):
        fam_idle(A,Am,D,W,t,look=headw(A),skip='a'); standp(A,t,-1.4,1.2,0); A['arm'][1].rotation_euler=(0,0,0); phone_up(A,1,ease(t/.2),h=3.85,fw=1.45,sx=.4); upright(ph,A,1,tilt=-70); fc(A,'shock'); speak(A,t,153,160,gesture=False); A['root'].rotation_euler[0]=R(-5)
        c1(t,A,yaw=-14,dist=2.6,lens=36,tz=-.3,ref=0)
    return dict(upd=upd)
SHOTS['CALL']=s_CALL
def s_HAYE():
    E=home(); A,Am,D,W=fam(Waleed_gear=3)
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='m'); standp(Am,t,1.6,.6,-30); fc(Am,'worry'); speak(Am,t,161,168,gesture=False); k=ease(t/.25); headtouch(Am,1,k,dx=.9,dy=-.3,dz=.35); arm_to(Am,-1,root_mat(Am)@Vector((-.2,-.45,3.6*Am['u'])),k,base=(0,0,0))
        Am['root'].rotation_euler[0]=R(-6*k); c1(t,Am,yaw=20,dist=2.6,lens=36,tz=-.25)
    return dict(upd=upd)
SHOTS['HAYE']=s_HAYE
def s_SIXHRS():
    E=home(); A,Am,D,W=fam(Waleed_gear=3)
    pile=in_hand(A,1,lambda e: [obox((-.42,-.45,-.1+k*.16),(.55,.38,.08),M(c,.95,kind='fabric'),.06,e) for k,c in enumerate(('#C8372D','#2B58C9','#F2C14E','#2E8A4A'))])
    th=in_hand(W,1,lambda e: thermos(e,2.0)); sc=empty((2.0,.9,0)); obox((0,0,.25),(.75,.5,.25),M('#2B58C9',.5),.05,sc); lid=empty((0,.5,.5),sc); obox((0,-.5,.03),(.75,.5,.03),M('#2B58C9',.5),.03,lid); lid.rotation_euler=(R(-100),0,0)
    for k,c in enumerate(('#C8372D','#F2C14E','#6A4C93')): obox((-.35+k*.35,0,.55+.05*k),(.2,.35,.12),M(c,.95,kind='fabric'),.06,sc)
    def upd(t):
        walk_path(A,[(-3.6,-.2),(1.0,-.5)],t,0,DUR,step=.5,arm=0); fc(A,'worry'); A['arm'][1].rotation_euler=(R(-80),0,R(-8)); A['arm'][-1].rotation_euler=(R(-80),0,R(8)); upright(pile,A,1)
        walk_path(W,[(3.4,-1.7),(-3.0,-1.4)],t,.2,DUR,step=.5,arm=10); fc(W,'worry'); W['arm'][1].rotation_euler=(R(-70),0,R(10)); upright(th,W,1)
        standp(Am,t,2.0,1.75,180); fc(Am,'firm'); jb=abs(math.sin(t*7)); arm_to(Am,1,(2.2,.9,.75+.25*jb),1,base=(0,0,0)); arm_to(Am,-1,(1.8,.9,.75+.25*jb),1,base=(0,0,0)); Am['root'].rotation_euler[0]=R(-18)
        sitp(D,t); fc(D,'worry'); look_at(D,headw(W),.7)
        cam2(t,(0,-6.0,3.4),(0,-5.4,3.2),(0,1.2,1.3),24)
    return dict(upd=upd)
SHOTS['SIXHRS']=s_SIXHRS
# ================================================================ APP (the weather app close-up, in Abbu's hand in the drawing room)
def s_APP():
    E=home(); A,Am,D,W=fam(); pe=empty((0,0,0)); phone_screen(pe,[('KARACHI',.034,'#FFFFFF',.16),('22°C',.09,'#FFFFFF',.03),('COLD WAVE',.036,'#FFE14A',-.09),('STAY INSIDE',.022,'#DDEBFF',-.16)],col='#2B6FD8',s=1.0,icon=None)
    for o in pe.children:
        if o.type=='FONT': o['keep']=1
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='a'); standp(A,t,-1.4,1.2,15); fc(A,'shock'); hold_phone(A,1,1.0)
        hpnt=A['arm'][1].matrix_world@Vector(hand_loc(A,1)); pe.location=hpnt+Vector((-.16,-.05,.2)); pe.rotation_euler=(R(-10),0,R(15))
        k=ease(t/1.6); f=Vector((math.sin(R(15)),-math.cos(R(15)),0)); c=pe.location+f*L(1.7,1.0,k)+Vector((0,0,.3-.1*k))
        camset(tuple(c),tuple(pe.location),L(34,40,k),8)
    return dict(upd=upd)
SHOTS['APP']=s_APP
# ================================================================ MURREE
def hasnain(x,y,rz,name='hasnain',jacket=False):
    C=dict(HASNAIN)
    if jacket: C.update(jacket='#3A4A6A')
    return mk(C,x,y,rz,name)
def name_tag(H,body,dz=1.05,size=.34,col='#FFFFFF'):
    e=empty((0,0,(4.75*H['u']+dz)),H['root']); obox((0,0,0),(len(body)*size*.34+.12,.03,size*.62),M('#16171C',.4,alpha=.85),.06,e)
    t=text(body,(0,-.04,0),(0,-1,0),size,M(col,.4,emit=1.5),ex=.005,parent=e); t['keep']=1; return e
def s_MURREE():
    MW=murree(); h=hasnain(0,0,0); tg=name_tag(h,'HASNAIN'); P=[]
    fr=mk(MURREE_F,-2.6,1.4,40,'mfriend')
    def upd(t):
        snow_fall(MW,t); standp(h,t,0,0,-10); fc(h,'happy'); h['arm'][1].rotation_euler=(R(-150+18*math.sin(t*6)),0,R(14)); look_at(h,(0,-6,2.6),.5)
        standp(fr,t,-2.6,1.4,40); fc(fr,'calm'); shiver(fr,t,.5)
        cam2(t,(1.2,-7.8,2.2),(.6,-6.2,2.5),(0,0,2.3),28)
    return dict(upd=upd)
SHOTS['MURREE']=s_MURREE
def s_MURREEBACK():
    MW=murree(); h=hasnain(.4,-.2,0); P=[]
    kids=[mk(street_k(60+i),x,y,rz,'mk%d'%i) for i,(x,y,rz) in enumerate(((-3.2,1.6,60),(3.6,2.4,-70)))]
    for k_ in kids: monkey_cap(k_,WINTER[kids.index(k_)*4])
    def upd(t):
        snow_fall(MW,t); standp(h,t,.4,-.2,-15+10*math.sin(t*.8)); fc(h,'happy'); arms_up(h,.55+.1*math.sin(t*3)) if 'arms_up' in globals() else None
        h['root'].location[2]+=.08*abs(math.sin(t*3.2))
        for i,k_ in enumerate(kids): x,y,rz=((-3.2,1.6,60),(3.6,2.4,-70))[i]; standp(k_,t,x,y,rz); fc(k_,'cold'); shiver(k_,t,.7)
        cam2(t,(-1.4,-7.6,2.0),(-.4,-6.2,2.3),(.4,0,2.2),28)
    return dict(upd=upd)
SHOTS['MURREEBACK']=s_MURREEBACK
def s_BUZZ():
    MW=murree(); h=hasnain(.4,-.2,0); pe=empty((0,0,0)); phone_screen(pe,[('KARACHI',.034,'#FFFFFF',.16),('22°C',.09,'#FFFFFF',.03),('COLD WAVE',.036,'#FFE14A',-.09),('AGAIN',.034,'#FF8A7A',-.16)],col='#2B6FD8',s=1.0,icon=None)
    for o in pe.children:
        if o.type=='FONT': o['keep']=1
    def upd(t):
        snow_fall(MW,t); standp(h,t,.4,-.2,0); hold_phone(h,1,1.0); hpnt=h['arm'][1].matrix_world@Vector(hand_loc(h,1)); pe.location=hpnt+Vector((-.16,-.05,.2)); pe.rotation_euler=(R(-14),0,0)
        pe.location.x+=.012*math.sin(t*70)*(t<1.4); k=ease((t-ws(403))/.3); fc(h,'shock' if k>.5 else 'happy'); look_at(h,tuple(pe.location),.9,maxpitch=40)
        c0=pe.location+Vector((0,-1.9,.6)); c1_=pe.location+Vector((0,-1.15,.25))
        camset(tuple(LV(c0,c1_,ease(t/2.2))),tuple(LV(headw(h)-Vector((0,0,.2)),pe.location,ease(t/2.2))),L(32,40,ease(t/2.2)),8)
    return dict(upd=upd)
SHOTS['BUZZ']=s_BUZZ
def s_NAHI():
    MW=murree(); h=hasnain(.4,-.2,0)
    def upd(t):
        snow_fall(MW,t); standp(h,t,.4,-.2,0); fc(h,'scream'); talk(h,t,W_[406]['s'],W_[406]['e']+.3,shapes=('O','O','o','O'),rest='O'); hands_head(h,ease(t/.15)); h['root'].rotation_euler[0]=R(-8)
        SHAKE[0]=.03*(1-ease(t/1.0)); k=ease_out(t/.35); camset(LV((.4,-9.5,2.2),(.4,-3.1,2.45),k),(.4,-.2,2.35),L(24,34,k),8)
    return dict(upd=upd)
SHOTS['NAHI']=s_NAHI
def s_MUFFLER():
    MW=murree(); h=hasnain(.6,0,-20,jacket=True); muffler_big(h,'#C8372D'); monkey_cap(h,'#2B58C9'); fr=mk(MURREE_F,-1.8,.6,60,'mfriend')
    def upd(t):
        snow_fall(MW,t); standp(fr,t,-1.8,.6,60); fc(fr,'happy'); speak(fr,t,418,418,s=1)
        kk=ease((t-ws(418))/.3); standp(h,t,.6,0,-60); fc(h,'cold'); shiver(h,t,.4+.8*kk)
        cam2(t,(-.4,-6.6,2.3),(-.5,-5.8,2.35),(-.5,.3,2.2),28)
    return dict(upd=upd)
SHOTS['MUFFLER']=s_MUFFLER
# ================================================================ AIRPORT ARRIVALS
APF=dict(A=(-1.9,.4,180),M=(-.6,.4,180),D=(.7,.4,180),W=(2.0,.4,180))
def airfam(gear=True):
    A=mk(ABBU_K,*APF['A'],'abbu'); Am=mk(AMMI_K,*APF['M'],'ammi'); D=mk(DADI_K,*APF['D'],'dadi'); W=mk(WALEED,*APF['W'],'waleed')
    if gear:
        monkey_cap(A,'#3A4A6A'); tiny_sweater(W); monkey_cap(W,'#8A1F2E'); monkey_cap(W,'#2B58C9',big=1.12,dz=.2,name='mcap2')
    return A,Am,D,W
CROWD=[(-4.6,.7,175),(-6.2,.4,185),(4.4,.6,190),(5.9,.9,170),(-7.8,.8,165),(7.5,.5,195)]
def s_AIRPORT():
    AP_=airport(); A,Am,D,W=airfam(); th=in_hand(A,1,lambda e: thermos(e,1.8)); hb=in_hand(W,1,lambda e: hotbottle(e,1.8)); bl=in_hand(Am,1,lambda e: obox((0,-.15,-.25),(.45,.3,.3),M('#C8372D',.95,kind='fabric'),.14,e))
    sg=welcome_sign(D,1); cr=[mk(street_k(80+i),x,y,rz,'cr%d'%i) for i,(x,y,rz) in enumerate(CROWD)]
    def upd(t):
        for H,k in ((A,'A'),(Am,'M'),(D,'D'),(W,'W')): standp(H,t,*APF[k]); fc(H,'firm' if H is not D else 'happy')
        A['arm'][1].rotation_euler=(R(-75),0,R(8)); upright(th,A,1); W['arm'][1].rotation_euler=(R(-75),0,R(8)); upright(hb,W,1); Am['arm'][1].rotation_euler=(R(-60),0,R(6)); upright(bl,Am,1)
        D['arm'][1].rotation_euler=(R(-125),0,R(-14)); D['arm'][-1].rotation_euler=(R(-125),0,R(14)); upright(sg,D,1)
        for i,H in enumerate(cr): standp(H,t,*CROWD[i]); fc(H,'flat')
        cam2(t,(.5,5.6,3.3),(.4,5.0,3.1),(.2,.2,2.1),22)
    return dict(upd=upd)
SHOTS['AIRPORT']=s_AIRPORT
HPATH=[(0,8.5),(0,4.2),(.2,2.6)]
def s_WALKOUT():
    AP_=airport(); A,Am,D,W=airfam(); h=hasnain(0,8.5,0); ic=in_hand(h,1,lambda e: icecream(e,1.9)); tg=name_tag(h,'HASNAIN'); cr=[mk(street_k(80+i),x,y,rz,'cr%d'%i) for i,(x,y,rz) in enumerate(CROWD)]
    def upd(t):
        k=ease((t-.1)/.6); AP_['doors'][-1].location.x=-.9-1.7*k; AP_['doors'][1].location.x=.9+1.7*k
        walk_path(h,[(0,8.5),(0,3.0)],t,.35,DUR-.2,step=.5,arm=16); fc(h,'happy'); h['arm'][1].rotation_euler=(R(-78),0,R(10)); upright(ic,h,1)
        for H,kk in ((A,'A'),(Am,'M'),(D,'D'),(W,'W')): standp(H,t,*APF[kk]); fc(H,'wow')
        for i,H in enumerate(cr): standp(H,t,*CROWD[i])
        TC=ws(205)-.12
        if t<TC: camset((-.4,-3.4,3.7),(0,6.0,2.9),30,8)
        else: q=ease((t-TC)/(DUR-TC)); hx,hy=h['root'].location.x,h['root'].location.y; camset((hx+.45,hy-L(2.1,1.8,q),1.0),(hx,hy,.45),30,8)
    return dict(upd=upd)
SHOTS['WALKOUT']=s_WALKOUT
def s_ICECREAM():
    AP_=airport(); AP_['doors'][-1].location.x=-2.6; AP_['doors'][1].location.x=2.6; h=hasnain(.1,2.7,0); ic=in_hand(h,1,lambda e: icecream(e,1.9))
    def upd(t):
        standp(h,t,.1,2.7,0); fc(h,'happy'); k=.5+.5*math.sin(t*5); arm_to(h,1,headw(h)+Vector((.12,-.32,-.42+.12*k)),1,base=(0,0,0)); upright(ic,h,1)
        c1(t,h,yaw=10,dist=2.4,lens=38,tz=-.35)
    return dict(upd=upd)
SHOTS['ICECREAM']=s_ICECREAM
def s_DADISHOCK():
    AP_=airport(); A,Am,D,W=airfam()
    def upd(t):
        for H,k in ((A,'A'),(Am,'M'),(W,'W')): standp(H,t,*APF[k]); fc(H,'shock'); look_at(H,(.1,2.7,2.2),.8)
        standp(D,t,*APF['D']); fc(D,'shock'); speak(D,t,210,214,s=1,base=-120); D['root'].rotation_euler[0]=R(6*ease(t/.3)); look_at(D,(.1,2.7,2.2),.8)
        c1(t,D,yaw=-20,dist=2.2,lens=34,tz=-.35)
    return dict(upd=upd)
SHOTS['DADISHOCK']=s_DADISHOCK
def s_GARMI():
    AP_=airport(); A,Am,D,W=airfam(); h=hasnain(.1,2.7,0); ic=in_hand(h,-1,lambda e: icecream(e,1.9)); blk=blanket_on(h,'#C8372D','#F2C14E')
    def upd(t):
        for H in (A,D,W): H['root'].location.z=-40
        standp(Am,t,-1.0,1.05,150); fc(Am,'worry'); kb=ease((t-.25)/.35); arm_to(Am,1,headw(h)+Vector((-.3,0,.3)),kb*(1-ease((t-.9)/.3)),base=(0,0,0))
        blk.scale=(kb,kb,kb) if kb>.01 else (0,0,0); blk.location=(0,0,(1-kb)*1.4)
        standp(h,t,.1,2.7,0); fc(h,'laugh'); speak(h,t,215,223,s=1,gesture=False); h['arm'][1].rotation_euler=(R(-120),R(20*math.sin(t*14)),R(30)); h['arm'][-1].rotation_euler=(R(-78),0,R(-10)); upright(ic,h,-1)
        c1(t,h,yaw=0,dist=3.0,lens=34,tz=-.4,dz=.3)
    return dict(upd=upd)
SHOTS['GARMI']=s_GARMI
# ================================================================ THE VAN (night drive). camera at the dashboard looking back
def vfam(V):
    z=VN['SEATZ']; A=mk(ABBU_K,VN['DRV'][0],VN['DRV'][1],180,'abbu'); D=mk(DADI_K,VN['PAS'][0],VN['PAS'][1],180,'dadi'); W=mk(WALEED,VN['M_R'][0],VN['M_R'][1],180,'waleed'); h=hasnain(VN['M_L'][0],VN['M_L'][1],180); Am=mk(AMMI_K,VN['B_R'][0]-.95,VN['B_R'][1],180,'ammi')
    monkey_cap(A,'#3A4A6A'); tiny_sweater(W); monkey_cap(W,'#8A1F2E'); monkey_cap(W,'#2B58C9',big=1.12,dz=.2,name='mcap2')
    for H,(x,y) in ((A,VN['DRV']),(D,VN['PAS']),(W,VN['M_R']),(h,VN['M_L']),(Am,(0,VN['B_R'][1]))): H['home']=(x,y,180)
    return A,D,W,h,Am
def vsit(Hs,t):
    for H in Hs: sitp(H,t,seat=.62); H['root'].location[2]+=.012*math.sin(t*9+H['seed'])
def s_CARHEAT():
    V=van(); A,D,W,h,Am=vfam(V); puff((0,2.3,1.9),ws(231)+.1,size=.35,n=10,col=M('#FFB070',.6,emit=1.2,alpha=.5),rise=.2,life=1.2,drift=(0,-2.0,0))
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t); k=ease((t-ws(231))/.3)
        for o in V['vents']: o.scale=(k,k,k) if k>.01 else (0,0,0)
        V['hot'].location=(0,2.75,1.6); V['hot'].data.energy=160*k
        arm_to(A,-1,(.2,2.52,1.36),ease((t-.2)/.5)*(1-ease((t-ws(232)-.3)/.4)),base=(0,0,0)); fc(A,'firm'); look_at(A,(.2,2.6,1.35),.5)
        for H in (D,W,Am): fc(H,'happy' if k>.5 else 'cold')
        fc(h,'worry' if k>.5 else 'calm')
        q=ease(t/DUR); camset((0,2.95,2.75),(0,-.9,L(1.75,1.6,q)),L(20,22,q),8)
    return dict(upd=upd)
SHOTS['CARHEAT']=s_CARHEAT
def s_WINDOWDN():
    V=van(); A,D,W,h,Am=vfam(V); g=V['glass'][(-1,'m')]; vcheat(V); V['hot'].data.energy=0
    for o in V['vents']: o.scale=(1,1,1)
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t); A['root'].location.z=-40; D['root'].location.z=-40; k=ease((t-.25)/1.0); g.location.z=1.75-1.2*k
        fc(h,'happy'); h['arm'][1].rotation_euler=(R(-50),0,R(-40)); look_at(h,(-3,-.2,2.0),.5*k,maxyaw=80)
        for H in (W,Am): fc(H,'cold')
        c1(t,h,yaw=-24,dist=2.7,lens=30,tz=-.3)
    return dict(upd=upd)
SHOTS['WINDOWDN']=s_WINDOWDN
def s_BANDKARO():
    V=van(); A,D,W,h,Am=vfam(V); V['glass'][(-1,'m')].location.z=.55; V['hot'].data.energy=0
    for o in V['vents']: o.scale=(1,1,1)
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t); SHAKE[0]=.02
        for H in (A,D,W,Am): fc(H,'shout'); look_at(H,headw(h),.9,maxyaw=85); talk(H,t,W_[238]['s'],W_[240]['e'],rate=9)
        fc(h,'shock')
        camset((0,2.95,2.75),(0,-.9,1.75),20,8)
    return dict(upd=upd)
SHOTS['BANDKARO']=s_BANDKARO
def s_ATHAARA():
    V=van(); A,D,W,h,Am=vfam(V); V['glass'][(-1,'m')].location.z=.55; vcheat(V); V['hot'].data.energy=0
    for o in V['vents']: o.scale=(1,1,1)
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t); A['root'].location.z=-40; D['root'].location.z=-40; fc(W,'worry'); speak(W,t,241,248,s=1,base=-95); look_at(W,headw(h),.9,maxyaw=85); fc(h,'calm'); look_at(h,headw(W),.7,maxyaw=85)
        c1(t,W,yaw=24,dist=2.7,lens=30,tz=-.3)
    return dict(upd=upd)
SHOTS['ATHAARA']=s_ATHAARA
def s_PANKHA():
    V=van(); A,D,W,h,Am=vfam(V); V['glass'][(-1,'m')].location.z=.55; vcheat(V); V['hot'].data.energy=0
    for o in V['vents']: o.scale=(1,1,1)
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t); A['root'].location.z=-40; D['root'].location.z=-40; fc(h,'laugh'); speak(h,t,249,258,s=-1,base=-100); h['root'].rotation_euler[1]=R(3*math.sin(t*8)*ease((t-.2)/.3)); look_at(h,headw(W),.7,maxyaw=85)
        fc(W,'dead'); look_at(W,headw(h),.9,maxyaw=85)
        c1(t,h,yaw=-24,dist=2.7,lens=30,tz=-.3)
    return dict(upd=upd)
SHOTS['PANKHA']=s_PANKHA
def s_INSULT():
    V=van(); A,D,W,h,Am=vfam(V); V['glass'][(-1,'m')].location.z=.55; V['hot'].data.energy=0
    for o in V['vents']: o.scale=(1,1,1)
    def upd(t):
        van_lights(V,t); vsit((A,D,W,h,Am),t)
        for i,H in enumerate((D,W,Am,A)):
            k=ease((t-.3-.45*i)/.6); look_at(H,headw(h),k*.95,maxyaw=88); fc(H,'firm' if k>.5 else 'flat')
        fc(h,'calm'); look_at(h,(0,2.75,2.2),.5)
        camset((0,2.95,2.75),(-.1,-.9,1.75),L(20,23,ease(t/DUR)),8)
    return dict(upd=upd)
SHOTS['INSULT']=s_INSULT
# ================================================================ THE BEDROOM (one room, four blankets each)
def bfam(morning=False,hjacket=False):
    A=mk(ABBU_K,0,0,0,'abbu'); Am=mk(AMMI_K,0,0,0,'ammi'); D=mk(DADI_K,0,0,0,'dadi'); W=mk(WALEED,0,0,0,'waleed'); h=hasnain(0,0,0,jacket=hjacket)
    monkey_cap(A,'#3A4A6A'); monkey_cap(W,'#8A1F2E')
    return A,Am,D,W,h
def blay(A,Am,D,W,h,t,hasnain_sleep=True,others_sleep=True):
    bx,by=BD['BED']; lie_bed(A,bx+.85,by-.45,.82,180,t,0,others_sleep); lie_bed(Am,bx-.85,by-.45,.82,180,t,1.3,others_sleep)
    dx,dy=BD['DADI']; lie_bed(D,dx,dy-.3,.78,180,t,2.1,others_sleep)
    mx,my=BD['MW']; lie_bed(W,mx,my-.2,.2,180,t,.7,others_sleep); hx,hy=BD['MH']; lie_bed(h,hx,hy-.2,.2,180,t,1.9,hasnain_sleep)
def quilts(morning=False,hasnain_pile=False):
    bx,by=BD['BED']; Q=[]
    for k,col in enumerate(('#C8372D','#2B58C9','#F2C14E','#2E8A4A')): Q.append(quilt(bx,by-.6,.82+k*.13,1.95,1.2,col,th=.08))
    dx,dy=BD['DADI']
    for k,col in enumerate(('#6A4C93','#E8742A','#16909E','#C8372D')): Q.append(quilt(dx,dy-.5,.78+k*.13,.9,1.25,col,th=.08))
    mx,my=BD['MW']
    for k,col in enumerate(('#2E8A4A','#C8372D','#F2C14E','#6A4C93')): Q.append(quilt(mx,my-.4,.2+k*.13,1.05,1.45,col,th=.08))
    hx,hy=BD['MH']
    if hasnain_pile:
        for k,col in enumerate(('#2B58C9','#C8372D','#F2C14E','#2E8A4A','#E8742A','#6A4C93','#16909E','#F4F1EA')): Q.append(quilt(hx+.04*math.sin(k),hy-.35,.2+k*.12,1.1,1.5,col,th=.08,rz=4*math.sin(k*2)))
    else: Q.append(quilt(hx,hy-1.0,.22,1.0,.6,'#2B58C9',th=.06))
    return Q
def s_ONEROOM():
    Bd=bedroom(); Hs=night_room(Bd)
    def upd(t):
        lay_all(Hs,t)
        for c in Bd['curt']: c.rotation_euler=(R(6*math.sin(t*2.3)),0,0)
        q=ease(t/DUR); camset(LV((-3.4,-1.1,4.1),(3.0,-1.1,4.1),q),LV((-3.1,2.1,.4),(3.3,2.9,.6),q),22,8)
    return dict(upd=upd)
SHOTS['ONEROOM']=s_ONEROOM
def s_TWOAM():
    Bd=bedroom(); Hs=night_room(Bd); hh,mm=Bd['clock']; hh.rotation_euler=(0,R(60),0)
    def upd(t):
        lay_all(Hs,t); k=ease((t-ws(297))/.4)
        f=1.0 if t<ws(297) else (0 if k>.95 else (1-k)*(1 if (t*17)%1<.5 else .2)); heater_set(Bd['heater'],f)
        tt=ease((t-.55)/.45)
        camset(LV((3.4,2.6,3.3),(2.6,-.6,1.7),tt),LV((3.4,4.55,3.35),(5.0,-.2,.75),tt),L(40,30,tt),8)
    return dict(upd=upd)
SHOTS['TWOAM']=s_TWOAM
def s_GASGAYI():
    Bd=bedroom(); Hs=night_room(Bd); heater_set(Bd['heater'],0)
    def upd(t):
        lay_all(Hs,t,skip='W'); W=Hs['W']; lay(W,'W',t,sleep=False); fc(W,'worry'); speak(W,t,299,301,gesture=False); look_at(W,(5.0,-.2,.7),.6,maxyaw=70)
        hw=headw(W); camset((hw.x+.3,hw.y-1.4,hw.z+1.5),(hw.x,hw.y-.05,hw.z),34,8)
    return dict(upd=upd)
SHOTS['GASGAYI']=s_GASGAYI
def s_NOGAS():
    Bd=bedroom(); Hs=night_room(Bd); heater_set(Bd['heater'],0)
    def upd(t):
        lay_all(Hs,t)
        for i,c in enumerate(Bd['curt']): c.rotation_euler=(R(14*math.sin(t*3.1+i)),0,R(10*math.sin(t*2.2+i)))
        k=ease((t-ws(307))/1.6); camset(LV((3.6,-2.6,3.3),(-2.0,-2.4,2.9),k),LV((4.9,-.2,.8),(-3.9,.9,.5),k),26,8)
    return dict(upd=upd)
SHOTS['NOGAS']=s_NOGAS
def s_MORNING():
    Bd=bedroom(morning=True,heater_on=False); Hs=morning_room(Bd)
    def upd(t):
        for k in 'AMDW':
            H=Hs[k]; sit_bed(H,k,t); fc(H,'happy'); arms_up(H,ease((t-.2-.15*'AMDW'.index(k))/.5)*(1-ease((t-1.8)/.4)),t)
        Hs['H']['root'].location.z=-40
        cam2(t,(1.6,-4.4,3.6),(1.6,-3.9,3.4),(1.8,2.6,1.3),24)
    return dict(upd=upd)
SHOTS['MORNING']=s_MORNING
def s_DIDNOT():
    Bd=bedroom(morning=True,heater_on=False); Hs=morning_room(Bd)
    def upd(t):
        for k in 'AMDW': sit_bed(Hs[k],k,t); fc(Hs[k],'happy')
        hpile(Hs,t)
        k=ease(t/1.4); camset(LV((-3.2,-2.4,2.8),(-3.4,-1.5,2.25),k),(-3.6,1.3,1.6),L(30,36,k),8)
    return dict(upd=upd)
SHOTS['DIDNOT']=s_DIDNOT
def s_ACHOO():
    Bd=bedroom(morning=True,heater_on=False); Hs=morning_room(Bd); h=Hs['H']
    def upd(t):
        for k in 'AMDW': sit_bed(Hs[k],k,t); fc(Hs[k],'shock' if .4<t<1.6 else 'calm'); Hs[k]['root'].location.z=-40 if k in 'AMD' else Hs[k]['root'].location.z
        Hs['W']['root'].location.z=-40
        sn=ease(t/.3)*(1-ease((t-.38)/.12)); sit_bed(h,'H',t,lean=-10*sn+14*ease((t-.38)/.1)*(1-ease((t-.7)/.3)))
        fc(h,'shock' if t<.38 else 'sick'); shiver(h,t,.6,hug=False)
        if t>.75: speak(h,t,327,341,gesture=False)
        SHAKE[0]=.03 if .36<t<.6 else 0
        c1(t,h,yaw=0,dist=2.6,lens=34,tz=-.25,ref=0,dz=.25)
    puff((-3.6,.6,2.0),.4,size=.28,n=9,col=M('#F4F8FC',.8,alpha=.85),rise=.2,life=.9,drift=(0,-1.0,0))
    return dict(upd=upd)
SHOTS['ACHOO']=s_ACHOO
# morning, the family stands around Hasnain's mattress
MFP=dict(D=(-2.0,-1.4,-150),W=(-4.6,-1.6,150),A=(-1.6,.6,-120),M=(-2.6,-1.9,170))
def stand_round(Hs,t,keys):
    for H,k in zip(Hs,keys): x,y,rz=MFP[k]; standp(H,t,x,y,rz)
def s_NIMONIA():
    Bd=bedroom(morning=True,heater_on=False); Hs=morning_room(Bd)
    def upd(t):
        hpile(Hs,t)
        for k in 'AMW': Hs[k]['root'].location.z=-40
        D=Hs['D']; standp(D,t,-1.9,-1.1,-20); fc(D,'smug'); speak(D,t,342,346,s=1,base=-120); pointw(D,1,headw(Hs['H']),.9); look_at(D,(-1.4,-4.2,2.2),.5)
        cam2(t,(-1.3,-4.3,2.4),(-1.4,-4.0,2.4),(-2.6,.2,1.6),28)
    return dict(upd=upd)
SHOTS['NIMONIA']=s_NIMONIA
def s_HALKA():
    Bd=bedroom(morning=True,heater_on=False); Hs=morning_room(Bd); W=Hs['W']; cp=chai(W,1)
    def upd(t):
        hpile(Hs,t)
        for k in 'AMD': Hs[k]['root'].location.z=-40
        standp(W,t,-1.9,-.9,-130); fc(W,'smug'); speak(W,t,347,354,gesture=False); W['arm'][1].rotation_euler=(R(-82),0,R(6)); upright(cp,W,1); look_at(W,headw(Hs['H']),.6)
        c1(t,W,yaw=26,dist=2.8,lens=34,tz=-.35)
    return dict(upd=upd)
SHOTS['HALKA']=s_HALKA
def s_JACKET():
    E=home(heater=False); A,Am,D,W=fam(Waleed_gear=3); h0=hasnain(-.2,-1.0,0,name='hasnain0'); nose_red(h0); jh=in_hand(h0,1,lambda e: jacket_held(e,1.6))
    h1=hasnain(-.2,-1.0,0,jacket=True,name='hasnain1'); nose_red(h1); muffler_big(h1,'#2E8A4A'); TS=1.3
    sparkles((-.2,-1.2,2.0),1.2,TS-.05,TS+.6,n=26,size=.05)
    def upd(t):
        fam_idle(A,Am,D,W,t,skip='w'); W['root'].location.z=-40
        for H in (A,Am,D): fc(H,'flat'); look_at(H,headw(h0),.6)
        if t<TS:
            standp(h0,t,-.2,-1.0,0); fc(h0,'sick'); h0['arm'][1].rotation_euler=(R(-70),0,R(20)); upright(jh,h0,1); h1['root'].location.z=-40
        else:
            standp(h1,t,-.2,-1.0,0); fc(h1,'happy' if t<TS+.9 else 'sick'); shiver(h1,t,.4); h0['root'].location.z=-40
        c1(t,h0 if t<TS else h1,yaw=0,dist=3.6,lens=32,tz=-.55)
    return dict(upd=upd)
SHOTS['JACKET']=s_JACKET
def s_GARMIAA():
    E=home(heater=False); A,Am,D,W=fam(Waleed_gear=3); pe=empty((0,0,0)); phone_screen(pe,[('KARACHI',.034,'#FFFFFF',.16),('25°C',.09,'#FFFFFF',.03),('SUNNY',.045,'#FFFFFF',-.1)],col='#F2A23A',s=1.0,icon=None)
    for o in pe.children:
        if o.type=='FONT': o['keep']=1
    caps=[c for c in bpy.data.objects if c.name.startswith('mcap') and c.parent==W['head']]
    def upd(t):
        fam_idle(A,Am,D,W,t,look=headw(A),skip='aw'); standp(A,t,-1.4,1.2,10); fc(A,'happy'); speak(A,t,364,368,s=-1,base=-150); hold_phone(A,1,1.0)
        hpnt=A['arm'][1].matrix_world@Vector(hand_loc(A,1)); pe.location=hpnt+Vector((-.16,-.05,.2)); pe.rotation_euler=(R(-10),0,R(10))
        standp(W,t,.25,.25,-15); k=ease((t-ws(366))/.5); fc(W,'happy' if k>.3 else 'cold')
        for i,c in enumerate(caps): c.location=(0,0,(.2*i+4.0*k*(1+.4*i))*W['u']); s_=max(0,1-k*1.3); c.scale=(s_,s_,s_)
        fc(Am,'happy')
        cam2(t,(-.8,-2.8,2.4),(-.8,-2.5,2.4),(-.75,.9,2.0),24)
    return dict(upd=upd)
SHOTS['GARMIAA']=s_GARMIAA
def s_TWODAYS():
    HOME_AC[0]=1.0; E=home(heater=False); HOME_AC[0]=0.0; A,Am,D,W=fam(summer=True); h=hasnain(-.4,-.6,0,jacket=True); nose_red(h); muffler_big(h,'#2E8A4A'); blk=blanket_on(h,'#E8742A','#F4F1EA')
    ks=[in_hand(H,1,lambda e: (ocyl((0,0,.08),.035,.22,M('#F2D0A0',.5),e,rot=(0,0,0),seg=8),ocyl((0,0,-.06),.008,.14,M('#C9A27A',.6),e,rot=(0,0,0),seg=6))) for H in (A,Am,W)]
    def upd(t):
        sitx(A,t,-.57,3.6,0); sitx(Am,t,1.77,3.6,0); sitx(W,t,.6,3.6,0); sitp(D,t); fc(D,'happy')
        for H,c in zip((A,Am,W),ks): fc(H,'happy'); H['arm'][1].rotation_euler=(R(-95+10*math.sin(t*4+H['seed'])),0,R(12)); upright(c,H,1)
        standp(h,t,-.4,-.6,0); fc(h,'sick'); shiver(h,t,1.0)
        cam2(t,(.6,-6.2,2.5),(.5,-5.4,2.4),(.4,1.6,1.6),24)
    return dict(upd=upd)
SHOTS['TWODAYS']=s_TWODAYS

# ---- helpers for the revised shots
def jog_place(H,t):
    H['root'].location[2]+=.06*abs(math.sin(t*7))
    for q in (1,-1): H['leg'][q].rotation_euler=(R(28*math.sin(t*7+q*pi)),0,0)
UNP=(1.0,1.1,-150); WAP=(-.3,3.4,30)
# ---------------- drawing room
EMP=dict(A=(-2.0,1.3,-164),M=(-.7,1.0,-150),W=(-1.3,.0,-164))
AMT=(1.85,1.4,73)
SWA=(1.0,.15,-62); SWW=(-.7,-.6,70)
MKA=(.45,-.35,-70); MKW=(-.65,-.75,40)
# ---------------- bedroom: x, head_y, surface z of each sleeping place
SLP=dict(A=(2.45,4.15,.82),M=(.75,4.15,.82),D=(4.2,4.0,.78),W=(-.6,2.05,.2),H=(-3.6,2.05,.2))
TILT=14.0
def lay(H,k,t,sleep=True,eyes_open=False):
    x,hy,s=SLP[k]; u=H['u']; c=math.cos(R(TILT))
    for q in (1,-1): H['leg'][q].rotation_euler=(R(-3*q),0,0); H['leg'][q].location[2]=2.0*u
    H['root'].location=(x,hy-4.75*u*c,s+.5*u+.004*math.sin(t*1.6+H['seed'])); H['root'].rotation_euler=(R(-90+TILT),0,0)
    H['arm'][1].rotation_euler=(0,R(-6),0); H['arm'][-1].rotation_euler=(0,R(6),0); H['head'].rotation_euler=(0,0,0)
    if sleep: blink(H,t,force=1); face(H,mouth='o' if math.sin(t*1.6+H['seed'])>0 else 'flat')
    else: blink(H,t)
def pillow_for(k,H):
    x,hy,s=SLP[k]; u=H['u']; obox((x,hy+.05,s+.2),(.55,.32,.2),M('#F4F1EA',.85,kind='fabric'),.1)
def quilt_stack(k,H,cols,z1=3.95,front=.72):
    """quilts parented to the lying avatar's root (root local: +z along the body, -y = up out of the bed): feet..shoulders"""
    u=H['u']; wd=H['C'].get('wide',1.0); hw=1.42*u*wd; e=empty((0,0,0),H['root']); zc=(z1-.15)*u/2; hz=(z1+.15)*u/2
    obox((0,(1.6*u-front*u)/2,zc),(hw,(1.6*u+front*u)/2,hz),M(cols[0],.95,kind='fabric',sc=.4),.1*u,e)
    for i,cc in enumerate(cols[1:]): obox((.03*math.sin(i*2.1)*u,-front*u-.035-i*.07,zc+.02*math.cos(i*1.7)),(hw-(.07+.05*i)*u,.035,hz-(.08+.06*i)*u),M(cc,.95,kind='fabric',sc=.4),.03,e,rot=(0,R(2.5*math.sin(i*2.3)),0))
    return e
QC=dict(A=('#C8372D','#2B58C9','#F2C14E','#2E8A4A'),M=('#2E7A6A','#E86A9A','#F2C14E','#6A4C93'),D=('#6A4C93','#E8742A','#16909E','#C8372D'),W=('#2E8A4A','#C8372D','#F2C14E','#2B58C9'))
def night_room(Bd):
    A,Am,D,W,h=bfam(); Hs=dict(A=A,M=Am,D=D,W=W,H=h)
    for k,H in Hs.items(): pillow_for(k,H)
    for k in 'AMDW': quilt_stack(k,Hs[k],QC[k])
    quilt_stack('H',h,('#E8E2D0',),z1=1.9,front=.45)
    return Hs
def lay_all(Hs,t,sleep=True,skip=''):
    for k,H in Hs.items():
        if k not in skip: lay(H,k,t,sleep)
# morning: everybody sits up in bed; Hasnain sits up on his mattress buried in every blanket in the house
SITP=dict(A=(2.45,3.55,.82),M=(.75,3.55,.82),D=(4.2,3.4,.78),W=(-.6,1.45,.2),H=(-3.6,1.45,.2))
def sit_bed(H,k,t,lean=0.0):
    x,y,s=SITP[k]; H['home']=(x,y,0); place(H,x,y,0); sit(H,1,s+.06,legs=88); blink(H,t); H['root'].rotation_euler[0]=R(lean); H['head'].rotation_euler=(0,0,0)
def leg_quilt(k,H,cols):
    x,y,s=SITP[k]; u=H['u']; L_=1.05; e=empty((x,y-L_+.15,0)); top=s+.95*u
    obox((0,0,(s+top)/2),(.62,L_,(top-s)/2),M(cols[0],.95,kind='fabric',sc=.4),.1,e)
    for i,cc in enumerate(cols[1:]): obox((0,0,top+.035+i*.07),(.58-.04*i,L_-.05*(i+1),.035),M(cc,.95,kind='fabric'),.03,e)
    return e
def morning_room(Bd,hpile=True):
    A,Am,D,W,h=bfam(); Hs=dict(A=A,M=Am,D=D,W=W,H=h)
    for k in 'AMDW': leg_quilt(k,Hs[k],QC[k]); x,y,s=SITP[k]; obox((x,y+.75,s+.12),(.55,.22,.12),M('#F4F1EA',.85,kind='fabric'),.08)
    if hpile:
        leg_quilt('H',h,('#2B58C9','#C8372D','#F2C14E','#2E8A4A','#E8742A','#6A4C93','#16909E','#F4F1EA','#C8372D','#2B58C9'))
        blanket_on(h,'#E8742A','#F4F1EA'); nose_red(h)
    return Hs
def hpile(Hs,t):
    h=Hs['H']; sit_bed(h,'H',t); fc(h,'sick'); shiver(h,t,.6,hug=False)
def vcheat(V):
    for o in V['front']: o.hide_render=True; o.hide_viewport=True
