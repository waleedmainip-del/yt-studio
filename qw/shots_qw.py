# "Karachi family vs Quetta, minus 8": shots. Rig note: brow_r POSITIVE = angry slant, NEGATIVE = worried slant.
SEQ=[('HOOK', 0.0), ('H22', 3.067), ('HWAVE', 4.6), ('HCARD', 6.033), ('HQUETTA', 7.633), ('MONDAY', 8.5), ('INQ', 12.1), ('APP', 14.433), ('MINUS', 16.167), ('TEMP', 18.833), ('NAHI', 21.233), ('PACK', 22.7), ('ARMS', 26.867), ('PLANE', 28.9), ('AC', 31.167), ('DADI', 32.367), ('QHAI', 34.067), ('ZARAK', 35.133), ('MARA', 38.8), ('SIRF', 42.167), ('RULES', 42.7), ('RULE1', 46.0), ('FRIDGE', 49.933), ('RULE2', 51.933), ('KULFI', 54.633), ('RULE3', 56.433), ('PAANI', 58.5), ('WEDDING', 60.367), ('LOCALS', 64.067), ('OWNED', 65.533), ('GUESTS', 68.367), ('NOTBRIDE', 71.867), ('SAJJI', 75.367), ('REFUSE', 78.8), ('PAK', 80.433), ('ROTATE', 83.4), ('DESSERT', 86.7), ('ICE', 87.9), ('LOGIC', 89.733), ('POINT', 94.433), ('SKY', 95.533), ('AASMAN', 97.833), ('SNOW', 99.167), ('FLAKE', 103.167), ('BALL', 104.733), ('DAY3', 107.267), ('MINUS2', 109.6), ('FLEW', 112.433), ('CAPS', 115.2), ('ANDAY', 117.067), ('WALK', 118.8), ('GARMI', 122.467), ('SIBERIA', 124.9), ('DEKH', 127.033), ('RANG', 129.5), ('JUNE', 131.8), ('AAJAO', 134.1), ('CTA', 136.467)]
END=140.5
WI={'HOOK': 0, 'H22': 9, 'HWAVE': 13, 'HCARD': 18, 'HQUETTA': 23, 'MONDAY': 25, 'INQ': 36, 'APP': 41, 'MINUS': 46, 'TEMP': 54, 'NAHI': 61, 'PACK': 65, 'ARMS': 76, 'PLANE': 82, 'AC': 88, 'DADI': 92, 'QHAI': 97, 'ZARAK': 100, 'MARA': 109, 'SIRF': 119, 'RULES': 120, 'RULE1': 130, 'FRIDGE': 142, 'RULE2': 147, 'KULFI': 155, 'RULE3': 160, 'PAANI': 166, 'WEDDING': 171, 'LOCALS': 180, 'OWNED': 184, 'GUESTS': 191, 'NOTBRIDE': 201, 'SAJJI': 212, 'REFUSE': 222, 'PAK': 227, 'ROTATE': 235, 'DESSERT': 244, 'ICE': 247, 'LOGIC': 252, 'POINT': 267, 'SKY': 271, 'AASMAN': 277, 'SNOW': 281, 'FLAKE': 293, 'BALL': 297, 'DAY3': 306, 'MINUS2': 312, 'FLEW': 321, 'CAPS': 328, 'ANDAY': 334, 'WALK': 338, 'GARMI': 348, 'SIBERIA': 355, 'DEKH': 362, 'RANG': 369, 'JUNE': 376, 'AAJAO': 383, 'CTA': 390}
SHOTS={}
def s_T_LOUNGE():
    D=lounge_q(); A=mk(light(ABBU_Q),0,0,0,'abbu'); Am=mk(light(AMMI_Q),0,0,0,'ammi'); W=mk(WALEED,0,0,0,'waleed'); Dd=mk(DADI_Q,0,0,0,'dadi')
    def upd(t):
        for H,(x,y) in zip((Dd,Am,A,W),LQ['SEAT']): sitx(H,t,x,y,0,seat=.58); fc(H,'calm')
        D['fan'].rotation_euler[2]=t*9
        cam2(t,(0,-4.2,2.0),(0,-3.6,1.9),(0,3.0,1.35),20)
    return dict(upd=upd)
SHOTS['T_LOUNGE']=s_T_LOUNGE
def s_T_TARMAC():
    D=tarmac_q(); A=mk(ABBU_Q,-.3,-2.3,0,'abbu',z=2.9); Dd=mk(DADI_Q,.35,-2.4,0,'dadi',z=2.9); Z=mk(ZARAK,TQ['ZK'][0],TQ['ZK'][1],180,'zarak'); shawl_on(Z,'#8A6A4A','#E6DCC6','zs'); pakol(Z)
    PA=karachi_armour(A,'#C8372D',caps=('#3A4A6A','#E8742A')); PD=karachi_armour(Dd,'#6A4C93',caps=('#7A1F2E','#2E8A4A','#F2C14E'),muff='#E8742A')
    def upd(t):
        standp(A,t,-.3,-2.3,0); standp(Dd,t,.35,-2.4,0); standp(Z,t,TQ['ZK'][0],TQ['ZK'][1],180); starfish(A,t); starfish(Dd,t); fc(Z,'happy'); snow_upd(D['snow'],t,(0,-6))
        D['door'].rotation_euler[2]=R(-150)
        cam2(t,(4.5,-15.5,1.6),(4.0,-14.5,1.6),(0,-4.5,2.4),22)
    return dict(upd=upd)
SHOTS['T_TARMAC']=s_T_TARMAC
def _tcam(name,build,cam,tg,lens,people=()):
    def s():
        D=build(); P=[(mk(C,x,y,rz,'p%d'%i),(x,y,rz)) for i,(C,x,y,rz) in enumerate(people)]
        def upd(t):
            for H,(x,y,rz) in P: standp(H,t,x,y,rz)
            if 'flames' in D: fire_upd(D,t)
            if D.get('snow'): snow_upd(D['snow'],t,(tg[0],tg[1]-2))
            camset(cam,tg,lens,8)
        return dict(upd=upd)
    SHOTS[name]=s
_tcam('T_GHAR1',ghar_q,(1.5,-8.3,2.3),(0,-1,1.5),20,((ZARAK,1.5,-3.5,180),(WALEED,-1.0,-4.2,150)))
_tcam('T_GHAR2',ghar_q,(-3.2,.55,1.75),(-4.9,4.4,1.1),22,((AMMI_Q,-4.6,3.0,180),))
_tcam('T_GHAR3',ghar_q,(.2,.55,1.7),(3.6,4.2,.7),19,((ABBU_Q,2.2,4.2,0),))
_tcam('T_GHAR4',ghar_q,(8.6,.5,1.65),(8.8,3.4,1.15),24,((WALEED,8.3,2.3,180),))
_tcam('T_SH1',shaadi_q,(0,-7.6,2.3),(0,8,2.0),19,((ZARAK,-1.6,-2.5,180),(AGHA,1.5,-3.0,180)))
_tcam('T_SH2',shaadi_q,(5.2,-7.2,1.9),(9.2,-3.2,1.0),24,((SAJJIW,11.0,-2.2,60),(ABBU_Q,7.6,-3.4,-80)))
_tcam('T_SH3',shaadi_q,(0,4.5,2.2),(0,-9,2.2),22,((ZARAK,-1.6,-2.5,0),))
_tcam('T_EXIT',exit_q,(1.5,-6.5,1.8),(0,5,2.4),19,((WALEED,0,1.0,0),(UNCLE_K,3.0,.4,-30)))
_tcam('T_WEL',tarmac_q,(-33,-20,2.2),(-33,-34,3.4),26)
# ================================================================ common helpers (qw)
def setm(H,x,y,rz): H['mark']=(x,y,rz); return H
def card_held(e,s=1.0):
    obox((0,-.06,.14*s),(.2*s,.012,.15*s),M('#F6ECD2',.45),.01,e); obox((0,-.074,.14*s),(.17*s,.004,.12*s),M('#B8232E',.5),.004,e)
    for q in (-1,1): obox((0,-.08,(.14+q*.09)*s),(.14*s,.003,.006*s),M('#E6B93A',.3,metal=.8),0,e)
def fam_home(cap=True):
    A=mk(light(ABBU_Q),0,0,0,'abbu'); Am=mk(light(AMMI_Q),0,0,0,'ammi'); W_=mk(WALEED,0,0,0,'waleed'); Dd=mk(DADI_Q,0,0,0,'dadi')
    if cap: monkey_cap(Dd,'#7A1F2E',name='dmc')
    return A,Am,W_,Dd
def fam_q(extra=False,dadi_wrap=False):
    """the family in Quetta: puffers, stacked monkey caps, mufflers. Waleed keeps his hair (teal puffer + big muffler). extra = wedding layers"""
    A=mk(ABBU_Q,0,0,0,'abbu'); Am=mk(AMMI_Q,0,0,0,'ammi'); W_=mk(WALEED,0,0,0,'waleed'); Dd=mk(DADI_Q,0,0,0,'dadi'); G={}
    G['A']=karachi_armour(A,'#C8372D',caps=('#3A4A6A',),muff='#F2C14E',glove='#2A2C30',blanket=('#2B58C9','#F2C14E') if extra else None,name='ka')
    G['Am']=karachi_armour(Am,'#2E8A4A',caps=('#C2378A',),muff='#F2C14E',glove='#7A1F2E',blanket=('#7A3A8A','#F2C14E') if extra else None,name='km')
    G['W']=karachi_armour(W_,'#16909E',caps=(),muff='#E8742A',glove='#22283A',name='kw')
    if extra: G['pil']=pillow_belly(A); G['hb']=in_hand(W_,1,lambda e: hotbottle(e,1.5))
    if dadi_wrap=='cape': G['D']=karachi_armour(Dd,'#6A4C93',caps=(),muff='#2E8A4A',glove='#5A3A22',name='kd'); G['rzc']=razai_cape(Dd)
    elif dadi_wrap: G['rz']=razai_wrap(Dd)
    else: G['D']=karachi_armour(Dd,'#6A4C93',caps=('#7A1F2E','#F2C14E'),muff='#2E8A4A',glove='#5A3A22',name='kd')
    return A,Am,W_,Dd,G
def stiff(H,t,x,y,rz,m='cold',k=1.0,shv=1.0,ang=20):
    """standing in Karachi armour: stiff arms held off the body (ang; 46 = full starfish), shivering"""
    standp(H,t,x,y,rz); starfish(H,t,k,ang=ang); fc(H,m)
    if shv: H['root'].rotation_euler[1]=R(1.5*shv*math.sin(t*44+H['seed'])); H['head'].rotation_euler[2]+=R(1.4*shv*math.sin(t*39))
def away(*Hs):
    for H in Hs: place(H,0,40,0); H['root'].location[2]=-30
def stair_pos(k):
    """(y,z) of air-stair step k (0 = first step under the platform)"""
    tx,ty,tz=TQ['TOP']; return ty-.9-.42*k-.21, tz-(k+1)*tz/14.5
def zarak(x,y,rz,name='zarak',z=0.0):
    Z=mk(ZARAK,x,y,rz,name,z=z); shawl_on(Z,'#8A6A4A','#E6DCC6',name+'sh'); pakol(Z,'#7A6A4A',name+'pk'); chin_beard(Z); Z['mark']=(x,y,rz); return Z
# ================================================================ HOOK: the card on the table
def s_HOOK():
    D=lounge_q(); A,Am,W_,Dd=fam_home(); P=(Dd,Am,A,W_); t5=ws(5)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; q=ease(t/DUR); cp=(0,L(-2.3,-1.5,q),L(1.25,1.3,q)); camset(cp,(0,3.3,L(1.5,1.55,q)),L(21,24,tl(t,t5,t5+.3)),8)
        for i,H in enumerate(P):
            x,y=LQ['SEAT'][i]; sitx(H,t,x,y,0,seat=.58); k=tl(t,t5-.1+.05*i,t5+.2+.05*i)
            if k>0: look_at(H,cp,k,maxyaw=60,maxpitch=30); arms_up(H,k,t,spread=16,jig=9); fc(H,'scream' if k>.45 else 'worry'); H['root'].location[2]+=.07*k*abs(math.sin(t*11+i))
            else: look_at(H,(0,1.7,.5),1.0,maxpitch=40); fc(H,'worry'); blink(H,t)
    return dict(upd=upd)
SHOTS['HOOK']=s_HOOK
def s_H22():
    D=lounge_q(card=False); Dd=mk(DADI_Q,2.3,2.9,-8,'dadi'); monkey_cap(Dd,'#7A1F2E',name='dmc'); blanket_on(Dd,'#2B58C9','#F2C14E'); breath(Dd,0,6,every=.9,size=.06)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(Dd,t,2.3,2.9,-8); shiver(Dd,t,1.3); fc(Dd,'cold'); blink(Dd,t)
        q=ease(t/DUR); camset((L(2.35,2.4,q),L(-.5,-.1,q),1.7),(2.95,4.4,1.95),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['H22']=s_H22
def s_HWAVE():
    D=lounge_q(card=False); A=mk(light(ABBU_Q),-5.0,2.6,172,'abbu'); Am=mk(light(AMMI_Q),-2.2,2.6,-172,'ammi'); muffler_low(A,'#2E4A7A'); gloves_on(Am,'#C8372D'); tk=ws(15)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(A,t,-5.0,2.6,172); standp(Am,t,-2.2,2.6,-172); shiver(A,t,1.1); shiver(Am,t,1.1); k=tl(t,tk-.1,tk+.2)
        look_at(A,headw(Am),k,maxyaw=85); look_at(Am,headw(A),k,maxyaw=85); fc(A,'shock' if k>.3 else 'worry'); fc(Am,'shock' if k>.3 else 'worry')
        q=ease(t/DUR); camset((-3.6,L(-2.3,-1.7,q),2.55),(-3.6,4.4,1.85),L(29,31,q),8)
    return dict(upd=upd)
SHOTS['HWAVE']=s_HWAVE
def s_HCARD():
    D=lounge_q(); tx,ty,tz=LQ['TABLE']; fm=M('#EAF6FF',.2,spec=1.0,emit=.45,alpha=.8); FR=[]
    for k in range(54): a=k*2.4; rr=.2+.0065*k; FR.append(oico((tx+rr*math.cos(a)*1.5,ty-.05+rr*math.sin(a)*1.0,tz+.016),.016+.012*((k*7)%5)/4,fm,sc=(1,1,.25),sub=1,smooth=False))
    puff((tx,ty-.05,tz+.06),.25,size=.16,n=9,col=M('#EAF6FF',.9,alpha=.28),rise=.1,life=1.8,seed=4)
    def upd(t):
        for k,o in enumerate(FR): g=popk(t,.1+.018*k); o.scale=(g*1.5,g*1.5,.3*g)
        D['card'].location[2]=tz+.012+.012*abs(math.sin(t*38))*(1-tl(t,.5,1.1)); q=ease(t/DUR)
        camset((0,L(.72,.9,q),L(1.62,1.45,q)),(0,ty-.04,tz),L(21,24,q),8)
    return dict(upd=upd)
SHOTS['HCARD']=s_HCARD
def s_HQUETTA():
    D=tarmac_q(flakes=150); wx,wy=TQ['WEL']
    def upd(t):
        snow_upd(D['snow'],t*2.4,(wx+1,wy+7),wind=(.45,0)); q=ease_out(t/.55); SHAKE[0]=.025*(1-tl(t,.25,.9))
        camset((wx+1.1,wy+L(18,13.2,q),L(2.7,2.2,q)),(wx+1.1,wy,3.25),L(23,25,q),8)
    return dict(upd=upd)
SHOTS['HQUETTA']=s_HQUETTA
# ================================================================ KARACHI: the card arrives
MA=(0,1.15,0); MAM=(-1.0,1.75,-28); MD=(1.0,1.8,28)
def home3(D):
    A,Am,W_,Dd=fam_home(); cd=in_hand(A,1,lambda e: card_held(e,1.3)); return A,Am,W_,Dd,cd
def home3_upd(D,t,A,Am,W_,Dd,cd,mA='happy',mO='calm',read=1.0):
    D['fan'].rotation_euler[2]=t*9; standp(A,t,*MA); standp(Am,t,*MAM); standp(Dd,t,*MD); sitx(W_,t,LQ['SEAT'][3][0],LQ['SEAT'][3][1],0,seat=.58)
    phone_up(A,1,read,h=3.55,fw=1.2,sx=.25); upright(cd,A,1,tilt=-12); cp=handw(A,1)+Vector((0,0,.2))
    fc(A,mA); look_at(A,cp,read,maxpitch=40); blink(A,t)
    for H in (Am,Dd): fc(H,mO); look_at(H,cp,1.0,maxyaw=70,maxpitch=35); blink(H,t)
    fc(W_,'calm'); look_at(W_,headw(A),.8); blink(W_,t)
def s_MONDAY():
    D=lounge_q(card=False); A,Am,W_,Dd,cd=home3(D)
    def upd(t):
        home3_upd(D,t,A,Am,W_,Dd,cd,mA='happy',mO='happy' if t>ws(31) else 'calm'); q=ease(t/DUR)
        camset((L(.5,.25,q),L(-2.9,-2.2,q),L(1.7,1.62,q)),(0,1.35,1.5),L(25,28,q),8)
    return dict(upd=upd)
SHOTS['MONDAY']=s_MONDAY
def s_INQ():
    D=lounge_q(card=False); A,Am,W_,Dd,cd=home3(D); t1=ws(38)-.06; t2=ws(40)-.06
    def upd(t):
        st=0 if t<t1 else (1 if t<t2 else 2); m=('calm','worry','shock')[st]; home3_upd(D,t,A,Am,W_,Dd,cd,mA=m,mO=m,read=1.0 if st<2 else .0)
        if st==2:
            for H in (A,Am,Dd): look_at(H,(0,-3,1.6),1.0)
        d=(2.5,1.95,2.3)[st]; lens=(34,38,30)[st]; h=headw(A); kk=tl(t,(0,t1,t2)[st],(0,t1,t2)[st]+.6)
        camset((h.x+.1,h.y-d*(1-.05*kk),h.z+.05),(h.x,h.y,h.z-.2),lens,8)
    return dict(upd=upd)
SHOTS['INQ']=s_INQ
def s_APP():
    D=lounge_q(card=False); A,Am,W_,Dd=fam_home(); pe=empty((0,0,0))
    phone_screen(pe,[('QUETTA',.036,'#FFFFFF',.16),('-8°C',.09,'#FFFFFF',.03),('SNOW',.04,'#BFE2FF',-.09),('FEELS LIKE -14',.02,'#DDEBFF',-.16)],col='#1B3F8F',s=1.0,icon=None)
    for o in pe.children:
        if o.type=='FONT': o['keep']=1
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(A,t,*MA); standp(Am,t,*MAM); standp(Dd,t,*MD); sitx(W_,t,LQ['SEAT'][3][0],LQ['SEAT'][3][1],0,seat=.58)
        for H in (Am,Dd,W_): fc(H,'worry'); blink(H,t)
        fc(A,'shock'); hold_phone(A,1,1.0); hp_=handw(A,1); pe.location=hp_+Vector((-.14,-.05,.2)); pe.rotation_euler=(R(-10),0,R(8))
        k=ease(t/1.3); f=Vector((math.sin(R(8)),-math.cos(R(8)),0)); c=pe.location+f*L(1.6,.95,k)+Vector((0,0,.28-.1*k)); camset(tuple(c),tuple(pe.location),L(34,40,k),8)
    return dict(upd=upd)
SHOTS['APP']=s_APP
def s_MINUS():
    D=lounge_q(card=False); A,Am,W_,Dd=fam_home(); ph=phone_of(A,1); setm(W_,1.35,1.3,35)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(A,t,*MA); at(W_,t,'flat',look=headw(A)); standp(Am,t,*MAM); standp(Dd,t,*MD)
        for H in (Am,Dd): fc(H,'worry'); look_at(H,headw(A),1.0); blink(H,t)
        k=tl(t,ws(48)-.1,ws(48)+.15); sh=math.sin(t*26)*tl(t,ws(49),ws(49)+.2)*(1-tl(t,ws(52),ws(53)))
        phone_up(A,1,1.0,h=3.7+.25*sh,fw=1.15,sx=.3); upright(ph,A,1,tilt=-15); speak(A,t,46,53,s=-1,gesture=False); look_at(A,handw(A,1)+Vector((0,0,.15)),1.0,maxpitch=40)
        if t<ws(46): fc(A,'worry')
        A['arm'][-1].rotation_euler=(R(-70*k),R(20*k),0)
        c2(t,A,W_,frm=(0,-1),lens=30,fit=1.05,dz=.05,tz=-.45)
    return dict(upd=upd)
SHOTS['MINUS']=s_MINUS
def s_TEMP():
    D=lounge_q(card=False); A,Am,W_,Dd=fam_home(); ph=phone_of(A,1); setm(W_,1.35,1.3,35)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(A,t,*MA); standp(Am,t,*MAM); standp(Dd,t,*MD); phone_up(A,1,.6,h=3.3,fw=1.1,sx=.3); upright(ph,A,1,tilt=-15); fc(A,'firm'); look_at(A,headw(W_),1.0)
        at(W_,t); speak(W_,t,54,60,s=1,base=-50); look_at(W_,headw(A),1.0)
        if t<ws(54): fc(W_,'flat')
        c1(t,W_,yaw=-28,dist=2.5,lens=34,tz=-.3)
    return dict(upd=upd)
SHOTS['TEMP']=s_TEMP
def s_NAHI():
    D=lounge_q(card=False); A,Am,W_,Dd=fam_home(); setm(W_,1.35,1.3,35)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; standp(A,t,0,1.15,10); standp(Am,t,-2.2,2.3,-30); standp(Dd,t,2.3,2.4,30); at(W_,t,'flat',look=headw(A)); speak(A,t,61,64,s=-1,gesture=False); pointw(A,1,headw(A)+Vector((-1.6,-.3,1.3)),tl(t,ws(61)-.05,ws(61)+.15))
        fc(A,'shout' if ws(61)-.05<t<ws(64)+.3 else 'firm'); crossed(A,tl(t,ws(64)+.35,ws(64)+.6)) if t>ws(64)+.35 else None
        h=headw(A); q=ease(t/DUR); camset((h.x+.7,h.y-L(2.9,2.6,q),1.05),(h.x-.15,h.y+.1,h.z+.12),24,8)
    return dict(upd=upd)
SHOTS['NAHI']=s_NAHI
def s_PACK():
    D=lounge_q(card=False); A,Am,W_,Dd=fam_home(cap=False); cx,cy=-.3,.3; SC=suitcase(cx,cy,0,'#2B58C9',1.5); SW=[]; CP=[]
    cols=['#C8372D','#F2C14E','#2E8A4A','#6A4C93','#E8742A','#16909E','#C2378A','#3A4A6A','#D9A230','#7A1F2E','#2B58C9','#8A5A3A']
    for k,c in enumerate(cols): SW.append(obox((cx+.04*math.sin(k*2.3),cy,.74+k*.165),(.5,.36,.08),M(c,.95,kind='fabric',sc=.5),.06,rot=(0,0,R(8*math.sin(k*1.7)))))
    for k,c in enumerate(('#7A1F2E','#2E8A4A','#F2C14E')): e=monkey_cap(Dd,c,big=1.0+.14*k,name='pc%d'%k); CP.append(e)
    t3=ws(73)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9; SC['lid'].rotation_euler[0]=R(100)
        place(Am,cx-1.35,cy+.05,-90); legs0(Am); Am['root'].location[2]=Am['z0']+.008; Am['root'].rotation_euler[0]=R(6); fc(Am,'firm'); blink(Am,t)
        arm_to(Am,1,Vector((cx-.35,cy-.15,1.35+.45*abs(math.sin(t*8)))),1.0,base=(0,0,0)); arm_to(Am,-1,Vector((cx-.35,cy+.2,1.2+.4*abs(math.cos(t*8)))),1.0,base=(0,0,0)); look_at(Am,(cx,cy,1.6),1.0)
        for k,o in enumerate(SW):
            g=popk(t,.2+k*(t3-.45)/len(SW)); o.scale=(g,g,g); o.location[2]=.74+k*.165+.5*max(0,1-g)
        standp(Dd,t,cx+1.75,cy+.35,20); fc(Dd,'calm' if t<t3 else 'dead'); blink(Dd,t); n=sum(1 for k in range(3) if t>t3+.05+k*.22)
        for k,e in enumerate(CP): g=popk(t,t3+.05+k*.22); e.scale=(g,g,g)
        Dd['head'].rotation_euler[0]=R(3*n); Dd['root'].location[2]-=.02*n
        sitx(A,t,LQ['SEAT'][1][0],LQ['SEAT'][1][1],0,seat=.58); fc(A,'worry'); look_at(A,(cx,cy,1.8),1.0); sitx(W_,t,LQ['SEAT'][3][0],LQ['SEAT'][3][1],0,seat=.58); fc(W_,'worry'); look_at(W_,(cx,cy,1.8),1.0)
        q=ease(t/DUR); camset((L(-.1,.15,q),L(-4.6,-4.2,q),L(1.5,1.8,q)),(cx+.2,cy,L(1.25,1.6,q)),L(19,20,q),8)
    return dict(upd=upd)
SHOTS['PACK']=s_PACK
def s_ARMS():
    D=lounge_q(card=False); W_=mk(WALEED,0,-1.5,0,'waleed'); puffer(W_,'#16909E',name='wp'); muffler_low(W_,'#E8742A'); tf=ws(79)
    def upd(t):
        D['fan'].rotation_euler[2]=t*9
        if t<tf:
            standp(W_,t,0,-1.5,0); starfish(W_,t,1.0,ang=46); face(W_,mouth='strain',brow=.03,brow_r=8,eyes=.9); W_['arm'][1].rotation_euler[0]=R(-24*abs(math.sin(t*7))); W_['root'].rotation_euler[1]=R(7*math.sin(t*3.5))
        else:
            faintp(W_,t,tf,0,-1.5,0,spr=46); fc(W_,'shock')
        kf=tl(t,tf,tf+.4); q=ease(t/DUR); camset((L(.4,.3,q),L(-5.1,-5.3,q),L(1.5,1.9,kf)),(0,L(-1.5,-.8,kf),L(1.25,.5,kf)),L(26,25,q),8)
    return dict(upd=upd)
SHOTS['ARMS']=s_ARMS
# ================================================================ QUETTA AIRPORT
def door_fam():
    A,Am,W_,Dd,G=fam_q(); tz=TQ['TOP'][2]
    for H in (A,Am,W_,Dd): H['z0']=tz
    return A,Am,W_,Dd,G
def s_PLANE():
    D=tarmac_q(); A,Am,W_,Dd,G=door_fam(); to=ws(85)-.1
    def upd(t):
        k=tl(t,to,to+.55); D['door'].rotation_euler[2]=R(-155*k); snow_upd(D['snow'],t,(0,-7),wind=(.25,0))
        stiff(Dd,t,.0,L(-.6,-2.0,tl(t,to+.45,to+1.1)),0,'calm',shv=0); stiff(W_,t,.0,.4,0,'calm',shv=0); away(A,Am)
        q=ease(t/DUR); camset((L(5.5,3.4,q),L(-14.5,-11.5,q),L(1.2,1.5,q)),(L(1.0,0,q),-2.2,L(3.2,3.7,q)),L(22,30,q),8)
    return dict(upd=upd)
SHOTS['PLANE']=s_PLANE
def s_AC():
    D=tarmac_q(flakes=170); A,Am,W_,Dd,G=door_fam(); breath(Dd,0,5,every=.5,size=.07)
    def upd(t):
        D['door'].rotation_euler[2]=R(-155); snow_upd(D['snow'],t*3,(0,-4),wind=(0,.55),zmin=2.0)
        stiff(Dd,t,.0,-2.2,0,'shout',shv=1.6); speak(Dd,t,88,91,gesture=False); Dd['root'].rotation_euler[0]=R(-7)
        pointw(Dd,-1,Vector((-.9,1.0,5.6)),tl(t,ws(89)-.05,ws(89)+.15))
        stiff(W_,t,-.25,-.55,0,'shock'); away(A,Am)
        h=headw(Dd); q=ease(t/DUR); SHAKE[0]=.012; camset((h.x+.6,h.y-L(2.9,2.5,q),h.z+.12),(h.x,h.y,h.z-.3),30,8)
    return dict(upd=upd)
SHOTS['AC']=s_AC
def s_DADI():
    D=tarmac_q(flakes=120); A,Am,W_,Dd,G=door_fam(); breath(W_,0,5,every=.8)
    def upd(t):
        D['door'].rotation_euler[2]=R(-155); snow_upd(D['snow'],t*2,(0,-4),wind=(0,.4),zmin=2.0); SHAKE[0]=0
        stiff(Dd,t,.45,-2.45,0,'cold',shv=1.4); look_at(Dd,headw(W_),.9)
        stiff(W_,t,-.45,-1.35,0,'flat',shv=.5); speak(W_,t,92,96,gesture=False); look_at(W_,headw(Dd),1.0); away(A,Am)
        h=headw(W_); q=ease(t/DUR); camset((h.x-.25,h.y-L(2.9,2.6,q),h.z+.1),(h.x+.3,h.y,h.z-.25),30,8)
    return dict(upd=upd)
SHOTS['DADI']=s_DADI
def s_QHAI():
    D=tarmac_q(flakes=120); A,Am,W_,Dd,G=door_fam(); Z=zarak(*TQ['ZK'],180)
    def upd(t):
        D['door'].rotation_euler[2]=R(-155); snow_upd(D['snow'],t*2,(0,-8),wind=(0,.3)); SHAKE[0]=0
        stiff(Dd,t,.45,-2.45,0,'cold'); stiff(W_,t,-.45,-2.3,0,'cold',shv=.5); speak(W_,t,97,99,gesture=False); away(A,Am)
        at(Z,t,'happy'); wave_hi(Z,t,.3,s=1,dur=3)
        q=ease(t/DUR); camset((0,-1.15,L(5.6,5.9,q)),(.5,-13,L(1.2,.8,q)),L(17,16,q),8)
    return dict(upd=upd)
SHOTS['QHAI']=s_QHAI
def s_ZARAK():
    D=tarmac_q(flakes=110); Z=zarak(*TQ['ZK'],180); breath(Z,0,6,every=1.5,size=.055); zx,zy=TQ['ZK']
    def upd(t):
        snow_upd(D['snow'],t,(zx,zy),wind=(.2,0)); at(Z,t,'happy'); blink(Z,t); Z['root'].rotation_euler[2]=R(180+4*math.sin(t*.8))
        q=ease(t/(DUR*.8)); h=headw(Z); camset((zx+.5,zy+L(3.0,3.4,q),L(.45,1.75,q)),(zx,zy,L(.35,h.z-.25,q)),L(30,32,q),8)
    return dict(upd=upd)
SHOTS['ZARAK']=s_ZARAK
def s_MARA():
    D=tarmac_q(flakes=110); Z=zarak(*TQ['ZK'],180); breath(Z,0,6,every=.7,size=.055); zx,zy=TQ['ZK']
    def upd(t):
        snow_upd(D['snow'],t,(zx,zy),wind=(.2,0)); at(Z,t); speak(Z,t,109,118,gesture=False); k=tl(t,ws(110)-.1,ws(110)+.25)*(1-tl(t,ws(116)-.25,ws(116)))
        spread(Z,k,ang=64,fw=-28); Z['head'].rotation_euler[0]=R(-14*k)
        k2=tl(t,ws(116)-.1,ws(116)+.12); Z['arm'][1].rotation_euler=(R(L(Z['arm'][1].rotation_euler[0]/R(1),-150,k2)),R(L(Z['arm'][1].rotation_euler[1]/R(1),-14,k2)),0)
        if t<ws(109) or t>ws(118)+.25: fc(Z,'happy')
        c1(t,Z,yaw=10,dist=3.3,lens=32,tz=-.45)
    return dict(upd=upd)
SHOTS['MARA']=s_MARA
def s_SIRF():
    D=tarmac_q(flakes=110); A,Am,W_,Dd,G=fam_q(); F=((W_,12),(Am,9),(A,6),(Dd,3))
    for H,k in F: H['z0']=stair_pos(k)[1]; breath(H,0,3,every=.5,size=.05)
    def upd(t):
        snow_upd(D['snow'],t,(0,-6)); D['door'].rotation_euler[2]=R(-155)
        for i,(H,k) in enumerate(F):
            y,z=stair_pos(k); stiff(H,t,(-.28,.28,-.28,.28)[i],y,0,'shock',shv=1.0,ang=14); H['root'].location[2]+=.1*math.sin(min(1,t/.25)*pi)
        q=ease_out(t/.4); camset((.1,L(-12.8,-12.0,q),1.9),(0,-5.6,2.5),L(34,40,q),8)
    return dict(upd=upd)
SHOTS['SIRF']=s_SIRF

# ================================================================ AGHA JAAN'S HOUSE: the rules
def fsit(H,t,x,y,rz,seat=.26,spl=36):
    sitx(H,t,x,y,rz,seat=seat)
    for s in (1,-1): H['leg'][s].rotation_euler[2]=R(s*spl)
def agha(x,y,rz,name='agha'):
    G_=mk(AGHA,x,y,rz,name); shawl_on(G_,'#5A4632','#E6DCC6',name+'sh'); G_['mark']=(x,y,rz); return G_
def s_RULES():
    D=ghar_q(); A,Am,W_,Dd,G=fam_q(); Z=zarak(0,0,0); pts=[(3.0,-8.5),(2.4,-6.2),(.5,-3.4),(0,-1.2),(0,1.2)]
    for H in (Dd,A,Am,W_): breath(H,0,6,every=.9,size=.05)
    def upd(t):
        walk_path(Z,pts,t,-4.2,3.8,step=.5); fc(Z,'happy'); blink(Z,t)
        for i,H in enumerate((Dd,A,Am,W_)):
            walk_path(H,pts,t,-2.9+i*.95,5.1+i*.95,step=.3,arm=0); starfish(H,t,1.0,ang=24); H['root'].rotation_euler[1]=R(6*math.sin(t*9+i*1.3)); fc(H,'cold'); blink(H,t); H['head'].rotation_euler[2]=R(22*math.sin(t*1.7+i))
        q=ease(t/DUR); camset((L(-4.3,-3.9,q),L(-2.9,-2.5,q),L(1.9,1.7,q)),(L(1.9,1.4,q),-6.2,1.25),L(21,23,q),8)
    return dict(upd=upd)
SHOTS['RULES']=s_RULES
KZ=(-4.8,3.9,-58); KA=(-3.55,3.55,-48)
def kitchen(D,milk=True,swap=False):
    zp,ap=(KZ,KA) if not swap else ((-3.5,3.7,-40),(-4.85,3.85,-58))
    Z=zarak(*zp); Am=mk(AMMI_Q,ap[0],ap[1],ap[2],'ammi'); karachi_armour(Am,'#2E8A4A',caps=('#C2378A',),muff='#F2C14E',glove='#7A1F2E',name='km'); Am['mark']=ap
    fb=empty((-4.15,4.85,.955)); milk_bottle(fb,1.3,frozen=True); mb=in_hand(Z,1,lambda e: milk_bottle(e,1.15)) if milk else None
    for k in range(6): oico((-4.15+.16*math.cos(k*1.05),4.85+.12*math.sin(k*1.05),.97),.03,M('#EAF6FF',.2,spec=1.0,emit=.4),sc=(1,1,.4),sub=1,smooth=False)
    return Z,Am,mb
def s_RULE1():
    D=ghar_q(); Z,Am,mb=kitchen(D); F=D['fridge']; to=ws(133)-.2; breath(Am,0,6,every=.8,size=.05)
    def upd(t):
        k=tl(t,to,to+.45); F['door'].rotation_euler[2]=R(-118*k); F['light'].data.energy=45*k
        at(Z,t,'happy'); kk=tl(t,to+.35,to+.9)*(1-tl(t,ws(138),ws(138)+.4)); arm_to(Z,1,Vector((-5.8,4.15,1.3)),kk,base=(R(-35),0,0)); upright(mb,Z,1)
        mb.scale=(1,1,1) if t<ws(138)+.2 else (0,0,0); look_at(Z,(-5.9,4.3,1.2) if t<ws(138) else headw(Am),1.0,maxyaw=60)
        x,y,rz=Am['mark']; stiff(Am,t,x,y,rz,'worry',shv=.8,ang=14); look_at(Am,(-5.9,4.3,1.2) if t<ws(139) else (-4.15,4.85,1.2),1.0,maxyaw=60)
        q=ease(t/DUR); camset((L(-4.8,-5.0,q),L(.4,.75,q),1.55),(-5.0,4.3,1.3),L(18,19,q),8)
    return dict(upd=upd)
SHOTS['RULE1']=s_RULE1
def s_FRIDGE():
    D=ghar_q(); Z,Am,mb=kitchen(D,milk=False,swap=True); F=D['fridge']; th=ws(146)+.25; breath(Am,0,6,every=.8,size=.05)
    def upd(t):
        F['door'].rotation_euler[2]=R(-118); F['light'].data.energy=60; x,y,rz=Am['mark']
        k=tl(t,th,th+.3); stiff(Am,t,x,y,rz,'worry',shv=.9*(1-k),ang=14); speak(Am,t,142,146,gesture=False); look_at(Am,headw(Z) if (t>ws(144)-.1 and k<=0) else (-5.9,4.2,1.25),1.0,maxyaw=60)
        for s in (1,-1): arm_to(Am,s,Vector((-5.85,4.15+s*.12,1.25)),k,base=tuple(Am['arm'][s].rotation_euler))
        if k>.5: fc(Am,'happy')
        at(Z,t,'happy',look=headw(Am))
        q=ease(t/DUR); camset((L(-4.8,-4.9,q),L(.9,1.2,q),1.6),(-4.9,4.1,1.42),L(19,20,q),8)
    return dict(upd=upd)
SHOTS['FRIDGE']=s_FRIDGE
BA=(1.6,4.92,0); BG=(3.25,4.92,0)
def baithak(D):
    A=mk(ABBU_Q,*BA,'abbu'); karachi_armour(A,'#C8372D',caps=('#3A4A6A',),muff='#F2C14E',glove='#2A2C30',name='ka'); Gh=agha(*BG)
    B_=empty((2.42,4.3,.03)); ocyl((0,0,0),.3,.02,M('#C9A24A',.3,metal=.8),B_,rot=(0,0,0),seg=18)
    for k in range(3): ocyl((.14*math.cos(k*2.1),.14*math.sin(k*2.1),.05),.045,.08,M('#F6F4EE',.4),B_,rot=(0,0,0),seg=10)
    return A,Gh
def s_RULE2():
    D=ghar_q(); A,Gh=baithak(D); ca=chai(A,1,1.5); cg=chai(Gh,1,1.5); NUM=[]; tn=ws(153)-.15
    for k,n in enumerate(('4','3','2','1')):
        o=text(n,(2.42,4.6,1.95),(0,-1,0),.5,M('#FFE14A',.4,emit=2.5),ex=.03); o.scale=(0,0,0); o['keep']=1; NUM.append(o)
    steam((BA[0]+.3,BA[1]-.95,1.0),0,tn+.1,n=10,seed=5,size=.045)
    def upd(t):
        fsit(A,t,BA[0],BA[1],0); fsit(Gh,t,BG[0],BG[1],0)
        hold_chai(A,ca,1,a=-70,sip=0,out=6); fc(A,'calm' if t<tn+1.0 else 'worry'); look_at(A,handw(A,1)+Vector((0,0,.2)),1.0,maxpitch=40); blink(A,t)
        ks=tl(t,.5,.8)*(1-tl(t,1.3,1.6)); hold_chai(Gh,cg,1,a=-70,sip=ks,out=6); fc(Gh,'calm'); look_at(Gh,headw(A),.8*(1-ks)); blink(Gh,t)
        step=(DUR-tn-.2)/4
        for k,o in enumerate(NUM):
            a=tn+k*step; g=popk(t,a) if a<=t<a+step else 0; o.scale=(g,g,g)
        q=ease(t/DUR); camset((L(1.1,1.3,q),L(.7,1.0,q),1.25),(2.42,4.9,1.15),L(23,25,q),8)
    return dict(upd=upd)
SHOTS['RULE2']=s_RULE2
def s_KULFI():
    D=ghar_q(); A,Gh=baithak(D); kf=in_hand(A,1,lambda e: kulfi_chai(e,1.9)); tl_=ws(158)+.25
    def upd(t):
        fsit(A,t,BA[0],BA[1],0); fsit(Gh,t,BG[0],BG[1],0); fc(Gh,'laugh'); look_at(Gh,headw(A),1.0); Gh['root'].location[2]+=.02*abs(math.sin(t*10))
        k=tl(t,tl_,tl_+.25); m=root_mat(A); u=A['u']; arm_to(A,1,m@Vector((1.3*u,-1.6*u,L(3.5,3.9,k)*u)),1.0,base=(0,0,0)); upright(kf,A,1,tilt=-20*k)
        fc(A,'dead' if k<=0 else 'bored'); look_at(A,handw(A,1)+Vector((0,0,.3)),1.0,maxpitch=30); blink(A,t)
        if k>0: face(A,mouth='o')
        h=headw(A); q=ease(t/DUR); camset((h.x+.75,h.y-L(3.1,2.8,q),h.z+.1),(h.x+.3,h.y,h.z-.3),30,8)
    return dict(upd=upd)
SHOTS['KULFI']=s_KULFI
TW=(8.5,2.5)
def bath_w():
    W_=mk(WALEED,TW[0],TW[1],180,'waleed'); puffer(W_,'#16909E',name='wp'); muffler_low(W_,'#E8742A'); return W_
def s_RULE3():
    D=ghar_q(); W_=bath_w(); tx,ty,tz=GQ['TAP']; breath(W_,0,5,every=1.0,size=.05); ic=empty((tx,ty-.07,tz-.1)); icicle(ic,1.0)
    def upd(t):
        standp(W_,t,TW[0],TW[1],-162); k=tl(t,.35,.7); tw=math.sin(t*14)*tl(t,.7,.9)*(1-tl(t,1.5,1.7))
        arm_to(W_,1,Vector((tx+.03*tw,ty-.12,tz+.1)),k,base=(0,0,R(8))); W_['arm'][-1].rotation_euler=(0,R(14),0); fc(W_,'flat' if t<1.0 else 'worry'); look_at(W_,(tx,ty,tz),1.0,maxpitch=40); blink(W_,t)
        W_['root'].rotation_euler[0]=R(7*tl(t,1.2,1.6)); g=tl(t,1.0,DUR-.1); ic.scale=(g,g,.15+.85*g)
        q=ease(t/DUR); camset((L(12.4,11.9,q),L(1.7,1.9,q),1.5),(8.7,3.0,1.3),L(24,27,q),8)
    return dict(upd=upd)
SHOTS['RULE3']=s_RULE3
def s_PAANI():
    D=ghar_q(); W_=bath_w(); tx,ty,tz=GQ['TAP']; breath(W_,0,5,every=.6,size=.05); ic=in_hand(W_,1,lambda e: None); e2=empty((0,-.06,.1),ic,rot=(R(180),0,0)); icicle(e2,1.5)
    def upd(t):
        k=tl(t,.0,.3); standp(W_,t,TW[0],TW[1],L(-162,-8,k)); m=root_mat(W_); u=W_['u']
        arm_to(W_,1,m@Vector((2.0*u,-1.0*u,3.7*u)),1.0,base=(0,0,0)); upright(ic,W_,1,tilt=8*math.sin(t*20)); W_['arm'][-1].rotation_euler=(0,R(22),0)
        speak(W_,t,166,170,s=-1,gesture=False); fc(W_,'shock') if t<ws(166) else None; W_['root'].location[2]+=.05*abs(math.sin(t*12))
        h=headw(W_); q=ease(t/DUR); camset((h.x+.25,.34,h.z-.05),(h.x+.25,h.y,h.z-L(.32,.26,q)),L(21,23,q),8)
    return dict(upd=upd)
SHOTS['PAANI']=s_PAANI

# ================================================================ THE WEDDING (night, minus 8)
CH=((1.45,0,-90),(-1.45,0,90),(0,1.45,0),(0,-1.45,180))
def guests_q(tabs=range(6),skip=()):
    Gs=[]
    for ti in tabs:
        tx,ty=SQ['TABLES'][ti]
        for ci,(dx,dy,rz) in enumerate(CH):
            if (ti,ci) in skip: continue
            i=ti*4+ci; H=qp(i,tx+dx,ty+dy,rz,'g%d'%i,kid=(i%7==5)); H['home']=(tx+dx,ty+dy,rz); H['tab']=(tx,ty); H['gi']=i; Gs.append(H)
    return Gs
def guests_upd(Gs,t,up=0.0,look=None,m='calm',clap=0.0):
    for H in Gs:
        i=H['gi']; x,y,rz=H['home']; u_=max(0.0,min(1.0,up(i) if callable(up) else up)); f=fwd(rz)
        place(H,x+f[0]*.42*u_,y+f[1]*.42*u_,rz); sit(H,1-u_,H['z0']+.5,legs=76); blink(H,t); H['root'].rotation_euler[0]=0; H['root'].rotation_euler[1]=R(.8)*math.sin(t*.8+H['seed'])*(1-u_)
        lap(H,1-u_); H['head'].rotation_euler=(0,0,0); fc(H,m)
        if look is not None: look_at(H,look,1.0,maxyaw=85,maxpitch=30)
        else:
            tx,ty=H['tab']; look_at(H,(tx+.5*math.sin(t*.5+i),ty+.5*math.cos(t*.4+i*2),1.2),.8); 
            if i%3==0: mouth_talk(H,(t+i*.37)%2.4,0,1.1)
        if clap>0 and u_>.6:
            c=abs(math.sin(t*11+i)); m_=root_mat(H); u=H['u']
            for s in (1,-1): arm_to(H,s,m_@Vector((s*(.12+.28*c)*u,-1.1*u,3.5*u)),clap,base=(0,0,0))
def groom_q():
    Gm=mk(GROOM_Q,SQ['STAGE'][0]-.55,SQ['STAGE'][1]+.45,0,'groom',z=.44); Gm['home']=(SQ['STAGE'][0]-.55,SQ['STAGE'][1]+.45,0); return Gm
def wed(tabs=range(6),skip=(),extra=True,dadi='wrap',groom=True,flakes=260):
    D=shaadi_q(flakes=flakes); Gs=guests_q(tabs,skip); A,Am,W_,Dd,G=fam_q(extra=extra,dadi_wrap=dadi); Gm=groom_q() if groom else None
    return D,Gs,A,Am,W_,Dd,G,Gm
def wupd(D,t,k=0.0,c=(0,-3)):
    fire_upd(D,T0+t); snow_upd(D['snow'],T0+t,c,k=k)
def groom_upd(Gm,t):
    if Gm is None: return
    x,y,rz=Gm['home']; sitp(Gm,t,x,y,rz,seat=1.12); fc(Gm,'calm')
def s_WEDDING():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(); away_=(A,Am,W_,Dd); Z=zarak(-2.2,-5.6,150); Gh=agha(2.1,-4.2,-150); cz=chai(Gh,1,1.4)
    for H in Gs[::3]: breath(H,0,6,every=1.6,size=.05)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); groom_upd(Gm,t); away(*away_)
        at(Z,t,'happy',look=headw(Gh)); mouth_talk(Z,t,.3,2.2); at(Gh,t,'happy',look=headw(Z)); hold_chai(Gh,cz,1,a=-62,sip=tl(t,1.6,2.0)*(1-tl(t,2.6,3.0)))
        q=ease(t/DUR); camset((0,L(-10.2,-8.4,q),L(6.6,3.0,q)),(0,L(4,7,q),L(1.2,2.0,q)),L(18,20,q),8)
    return dict(upd=upd)
SHOTS['WEDDING']=s_WEDDING
def s_LOCALS():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(0,3),skip=((0,0),(0,3)),groom=False); cups=[chai(H,1,1.3) for H in Gs[:3]]
    for H in Gs[:3]: breath(H,0,4,every=1.3,size=.045)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t,m='happy'); away(A,Am,W_,Dd)
        for i,(H,c) in enumerate(zip(Gs[:3],cups)): hold_chai(H,c,1,a=-66,sip=tl(t,.3+i*.45,.6+i*.45)*(1-tl(t,1.0+i*.45,1.3+i*.45)),out=4)
        tx,ty=SQ['TABLES'][0]; q=ease(t/DUR); camset((L(-1.9,-2.3,q),L(.4,.7,q),1.6),(tx-.25,ty+.3,1.12),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['LOCALS']=s_LOCALS
def s_OWNED():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(5,1),groom=False); F=((A,-1.5),(W_,0.0),(Am,1.5))
    for H,x in F: breath(H,0,5,every=.7,size=.05)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t,look=(0,-7,1.6),m='wow'); away(Dd)
        for i,(H,x) in enumerate(F):
            walk_path(H,[(x,-9.4),(x,-4.2)],t,-.6,6.5,step=.3,arm=0,ease_in=.0,ease_out_=.0); starfish(H,t,1.0,ang=30); H['root'].rotation_euler[1]=R(6*math.sin(t*9+i*1.9)); fc(H,'cold'); blink(H,t)
        upright(G['hb'],W_,1)
        q=ease(t/DUR); camset((L(.5,.3,q),L(-3.4,-2.9,q),L(.85,1.0,q)),(0,-7.6,L(1.55,1.65,q)),L(20,21,q),8)
    return dict(upd=upd)
SHOTS['OWNED']=s_OWNED
DARCH=(0,-8.3)
def s_GUESTS():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(1,5,0),dadi='wrap',groom=False); sp=point((0,-6.5,4.5),0,(1,.92,.8),r=.8,shadow=False); tu=ws(195)-.15
    FP=((A,2.9,-5.6,60),(W_,2.4,-4.0,75),(Am,3.9,-4.4,70))
    def upd(t):
        wupd(D,t); k=lambda i: tl(t,tu+.04*(i%7),tu+.4+.04*(i%7))
        guests_upd(Gs,t,up=k,look=(0,-9,1.7) if t>tu-.2 else None,m='wow' if t>tu else 'calm',clap=tl(t,ws(197),ws(197)+.3))
        for H,x,y,rz in FP: stiff(H,t,x,y,rz,'wow',shv=.6); look_at(H,(0,-9,1.7),1.0,maxyaw=80)
        upright(G['hb'],W_,1)
        y=L(-10.4,DARCH[1],tl(t,tu-.2,DUR+.6)); place(Dd,0,y,180); legs0(Dd); Dd['root'].location[2]=Dd['z0']+.008+.02*abs(math.sin(t*6)); Dd['root'].rotation_euler[1]=R(3*math.sin(t*6)); G['rz']['veil'].rotation_euler[0]=0
        sp.data.energy=900*tl(t,tu-.1,tu+.4); sp.location=(0,y+1.6,4.2)
        q=ease(t/DUR); camset((L(-9.3,-8.9,q),L(3.7,3.3,q),L(3.2,3.0,q)),(L(-1.0,-.6,q),-8.6,1.35),L(24,26,q),8)
    return dict(upd=upd)
SHOTS['GUESTS']=s_GUESTS
def s_NOTBRIDE():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(5,1),groom=False,dadi='wrap'); sp=point((0,DARCH[1]+1.6,4.2),900,(1,.92,.8),r=.8,shadow=False); tv=ws(205)-.1; breath(Dd,tv+.5,9,every=.6,size=.05)
    def upd(t):
        wupd(D,t); k=tl(t,tv,tv+.35); guests_upd(Gs,t,up=1-tl(t,tv+.5,tv+1.0),look=headw(Dd),m='wow' if k<.5 else 'flat'); away(A,Am,W_)
        place(Dd,0,DARCH[1],180); legs0(Dd); Dd['root'].location[2]=Dd['z0']+.008; Dd['root'].rotation_euler[1]=R(1.8*k*math.sin(t*44)); G['rz']['veil'].rotation_euler[0]=R(-262*k)
        fc(Dd,'cold'); blink(Dd,t); Dd['head'].rotation_euler=(0,0,R(1.5*math.sin(t*39)*k))
        h=headw(Dd); kb=tl(t,ws(208)-.2,ws(208)+.6); camset((h.x+.35,h.y+L(2.6,4.3,kb),h.z+L(.05,.2,kb)),(h.x,h.y,h.z-L(.25,.75,kb)),L(34,26,kb),8)
    return dict(upd=upd)
SHOTS['NOTBRIDE']=s_NOTBRIDE
PX,PY=SQ['PIT']
def ringp(a,r=1.78): return (PX+r*math.cos(R(a)),PY+r*math.sin(R(a)),face_dir(-math.cos(R(a)),-math.sin(R(a))))
RING=dict(W=ringp(18),Am=ringp(64),A=ringp(116),Dd=ringp(162))
def cookq(): C=mk(SAJJIW,PX-1.6,PY-2.2,144,'cook'); C['mark']=(PX-1.6,PY-2.2,144); return C
def s_SAJJI():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(2,4),groom=False,dadi='cape'); C=cookq(); tg=ws(219)-.15
    ST=dict(Dd=[(5.3,-2.3),RING['Dd'][:2]],A=[(4.6,-1.2),(7.8,-.5),RING['A'][:2]],Am=[(5.6,-.2),(9.6,-.2),RING['Am'][:2]],W=[(4.4,.9),(10.8,-.1),RING['W'][:2]])
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); at(C,t,'calm',look=(PX,PY,1.0))
        for i,(H,k_) in enumerate(((Dd,'Dd'),(A,'A'),(Am,'Am'),(W_,'W'))):
            if t<tg: x,y=ST[k_][0]; stiff(H,t,x,y,face_dir(PX-x,PY-y),'wow',shv=1.2); look_at(H,(PX,PY,.8),1.0)
            else: walk_path(H,ST[k_],t,tg,tg+1.5+.25*i,step=.3,arm=0,ease_in=.1,ease_out_=.2); starfish(H,t,1.0,ang=26); H['root'].rotation_euler[1]=R(7*math.sin(t*16+i)); fc(H,'happy')
        upright(G['hb'],W_,1); q=ease(t/DUR); camset((PX+L(1.4,1.7,q),PY-L(4.3,4.7,q),L(1.2,1.35,q)),(PX-2.0,PY+1.1,1.3),L(22,23,q),8)
    return dict(upd=upd)
SHOTS['SAJJI']=s_SAJJI
def ring_fam(A,Am,W_,Dd,t,m='happy',spin=None,warm=1.0):
    for i,(H,k_) in enumerate(((W_,'W'),(Am,'Am'),(A,'A'),(Dd,'Dd'))):
        x,y,rz=RING[k_]; standp(H,t,x,y,rz if spin is None else rz+spin(i)); fc(H,m)
        if spin is None:
            for s in (1,-1): H['arm'][s].rotation_euler=(R(-58*warm+4*math.sin(t*3+i+s)),R(-s*10),0)
            blink(H,t,force=1 if (m=='happy' and math.sin(t*1.3+i)>-.4) else None)
        else: starfish(H,t,1.0,ang=40)
def s_REFUSE():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(2,4),groom=False,dadi='cape'); C=cookq()
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); ring_fam(A,Am,W_,Dd,t); upright(G['hb'],W_,1); at(C,t,'worry',look=headw(A))
        q=ease(t/DUR); camset((PX+L(1.1,.9,q),PY-L(5.2,4.7,q),L(1.25,1.35,q)),(PX+.1,PY+.6,1.5),L(24,26,q),8)
    return dict(upd=upd)
SHOTS['REFUSE']=s_REFUSE
def s_PAK():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(2,),groom=False,dadi='cape'); C=cookq()
    for k in range(4): puff((RING['A'][0],RING['A'][1]+.4,2.0),.3+k*.7,size=.16,n=4,col=M('#D8D8D8',.9,alpha=.35),rise=.7,life=1.3,seed=k)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); ring_fam(A,Am,W_,Dd,t); upright(G['hb'],W_,1)
        at(C,t); speak(C,t,227,234,s=1,amp=1.3,base=-75); look_at(C,headw(A),1.0); fc(C,'worry') if t<ws(227) else None
        C['arm'][-1].rotation_euler=(R(-70+18*math.sin(t*9)),R(18),0)
        h=headw(C); q=ease(t/DUR); camset((PX+.97,PY+L(4.1,3.8,q),2.5),(h.x,h.y,h.z-.2),L(31,33,q),8)
    return dict(upd=upd)
SHOTS['PAK']=s_PAK
def s_ROTATE():
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=(2,),groom=False,dadi='cape'); C=cookq(); t0=ws(236)-.1
    for k in range(6): puff((RING['A'][0],RING['A'][1],2.1),.4+k*.5,size=.14,n=3,col=M('#D8D8D8',.9,alpha=.3),rise=.7,life=1.2,seed=k+9)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t,look=(PX,PY,1.5),m='wow'); a=lambda i: 150*max(0,t-t0)
        ring_fam(A,Am,W_,Dd,t,m='dead',spin=a if t>t0 else None); upright(G['hb'],W_,1); at(C,t,'dead',look=(PX,PY,1.5)); what_pose(C,tl(t,t0+.4,t0+.8),t,.3)
        q=ease(t/DUR); camset((PX+L(.4,.1,q),PY-L(6.2,5.6,q),L(4.6,5.0,q)),(PX,PY+.2,.95),L(24,26,q),8)
    return dict(upd=upd)
SHOTS['ROTATE']=s_ROTATE
DZ=(-6.2,-6.6,90); DA=(-4.25,-6.6,-90); DW=(-3.8,-5.1,-112); DM=(-3.9,-8.2,-72)
def tray_q():
    T=empty((0,0,-9)); ocyl((0,0,0),.42,.03,M('#C9CED8',.25,metal=.85),T,rot=(0,0,0),seg=22)
    for k in range(4): e=empty((.2*math.cos(k*1.57+.78),.2*math.sin(k*1.57+.78)+.07,.0),T); ice_cup(e,1.7,col=('#F6E0C8','#F6C8D8','#D8F0C8','#F6E0C8')[k])
    return T
def tray_hold(Z,T):
    m=root_mat(Z); u=Z['u']; T.location=m@Vector((0,-1.45*u,2.85*u)); T.rotation_euler=(0,0,Z['root'].rotation_euler[2])
    for s in (1,-1): arm_to(Z,s,m@Vector((s*.75*u,-1.4*u,2.75*u)),1.0,base=(0,0,0))
def dessert(tabs=(3,1)):
    D,Gs,A,Am,W_,Dd,G,Gm=wed(tabs=tabs,groom=False,dadi='cape'); Z=zarak(*DZ); return D,Gs,A,Am,W_,Dd,G,Z
def dfam(t,A,Am,W_,Dd,G,m='cold'):
    stiff(A,t,*DA,m,ang=22); stiff(W_,t,*DW,m,shv=.6,ang=22); stiff(Am,t,*DM,m,ang=22); upright(G['hb'],W_,1); away(Dd)
def s_DESSERT():
    D,Gs,A,Am,W_,Dd,G,Z=dessert(); T=tray_q()
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); dfam(t,A,Am,W_,Dd,G)
        walk_path(Z,[(-9.4,-6.6),(DZ[0],DZ[1])],t,-1.2,DUR+.3,step=.5,ease_in=.0,ease_out_=.3); fc(Z,'happy'); tray_hold(Z,T); zx=Z['root'].location[0]
        camset((zx+1.85,-7.6,1.5),(zx+.25,-6.6,1.36),26,8)
    return dict(upd=upd)
SHOTS['DESSERT']=s_DESSERT
def s_ICE():
    D,Gs,A,Am,W_,Dd,G,Z=dessert(); T=tray_q(); breath(A,0,5,every=.6,size=.05)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); dfam(t,A,Am,W_,Dd,G,'shock'); at(Z,t,'happy',look=headw(A)); tray_hold(Z,T)
        speak(A,t,247,251,gesture=False); pointw(A,1,T.location+Vector((0,0,.2)),tl(t,ws(247)-.05,ws(247)+.15)); look_at(A,T.location if t<ws(249) else headw(Z),1.0,maxpitch=40)
        A['root'].location[2]+=.06*math.sin(min(1,max(0,t-ws(247))/.3)*pi)
        h=headw(A); q=ease(t/DUR); camset((L(-5.9,-5.75,q),L(-8.5,-8.3,q),1.7),(h.x-.1,h.y,h.z-.38),L(28,30,q),8)
    return dict(upd=upd)
SHOTS['ICE']=s_ICE
def s_LOGIC():
    D,Gs,A,Am,W_,Dd,G,Z=dessert(); cz=in_hand(Z,-1,lambda e: ice_cup(e,1.8)); breath(Z,0,6,every=1.4,size=.045)
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); dfam(t,A,Am,W_,Dd,G,'flat'); look_at(A,headw(Z),1.0)
        at(Z,t); speak(Z,t,252,266,s=1,amp=1.1,base=-58); look_at(Z,headw(A),1.0); Z['arm'][-1].rotation_euler=(R(-34),R(10),0); upright(cz,Z,-1)
        if t<ws(252) or t>ws(266)+.2: fc(Z,'happy')
        kk=tl(t,ws(261)-.1,ws(261)+.2); Z['head'].rotation_euler[1]=R(8*kk*math.sin(t*5))
        h=headw(Z); q=ease(t/DUR); camset((L(-4.85,-4.95,q),L(-8.05,-7.85,q),1.7),(h.x+.05,h.y,h.z-.4),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['LOGIC']=s_LOGIC
def s_POINT():
    D,Gs,A,Am,W_,Dd,G,Z=dessert(); ca=in_hand(A,1,lambda e: ice_cup(e,1.8)); cw=in_hand(W_,-1,lambda e: ice_cup(e,1.8))
    def upd(t):
        wupd(D,t); guests_upd(Gs,t); dfam(t,A,Am,W_,Dd,G,'flat'); at(Z,t,'happy'); k=tl(t,.25,.55)
        look_at(A,headw(W_),1.0-k,maxyaw=80); look_at(W_,headw(A),1.0-k,maxyaw=80); nd=math.sin(max(0,t-.5)*11)*(1 if .5<t<1.1 else 0)
        for H in (A,W_): H['head'].rotation_euler[0]=R(9*nd)
        A['arm'][1].rotation_euler=(R(-64*k),R(-6),0); upright(ca,A,1); W_['arm'][-1].rotation_euler=(R(-64*k),R(6),0); upright(cw,W_,-1); ca.scale=(k,k,k); cw.scale=(k,k,k)
        q=ease(t/DUR); camset((L(-7.1,-6.9,q),-4.3,1.75),(-4.0,-5.85,1.45),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['POINT']=s_POINT
SD=(.4,-5.0,0); SA=(2.9,-4.3,-25); SM=(-1.9,-4.2,18); SW=(-3.4,-5.5,28)
def snowfam():
    return wed(tabs=(0,2),dadi='cape',flakes=320)
def sfam(t,A,Am,W_,Dd,G,m='wow',up=1.0,skip=()):
    for H,p in ((A,SA),(Am,SM),(W_,SW),(Dd,SD)):
        if H in skip: continue
        stiff(H,t,*p,m,shv=.5,ang=20); H['head'].rotation_euler[0]=R(-24*up)
    upright(G['hb'],W_,1)
def s_SKY():
    D,Gs,A,Am,W_,Dd,G,Gm=snowfam()
    def upd(t):
        k=tl(t,.25,DUR)*.75; wupd(D,t,k=k,c=(0,-5)); guests_upd(Gs,t,look=(0,0,9) if t>1.0 else None,m='wow' if t>1.0 else 'calm'); groom_upd(Gm,t)
        for i,(H,p) in enumerate(((A,SA),(Am,SM),(W_,SW),(Dd,SD))):
            u_=tl(t,.5+.22*i,.85+.22*i); stiff(H,t,*p,'wow' if u_>.4 else 'cold',shv=.5,ang=20); H['head'].rotation_euler[0]=R(-26*u_)
        upright(G['hb'],W_,1); q=ease(t/DUR); camset((.3,L(-9.6,-9.2,q),L(.9,1.0,q)),(.2,-3.4,L(2.3,3.0,q)),L(21,20,q),8)
    return dict(upd=upd)
SHOTS['SKY']=s_SKY
def s_AASMAN():
    D,Gs,A,Am,W_,Dd,G,Gm=snowfam()
    def upd(t):
        wupd(D,t,k=.85,c=(0,-5)); guests_upd(Gs,t,look=(0,0,9),m='happy'); groom_upd(Gm,t); sfam(t,A,Am,W_,Dd,G,'shock',up=.6,skip=(Dd,Am))
        standp(Dd,t,SD[0]+.25*math.sin(t*9),SD[1],SD[2]+18*math.sin(t*9)); speak(Dd,t,277,280,gesture=False); arms_up(Dd,1.0,t,spread=24,jig=14); Dd['root'].location[2]+=.08*abs(math.sin(t*13)); Dd['head'].rotation_euler[0]=R(-16)
        if t<ws(277): fc(Dd,'scream')
        standp(Am,t,*SM); kneel(Am,.7); hands_head(Am,1.0); fc(Am,'scream')
        h=headw(Dd); q=ease(t/DUR); SHAKE[0]=.01; camset((1.4,L(-8.3,-8.0,q),1.45),(.2,SD[1],h.z-.35),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['AASMAN']=s_AASMAN
def s_SNOW():
    D,Gs,A,Am,W_,Dd,G,Gm=snowfam(); breath(Dd,0,8,every=1.8,size=.05)
    def upd(t):
        wupd(D,t,k=1.0,c=(.4,-6)); guests_upd(Gs,t,look=(0,0,9),m='happy'); groom_upd(Gm,t); sfam(t,A,Am,W_,Dd,G,'wow',up=1.0,skip=(Dd,)); SHAKE[0]=0
        k=tl(t,.2,1.4); standp(Dd,t,*SD); starfish(Dd,t,1.0,ang=16); Dd['head'].rotation_euler[0]=R(-20*k); fc(Dd,'wow' if t<ws(288) else 'happy'); blink(Dd,t)
        m=root_mat(Dd); u=Dd['u']; kh=tl(t,ws(288),ws(288)+.8); arm_to(Dd,1,m@Vector((.9*u,-1.5*u,3.4*u)),kh,base=tuple(Dd['arm'][1].rotation_euler))
        h=headw(Dd); q=ease(t/DUR); camset((h.x+.45,h.y-L(3.4,2.3,q),h.z+L(-.25,-.1,q)),(h.x,h.y,h.z-.12),L(38,44,q),2.4)
    return dict(upd=upd)
SHOTS['SNOW']=s_SNOW
def flake_big(s=1.0):
    e=empty((0,0,-9)); m=M('#FFFFFF',.3,emit=3.0)
    for k in range(3): obox((0,0,0),(.09*s,.008*s,.012*s),m,0,e,rot=(0,0,k*1.047))
    for k in range(6):
        a=k*1.047
        for q in (.8,-.8): obox((.06*s*math.cos(a),.06*s*math.sin(a),0),(.022*s,.006*s,.01*s),m,0,e,rot=(0,0,a+q))
    return e
def s_FLAKE():
    D,Gs,A,Am,W_,Dd,G,Gm=snowfam(); F_=flake_big(1.0); tc=ws(295); sparkles((SD[0]+.38,SD[1]-.62,1.3),.12,tc,tc+1.2,n=14,size=.018,seed=5,rise=.15)
    def upd(t):
        wupd(D,t,k=1.0,c=(.4,-6)); guests_upd(Gs,t,look=(0,0,9),m='happy'); groom_upd(Gm,t); sfam(t,A,Am,W_,Dd,G,'wow',up=1.0,skip=(Dd,))
        standp(Dd,t,*SD); starfish(Dd,t,1.0,ang=16); m=root_mat(Dd); u=Dd['u']; arm_to(Dd,1,m@Vector((.9*u,-1.5*u,3.4*u)),1.0,base=(0,0,0)); fc(Dd,'happy'); hw_=handw(Dd,1); look_at(Dd,hw_,1.0,maxpitch=40)
        q=min(1,t/max(.2,tc)); F_.location=(hw_.x+.12*math.sin(q*5)*(1-q),hw_.y-.02,hw_.z+.14+1.1*(1-q)**1.5); F_.rotation_euler=(R(60),0,t*1.5*(1-q)+.4)
        g=1.15 if q<1 else 1.15+.2*math.sin((t-tc)*9)*math.exp(-(t-tc)*3); F_.scale=(g,g,g)
        qq=ease(t/DUR); camset((hw_.x-.25,hw_.y-L(1.25,1.05,qq),hw_.z+.42),(hw_.x,hw_.y,hw_.z+.1),L(42,46,qq),2.8)
    return dict(upd=upd)
SHOTS['FLAKE']=s_FLAKE
def s_BALL():
    D,Gs,A,Am,W_,Dd,G,Gm=snowfam(); ti=ws(302)-.05; tt=ti-.42; sb=oico((0,0,-9),.13,M('#FAFCFF',.5,emit=.25),sub=2); SP=[oico((0,0,-9),.1,M('#FAFCFF',.5,emit=.25),sub=1,smooth=False) for k in range(9)]
    def upd(t):
        wupd(D,t,k=1.0,c=(1,-6)); guests_upd(Gs,t,look=(1.5,-4.6,1.6),m='happy'); groom_upd(Gm,t); sfam(t,A,Am,W_,Dd,G,'happy',up=.0,skip=(Dd,A))
        standp(Dd,t,SD[0],SD[1],-62); wu=tl(t,tt-.45,tt-.05); th=tl(t,tt-.05,tt+.12); Dd['arm'][1].rotation_euler=(R(L(-200*wu,-70,th)),R(-10),0); Dd['arm'][-1].rotation_euler=(R(20*wu),R(14),0)
        fc(Dd,'firm' if t<tt else 'laugh')
        if t>ti: Dd['root'].location[2]+=.09*abs(math.sin((t-ti)*11))
        kb=tl(t,ti,ti+.25); standp(A,t,SA[0]+.5*kb,SA[1]+.12*kb,55); A['root'].rotation_euler[0]=R(-14*kb*(1-tl(t,ti+.5,ti+1.0)))
        starfish(A,t,1.0,ang=20+40*kb); fc(A,'calm' if t<ti else 'shock'); look_at(A,headw(Dd),1.0 if t<ti else 0.0,maxyaw=80)
        hA=headw(A)+Vector((-.25,-.2,-.05))
        if t<tt: sb.location=handw(Dd,1)+Vector((0,0,.12)); sb.scale=(1,1,1) if t>tt-.5 else (0,0,0)
        elif t<ti:
            q=(t-tt)/(ti-tt); a_=Vector((SD[0]+.5,SD[1]-.3,2.25)); sb.location=a_.lerp(hA,q)+Vector((0,0,.35*math.sin(pi*q))); sb.scale=(1,1,1)
        else: sb.scale=(0,0,0)
        for k,o in enumerate(SP):
            q=(t-ti)/.55
            if q<=0 or q>=1: o.scale=(0,0,0); continue
            a=k*.7; o.location=hA+Vector((math.cos(a)*.7*q,-.25*q+.1*math.sin(a*2),math.sin(a)*.6*q-.5*q*q)); g=(1-q)*(1.0 if k%2 else .7); o.scale=(g,g,g)
        c2(t,Dd,A,frm=(0,-1),lens=27,fit=1.08,dz=.0,tz=-.5)
    return dict(upd=upd)
SHOTS['BALL']=s_BALL

# ================================================================ DAY THREE (sunny, minus 2)
def tee(C,top,**k):
    c=tshirt_look(C,top); c['short']=True; c.pop('kurta',None); c.pop('shalwar',None); c.update(k); return c
ABBU_T=tee(ABBU_Q,'#F2C14E',pants='#3A6A9A',shades=True); WAL_T=dict(tee(WALEED,'#F4F1EA',shades=True),trim='#0E7C74'); AMMI_T=dict(light(AMMI_Q),shades=True); DADI_T=dict(light(DADI_Q),shades=True,glasses=False)
def s_DAY3():
    D=ghar_q(); W_=mk(WALEED,0,0,0,'waleed'); breath(W_,0,6,every=1.6,size=.045)
    def upd(t):
        q=walk_path(W_,[(0,1.4),(0,-1.2),(-.2,-3.0)],t,.15,DUR-.5,step=.5); fc(W_,'happy'); blink(W_,t); k=tl(t,DUR-.55,DUR-.2)
        if k>0: arms_up(W_,k,t,spread=28); W_['head'].rotation_euler[0]=R(-12*k)
        qq=ease(t/DUR); camset((L(1.6,1.2,qq),L(-7.4,-6.6,qq),L(1.3,1.5,qq)),(0,-1.2,L(1.75,1.6,qq)),L(24,27,qq),8)
    return dict(upd=upd)
SHOTS['DAY3']=s_DAY3
def s_MINUS2():
    D=ghar_q(); W_=mk(WALEED,-.2,-3.0,0,'waleed'); A=mk(ABBU_T,0,0,0,'abbu'); Dd=mk(DADI_T,0,0,0,'dadi'); Am=mk(AMMI_T,0,0,0,'ammi'); Z=zarak(1.7,-.9,-20); Gh=agha(-1.9,-.9,15)
    blanket_on(Z,'#2B58C9','#F2C14E'); blanket_on(Gh,'#7A3A8A','#F2C14E'); P=paper_prop(); ch=empty((-3.2,-4.4,0)); obox((0,0,.42),(.3,.3,.04),M('#C8372D',.5),.03,ch); obox((0,.3,.8),(.3,.04,.4),M('#C8372D',.5),.03,ch)
    for sx in (-.25,.25):
        for sy in (-.25,.25): ocyl((sx,sy,.2),.03,.4,M('#C9CED8',.3,metal=.8),ch,rot=(0,0,0),seg=6)
    cx,cy=GQ['CHARPAI']; tw=ws(318)-.2
    def upd(t):
        standp(W_,t,-.2,-3.0,0); speak(W_,t,312,320,s=1,base=-45); k=tl(t,ws(312),ws(312)+.3)*(1-tl(t,ws(317),ws(317)+.3)); spread(W_,k*.6,ang=50,fw=-20)
        if t<ws(312): fc(W_,'happy')
        sitx(A,t,cx-.3,cy+.05,0,seat=.56); read_paper(A,P,t); fc(A,'calm'); blink(A,t)
        sitx(Dd,t,-3.2,-4.42,0,seat=.46); fc(Dd,'smug'); Dd['head'].rotation_euler[0]=R(-14); lap(Dd,1.0)
        standp(Am,t,-3.4,-5.75,180); fc(Am,'calm'); arm_to(Am,1,Vector((-3.2,-5.25,1.95)),1.0,base=(0,0,0)); arm_to(Am,-1,Vector((-3.7,-5.25,1.95)),.8+.2*math.sin(t*3),base=(0,0,0))
        for H in (Z,Gh): at(H,t,'shock'); shiver(H,t,1.2,hug=False); look_at(H,headw(W_),1.0,maxyaw=80)
        kw=tl(t,tw,tw+.8); h=headw(W_); camset((L(h.x+.4,.6,kw),L(h.y-2.6,-8.45,kw),L(h.z,2.3,kw)),(L(h.x,.4,kw),L(h.y,-3.4,kw),L(h.z-.3,1.25,kw)),L(32,22,kw),8)
    return dict(upd=upd)
SHOTS['MINUS2']=s_MINUS2
# ================================================================ KARACHI AIRPORT: 22 degrees
def crowd_k(n=10,seed=0):
    P=[]
    for i in range(n):
        s=1 if i%2==0 else -1; x=s*(3.3+1.45*(i//2)); H=mk(street_k(40+i+seed),x,3.0+.5*((i*3)%2),-s*90,'k%d'%i); monkey_cap(H,WINTER[(i*3)%10],name='kc%d'%i)
        if i%3==0: blanket_on(H,WINTER[(i*7+1)%10],'#F2C14E')
        H['mark']=(x,3.0+.5*((i*3)%2),-s*90); P.append(H)
    return P
def crowd_upd(P,t,look=None,m='cold'):
    for i,H in enumerate(P):
        at(H,t,m); shiver(H,t,1.2,hug=(i%3!=0))
        if look is not None: look_at(H,look,1.0,maxyaw=85)
def anda(): An=mk(ANDA_K,EQ['CART'][0]+2.2,EQ['CART'][1]-.3,0,'anda'); An['mark']=(EQ['CART'][0]+2.2,EQ['CART'][1]-.3,0); monkey_cap(An,'#8A6A3A',name='amc'); return An
def summer_fam():
    A=mk(ABBU_T,0,0,0,'abbu'); Am=mk(AMMI_T,0,0,0,'ammi'); W_=mk(WAL_T,0,0,0,'waleed'); Dd=mk(DADI_T,0,0,0,'dadi'); IC={}
    for H,s in ((A,1),(Am,1),(W_,-1),(Dd,1)): IC[H['root'].name]=(in_hand(H,s,lambda e: icecream(e,1.7)),s)
    return A,Am,W_,Dd,IC
FX_=(-1.95,-.65,.65,1.95)
def lick(H,IC,t,ph=0.0):
    e,s=IC[H['root'].name]; k=.5+.5*math.sin(t*2.2+ph); hold_chai(H,e,s,a=-64,sip=k*.9,out=6)
def kerb(t,A,Am,W_,Dd,IC,m='smug',y=.6):
    for i,H in enumerate((Am,W_,A,Dd)): standp(H,t,FX_[i],y+(.2 if i in (0,3) else 0),0); fc(H,m); lick(H,IC,t,i*1.3); blink(H,t)
def s_FLEW():
    D=exit_q(); P=crowd_k(10); An=anda()
    def upd(t):
        crowd_upd(P,t); at(An,t,'cold'); shiver(An,t,1.0); D['cart']['sign'].rotation_euler[2]=pi
        q=ease(t/DUR); camset((L(1.0,.6,q),L(-10.5,-8.6,q),L(6.2,2.4,q)),(0,5.5,L(5.2,2.6,q)),L(20,21,q),8)
    return dict(upd=upd)
SHOTS['FLEW']=s_FLEW
def s_CAPS():
    D=exit_q(); P=crowd_k(10); An=anda()
    for H in P: H['mark']=(H['mark'][0],H['mark'][1],0)
    for H in P[::2]: breath(H,0,4,every=.7,size=.045)
    def upd(t):
        crowd_upd(P,t,look=(L(2,9,t/DUR),-3,1.6)); at(An,t,'cold'); D['cart']['sign'].rotation_euler[2]=pi
        q=t/DUR; camset((L(2.6,7.4,q),-1.5,1.65),(L(4.2,8.6,q),3.2,1.55),26,8)
    return dict(upd=upd)
SHOTS['CAPS']=s_CAPS
def s_ANDAY():
    D=exit_q(); P=crowd_k(4,seed=20); An=anda(); breath(An,0,4,every=.6,size=.05)
    def upd(t):
        crowd_upd(P,t); at(An,t); speak(An,t,334,337,gesture=False); call(An,1,1.0); An['root'].location[2]+=.03*abs(math.sin(t*10)); D['cart']['sign'].rotation_euler[2]=pi
        q=ease(t/DUR); camset((L(-5.2,-5.4,q),L(-4.3,-3.9,q),1.75),(EQ['CART'][0]+.9,EQ['CART'][1]+.2,1.95),L(21,22,q),8)
    return dict(upd=upd)
SHOTS['ANDAY']=s_ANDAY
def s_WALK():
    D=exit_q(); P=crowd_k(10); A,Am,W_,Dd,IC=summer_fam(); F=(Am,W_,A,Dd)
    def upd(t):
        k=tl(t,-.2,.5)
        for q_ in (-1,1): D['doors'][q_].location[0]=q_*(.84+1.45*(1-tl(t,1.6,2.4)))
        y=None
        for i,H in enumerate(F):
            walk_path(H,[(FX_[i],5.6+(.5 if i in (0,3) else 0)),(FX_[i],-.4+(.5 if i in (0,3) else 0))],t,-.6,DUR+2.2,step=.5,ease_in=.0,ease_out_=.0,arm=18); fc(H,'smug'); lick(H,IC,t,i*1.3); H['head'].rotation_euler[2]=0
        crowd_upd(P,t,look=headw(W_),m='shock'); D['cart']['sign'].rotation_euler[2]=pi
        wy=W_['root'].location[1]; q=ease(t/DUR); camset((.2,wy-L(5.6,5.2,q),L(.85,.95,q)),(0,wy,1.55),L(22,23,q),8)
    return dict(upd=upd)
SHOTS['WALK']=s_WALK
def sweat(H,n=3):
    for k in range(n):
        o=oico((0,0,-9),.035,M('#9CD8F4',.05,spec=1.0,alpha=.8),sub=2)
        def fn(o,t,k=k):
            q=((t*1.1+k*.37)%1.0); p=headw(H)+Vector(((-.3+.3*k)*H['u']*2,-.3,.15-.5*q)); o.location=p; g=math.sin(pi*q); o.scale=(g,g,g*1.5)
        fx.add(o,fn)
def s_GARMI():
    D=exit_q(); P=crowd_k(6); A,Am,W_,Dd,IC=summer_fam(); sweat(W_)
    def upd(t):
        kerb(t,A,Am,W_,Dd,IC,'bored'); crowd_upd(P,t,look=headw(W_),m='shock'); D['cart']['sign'].rotation_euler[2]=pi
        speak(W_,t,348,354,s=1,gesture=False); W_['arm'][1].rotation_euler=(R(-138+8*math.sin(t*16)),R(-52+10*math.sin(t*16)),0)
        if t<ws(348): fc(W_,'bored')
        h=headw(W_); q=ease(t/DUR); camset((h.x+.25,h.y-L(3.0,2.7,q),h.z+.05),(h.x+.1,h.y,h.z-.3),30,8)
    return dict(upd=upd)
SHOTS['GARMI']=s_GARMI
UNC=(3.3,.9,-90)
def uncle(): U=mk(UNCLE_K,*UNC,'uncle'); U['mark']=UNC; return U
def s_SIBERIA():
    D=exit_q(); P=crowd_k(6,seed=6); A,Am,W_,Dd,IC=summer_fam(); U=uncle(); breath(U,0,5,every=.7,size=.05)
    def upd(t):
        kerb(t,A,Am,W_,Dd,IC); crowd_upd(P[2:],t,look=headw(A)); away(*P[:2]); D['cart']['sign'].rotation_euler[2]=pi
        at(U,t); shiver(U,t,1.3,hug=False); speak(U,t,355,361,s=1,gesture=False); U['arm'][1].rotation_euler=(R(-150*tl(t,ws(356)-.1,ws(356)+.2)*(1-tl(t,ws(360),ws(361)))),R(-40),0); look_at(U,headw(Dd),1.0)
        if t<ws(355): fc(U,'worry')
        h=headw(U); q=ease(t/DUR); camset((L(.9,1.1,q),L(-1.6,-1.4,q),h.z+.05),(h.x,h.y,h.z-.3),L(30,32,q),8)
    return dict(upd=upd)
SHOTS['SIBERIA']=s_SIBERIA
def s_DEKH():
    D=exit_q(); P=crowd_k(6,seed=6); A,Am,W_,Dd,IC=summer_fam(); U=uncle(); sh=A['props']['shades']; u=A['u']
    def upd(t):
        kerb(t,A,Am,W_,Dd,IC); crowd_upd(P[2:],t,look=headw(A)); away(*P[:2]); at(U,t,'cold'); shiver(U,t,1.2,hug=True); D['cart']['sign'].rotation_euler[2]=pi
        e,s=IC[A['root'].name]; hold_chai(A,e,s,a=-64,sip=0,out=6); speak(A,t,362,368,s=-1,gesture=False); look_at(A,headw(U),1.0,maxyaw=70)
        k=tl(t,ws(363)-.2,ws(363)+.1); sh.location=(0,-.02*u*k,-.11*u*k); sh.rotation_euler=(R(8*k),0,0)
        if t<ws(362) or t>ws(368)+.2: fc(A,'smug')
        h=headw(A); q=ease(t/DUR); camset((h.x+L(1.5,1.3,q),h.y-L(2.3,2.1,q),h.z+.02),(h.x+.05,h.y,h.z-.22),L(34,36,q),8)
    return dict(upd=upd)
SHOTS['DEKH']=s_DEKH
def s_RANG():
    D=exit_q(); P=crowd_k(4,seed=6); A,Am,W_,Dd,IC=summer_fam(); pe=empty((0,0,0)); obox((0,0,0),(.13,.012,.25),M('#16171C',.2,spec=.9),.02,pe); obox((0,-.013,0),(.12,.002,.235),M('#1E8A4A',.35,emit=1.8),.004,pe)
    for body,sz,dz in (('ZARAK',.05,.11),('QUETTA',.026,.045),('calling...',.03,-.03)):
        o=text(body,(0,-.017,dz),(0,-1,0),sz,M('#FFFFFF',.4,emit=2.4),ex=.0015,parent=pe); o['keep']=1
    for q_ in (-1,1): ocyl((q_*.06,-.017,-.15),.03,.004,M('#FF3A3A' if q_<0 else '#FFFFFF',.4,emit=2),pe,seg=14)
    def upd(t):
        kerb(t,A,Am,W_,Dd,IC); crowd_upd(P,t); D['cart']['sign'].rotation_euler[2]=pi; fc(A,'wow'); A['arm'][-1].rotation_euler=(0,0,0); hold_phone(A,-1,1.0)
        hp_=handw(A,-1); pe.location=hp_+Vector((.14+.012*math.sin(t*70),-.05,.2)); pe.rotation_euler=(R(-10),0,R(-8)); look_at(A,pe.location,1.0,maxpitch=40)
        k=ease(t/1.2); f=Vector((math.sin(R(-8)),-math.cos(R(-8)),0)); c=pe.location+f*L(1.6,.95,k)+Vector((0,0,.28-.1*k)); camset(tuple(c),tuple(pe.location),L(34,40,k),8)
    return dict(upd=upd)
SHOTS['RANG']=s_RANG
def s_JUNE():
    D=ghar_q(mood='qw_grey',flakes=220); Z=zarak(.3,-3.4,0); ph=phone_of(Z,1); breath(Z,0,5,every=.9,size=.05)
    def upd(t):
        snow_upd(D['snow'],T0+t,(.3,-5)); at(Z,t); phone_up(Z,1,1.0,h=3.3,fw=1.2,sx=.85); upright(ph,Z,1,tilt=-12); speak(Z,t,376,382,s=-1,base=-50,amp=1.1); look_at(Z,handw(Z,1)+Vector((0,0,.25)),.6,maxpitch=30)
        if t<ws(376) or t>ws(382)+.2: fc(Z,'happy')
        c1(t,Z,yaw=-12,dist=3.0,lens=32,tz=-.42)
    return dict(upd=upd)
SHOTS['JUNE']=s_JUNE
def s_AAJAO():
    D=exit_q(); P=crowd_k(4,seed=6); A,Am,W_,Dd,IC=summer_fam(); ph=phone_of(A,-1)
    def upd(t):
        crowd_upd(P,t); D['cart']['sign'].rotation_euler[2]=pi; standp(A,t,0,.2,0); phone_up(A,-1,1.0,h=3.3,fw=1.2,sx=.85); upright(ph,A,-1,tilt=-12); e,s=IC[A['root'].name]; hold_chai(A,e,s,a=-64,sip=0,out=14)
        speak(A,t,383,389,s=1,gesture=False)
        if t<ws(383) or t>ws(389)+.15: fc(A,'smug')
        k=tl(t,ws(386)-.2,ws(386)+.3)
        for i,(H,x,y,rz) in enumerate(((W_,-1.5,1.3,14),(Am,1.5,1.3,-14),(Dd,0,2.3,0))): standp(H,t,x,y,rz); fc(H,'smug' if k>.4 else 'calm'); lick(H,IC,t,i*1.3); H['root'].rotation_euler[0]=R(6*k); blink(H,t)
        h=headw(A); q=ease(t/DUR); camset((h.x+.15,h.y-L(3.3,2.8,q),h.z-.15),(h.x,h.y+.4,h.z-.2),L(27,29,q),8)
    return dict(upd=upd)
SHOTS['AAJAO']=s_AAJAO
def signpost(x,y):
    e=empty((x,y,0)); ocyl((0,0,2.4),.08,4.8,M('#6B4A2E',.6,kind='wood',sc=.5),e,rot=(0,0,0),seg=10); S_=[]
    for k,(nm,c,d) in enumerate((('LAHORE','#C8372D',1),('PESHAWAR','#2E8A4A',-1),('MULTAN','#E8742A',1),('MURREE','#2B58C9',-1),('FAISALABAD','#7A3A8A',1))):
        b=empty((d*.55,-.1,4.5-k*.5),e); obox((0,0,0),(.95,.03,.22),M(c,.5),.03,b); obox((d*1.03,0,0),(.155,.03,.155),M(c,.5),.01,b,rot=(0,R(45),0)); tx=text(nm,(0,-.045,0),(0,-1,0),.27 if len(nm)<9 else .22,M('#FFFFFF',.5,emit=.9),ex=.006,parent=b); tx['keep']=1; b.scale=(0,0,0); S_.append(b)
    point((x,y-1.6,3.6),220,(1,.96,.9),r=.8,shadow=False)
    return S_
def s_CTA():
    D=exit_q(); P=crowd_k(4,seed=6); A,Am,W_,Dd,IC=summer_fam(); S_=signpost(0,2.5); t0=ws(393)-.1
    def upd(t):
        crowd_upd(P,t); D['cart']['sign'].rotation_euler[2]=pi
        for i,(H,x) in enumerate(((Am,-1.95),(W_,-.65),(A,.65),(Dd,1.95))):
            standp(H,t,x,.5,0); fc(H,'happy'); lick(H,IC,t,i*1.3); look_at(H,(0,-5,1.6),1.0); blink(H,t)
        W_['arm'][1].rotation_euler=(R(-168*tl(t,t0+.2,t0+.5)),R(-8),0)
        for k,b in enumerate(S_): g=popk(t,t0+k*.2); b.scale=(g,g,g)
        q=ease(t/DUR); kz=tl(t,t0-.1,t0+.5); camset((.2,L(-5.2,-5.6,q),L(1.6,1.7,kz)),(0,1.2,L(1.6,2.55,kz)),L(24,21,kz),8)
    return dict(upd=upd)
SHOTS['CTA']=s_CTA
