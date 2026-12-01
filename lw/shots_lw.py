# "Who Will Ride the Bike?" (Lahore winter fog): shots. Rig note: brow_r POSITIVE = angry slant, NEGATIVE = worried slant.
SEQ=[('HOOK', 0.0), ('COLD', 3.3), ('FOG', 4.533), ('BIKE', 5.633), ('DEC', 8.367), ('HAND', 11.533), ('SALAAM', 13.533), ('REPLY', 16.233), ('SIXAM', 17.867), ('ALARM', 20.133), ('UTHO', 21.7), ('SURAJ', 24.9), ('BILALREF', 28.0), ('KITCHEN', 31.967), ('BILAL', 34.667), ('AUNTY', 37.667), ('BATH', 39.867), ('GAS', 42.5), ('PENGUIN', 45.633), ('LBATH', 48.433), ('PERFUME', 52.367), ('PHUPPO', 55.233), ('KAMZOR', 58.567), ('PAIT', 61.167), ('THINFAT', 62.733), ('SHAADI', 66.8), ('DECIDE', 68.1), ('BECAUSE', 71.867), ('ONECD', 76.0), ('FROZEN', 77.967), ('SARBARAH', 84.633), ('ZIMMEDARI', 87.2), ('CHOTI', 89.733), ('CARD', 91.567), ('HALWA', 93.833), ('EVERYONE', 96.867), ('WON', 99.067), ('GEAR', 100.067), ('EYES', 102.2), ('LEFT', 106.0), ('GADHA', 108.0), ('IDEA', 109.233), ('TRUCK', 111.7), ('FORTY', 113.333), ('CLEARED', 115.667), ('GUJ', 117.633), ('YEH', 118.667), ('JIAYAN', 120.2), ('BUZZ', 123.367), ('SMOG', 125.633), ('CHUTTI', 129.7), ('NOTHING', 131.7), ('HOME', 134.3), ('HALWA2', 136.933), ('MAZAY', 138.6), ('TODAY', 140.667), ('CTA', 144.1)]
END=148.2333
WI={'HOOK': 0, 'COLD': 9, 'FOG': 13, 'BIKE': 17, 'DEC': 26, 'HAND': 35, 'SALAAM': 42, 'REPLY': 51, 'SIXAM': 56, 'ALARM': 62, 'UTHO': 66, 'SURAJ': 74, 'BILALREF': 81, 'KITCHEN': 93, 'BILAL': 101, 'AUNTY': 113, 'BATH': 121, 'GAS': 128, 'PENGUIN': 139, 'LBATH': 144, 'PERFUME': 157, 'PHUPPO': 164, 'KAMZOR': 173, 'PAIT': 180, 'THINFAT': 187, 'SHAADI': 200, 'DECIDE': 206, 'BECAUSE': 216, 'ONECD': 228, 'FROZEN': 233, 'SARBARAH': 255, 'ZIMMEDARI': 263, 'CHOTI': 270, 'CARD': 276, 'HALWA': 282, 'EVERYONE': 290, 'WON': 295, 'GEAR': 297, 'EYES': 301, 'LEFT': 313, 'GADHA': 317, 'IDEA': 319, 'TRUCK': 325, 'FORTY': 332, 'CLEARED': 339, 'GUJ': 344, 'YEH': 346, 'JIAYAN': 349, 'BUZZ': 358, 'SMOG': 363, 'CHUTTI': 373, 'NOTHING': 377, 'HOME': 384, 'HALWA2': 393, 'MAZAY': 399, 'TODAY': 404, 'CTA': 414}
SHOTS={}
SHOTS={}
def cam2(t,p0,p1,tg,lens,tg1=None,fs=8):
    q=ease(t/DUR); camset(LV(p0,p1,q),tg if tg1 is None else LV(tg,tg1,q),lens,fs)
def headw(H): return root_mat(H)@Vector((0,0,4.75*H['u']))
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
# ================================================================ set tests (KEY=T_* via tk.sh)
def fam_bike(V,who=('A','Z','W')):
    A=mk(ABBU_L,0,0,0,'abbu'); Z=mk(AIZA,0,0,0,'aiza'); W_=mk(WALEED,0,0,0,'waleed'); return A,Z,W_
def s_T_LANE():
    D=lane_lw(); V=cd70(1.2,1.6,0)
    A=mk(ABBU_L,-1.0,.6,-30,'abbu'); W_=mk(WALEED,3.2,.4,30,'waleed'); Z=mk(AIZA,1.2,-.6,0,'aiza'); Am=mk(AMMI_L,-.8,2.4,0,'ammi')
    def upd(t):
        for H,p in ((A,(-1.0,.6,-30)),(W_,(3.2,.4,30)),(Z,(1.2,-.6,0)),(Am,(-.8,2.4,0))): standp(H,t,*p)
        cam2(t,(-6,-2.8,3.0),(-4,-2.2,2.6),(1.5,1.2,1.6),24)
    return dict(upd=upd)
SHOTS['T_LANE']=s_T_LANE
def s_T_LANEHI():
    D=lane_lw()
    def upd(t): cam2(t,(-14,-1.5,10),(-10,-1.0,8),(2,1.5,1.0),22)
    return dict(upd=upd)
SHOTS['T_LANEHI']=s_T_LANEHI
def s_T_ROOM():
    D=room_lw(); rz=razai(RM['BED'][0],RM['BED'][1]-.1,.72)
    def upd(t): cam2(t,(2.6,-2.6,2.4),(2.4,-2.4,2.4),(-1.0,2.2,1.4),18)
    return dict(upd=upd)
SHOTS['T_ROOM']=s_T_ROOM
def s_T_HOUSE():
    D=house_lw(); V=cd70(HS['BIKE'][0],HS['BIKE'][1],0); A,Z,W_=fam_bike(V); table_food(*HS['TABLE'])
    def upd(t):
        ride(A,V,'D',t,grip=True); ride(Z,V,'M',t); ride(W_,V,'B',t)
        cam2(t,(-1.5,-5.4,2.6),(-1.4,-5.2,2.6),(1.0,3.0,1.6),17)
    return dict(upd=upd)
SHOTS['T_HOUSE']=s_T_HOUSE
def s_T_HOUSE2():
    D=house_lw(); V=cd70(HS['BIKE'][0],HS['BIKE'][1],0); table_food(*HS['TABLE'])
    def upd(t): cam2(t,(4.0,5.6,2.4),(4.0,5.4,2.4),(-4,-2,1.4),16)
    return dict(upd=upd)
SHOTS['T_HOUSE2']=s_T_HOUSE2
def s_T_BIKE():
    D=house_lw(sunny=True); V=cd70(0,0,0); A,Z,W_=fam_bike(V)
    def upd(t):
        ride(A,V,'D',t,grip=True); ride(Z,V,'M',t); ride(W_,V,'B',t)
        a=R(-90+60*t/DUR); camset((6.0*math.sin(a),-6.0*math.cos(a),1.9),(-.2,0,1.45),30,8)
    return dict(upd=upd)
SHOTS['T_BIKE']=s_T_BIKE
def s_T_ROAD():
    D=road_lw(); V=cd70(0,10,90); A,Z,W_=fam_bike(V); T=truck_pk(.3,22,90); G=donkey_cart(-2.2,34,-90)
    def upd(t):
        ride(A,V,'D',t,grip=True); ride(Z,V,'M',t); ride(W_,V,'B',t); donkey_trot(G,t)
        cam2(t,(1.6,3.0,2.6),(1.6,3.4,2.6),(0,16,1.6),26)
    return dict(upd=upd)
SHOTS['T_ROAD']=s_T_ROAD
def s_T_GUJ():
    D=guj_lw(); V=cd70(-.8,6,90); A,Z,W_=fam_bike(V)
    def upd(t):
        ride(A,V,'D',t,grip=True); ride(Z,V,'M',t); ride(W_,V,'B',t)
        cam2(t,(2.5,-4,1.6),(2.5,-3.6,1.6),(0,12,4.0),20)
    return dict(upd=upd)
SHOTS['T_GUJ']=s_T_GUJ
def s_T_CAST():
    D=house_lw(sunny=True); P=[mk(C,-4.2+i*1.4,0,0,'c%d'%i) for i,C in enumerate((ABBU_L,AMMI_L,WALEED,AIZA,PHUPPO,BILAL,PEHLWAN))]
    def upd(t):
        for i,H in enumerate(P): standp(H,t,-4.2+i*1.4,0,0); fc(H,'calm')
        camset((0,-5.6,2.0),(0,0,1.25),19,8)
    return dict(upd=upd)
SHOTS['T_CAST']=s_T_CAST
# ================================================================ common helpers (lw)
LB=(.5,1.75)          # the family CD-70 parked at the green gate (heading +x)
def fwdv(H): a=H['root'].rotation_euler[2]; return Vector((math.sin(a),-math.cos(a),0))
def mouthw(H,fw=.8,dz=-.28): return headw(H)+fwdv(H)*(fw*H['u'])+Vector((0,0,dz*H['u']))
def cheeks(H,k=1.0):
    """horror-movie hands on the cheeks (blends from the current arm pose)"""
    m=root_mat(H); u=H['u']
    for s in (1,-1): arm_to(H,s,m@Vector((s*.82*u,-.55*u,4.55*u)),k,base=tuple(H['arm'][s].rotation_euler))
def lw_person(i,x,y,rz,name,female=None,wrap=None,cap=False,col=None):
    C=lahori_w(i,female); H=mk(C,x,y,rz,name)
    if wrap=='shawl': shawl_on(H,col or WINTER_L[i%10],'#E6B93A',name+'sh')
    elif wrap=='blanket': blanket_on(H,col or WINTER_L[(i*3)%10],'#F2C14E')
    elif wrap=='muffler': muffler_big(H,col or WINTER_L[(i*5)%10])
    if cap: monkey_cap(H,WINTER_L[(i*7+2)%10],name=name+'mc')
    H['mark']=(x,y,rz); return H
def at(H,t,m=None,look=None,amt=1.0):
    x,y,rz=H['mark']; standp(H,t,x,y,rz)
    if m: fc(H,m)
    if look is not None: look_at(H,look,amt,maxyaw=75,maxpitch=30)
def flashlight(loc=(0,-6,9),col=(.85,.9,1.0)):
    l=point(loc,0,col,r=6,shadow=False); return l
def flash(l,t,t0,e=9000,dur=.35):
    q=(t-t0)/dur; l.data.energy=e*(1-q)**2*(1 if q<.15 or q>.3 else .35) if 0<=q<1 else 0
def sip(H,cup,t,s=1,k=1.0,dz=0.0):
    """hold a cup at the mouth (k=1) or at the chest (k=0)"""
    u=H['u']; tg=mouthw(H,1.05,-.35+dz) if k>.5 else headw(H)+fwdv(H)*(1.1*u)+Vector((0,0,-1.6*u))
    lo=headw(H)+fwdv(H)*(1.1*u)+Vector((0,0,-1.55*u)); p=lo.lerp(mouthw(H,1.05,-.35+dz),k)
    arm_to(H,s,p,1.0,base=(0,0,0)); upright(cup,H,s)
# ================================================================ OPENING: everyone in Lahore is scared of winter (lane, dawn fog)
def s_HOOK():
    D=lane_lw(fogk=.95,fogd=20.0); V=cd70(LB[0],LB[1],0)
    P=[lw_person(3,-3.3,-1.0,-95,'h3',False,'muffler',cap=True),lw_person(2,-3.0,1.05,-85,'h2',True,'shawl'),lw_person(1,-2.2,-2.35,-80,'h1',False,'blanket'),
       lw_person(5,-2.0,2.4,-100,'h4',False,'blanket',cap=True),lw_person(8,-1.2,.0,-90,'h5',False,'shawl'),lw_person(6,1.2,-1.6,-80,'h6',True,'shawl'),lw_person(10,1.6,1.7,-100,'h7',False,'muffler',cap=True)]
    t5=ws(5)
    def upd(t):
        q=ease(t/t5)*.45+ease((t-t5)/(DUR-t5))*.55 if t>t5 else ease(t/t5)*.45; cp=Vector((L(-9.4,-6.6,q),L(-.1,-.05,q),L(1.82,1.7,q))); kz=tl(t,t5,t5+.35)
        camset(tuple(cp),(0,0,1.55),L(23,27,kz),8)
        for i,H in enumerate(P):
            x,y,rz=H['mark']; standp(H,t,x,y,rz); k=tl(t,t5-.1+.05*i,t5+.22+.05*i)
            shiver(H,t,.5+.9*k,hug=True)
            if k>0:
                look_at(H,tuple(cp),k,maxyaw=85,maxpitch=25); cheeks(H,k); fc(H,'scream' if k>.45 else 'cold'); H['root'].location[0]+=-.12*k*math.sin(R(rz)); H['root'].location[1]+=.12*k*math.cos(R(rz))
                H['root'].location[2]+=.22*math.sin(min(1,max(0,(t-t5-.05*i)/.3))*pi)
            else: look_at(H,(x+3*math.cos(t*.7+i*2),y+4*math.sin(t*.5+i),1.7),.6); fc(H,'cold'); blink(H,t)
    return dict(upd=upd)
SHOTS['HOOK']=s_HOOK
def s_COLD():
    D=lane_lw(fogk=.9,fogd=20.0); C=tshirt_look(lahori_w(7,False),'#F4F1EA'); C['h']=1.02; C['sleeve']=C['skin']; C['trim']='#E8E4DA'; H=mk(C,-11.4,-1.45,60,'chill'); cup=chai(H,1)
    other=lw_person(9,-13.7,-1.3,-20,'c2',False,'blanket',cap=True)
    def upd(t):
        standp(H,t,-11.4,-1.45,60); k=1-tl(t,.42,.62)*.6; sip(H,cup,t,1,k)
        if t<.5: fc(H,'calm'); blink(H,t,force=1)
        else: fc(H,'smug'); look_at(H,camset_p[0],1.0,maxyaw=70)
        H['arm'][-1].rotation_euler=(R(-20*tl(t,.55,.8)),R(40*tl(t,.55,.8)),0)
        at(other,t,'cold',look=headw(H)); shiver(other,t,1.3)
        cp=(-8.75,-2.75,2.45); camset_p[0]=cp; camset(cp,tuple(headw(H)+Vector((-.15,0,-.62))),25,8)
    return dict(upd=upd)
camset_p=[(0,0,0)]
SHOTS['COLD']=s_COLD
def s_FOG():
    D=lane_lw(fogk=.97,fogd=12.0); H=lw_person(4,7.6,-.9,90,'aunty1',True,'shawl',col='#6A3A5A'); bg=in_hand(H,1,lambda e: bag(e,'#C8A050',1.3))
    def upd(t):
        walk_path(H,[(7.6,-.9),(4.9,-.9)],t,-.3,DUR+.5,ease_in=.0,ease_out_=.0); fc(H,'smug'); look_at(H,(1.7,-1.7,1.6),.8,maxyaw=60)
        upright(bg,H,1); camset((1.7,-1.7,1.45),(5.6,-.95,1.65),36,8)
    return dict(upd=upd)
SHOTS['FOG']=s_FOG
def s_BIKE():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); fl=flashlight((0,-5,8))
    A=mk(ABBU_L,2.45,2.6,-10,'abbu'); W_=mk(WALEED,-1.45,2.65,10,'waleed'); Z=mk(AIZA,1.25,2.85,-5,'aiza'); Am=mk(AMMI_L,-.25,3.0,0,'ammi')
    for H,p in ((A,(2.45,2.6,-10)),(W_,(-1.45,2.65,10)),(Z,(1.25,2.85,-5)),(Am,(-.25,3.0,0))): H['mark']=p
    tq=ws(21)
    def upd(t):
        k=tl(t,tq-.05,tq+.25); bk=Vector((LB[0]+.2,LB[1],1.2))
        for i,H in enumerate((A,W_,Z,Am)):
            at(H,t)
            if k<=0: look_at(H,headw((W_,A,Am,Z)[i]),.8); fc(H,'firm' if i<2 else 'worry')
            else: look_at(H,bk,k,maxyaw=80,maxpitch=35); fc(H,'shock'); H['root'].location[2]+=.06*math.sin(min(1,k)*pi)
        flash(fl,t,tq+.05)
        q=ease(t/(tq+.1)); cam=(L(.5,.5,q),L(-3.2,-2.4,q),L(1.55,1.7,q)); camset(cam,(.5,2.2,L(1.75,1.55,k)),L(19,22,k),8)
    return dict(upd=upd)
SHOTS['BIKE']=s_BIKE
def s_DEC():
    D=lane_lw(fogk=.95,fogd=18.0); V=cd70(LB[0],LB[1],0)
    P=[lw_person(11,-3.5,-1.2,90,'d1',False,'shawl'),lw_person(12,6.0,1.2,-90,'d2',True,'shawl'),lw_person(13,9.5,-1.8,-90,'d3',False,'blanket',cap=True),lw_person(14,-1.0,2.4,90,'d4',False,'muffler')]
    paths=[[(-3.5,-1.2),(2.5,-1.2)],[(6.0,1.2),(1.6,.6)],[(9.5,-1.8),(5.5,-1.6)],[(-1.0,2.6),(2.6,2.6)]]
    def upd(t):
        for H,pp in zip(P,paths): walk_path(H,pp,t,0,DUR+.4,ease_in=.05,ease_out_=.05); fc(H,'cold'); shiver(H,t,.4,hug=False)
        q=ease(t/DUR); camset((L(-6.8,-5.8,q),L(2.0,1.6,q),L(5.0,3.0,q)),(L(3.0,2.0,q),-.4,L(1.0,1.4,q)),L(20,24,q),8)
    return dict(upd=upd)
SHOTS['DEC']=s_DEC
def s_HAND():
    D=lane_lw(fogk=1.0,fogd=1.3); fog(.78,.8,1.0,'#D2D2CE'); W_=mk(WALEED,0,0,90,'waleed')
    def upd(t):
        standp(W_,t,0,0,90); u=W_['u']; m=root_mat(W_)
        ext=tl(t,.12,.7)*(1-tl(t,1.25,1.65)); arm_to(W_,-1,m@Vector((-1.0*u,-(1.6+3.6*ext)*u,(4.1+.4*ext)*u)),1.0,base=(0,0,0))
        h=headw(W_); cam=Vector((h.x-.5,h.y-.62,h.z+.1)); tn=tl(t,1.3,1.6)
        W_['root'].rotation_euler[0]=R(7*ext)
        if tn<=0: look_at(W_,m@Vector((-.6*u,-6*u,4.6*u)),1.0); fc(W_,'worry')
        else: look_at(W_,tuple(cam),tn,maxyaw=85); fc(W_,'shock')
        camset(tuple(cam),(h.x+1.1,h.y+.1,h.z-.3),18,8)
    return dict(upd=upd)
SHOTS['HAND']=s_HAND
LPU=(-5.5,-3.25)   # the lamp post the uncle greets
def s_SALAAM():
    D=lane_lw(fogk=.95,fogd=16.0); U=mk(UNCLE_L,-1.6,-2.75,-90,'uncle'); shawl_on(U,'#3A4A6A','#E6B93A','ush')
    def upd(t):
        q=walk_path(U,[(-1.6,-2.75),(-4.75,-2.85)],t,-.1,ws(46)-.15,ease_out_=.35); fc(U,'calm')
        if t>=ws(46)-.15:
            place(U,-4.75,-2.85,-62); legs0(U); blink(U,t); k=tl(t,ws(46)-.1,ws(46)+.25)
            arm_to(U,-1,headw(U)+fwdv(U)*(.75*U['u'])+Vector((0,0,.15)),k*(1-tl(t,ws(48),ws(48)+.3)),base=(0,0,0))
            k2=tl(t,ws(48),ws(50)); arm_to(U,1,Vector((LPU[0]+.3,LPU[1]+.2,1.35)),k2,base=(0,0,0)); fc(U,'happy'); look_at(U,(LPU[0],LPU[1],2.0),1.0)
            U['root'].rotation_euler[0]=R(10*k)
        camset((L(-8.2,-7.8,ease(t/DUR)),-1.05,1.95),(-4.9,-2.75,1.8),L(26,30,ease(t/DUR)),8)
    return dict(upd=upd)
SHOTS['SALAAM']=s_SALAAM
def s_REPLY():
    D=lane_lw(fogk=.95,fogd=16.0); U=mk(UNCLE_L,-4.75,-2.85,-62,'uncle'); shawl_on(U,'#3A4A6A','#E6B93A','ush')
    def upd(t):
        place(U,-4.75,-2.85,-62); legs0(U); blink(U,t); arm_to(U,1,Vector((LPU[0]+.3,LPU[1]+.2,1.35)),1.0,base=(0,0,0))
        look_at(U,(LPU[0],LPU[1],2.6),1.0); k=tl(t,.9,1.1); fc(U,'happy' if t<.5 else ('wow' if k>.5 else 'calm'))
        U['head'].rotation_euler[1]=R(8*math.sin(min(t,1.0)*3)); 
        on=(k<.5 or int(t*9)%2==0 or t>1.5); D['lamp']['head'].scale=(1,1,1) if on else (0,0,0); D['lamp']['glow'].data.energy=260 if on else 0
        camset((-7.55,-1.35,2.4),(-5.15,-2.95,3.45),19,8)
    return dict(upd=upd)
SHOTS['REPLY']=s_REPLY
def s_BILALREF():
    D=lane_lw(fogk=.93,fogd=20.0); B_=mk(BILAL,7.4,2.9,0,'bilal'); bc=in_hand(B_,1,lambda e: briefcase(e,1.3)); sparkles((8.4,1.6,1.9),1.3,.2,3.6,n=40,size=.035)
    def upd(t):
        q=walk_path(B_,[(7.4,2.9),(7.6,1.4),(12.5,.9)],t,.2,DUR+.3,ease_out_=.0); upright(bc,B_,1); fc(B_,'smug')
        if t<1.9: B_['arm'][-1].rotation_euler=(R(-150*tl(t,.4,.7)*(1-tl(t,1.6,1.9))),R(25*math.sin(t*12)),R(-20)); look_at(B_,(5.0,-2.6,1.8),.8,maxyaw=80)
        camset((L(4.6,5.8,ease(t/DUR)),-2.6,1.85),(L(7.8,9.8,ease(t/DUR)),1.4,1.75),22,8)
    return dict(upd=upd)
SHOTS['BILALREF']=s_BILALREF
# ================================================================ WALEED'S ROOM: 6 AM
def room_set(open_=0.0):
    D=room_lw(); bx,by=RM['BED']; Wl=mk(WALEED,bx,1.1,0,'waleed'); rz=razai(bx,1.78,.74,'#C8372D','#F2C14E',hx=1.12,hy=1.02,hz=.36)
    D['door'].rotation_euler[2]=R(-85*open_); return D,Wl,rz
def wal_bed(W_,rz,t,awake=0.0,ph=0.0):
    bx,by=RM['BED']; lie_bed(W_,bx,1.1,.76,0,t,ph=ph,sleep=awake<.5); rz.scale=(1,1,1+.03*math.sin(t*1.6+ph))
def alarm_rings(H,t0,n=3):
    """alarm-clock bell waves coming off Ammi's head (both sides), pulsing outward"""
    u=H['u']; R_=[]
    for s in (1,-1):
        for k in range(n):
            e=empty((s*1.0*u,0,.7*u),H['head']); m=M('#F2C14E',.4,emit=2.2)
            for j in range(7): a=-.75+j*.25; obox((s*.0,0,0),(.03*u,.05*u,.13*u),m,.01*u,empty((s*math.cos(a)*.6*u,0,math.sin(a)*.6*u),e,rot=(0,s*-a,0)))
            e.scale=(0,0,0); R_.append((e,s,k))
    def fn(t):
        for e,s,k in R_:
            q=((t-t0)*2.6+k/n)%1.0
            if t<t0: e.scale=(0,0,0); continue
            g=.5+1.1*q; e.scale=(g,g,g) if q<.85 else (0,0,0); e.location.x=s*(1.0+1.2*q)*u
    return fn
def s_SIXAM():
    D,W_,rz=room_set(); hh,mm=D['clock']
    def upd(t):
        wal_bed(W_,rz,t); W_['root'].location.z-=0
        mm.rotation_euler=(0,R(360*min(1,t/.6)*0+0),0); hh.rotation_euler=(0,R(180),0)
        q=ease((t-.35)/1.4); cx,cy,cz=RM['CLOCK']
        camset((L(-2.2,.8,q),L(1.9,-1.4,q),L(3.25,2.3,q)),(L(cx,-1.3,q),L(cy,2.3,q),L(cz,1.0,q)),L(40,22,q),8)
    return dict(upd=upd)
SHOTS['SIXAM']=s_SIXAM
def s_ALARM():
    D,W_,rz=room_set(); Am=mk(AMMI_L,4.9,-1.6,-90,'ammi'); rf=alarm_rings(Am,ws(63)-.05)
    def upd(t):
        wal_bed(W_,rz,t); k=tl(t,0,.25); D['door'].rotation_euler[2]=R(-88*k)
        x=L(4.9,3.55,tl(t,.05,.45)); place(Am,x,-1.6,-90+30*tl(t,.5,.8)); legs0(Am); blink(Am,t)
        Am['root'].rotation_euler[1]=R(3.5*math.sin(t*70))*tl(t,ws(63)-.1,ws(63)); Am['root'].location.z=Am['z0']+.008+.02*abs(math.sin(t*55))*tl(t,ws(63)-.1,ws(63))
        for s in (1,-1): arm_to(Am,s,root_mat(Am)@Vector((s*1.15*Am['u'],.2*Am['u'],2.6*Am['u'])),1.0,base=(0,0,0))
        fc(Am,'shout' if t>ws(63)-.1 else 'firm'); rf(t); look_at(Am,(-1.6,2.4,1.0),.7)
        camset((.6,-3.4,2.0),(3.6,-1.5,1.85),24,8)
    return dict(upd=upd)
SHOTS['ALARM']=s_ALARM
def s_UTHO():
    D,W_,rz=room_set(1.0); Am=mk(AMMI_L,.05,1.7,-90,'ammi')
    def upd(t):
        wal_bed(W_,rz,t); place(Am,.05,1.7,-90); legs0(Am); blink(Am,t); fc(Am,'shout')
        y=tl(t,ws(67)-.1,ws(67)+.15)*(1-tl(t,ws(67)+.5,ws(67)+.8)); rz.location.x=RM['BED'][0]+.25*y; rz.scale=(1,1,1+.25*y)
        speak(Am,t,66,73,s=1,base=-80,gesture=False); m=root_mat(Am); u=Am['u']
        arm_to(Am,-1,m@Vector((-1.2*u,-2.2*u,3.6*u)) if t<ws(68)-.1 else Vector((RM['WIN'][0],3.5,2.5)),1.0,base=(0,0,0))
        arm_to(Am,1,Vector((RM['BED'][0]+.6,1.9,1.05)),y,base=(R(-20),0,0)); look_at(Am,(RM['BED'][0],2.6,.9),1.0)
        if t>ws(68): look_at(Am,(RM['WIN'][0],3.5,2.4),tl(t,ws(68),ws(68)+.3))
        camset((-2.7,-.45,2.4),(-.45,1.75,1.55),23,8)
    return dict(upd=upd)
SHOTS['UTHO']=s_UTHO
def s_SURAJ():
    D,W_,rz=room_set(1.0); Am=mk(AMMI_L,.05,1.35,-95,'ammi')
    def upd(t):
        wal_bed(W_,rz,t,awake=1.0); place(Am,.05,1.35,-95); legs0(Am); blink(Am,t); fc(Am,'firm'); crossed(Am,1.0); look_at(Am,headw(W_),1.0)
        blink(W_,t); speak(W_,t,74,80,s=1,gesture=False)
        if t<ws(75): fc(W_,'bored')
        kp=tl(t,ws(77)-.15,ws(77)+.15); W_['head'].rotation_euler=(0,R(-28*kp),0)
        q=tl(t,ws(78)+.05,ws(80)+.1); h=headw(W_)
        camset((L(h.x+.05,-1.0,q),L(h.y-.75,1.5,q),L(h.z+1.55,2.3,q)),(L(h.x,.9,q),L(h.y+.05,3.6,q),L(h.z-.05,2.35,q)),L(30,24,q),8)
    return dict(upd=upd)
SHOTS['SURAJ']=s_SURAJ
# ================================================================ THE HOUSE (foggy morning): kitchen, bath war, breakfast with Phuppo
def house_fog(k=.95,d=9.0,st=1.5):
    D=house_lw(); fog(st,d,k,'#D2D2CE'); V=cd70(HS['BIKE'][0],HS['BIKE'][1],0); D['V']=V; return D
def paper_prop():
    e=empty((0,0,-9)); obox((0,0,0),(.36,.01,.26),M('#ECE8DC',.8),.005,e)
    obox((0,-.012,.19),(.3,.002,.035),M('#2A2A2A',.6),0,e)
    for k in range(5): obox((-.16,-.012,.1-k*.065),(.13,.002,.012),M('#5A5A5A',.6),0,e)
    obox((.17,-.012,.0),(.12,.002,.12),M('#8A8A8A',.6),0,e); return e
def read_paper(H,P,t,low=0.0):
    m=root_mat(H); u=H['u']; P.location=m@Vector((0,-1.6*u,(3.75-1.2*low)*u)); P.rotation_euler=(R(-10),0,H['root'].rotation_euler[2])
    for s in (1,-1): arm_to(H,s,m@Vector((s*.78*u,-1.5*u,(3.55-1.2*low)*u)),1.0,base=(0,0,0))
SEATS=dict(A=(-1.75,6.3,0),Z=(-.65,6.3,0),W=(.22,5.6,-90),P=(-2.62,5.6,90))
def s_KITCHEN():
    D=house_fog(.97,9.0,4.2); Am=mk(AMMI_L,-9.65,1.2,-90,'ammi'); B_=mk(BILAL,-1.0,2.0,90,'bilal'); bc=in_hand(B_,1,lambda e: briefcase(e,1.3))
    pan=empty((-10.45,1.2,1.18)); ocyl((0,0,0),.26,.03,M('#2A2C30',.35,metal=.6),pan,rot=(0,0,0),seg=18); ocyl((0,0,.025),.2,.01,M('#D9A24A',.7),pan,rot=(0,0,0),seg=16)
    def upd(t):
        place(Am,-9.65,1.2,-90+150*tl(t,1.6,2.1)); legs0(Am); blink(Am,t); fc(Am,'calm' if t<1.7 else 'shock')
        arm_to(Am,1,Vector((-10.4,1.25,1.3)),1.0-tl(t,1.6,1.9),base=(0,0,0)); arm_to(Am,-1,Vector((-10.4,.85,1.25)),1.0-tl(t,1.6,1.9),base=(0,0,0))
        walk_path(B_,[(-1.0,2.0),(-5.2,1.9),(-7.7,1.6)],t,-.6,DUR-.1,ease_out_=.3); upright(bc,B_,1); fc(B_,'flat')
        camset((-10.9,-1.2,2.35),(-7.6,1.5,1.45),19,8)
    return dict(upd=upd)
SHOTS['KITCHEN']=s_KITCHEN
def s_BILAL():
    D=house_fog(.97,9.0,4.2); Am=mk(AMMI_L,-9.65,1.2,60,'ammi'); B_=mk(BILAL,-7.7,1.6,-95,'bilal'); bc=in_hand(B_,1,lambda e: briefcase(e,1.3))
    def upd(t):
        place(Am,-9.65,1.2,60); legs0(Am); blink(Am,t); fc(Am,'shock'); look_at(Am,headw(B_),1.0); crossed(Am,tl(t,1.2,1.6))
        standp(B_,t,-7.7,1.6,-95); upright(bc,B_,1); fc(B_,'worry'); B_['head'].rotation_euler[2]=R(38*math.sin(t*2.6)); B_['head'].rotation_euler[0]=R(-6)
        headtouch(B_,-1,tl(t,1.4,1.7))
        q=ease(t/DUR); camset((L(-8.6,-8.9,q),L(-1.2,-.9,q),2.15),(-8.55,1.45,1.75),L(20,23,q),8)
    return dict(upd=upd)
SHOTS['BILAL']=s_BILAL
def s_AUNTY():
    D=house_fog(.97,9.0,4.2); Am=mk(AMMI_L,-9.65,1.2,60,'ammi'); B_=mk(BILAL,-7.7,1.6,-115,'bilal'); bc=in_hand(B_,-1,lambda e: briefcase(e,1.3))
    def upd(t):
        place(Am,-9.65,1.2,60); legs0(Am); blink(Am,t); fc(Am,'firm'); crossed(Am,1.0); look_at(Am,headw(B_),1.0)
        standp(B_,t,-7.7,1.6,-115); upright(bc,B_,-1); fc(B_,'worry'); headtouch(B_,1,1.0); speak(B_,t,113,120,s=-1,gesture=False); look_at(B_,headw(Am),1.0)
        B_['head'].rotation_euler[1]=R(8)
        camset((-9.2,2.6,2.15),tuple(headw(B_)+Vector((0,0,-.3))),28,8)
    return dict(upd=upd)
SHOTS['AUNTY']=s_AUNTY
def s_BATH():
    D=house_fog(.85,14.0,2.0); W_=mk(WALEED,4.6,5.75,180,'waleed'); towel_on(W_); mg=in_hand(W_,1,lambda e: mug_lota(e,1.6))
    def upd(t):
        standp(W_,t,4.6,5.75,180); upright(mg,W_,1); fc(W_,'firm'); W_['arm'][1].rotation_euler=(R(-20),R(-10),0)
        W_['root'].location.z+=.0; W_['head'].rotation_euler[0]=R(-4)
        q=ease(t/DUR); camset((L(3.6,3.9,q),L(7.25,7.15,q),L(.55,.7,q)),(4.6,5.75,L(2.15,2.05,q)),L(18,22,q),8)
    return dict(upd=upd)
SHOTS['BATH']=s_BATH
def s_GAS():
    D=house_fog(.8,16.0,2.0); W_=mk(WALEED,3.25,6.45,180,'waleed'); towel_on(W_); A=mk(ABBU_L,*SEATS['A'],'abbu'); P=paper_prop()
    def upd(t):
        standp(W_,t,3.25,6.45,180); u=W_['u']
        press=tl(t,.05,.25)*(1-tl(t,ws(131),ws(131)+.2)); arm_to(W_,1,Vector((3.25,6.86,2.92+.03*math.sin(t*30)*press)),press,base=(0,0,0))
        if t<ws(131)+.3: look_at(W_,(3.25,7.3,3.0),1.0); fc(W_,'worry')
        else: look_at(W_,headw(A),tl(t,ws(131)+.2,ws(131)+.5)); fc(W_,'shout')
        speak(W_,t,128,131,s=-1,gesture=False)
        sitx(A,t,*SEATS['A']); read_paper(A,P,t); speak(A,t,132,138,gesture=False); fc(A,'calm') if t<ws(132) else None; look_at(A,P.location+Vector((0,-.3,0)),1.0)
        k=tl(t,ws(132)-.35,ws(132)+.1); camset((L(2.3,1.2,k),L(3.2,2.9,k),2.2),(L(3.15,-1.0,k),L(6.9,6.2,k),L(2.45,1.7,k)),L(24,26,k),8)
    return dict(upd=upd)
SHOTS['GAS']=s_GAS
def s_PENGUIN():
    D=house_fog(.8,16.0,2.0); W_=mk(WALEED,3.25,6.2,-20,'waleed'); towel_on(W_)
    def upd(t):
        standp(W_,t,3.25,6.2,-20); shiver(W_,t,1.4,hug=True); speak(W_,t,139,143,s=1,gesture=False); fc(W_,'cold') if t<ws(139) else None
        if t>ws(142)-.1: fc(W_,'shout')
        if int(t*6)%3==0: puff(mouthw(W_,1.0,-.3),round(t*6)/6,size=.08,n=2,col=M('#F4F4F4',.9,alpha=.4),rise=.15,life=.6,seed=int(t*6))
        c1(t,W_,yaw=8,dist=2.6,lens=30,tz=-.35)
    return dict(upd=upd)
SHOTS['PENGUIN']=s_PENGUIN
def drops(src_fn,times):
    """water drops: from the fingertips to the hair"""
    for i,t0 in enumerate(times):
        o=oico((0,0,0),.03,M('#9CD8F4',.05,spec=1.0,alpha=.8),sub=2); o.scale=(0,0,0)
        def fn(o,t,t0=t0):
            q=(t-t0)/.45
            if q<0 or q>1: o.scale=(0,0,0); return
            a,b=src_fn(t0); o.location=a.lerp(b,q)+Vector((0,0,.25*math.sin(pi*q))); o.scale=(1,1,1.4)
        fx.add(o,fn)
def s_LBATH():
    D=house_fog(.8,16.0,2.0); W_=mk(WALEED,2.0,2.7,180,'waleed'); mg=in_hand(W_,1,lambda e: mug_lota(e,1.5))
    hp_=lambda t: (headw(W_)+Vector((.5,.12,.5)), headw(W_)+Vector((.1,.0,.52)))
    T=[ws(153)+.0,ws(154)+.05,ws(156)+.0]; drops(lambda t0: hp_(t0),T)
    def upd(t):
        standp(W_,t,2.0,2.7,180); upright(mg,W_,1); u=W_['u']; m=root_mat(W_)
        arm_to(W_,1,m@Vector((.75*u,-1.6*u,2.7*u)),1.0,base=(0,0,0))
        flick=any(0<=t-x<.35 for x in T); arm_to(W_,-1,headw(W_)+Vector((.5,.12,.42)) if flick else m@Vector((-.8*u,-1.5*u,2.9*u)),1.0,base=(0,0,0))
        fc(W_,'firm' if t<ws(151) else 'smug'); look_at(W_,(2.0,3.95,2.0),.8)
        q=ease(t/DUR); camset((2.0,3.8,L(2.2,2.05,q)),(2.0,2.6,L(1.9,1.8,q)),L(16,18,q),8)
    return dict(upd=upd)
SHOTS['LBATH']=s_LBATH
def s_PERFUME():
    D=house_fog(.8,16.0,2.0); W_=mk(WALEED,1.6,2.4,15,'waleed'); pf=in_hand(W_,1,lambda e: perfume(e,1.8)); Z=mk(AIZA,-1.4,1.6,90,'aiza'); bg_=in_hand(Z,1,lambda e: bag(e,'#E86AA8',1.1))
    PP=[ws(157)+i*.22 for i in range(7)]
    for i,x in enumerate(PP): puff((1.6+.5*math.sin(i*2.3),2.0+.2*math.cos(i*1.7),1.5+.6*((i*3)%4)/3),x,size=.5,n=7,col=M('#F4A8D0',.9,alpha=.35),rise=.4,life=1.6,seed=i)
    sparkles((1.6,2.3,2.0),.9,ws(161),ws(163)+.6,n=30,size=.04)
    def upd(t):
        standp(W_,t,1.6,2.4,15); u=W_['u']; m=root_mat(W_); upright(pf,W_,1)
        sp=t<ws(161); a=t*9
        arm_to(W_,1,m@Vector(((.6+.5*math.sin(a))*u,-1.4*u,(3.2+1.2*math.cos(a*.7))*u)) if sp else m@Vector((.9*u,-.9*u,2.3*u)),1.0,base=(0,0,0))
        if sp: fc(W_,'happy'); W_['arm'][-1].rotation_euler=(R(-10),R(8),0)
        else:
            fc(W_,'smug'); arm_to(W_,-1,m@Vector((-.35*u,-.65*u,4.0*u)),tl(t,ws(161),ws(161)+.25),base=(0,0,0)); W_['root'].rotation_euler[0]=R(-4)
        walk_path(Z,[(-1.4,1.6),(.2,1.0)],t,.2,1.6,ease_out_=.4); fc(Z,'sick'); 
        if t>1.3: legs0(Z); place(Z,.2,1.0,60); arm_to(Z,-1,mouthw(Z,1.2,-.2),1.0,base=(0,0,0)); Z['root'].rotation_euler[0]=R(12*abs(math.sin(t*9)))
        upright(bg_,Z,1)
        camset((.2,-1.6,2.0),(1.0,2.2,1.65),24,8)
    return dict(upd=upd)
SHOTS['PERFUME']=s_PERFUME
def breakfast(D,who='AZ',food=True):
    F={}
    if 'A' in who: F['A']=mk(ABBU_L,*SEATS['A'],'abbu')
    if 'Z' in who: F['Z']=mk(AIZA,*SEATS['Z'],'aiza')
    if 'W' in who: F['W']=mk(WALEED,*SEATS['W'],'waleed')
    if food: table_food(*HS['TABLE'])
    return F
def seat_all(F,t,m='calm',look=None):
    for k,H in F.items():
        if k not in SEATS: continue
        sitx(H,t,*SEATS[k]); fc(H,m)
        if look is not None: look_at(H,look,1.0,maxyaw=80)
def s_PHUPPO():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=mk(PHUPPO,5.7,-2.3,40,'phuppo'); hb=in_hand(P,1,lambda e: bag(e,'#F2C14E',1.2))
    sparkles((3.6,-.4,1.9),1.6,0,DUR,n=50,size=.04)
    def upd(t):
        q=walk_path(P,[(5.7,-2.3),(4.3,-.9),(3.0,.9)],t,0,DUR+.25,ease_out_=.15,step=.5); upright(hb,P,1); fc(P,'smug')
        P['root'].rotation_euler[1]+=R(5*math.sin(t*5)); look_at(P,(1.7,2.6,1.6),.6)
        P['arm'][-1].rotation_euler=(R(-15),R(18),R(-8))
        seat_all(F,t,'calm' if t<ws(168) else 'worry',look=headw(P))
        camset((L(1.55,1.75,q),L(2.85,2.75,q),.85),(L(4.7,3.6,q),L(-1.4,.2,q),L(1.9,2.05,q)),L(26,22,q),8)
    return dict(upd=upd)
SHOTS['PHUPPO']=s_PHUPPO
PSTAND=(.78,5.0)
def phuppo_at(D,x=PSTAND[0],y=PSTAND[1]):
    P=mk(PHUPPO,x,y,0,'phuppo'); P['mark']=(x,y,face_dir(SEATS['W'][0]-x,SEATS['W'][1]-y)); return P
def s_KAMZOR():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=phuppo_at(D)
    def upd(t):
        seat_all(F,t,'calm',look=headw(P)); W_=F['W']; fc(W_,'worry' if t>ws(175) else 'calm')
        at(P,t,'happy',look=headw(W_)); speak(P,t,173,179,gesture=False); k=tl(t,ws(175)-.3,ws(175))
        sv=Vector((0,-1,0)); h=headw(W_)
        for s in (1,-1): arm_to(P,s,h+sv*(s*.36)+Vector((-.1,0,-.12+.03*math.sin(t*14))),k,base=(0,0,0))
        W_['head'].rotation_euler[1]=R(5*math.sin(t*14))*k
        c2(t,P,W_,frm=(-1,-1),lens=26,fit=1.15,tz=-.55)
    return dict(upd=upd)
SHOTS['KAMZOR']=s_KAMZOR
def s_PAIT():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=phuppo_at(D)
    def upd(t):
        seat_all(F,t,'calm'); W_=F['W']; at(P,t,'firm',look=W_['root'].location+Vector((0,0,1.1))); speak(P,t,180,186,gesture=False)
        k=tl(t,ws(182)-.2,ws(182)+.05); arm_to(P,1,Vector((.0,5.62,1.22)),k,base=(0,0,0))
        fc(W_,'shock' if k>.5 else 'calm'); W_['root'].rotation_euler[0]=R(-9*k); look_at(W_,headw(P),1.0)
        camset((-1.0,4.35,2.0),(.5,5.3,1.5),24,8)
    return dict(upd=upd)
SHOTS['PAIT']=s_PAIT
def s_THINFAT():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=phuppo_at(D); cup=chai(P,1); sparkles((PSTAND[0],PSTAND[1],2.2),.6,ws(194),ws(199)+.6,n=26,size=.03)
    def upd(t):
        seat_all(F,t,'calm'); W_=F['W']; fc(W_,'flat'); blink(W_,t)
        at(P,t,'smug'); sip(P,cup,t,1,tl(t,ws(195),ws(196))*(1-tl(t,ws(198),ws(199))))
        k=tl(t,ws(194)-.15,ws(194)+.25); h=headw(W_)
        look_at(W_,(h.x-2.2,h.y-1.0,h.z),1.0)
        hp_=headw(P); camset(tuple(Vector((h.x-2.0,h.y-.85,h.z-.05)).lerp(hp_+Vector((-.9,-1.9,-.1)),k)),tuple(Vector((h.x,h.y,h.z-.12)).lerp(hp_+Vector((0,0,-.2)),k)),L(32,28,k),8)
        if k>.5: look_at(P,(hp_.x-.9,hp_.y-1.9,hp_.z),1.0)
    return dict(upd=upd)
SHOTS['THINFAT']=s_THINFAT
def s_SHAADI():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=phuppo_at(D)
    def upd(t):
        seat_all(F,t,'calm'); W_=F['W']; at(P,t,'wow',look=headw(W_)); P['root'].rotation_euler[0]=R(14*tl(t,0,.3)); speak(P,t,200,205,gesture=False)
        fc(W_,'dead'); look_at(W_,headw(P),.6); Z=F['Z']; fc(Z,'laugh'); arm_to(Z,1,mouthw(Z,1.1,-.25),1.0,base=(0,0,0))
        c2(t,P,W_,frm=(-1,-1),lens=30,fit=1.0,tz=-.5,push=.12)
    return dict(upd=upd)
SHOTS['SHAADI']=s_SHAADI
def s_DECIDE():
    D=house_fog(.85,14.0,2.0); F=breakfast(D,'AZW'); P=phuppo_at(D,1.12,4.85); W_=F['W']; bk=Vector((HS['BIKE'][0],HS['BIKE'][1],1.1))
    def upd(t):
        for k_ in 'AZ': sitx(F[k_],t,*SEATS[k_])
        k=tl(t,.0,.45); x=L(.22,.62,k); y=L(5.6,6.35,k); rz=L(-90,face_dir(bk.x-.62,bk.y-6.35),k)
        place(W_,x,y,rz); sit(W_,1-k,.58,legs=76); blink(W_,t); speak(W_,t,206,215,s=-1,gesture=False)
        pk=tl(t,ws(213)-.3,ws(213)); arm_to(W_,1,bk,pk,base=(R(-30),0,0)); fc(W_,'firm' if t<ws(213) else 'shout'); look_at(W_,headw(P) if t<ws(212) else bk,1.0)
        lk=tl(t,ws(213)-.1,ws(213)+.3)
        for k_ in 'AZ': fc(F[k_],'shock' if lk>.5 else 'calm'); look_at(F[k_],bk if lk>.5 else headw(W_),1.0,maxyaw=85)
        at(P,t,'worry' if lk>.5 else 'calm',look=bk if lk>.5 else headw(W_))
        q=ease(t/DUR); camset((L(-.7,-.5,q),L(1.7,2.2,q),L(2.0,1.95,q)),(L(-.1,.1,q),5.9,L(1.75,1.85,q)),L(22,25,q),8)
    return dict(upd=upd)
SHOTS['DECIDE']=s_DECIDE
LINE=dict(A=(-2.5,-1.95,0),W=(-1.0,-1.95,0),Z=(.4,-1.9,0))
def s_BECAUSE():
    D=house_fog(.8,16.0,2.0); A=mk(ABBU_L,*LINE['A'],'abbu'); W_=mk(WALEED,*LINE['W'],'waleed'); Z=mk(AIZA,*LINE['Z'],'aiza')
    bA=in_hand(A,1,lambda e: briefcase(e,1.4)); bW=in_hand(W_,1,lambda e: bag(e,'#2E2E36',1.4)); bZ=in_hand(Z,1,lambda e: bag(e,'#E86AA8',1.1))
    T=dict(A=ws(217),W=ws(220),Z=ws(225))
    for k_,H in (('A',A),('W',W_),('Z',Z)): H['mark']=LINE[k_]
    def upd(t):
        for k_,H,b in (('A',A,bA),('W',W_,bW),('Z',Z,bZ)):
            x,y,rz=LINE[k_]; st=tl(t,T[k_]-.1,T[k_]+.2); place(H,x,y-.35*st,rz); legs0(H); blink(H,t); upright(b,H,1)
            fc(H,'happy' if st>.5 else 'flat'); H['root'].location.z=H['z0']+.008+.12*math.sin(min(1,max(0,(t-T[k_]+.1)/.3))*pi)
            H['arm'][1].rotation_euler=(R(-25*st),0,0)
        q=ease((t-.2)/(T['Z']+.3)); camset((L(-1.9,-.9,q),-5.6,1.85),(L(-2.3,-.95,q),-1.9,1.55),L(24,18,q),8)
        if t>T['Z']+.5:
            for H in (A,W_,Z): look_at(H,(HS['BIKE'][0],HS['BIKE'][1],1.0),tl(t,T['Z']+.5,T['Z']+.9))
    return dict(upd=upd)
SHOTS['BECAUSE']=s_BECAUSE
def s_ONECD():
    D=house_fog(.85,14.0,2.0); A=mk(ABBU_L,*LINE['A'],'abbu'); W_=mk(WALEED,*LINE['W'],'waleed'); Z=mk(AIZA,*LINE['Z'],'aiza')
    sp=point((3.0,-2.0,3.6),0,(1,.93,.8),r=.6,shadow=True); sparkles((3.0,-2.0,1.4),1.0,.25,1.9,n=22,size=.03)
    def upd(t):
        for k_,H in (('A',A),('W',W_),('Z',Z)):
            x,y,rz=LINE[k_]; place(H,x,y-.35,rz+70); legs0(H); blink(H,t); fc(H,'worry'); look_at(H,(3.0,-2.0,1.0),1.0)
        sp.data.energy=700*tl(t,.1,.3)
        q=ease(t/DUR); camset((L(4.6,4.3,q),L(1.1,.9,q),L(1.15,1.25,q)),(L(2.2,2.4,q),-2.1,1.15),L(21,25,q),8)
    return dict(upd=upd)
SHOTS['ONECD']=s_ONECD
# ================================================================ THE BIKE WAR (lane, at the green gate)
def gloves_on(H,col='#2A2C30'):
    u=H['u']; G=[]
    for s in (1,-1):
        e=empty((s*.5*u,-.05*u,-1.88*u),H['arm'][s]); obox((0,0,0),(.28*u,.28*u,.34*u),M(col,.9,kind='fabric',sc=.6),.08*u,e); obox((0,0,.3*u),(.3*u,.3*u,.06*u),M(shade(col,1.4),.9,kind='fabric'),.03*u,e); G.append(e)
    return G
def frost_glasses(H):
    u=H['u']; fy=-.62*u-.004
    return [obox((s*.25*u,fy-.02,.66*u),(.168*u,.004,.168*u),M('#EEF4F8',.35,alpha=.9,emit=.3),.002,H['head']) for s in (-1,1)]
def abbu_gear(A,k=1.0,frost=0.0):
    mc=monkey_cap(A,'#7A1F2E',name='amc'); mf=muffler_big(A,'#2E4A7A'); G=gloves_on(A); F=frost_glasses(A)
    for o in [mc,mf]+G: o.scale=(k,k,k)
    for o in F: o.scale=(frost,1,frost)
    return dict(cap=mc,muf=mf,gl=G,fr=F)
def popk(t,t0): return min(1.15,pop(t-t0)) if t>=t0 else 0.0
FAMP=dict(A=(2.35,.75,-90),W=(-.95,.75,90),Z=(.6,.3,0),M=(.0,2.75,0))
def lane_fam(who='AWZM'):
    F={}
    if 'A' in who: F['A']=mk(ABBU_L,*FAMP['A'],'abbu')
    if 'W' in who: F['W']=mk(WALEED,*FAMP['W'],'waleed')
    if 'Z' in who: F['Z']=mk(AIZA,*FAMP['Z'],'aiza')
    if 'M' in who: F['M']=mk(AMMI_L,*FAMP['M'],'ammi')
    for k_,H in F.items(): H['mark']=FAMP[k_]
    return F
def s_FROZEN():
    D=lane_lw(fogk=.95,fogd=18.0); V0=cd70(LB[0],LB[1],0); V=cd70(13,-1.05,180,col='#2B58C9',name='bike2')
    Dr=mk(lahori_w(21,False),0,0,0,'drv'); Kd=mk(dict(AIZA,top='#E8742A',jacket='#5A2A7A',hairstyle='fringe',lashes=None,dupatta=None,h=.66),0,0,0,'kid'); Wf=mk(lahori_w(22,True),0,0,0,'wife')
    blanket_on(Kd,'#C8372D','#F2C14E'); shawl_on(Wf,'#3A5A3A','#E6B93A','wsh'); ice=ear_ice(Dr); ice.scale=(0,0,0); fr=[]
    tf=ws(253)
    for k in range(9): puff((13-1.6*(k*.75)-1.2,-1.05,1.9),k*.75,size=.35,n=4,col=M('#E8E8E6',.9,alpha=.35),rise=.1,life=.9,drift=(1.6,0,0),seed=k)
    def upd(t):
        x=13-1.6*min(t,tf+.2)-0.0; bike_roll(V,x,-1.05,180,1.6*min(t,tf+.2))
        ride(Dr,V,'D',t,grip=True); ride(Kd,V,'M',t); ride(Wf,V,'B',t)
        fc(Dr,'cold' if t<ws(247) else 'sick'); Dr['head'].rotation_euler[2]=R(6*math.sin(t*23))*tl(t,ws(248),ws(251)); fc(Kd,'happy'); fc(Wf,'calm'); blink(Kd,t); blink(Wf,t)
        k=popk(t,tf+.05); ice.scale=(k,k,k)
        for o in fr: o.scale=(min(1,tl(t,ws(247),ws(250))),1,min(1,tl(t,ws(247),ws(250))))
        h=headw(Dr); c=tl(t,ws(250)-.3,tf); camset((L(x-3.6,h.x-1.85,c),L(-2.75,-2.1,c),L(1.75,h.z+.12,c)),(L(x-.3,h.x,c),L(-1.05,h.y,c),L(1.6,h.z-.1,c)),L(22,30,c),8)
    return dict(upd=upd)
SHOTS['FROZEN']=s_FROZEN
def s_SARBARAH():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); F=lane_fam('AWZM')
    def upd(t):
        A=F['A']; at(A,t,'firm',look=headw(F['W'])); speak(A,t,255,262,gesture=False); m=root_mat(A); u=A['u']
        A['arm'][-1].rotation_euler=(0,0,0)
        if t<ws(260)-.1: arm_to(A,1,m@Vector((.25*u,-.75*u,3.4*u)),tl(t,.1,.35),base=(0,0,0)); A['root'].rotation_euler[0]=R(-6*tl(t,.1,.35))
        else: A['arm'][1].rotation_euler=(0,0,0); arm_to(A,-1,Vector((-.35,LB[1],1.25)),tl(t,ws(260)-.1,ws(260)+.2),base=(0,0,0)); look_at(A,(-.3,LB[1],1.2),.8)
        for k_ in 'WZM': at(F[k_],t,'flat',look=headw(A))
        camset((-.35,-1.25,2.05),tuple(headw(A)+Vector((0,0,-.5))),24,8)
    return dict(upd=upd)
SHOTS['SARBARAH']=s_SARBARAH
def s_ZIMMEDARI():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); F=lane_fam('AWZM')
    def upd(t):
        W_=F['W']; A=F['A']; at(W_,t,'smug',look=headw(A)); speak(W_,t,263,269,s=1,gesture=False)
        u=W_['u']; arm_to(W_,1,headw(A)+Vector((-.4,0,-.15+.06*math.sin(t*16))),tl(t,.1,.35),base=(0,0,0))
        at(A,t,'shock' if t>ws(268) else 'flat',look=headw(W_)); at(F['Z'],t,'laugh',look=headw(A)); at(F['M'],t,'flat',look=headw(W_))
        camset((.65,-3.15,2.05),(.7,.85,1.85),20,8)
    return dict(upd=upd)
SHOTS['ZIMMEDARI']=s_ZIMMEDARI
def s_CHOTI():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); F=lane_fam('AWM'); Z=mk(AIZA,0,0,0,'aiza')
    def upd(t):
        ride(Z,V,'M',t); crossed(Z,1.0); fc(Z,'smug'); speak(Z,t,270,275,gesture=False); Z['head'].rotation_euler[2]=R(-25+10*math.sin(t*3))
        for k_ in 'AWM': at(F[k_],t,'flat',look=headw(Z))
        c1(t,Z,yaw=-75,dist=2.3,lens=28,tz=-.4,dz=.05)
    return dict(upd=upd)
SHOTS['CHOTI']=s_CHOTI
def s_CARD():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); F=lane_fam('AW'); Z=mk(AIZA,0,0,0,'aiza'); Am=mk(AMMI_L,.5,3.3,0,'ammi'); hb=in_hand(Am,1,lambda e: halwa_bowl(e,1.5))
    sparkles((.5,2.7,2.3),1.0,.3,DUR,n=40,size=.04); steam((.5,2.2,1.9),.3,DUR,n=10,seed=4,size=.07)
    def upd(t):
        y=L(3.3,2.65,tl(t,.15,1.3)); place(Am,.5,y,0); legs0(Am); blink(Am,t); fc(Am,'smug'); m=root_mat(Am); u=Am['u']
        if tl(t,.15,1.3)<1: walk(Am,3.3-y,t=t)
        arm_to(Am,1,m@Vector((.3*u,-1.45*u,3.2*u)),1.0,base=(0,0,0)); upright(hb,Am,1)
        ride(Z,V,'M',t); crossed(Z,1-tl(t,.6,.9)); fc(Z,'wow' if t>.7 else 'smug'); look_at(Z,headw(Am),tl(t,.5,.9))
        for k_ in 'AW': at(F[k_],t,'wow' if t>.6 else 'flat',look=headw(Am))
        q=ease(t/DUR); camset((L(1.0,.95,q),L(-.9,-.5,q),L(1.05,1.15,q)),(.55,2.75,L(2.3,2.15,q)),L(22,26,q),8)
    return dict(upd=upd)
SHOTS['CARD']=s_CARD
def s_HALWA():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); F=lane_fam('AW'); Z=mk(AIZA,0,0,0,'aiza'); Am=mk(AMMI_L,.5,2.65,0,'ammi'); hb=in_hand(Am,1,lambda e: halwa_bowl(e,1.5))
    sparkles((.8,2.2,2.9),.8,.0,DUR,n=40,size=.04)
    def upd(t):
        place(Am,.5,2.65,0); legs0(Am); blink(Am,t); fc(Am,'smug'); speak(Am,t,282,289,s=-1,gesture=False); m=root_mat(Am); u=Am['u']
        k=tl(t,ws(285)-.2,ws(286)); arm_to(Am,1,m@Vector((.35*u,-1.35*u,(3.2+3.6*k)*u)),1.0,base=(0,0,0)); upright(hb,Am,1)
        steam_p=hb.matrix_world.translation
        ride(Z,V,'M',t); fc(Z,'wow' if k>.5 else 'flat'); look_at(Z,steam_p,1.0)
        for k_ in 'AW': at(F[k_],t,'wow' if k>.5 else 'flat',look=steam_p if k>.3 else headw(Am))
        if k>.5:
            for H in (F['A'],F['W'],Z): H['root'].location.z+=.04*math.sin(min(1,(t-ws(286))/.25)*pi) if t>ws(286) else 0
        q=ease(t/DUR); camset((L(1.9,1.6,q),L(-1.0,-.6,q),L(1.5,1.45,q)),(L(.6,.7,q),2.4,L(2.15,2.6,k)),L(24,26,q),8)
    return dict(upd=upd)
SHOTS['HALWA']=s_HALWA
def s_EVERYONE():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); A=mk(ABBU_L,1.95,.1,-60,'abbu'); W_=mk(WALEED,-1.25,.75,90,'waleed'); Z=mk(AIZA,0,0,0,'aiza')
    g1=Vector((1.42,LB[1]-.5,1.55)); g2=Vector((1.42,LB[1]+.5,1.55))
    def upd(t):
        k=tl(t,ws(291),ws(294)); ka=tl(t,ws(291)-.1,ws(291)+.4)
        place(A,L(1.95,1.45,ka),L(.1,.75,ka),L(-60,180,ka)); legs0(A); blink(A,t); arm_to(A,1,g1+Vector((0,0,.03*math.sin(t*20))),ka,base=(0,0,0)); arm_to(A,-1,g1+Vector((.15,-.1,0)),ka,base=(0,0,0))
        A['root'].rotation_euler[0]=R(-10*ka+4*math.sin(t*18)*ka)
        kw=tl(t,ws(292)-.1,ws(292)+.45); xw=L(-1.25,1.45,kw); yw=L(.75,LB[1]+1.2,kw)
        if kw<1: walk_path(W_,[(-1.25,.75),(-1.0,LB[1]+1.2),(1.45,LB[1]+1.2)],t,ws(292)-.1,ws(292)+.45,ease_in=.05,ease_out_=.3,step=.7,arm=50)
        else: place(W_,1.45,LB[1]+1.2,0); legs0(W_)
        if kw>.6: arm_to(W_,1,g2,1.0,base=(0,0,0)); arm_to(W_,-1,g2+Vector((-.1,.12,0)),1.0,base=(0,0,0)); W_['root'].rotation_euler[0]=R(-8+4*math.sin(t*17))
        blink(W_,t)
        ride(Z,V,'D',t); arm_to(Z,1,g2+Vector((0,-.25,0)),1.0,base=(0,0,0)); arm_to(Z,-1,g1+Vector((0,.25,0)),1.0,base=(0,0,0)); Z['root'].rotation_euler[1]=R(5*math.sin(t*15))
        for H in (A,W_,Z): fc(H,'shout' if int(t*5+H['seed'])%2 else 'firm')
        V['root'].rotation_euler[0]=R(2.5*math.sin(t*19))*k
        q=ease(t/DUR); camset((L(5.6,4.5,q),L(1.55,1.65,q),L(2.3,2.05,q)),(1.3,LB[1],1.6),L(22,21,q),8)
    return dict(upd=upd)
SHOTS['EVERYONE']=s_EVERYONE
def s_WON():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); A=mk(ABBU_L,0,0,0,'abbu'); Z=mk(AIZA,0,0,0,'aiza'); W_=mk(WALEED,0,0,0,'waleed'); sparkles((.6,LB[1],2.7),.7,0,DUR,n=24,size=.04)
    def upd(t):
        ride(A,V,'D',t,grip=True); arms_up(A,1.0,t,spread=10,only=1); fc(A,'laugh'); ride(Z,V,'M',t); fc(Z,'sad'); crossed(Z,1.0); ride(W_,V,'B',t); fc(W_,'sad'); crossed(W_,1.0)
        A['root'].location.z+=.05*abs(math.sin(t*10))
        camset((3.4,-1.6,2.0),(.4,LB[1],1.75),22,8)
    return dict(upd=upd)
SHOTS['WON']=s_WON
def s_GEAR():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); A=mk(ABBU_L,0,0,0,'abbu'); Z=mk(AIZA,0,0,0,'aiza'); W_=mk(WALEED,0,0,0,'waleed'); G=abbu_gear(A,0.0)
    T=(ws(297),ws(299),ws(300))
    def upd(t):
        ride(A,V,'D',t,grip=True); fc(A,'firm'); ride(Z,V,'M',t); fc(Z,'flat'); ride(W_,V,'B',t); fc(W_,'flat')
        k=popk(t,T[0]); G['cap'].scale=(k,k,k); k=popk(t,T[1]); G['muf'].scale=(k,k,k); k=popk(t,T[2])
        for o in G['gl']: o.scale=(k,k,k)
        h=headw(A); camset((h.x+1.7,h.y-1.25,h.z+.05),(h.x,h.y,h.z-.45),30,8)
    return dict(upd=upd)
SHOTS['GEAR']=s_GEAR
def s_EYES():
    D=lane_lw(fogk=.93,fogd=20.0); V=cd70(LB[0],LB[1],0); A=mk(ABBU_L,0,0,0,'abbu'); G=abbu_gear(A,1.0)
    def upd(t):
        ride(A,V,'D',t,grip=True); fc(A,'firm'); blink(A,t)
        k=tl(t,ws(306)-.2,ws(309)); 
        for o in G['fr']: o.scale=(k,1,k)
        A['head'].rotation_euler[2]=R(14*math.sin(t*2.2))*tl(t,ws(309),ws(312))
        fog_k(L(.93,.99,k)); bpy.context.scene.world.mist_settings.depth=L(20.0,5.0,k)
        h=headw(A); f=Vector((1,0,0)); q=ease(t/DUR); camset((h.x+L(1.05,.75,q),h.y-.08,h.z+.02),(h.x,h.y,h.z+.0),L(36,42,q),8)
    return dict(upd=upd)
SHOTS['EYES']=s_EYES
def s_CTA():
    D=lane_lw(fogk=.95,fogd=16.0); V=cd70(LB[0],LB[1],0,lit=1.0); A=mk(ABBU_L,0,0,0,'abbu'); Z=mk(AIZA,0,0,0,'aiza'); W_=mk(WALEED,0,0,0,'waleed'); G=abbu_gear(A,1.0)
    tl_=point((0,0,0),0,(1,.2,.1),r=.2,shadow=False); cam=(5.6,-1.15,1.85)
    def upd(t):
        go=tl(t,ws(420),DUR+.6); d=9.0*go*go; x=LB[0]+d; bike_roll(V,x,LB[1],0,d)
        ride(A,V,'D',t,grip=True); ride(Z,V,'M',t); ride(W_,V,'B',t)
        lk=1-tl(t,ws(419),ws(420)+.15)
        for H in (A,Z,W_): look_at(H,cam,lk,maxyaw=85); fc(H,'smug' if H is not A else 'firm')
        if lk>0: Z['arm'][1].rotation_euler=(R(-150*lk),R(20*math.sin(t*10)),0)
        tl_.location=V['root'].matrix_world@Vector((-1.75,0,.86)); tl_.data.energy=60
        camset(cam,(L(.9,x+.4,go),LB[1],L(1.65,1.5,go)),L(24,26,go),8)
    return dict(upd=upd)
SHOTS['CTA']=s_CTA
# ================================================================ GT ROAD IN THE FOG
def road_fam(V,gear=True):
    A=mk(ABBU_L,0,0,0,'abbu'); Z=mk(AIZA,0,0,0,'aiza'); W_=mk(WALEED,0,0,0,'waleed'); G=abbu_gear(A,1.0,frost=.55) if gear else None
    return A,Z,W_,G
def ride3(V,A,Z,W_,t,bob=True):
    b=.012*math.sin(t*17) if bob else 0
    ride(A,V,'D',t,grip=True,bob=b); ride(Z,V,'M',t,bob=b); ride(W_,V,'B',t,bob=b)
def s_LEFT():
    D=road_lw(fogk=.97,fogd=13.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V)
    def upd(t):
        y=4.0+2.2*t; sw=math.sin(t*5.0)*tl(t,.3,1.6); x=.9+.45*sw; bike_roll(V,x,y,90+9*math.cos(t*5.0)*tl(t,.3,1.6),y)
        ride3(V,A,Z,W_,t); fc(A,'worry'); A['head'].rotation_euler[2]=R(-20*sw)
        for H_ in (W_,Z):
            for s_ in (1,-1): H_['arm'][s_].rotation_euler=(R(-12),0,0)
        sp=t<ws(315)-.05; tg=V['root'].matrix_world@Vector((1.2,2.6 if sp else -2.6,2.0))
        arm_to(W_,1 if sp else -1,tg,1.0,base=(0,0,0)); fc(W_,'shout'); speak(W_,t,313,316,gesture=False); look_at(W_,tg,.7)
        arm_to(Z,-1 if sp else 1,V['root'].matrix_world@Vector((1.4,-2.4 if sp else 2.4,1.8)),tl(t,ws(315),ws(315)+.2),base=(0,0,0)); fc(Z,'worry')
        camset((.9,y+3.9,2.3),(.9,y-.2,1.65),24,8)
    return dict(upd=upd)
SHOTS['LEFT']=s_LEFT
def s_GADHA():
    D=road_lw(fogk=.97,fogd=13.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V); Gd=donkey_cart(.6,14.5,-90)
    def upd(t):
        k=tl(t,.25,.75); y=8.0+2.0*t-1.0*k*k; x=.9+1.6*k; bike_roll(V,x,y,90-25*math.sin(min(1,k)*pi),y)
        ride3(V,A,Z,W_,t); gy=14.5-1.3*t; Gd['root'].location=(.6-.3*k,gy,0); donkey_trot(Gd,t,.8)
        Gd['head'].rotation_euler=(0,R(-20*k),R(25*k))
        for H in (A,Z,W_): fc(H,'scream'); look_at(H,(.6,gy+1.8,1.9),1.0,maxyaw=80)
        arm_to(W_,1,Vector((.6,gy+1.6,2.0)),1.0,base=(0,0,0))
        camset((x+3.0,y+1.3,1.75),(L(.6,.9,k),L(gy+.8,y+.8,k),1.55),20,8)
    return dict(upd=upd)
SHOTS['GADHA']=s_GADHA
def bulb_obj():
    e=empty((0,0,-9)); oico((0,0,.12),.11,M('#FFF2A8',.2,emit=7.0),e,sc=(1,1,1.15),sub=2); ocyl((0,0,-.01),.055,.08,M('#C9CED8',.3,metal=.8),e,rot=(0,0,0),seg=10)
    for k in range(8): a=k*pi/4; obox((math.cos(a)*.26,0,.12+math.sin(a)*.26),(.012,.012,.05),M('#FFE680',.3,emit=5),0,e,rot=(0,-a+pi/2,0))
    return e
def s_IDEA():
    D=road_lw(fogk=.97,fogd=13.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V); bl=bulb_obj(); bl_l=point((0,0,0),0,(1,.95,.7),r=.3,shadow=False)
    def upd(t):
        y=20+2.0*t; bike_roll(V,.9,y,90,y); ride3(V,A,Z,W_,t); fc(A,'firm' if t<ws(323) else 'smug'); fc(Z,'worry'); fc(W_,'worry')
        k=popk(t,ws(323)-.05); h=headw(A); bl.location=h+Vector((0,0,.75+.03*math.sin(t*6))); bl.scale=(k,k,k); bl.rotation_euler=(0,0,R(-90+35))
        bl_l.location=bl.location; bl_l.data.energy=120*min(1,k)
        A['head'].rotation_euler[0]=R(-10*tl(t,ws(323)-.1,ws(323)+.2))
        camset((h.x+.9,h.y+2.6,h.z+.25),(h.x,h.y,h.z+.25),26,8)
    return dict(upd=upd)
SHOTS['IDEA']=s_IDEA
def s_TRUCK():
    D=road_lw(fogk=.97,fogd=14.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V); T=truck_pk(.6,40,90)
    def upd(t):
        y=30+2.6*t+1.2*t*t; bike_roll(V,.9,y,90,y); ride3(V,A,Z,W_,t)
        ty=44.5+1.8*t; T['root'].location=(.6,ty,0)
        for w in T['wheels']: w.rotation_euler[1]=ty/.62
        for H in (A,Z,W_): fc(H,'happy'); look_at(H,(.6,ty-3.9,1.4),1.0)
        camset((2.1,y-3.4,2.2),(.6,ty-4.2,1.9),30,8)
    return dict(upd=upd)
SHOTS['TRUCK']=s_TRUCK
def s_FORTY():
    D=road_lw(fogk=.95,fogd=18.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V); T=truck_pk(.6,40,90)
    def upd(t):
        y=96+6.0*t; bike_roll(V,.9,y,90,y); ride3(V,A,Z,W_,t); ty=y+7.2; T['root'].location=(.6,ty,0)
        for w in T['wheels']: w.rotation_euler[1]=ty/.62
        for H in (A,Z,W_): fc(H,'bored'); look_at(H,(.6,ty-3.9,1.6),.8)
        A['head'].rotation_euler[0]+=R(8*tl(t,1.0,1.6)); fc(A,'dead')
        camset((6.0,y+1.2,1.9),(.7,y+1.6,1.7),24,8)
    return dict(upd=upd)
SHOTS['FORTY']=s_FORTY
def s_CLEARED():
    D=road_lw(fogk=.95,fogd=16.0,clear=0.0); V=cd70(.9,0,90,lit=1.0); A,Z,W_,G=road_fam(V); T=truck_pk(.6,40,90); S=D['S']
    def upd(t):
        k=tl(t,.1,1.7); y=180+5.0*t; bike_roll(V,.9,y,90,y); ride3(V,A,Z,W_,t); ty=y+7.2+3.5*t*t; T['root'].location=(.6+2.0*k,ty,0)
        fog_k(L(.95,.18,k)); w=bpy.context.scene.world; w.mist_settings.start=L(1.0,40.0,k); w.mist_settings.depth=L(16.0,120.0,k)
        S.data.energy=L(1.55,3.0,k)
        for H in (A,Z,W_): fc(H,'wow' if k>.5 else 'bored'); look_at(H,(0,y+20,4.0),k)
        for o in G['fr']: o.scale=(.55*(1-k),1,.55*(1-k))
        camset((-1.9,y-4.2,1.6),(.6,y+4.0,2.4),20,8)
    return dict(upd=upd)
SHOTS['CLEARED']=s_CLEARED
# ================================================================ GUJRANWALA (sunny)
def s_GUJ():
    D=guj_lw(); V=cd70(-.9,0,90,lit=0.0); A,Z,W_,G=road_fam(V); 
    for o in G['fr']: o.scale=(0,1,0)
    def upd(t):
        y=7.0+3.4*t; bike_roll(V,-.9,y,90,y); ride3(V,A,Z,W_,t)
        for H in (A,Z,W_): fc(H,'flat'); look_at(H,(0,14,7),.6)
        camset((L(1.5,1.2,t),L(-1.5,-1.2,t),.75),(0,14,L(5.3,5.6,t)),18,8)
    return dict(upd=upd)
SHOTS['GUJ']=s_GUJ
def s_YEH():
    D=guj_lw(); V=cd70(-.9,10.6,90,lit=0.0); A,Z,W_,G=road_fam(V)
    for o in G['fr']: o.scale=(0,1,0)
    def upd(t):
        bike_roll(V,-.9,10.6,90,10.6); ride3(V,A,Z,W_,t,bob=False); k=tl(t,.1,.5)
        G['muf'].location.z=-.55*A['u']*k
        for H in (A,Z,W_): fc(H,'shock'); look_at(H,(0,14,7.2),1.0,maxpitch=40)
        speak(A,t,346,348,gesture=False); fc(A,'shock') if t<ws(346) else None
        camset((1.7,13.3,1.9),(-.9,10.7,2.15),24,8)
    return dict(upd=upd)
SHOTS['YEH']=s_YEH
def s_JIAYAN():
    D=guj_lw(); Pw=mk(PEHLWAN,7.2,2.4,-60,'pehlwan'); ps=in_hand(Pw,1,lambda e: paratha_stack(e,8,.85)); ps.scale=(0,0,0)
    steam((7.4,6.0,1.35),0,DUR,n=12,seed=7,size=.09)
    def upd(t):
        standp(Pw,t,7.2,2.4,-60); speak(Pw,t,349,357,s=1,gesture=False); fc(Pw,'happy' if t<ws(355) else 'laugh'); u=Pw['u']; m=root_mat(Pw)
        if t<ws(352): arms_up(Pw,.55,t,spread=55); ps.scale=(0,0,0)
        else:
            k=popk(t,ws(355)-.1); ps.scale=(k,k,k) if k>0 else (0,0,0); arm_to(Pw,1,m@Vector((.7*u,-1.6*u,3.6*u)),tl(t,ws(352),ws(352)+.3),base=(0,0,0)); upright(ps,Pw,1)
            arm_to(Pw,-1,m@Vector((-.9*u,-1.5*u,3.3*u)),tl(t,ws(352),ws(352)+.3),base=(0,0,0))
        c1(t,Pw,yaw=10,dist=3.3,lens=24,tz=-.55,dz=-.2)
    return dict(upd=upd)
SHOTS['JIAYAN']=s_JIAYAN
def smog_phone():
    pe=empty((0,0,-9)); phone_screen(pe,[('SMOG',.05,'#FFFFFF',.17),('EMERGENCY',.03,'#FFE14A',.1),('All schools &',.022,'#FFFFFF',.01),('offices in Lahore',.022,'#FFFFFF',-.04),('CLOSED',.045,'#FF8A7A',-.13),('TODAY',.03,'#FFFFFF',-.19)],col='#C8372D',s=1.0,icon=None)
    return pe
def dhaba_fam():
    A=mk(ABBU_L,5.2,-.2,90,'abbu'); Z=mk(AIZA,4.6,-1.15,60,'aiza'); W_=mk(WALEED,4.5,.8,120,'waleed'); return A,Z,W_
def s_BUZZ():
    D=guj_lw(); V=cd70(1.6,-1.6,90); A,Z,W_=dhaba_fam(); G=abbu_gear(A,1.0); G['cap'].scale=(0,0,0); G['muf'].location.z=-.55*A['u']; pe=smog_phone()
    def upd(t):
        for H,p in ((A,(5.2,-.2,90)),(Z,(4.6,-1.15,60)),(W_,(4.5,.8,120))): standp(H,t,*p)
        k=tl(t,ws(361)-.3,ws(361)+.1); u=A['u']; m=root_mat(A); hpos=m@Vector((.35*u,-1.3*u,(2.9+.7*k)*u)); arm_to(A,1,hpos,1.0,base=(0,0,0))
        pe.location=A['arm'][1].matrix_world@Vector(hand_loc(A,1))+Vector((0,0,.02*math.sin(t*90)*(t>ws(361)))); pe.rotation_euler=(R(-15),R(4*math.sin(t*80)*(t>ws(361))),A['root'].rotation_euler[2]+pi)
        fc(A,'calm' if t<ws(362) else 'wow'); look_at(A,pe.location,k); fc(Z,'calm'); fc(W_,'calm'); look_at(Z,headw(A),1.0); look_at(W_,headw(A),1.0)
        h=headw(A); camset((h.x+2.0,h.y-.3,h.z-.35),(L(h.x+.3,pe.location.x,k),L(h.y-.1,pe.location.y,k),L(h.z-.6,pe.location.z,k)),L(26,34,k),8)
    return dict(upd=upd)
SHOTS['BUZZ']=s_BUZZ
def s_SMOG():
    D=guj_lw(); A,Z,W_=dhaba_fam(); G=abbu_gear(A,1.0); G['cap'].scale=(0,0,0); G['muf'].location.z=-.55*A['u']; pe=smog_phone()
    def upd(t):
        for H,p in ((A,(5.2,-.2,90)),(Z,(4.6,-1.15,60)),(W_,(4.5,.8,120))): standp(H,t,*p)
        u=A['u']; m=root_mat(A); arm_to(A,1,m@Vector((.3*u,-2.0*u,3.75*u)),1.0,base=(0,0,0))
        pe.location=A['arm'][1].matrix_world@Vector(hand_loc(A,1))+Vector((0,0,.34)); pe.rotation_euler=(R(8),0,A['root'].rotation_euler[2])
        k=tl(t,ws(370),ws(371)+.2); fc(A,'shock' if t>ws(371) else 'wow'); look_at(A,pe.location,1.0-k*.5)
        for H in (Z,W_): look_at(H,pe.location,1.0); fc(H,'shock' if t>ws(371) else 'calm')
        p=pe.location+Vector((0,0,.0)); nrm=Vector((math.sin(A['root'].rotation_euler[2]),-math.cos(A['root'].rotation_euler[2]),0))
        cp=p+nrm*L(.75,2.7,k)+Vector((0,0,L(.02,.3,k))); camset(tuple(cp),tuple(p.lerp(headw(A)+Vector((0,0,-.35)),k)),L(30,26,k),8)
    return dict(upd=upd)
SHOTS['SMOG']=s_SMOG
def s_CHUTTI():
    D=guj_lw(); A,Z,W_=dhaba_fam(); G=abbu_gear(A,1.0); G['cap'].scale=(0,0,0); G['muf'].location.z=-.55*A['u']
    def upd(t):
        for H,p in ((A,(5.2,-.2,90)),(Z,(4.6,-1.15,60)),(W_,(4.5,.8,120))): standp(H,t,*p)
        k=tl(t,.0,.8)
        for H in (Z,W_): look_at(H,headw(A),k); fc(H,'flat'); H['root'].rotation_euler[2]+=0
        speak(W_,t,373,376,gesture=False); fc(A,'smug'); A['head'].rotation_euler[1]=R(-8); look_at(A,headw(W_),.6)
        A['arm'][-1].rotation_euler=(R(-140),R(-20),0) if t>ws(375) else (0,0,0)
        camset((7.5,-.1,2.35),(4.85,-.15,2.0),22,8)
    return dict(upd=upd)
SHOTS['CHUTTI']=s_CHUTTI
def s_NOTHING():
    D=guj_lw(); Pw=mk(PEHLWAN,10.9,-2.5,150,'pehlwan'); ps=in_hand(Pw,1,lambda e: paratha_stack(e,8,1.5))
    A=mk(ABBU_L,8.6,-1.6,0,'abbu'); Z=mk(AIZA,7.0,-1.0,0,'aiza'); W_=mk(WALEED,10.2,-1.0,0,'waleed')
    tb=empty((8.6,-2.75,0)); obox((0,0,.74),(1.9,.42,.04),M('#C8372D',.45),.02,tb)
    for sx in (-1.8,1.8):
        for sy in (-.35,.35): obox((sx,sy,.37),(.03,.03,.37),M('#C8372D',.45),0,tb)
    for x in (7.0,8.6,10.2): pl=empty((x,-2.75,.78)); paratha_stack(pl,3,1.0)
    def upd(t):
        sitx(A,t,8.6,-1.6,0,seat=.52); sitx(Z,t,7.0,-1.0,0,seat=.52); sitx(W_,t,10.2,-1.0,0,seat=.52)
        for H in (A,Z,W_): fc(H,'sad'); look_at(H,(H['root'].location.x,-2.75,.8),1.0,maxpitch=40); H['root'].rotation_euler[0]=R(10)
        standp(Pw,t,10.9,-2.5,150); fc(Pw,'happy'); upright(ps,Pw,1); arm_to(Pw,1,root_mat(Pw)@Vector((.7*Pw['u'],-1.6*Pw['u'],3.2*Pw['u'])),1.0,base=(0,0,0))
        q=ease(t/DUR); camset((L(8.4,8.6,q),L(-7.2,-6.4,q),L(2.4,2.2,q)),(8.7,-1.8,1.25),L(20,23,q),8)
    return dict(upd=upd)
SHOTS['NOTHING']=s_NOTHING
# ================================================================ HOME AT 2 PM (sunny house)
def s_HOME():
    D=house_lw(sunny=True); V=cd70(7.5,-2.2,180); A,Z,W_,G=road_fam(V)
    for o in G['fr']: o.scale=(0,1,0)
    G['cap'].scale=(0,0,0); G['muf'].location.z=-.55*A['u']
    Am=mk(AMMI_L,-.2,1.6,58,'ammi')
    def upd(t):
        k=tl(t,0,1.9); x=L(7.5,2.4,k); bike_roll(V,x,-2.2+.2*k,180,7.5-x); ride3(V,A,Z,W_,t,bob=k<1)
        for H in (A,Z,W_): fc(H,'dead'); H['root'].rotation_euler[0]=R(10)
        place(Am,-.2,1.6,58); legs0(Am); blink(Am,t); crossed(Am,1.0); fc(Am,'firm' if t>ws(391) else 'flat'); look_at(Am,headw(A),1.0)
        q=ease(t/DUR); camset((L(-3.5,-3.2,q),L(-3.9,-3.6,q),2.2),(L(3.0,1.6,q),L(-1.0,-.2,q),1.6),L(19,21,q),8)
    return dict(upd=upd)
SHOTS['HOME']=s_HOME
def home_after(D,bilal=True):
    V=cd70(2.4,-2.0,180); A,Z,W_,G=road_fam(V); G['cap'].scale=(0,0,0); G['muf'].scale=(0,0,0)
    for o in G['gl']+G['fr']: o.scale=(0,0,0)
    Am=mk(AMMI_L,.6,1.2,-20,'ammi'); B_=mk(BILAL,*SEATS['W'],'bilal') if bilal else None
    return V,A,Z,W_,Am,B_
WSTAND=dict(W=(1.9,.2,30),Z=(3.4,.4,10),A=(4.6,.0,-20))
def s_HALWA2():
    D=house_lw(sunny=True); V,A,Z,W_,Am,B_=home_after(D); hb=empty((-.35,5.6,.97)); halwa_bowl(hb,1.4,empty=True); sp=empty((-.15,5.4,.98)); obox((0,0,.0),(.03,.12,.01),M('#C9CED8',.3,metal=.8),0,sp)
    def upd(t):
        for k_,H in (('W',W_),('Z',Z),('A',A)): standp(H,t,*WSTAND[k_]); fc(H,'wow' if t<ws(394) else 'shock'); look_at(H,headw(Am) if t<ws(394)+.2 else headw(B_),1.0)
        speak(W_,t,393,393,gesture=False)
        place(Am,.6,1.2,-20); legs0(Am); blink(Am,t); fc(Am,'flat'); speak(Am,t,394,398,s=-1,gesture=False); arm_to(Am,-1,headw(B_),tl(t,ws(394),ws(395)),base=(0,0,0)); look_at(Am,headw(W_),1.0)
        sitx(B_,t,*SEATS['W']); fc(B_,'happy'); look_at(B_,headw(Am),1.0)
        camset((.35,-3.2,1.9),(.55,2.4,1.75),20,8)
    return dict(upd=upd)
SHOTS['HALWA2']=s_HALWA2
def s_MAZAY():
    D=house_lw(sunny=True); V,A,Z,W_,Am,B_=home_after(D); hb=empty((-.35,5.6,.97)); halwa_bowl(hb,1.4,empty=True)
    spn=in_hand(B_,1,lambda e: obox((0,-.08,-.05),(.03,.02,.14),M('#C9CED8',.3,metal=.8),.01,e))
    def upd(t):
        sitx(B_,t,*SEATS['W']); fc(B_,'laugh'); speak(B_,t,399,403,s=-1,gesture=False); u=B_['u']; m=root_mat(B_)
        arm_to(B_,1,mouthw(B_,1.0,-.3),1.0-tl(t,ws(400),ws(400)+.2),base=(0,0,0)); upright(spn,B_,1)
        k=tl(t,ws(400),ws(401)); arm_to(B_,-1,m@Vector((-.6*u,-1.5*u,4.4*u)),k,base=(0,0,0)); look_at(B_,(-1.6,3.0,2.0),1.0)
        camset((-1.6,4.55,2.1),tuple(headw(B_)+Vector((0,0,-.45))),28,8)
    return dict(upd=upd)
SHOTS['MAZAY']=s_MAZAY
def s_TODAY():
    D=house_lw(sunny=True); V,A,Z,W_,Am,B_=home_after(D,bilal=False); B_=mk(BILAL,0,0,0,'bilal'); rz=razai(-4.6,-1.45,.48,'#2B58C9','#F2C14E',hx=.86,hy=.9,hz=.3)
    zz=[stext('Z',(0,0,-9),.16+.04*k,'#2B58C9') for k in range(3)]
    def upd(t):
        lie_bed(B_,-4.6,-2.4,.48,0,t,ph=0.0,sleep=True); fc(B_,'smile' if False else 'calm'); blink(B_,t,force=1); rz.scale=(1,1,1+.05*math.sin(t*1.6))
        for k,o in enumerate(zz): q=((t*.5+k/3)%1.0); o.location=(-4.4+.3*q,-.6+.2*q,1.3+1.1*q); o.scale=(1,1,1) if q<.9 else (0,0,0)
        for H,p in ((W_,(-3.0,-2.9,25)),(Z,(-4.2,-3.35,0)),(A,(-5.4,-3.3,-20))): standp(H,t,*p); fc(H,'flat'); look_at(H,(-4.6,-.6,.9),1.0); crossed(H,1.0)
        Am_=Am; place(Am_,-9,-9,0)
        q=ease(t/DUR); camset((L(-2.2,-2.6,q),L(1.5,1.1,q),L(2.6,2.4,q)),(-4.4,-1.6,L(1.0,.95,q)),L(20,23,q),8)
    return dict(upd=upd)
SHOTS['TODAY']=s_TODAY
def s_T_DONKEY():
    D=guj_lw(); G=donkey_cart(0,0,0)
    def upd(t):
        donkey_trot(G,t,.8); camset((4.6,-2.6,2.0),(2.2,0,1.6),26,8)
    return dict(upd=upd)
SHOTS['T_DONKEY']=s_T_DONKEY
