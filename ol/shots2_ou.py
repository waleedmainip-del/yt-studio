# ================================================================ OUII full film — the new branch shots + all new first-half shots (narration-timed)
LANES=list(LANES); LANES[5]=(2.9,-15.3); LANES[8]=(7.9,-12.7); LANES[10]=(-2.9,-19.9); LANES[15]=(5.6,-17.0); LANES[17]=(-5.0,-20.9)
LANES=[l for i,l in enumerate(LANES) if i not in (18,19)]      # (those two started inside the shops across the road)
DIN['seat'].update({'hamza':(0,2.264,0),'dadi':(-1.063,.52,72),'abbu':(1.153,.5,-72),'zoya':(-1.0035,-1.26,72),'ammi':(1.097,-1.36,-72)}); DIN.update(ty=-.335,th=2.085,handi=-2.05,pot=-.38)      # longer table: clear room between the family's elbows
def staff2(st1,st2,t,wave=True,mouth='grin',away=False):
    if away: put_at(st1,t,-30,32,0); put_at(st2,t,-33,32,0); return
    put_at(st1,t,-.95,-1.25,8,z=PL); put_at(st2,t,.95,-1.25,-8,z=PL)      # behind the balloon arch with room to wave
    if wave: GEST(st1,-1,78+9*math.sin(t*9),6); GEST(st2,1,76+9*math.sin(t*9+1),6)
    face(st1,mouth=mouth,brow=.04); face(st2,mouth=mouth,brow=.04)
def decals():
    for cx in (-4.35,4.35): logo_tag(img_plane('ouii_w.png',(cx,BWY-.09,PL+2.42),1.5,1.5*WM_AR,(0,-1,0),alpha=True,rough=.5,emit=.15))
def SH_BR2(view):
    gold=view=='F_full'
    SIDEWM[0]=4.6 if view=='B_reveal' else 6.2
    V=branch2(tables=(view!='T_throat'))
    if view=='R_wide': decals()
    S,w,rp,bg=set_day('ouii_gold' if gold else 'ouii',expo=0.0)
    st1=person((0,0,0),0,STAFF1,'grin',name='staff1'); st2=person((0,0,0),0,STAFF2,'grin',name='staff2')
    master=fries_bowl(hero=(view=='B_fries'),seed=3); master.location=(0,0,-50)
    if view=='B_reveal':
        sparkles((.5,-2.0,6.6),6.5,.2,2.4,n=70,size=.07,seed=4,rise=1.4,mat=M('#FFE7A8',.3,emit=5))
        sparkles((6.5,-1.5,7.2),4.0,.4,2.4,n=40,size=.06,seed=9,rise=1.2,mat=M('#FFFFFF',.3,emit=5))
        def upd(t):
            staff2(st1,st2,t); q=ease_out(cl(t/2.1))
            camset((L(4.5,13.0,q),L(-9.5,-15.5,q),L(1.2,2.3,q)),(L(1.2,3.2,q),L(0,1.0,q),L(5.0,4.3,q)),L(26,21,q),8.0)
        return dict(upd=upd)
    if view=='B_fries':
        HX,HY=4.6,-1.75
        hero=master; hero.location=(HX,HY,PL+.803); hero.rotation_euler=(0,0,R(8))
        img_plane('liner_red.png',(HX,HY,PL+.802),.92,.72,rot=(R(-90),0,0),rough=.7)
        area((HX-1.05,HY-1.68,2.5),95,(1.4,1.0),(1,.95,.86),rot=(R(58),0,R(-38)),shadow=True); area((HX+1.25,HY-.98,2.1),30,(1.0,.8),(1,.85,.7),rot=(R(70),0,R(50)),shadow=False)
        def upd(t):
            staff2(st1,st2,t,away=True)
            q=ease(cl(t/1.75)); a=R(L(-16,10,q)); d=L(1.75,1.3,q)
            camset((HX+d*math.sin(a),HY-d*math.cos(a),PL+L(1.36,1.3,q)),(HX,HY,PL+.98),35,2.8,focus=(HX,HY-.18,PL+1.0))
        return dict(upd=upd)
    if view in ('R_wide','R_low'):
        RN=[person((0,0,0),180,lahori(i),'grin',name='r%d'%i) for i in range(len(LANES))]
        rk=rick(-30,-13.2,90,'#2E8B6E'); mb=mbike(30,-16.8,270,'#B8232E'); gofs=0.0 if view=='R_wide' else dur('R_wide')-dur('R_low')
        def upd(t):
            g=t+gofs
            staff2(st1,st2,t,mouth='O')
            for i,(H,(x0,y0)) in enumerate(zip(RN,LANES)):
                v=4.6+.05*math.sin(i*2.3); d=accel(g+.25,v,.2); reset(H); H['z0']=0      # one pace for the whole crowd: nobody runs into anybody
                H['root'].location=(x0+(1.6-x0)*.012*d,y0+d,.008); H['root'].rotation_euler=(0,0,R(180)); run(H,d+i*.37,arm=50); blink(H,t)
                face(H,mouth=('O','grin','shout','grin')[i%4],brow=.05)
            rk.location=(-30+7.5*g+4,-13.2,0); mb.location=(30-9*g-6,-16.8,0)
            if view=='R_wide':
                q=ease_out(cl(t/1.5)); camset((L(3.6,3.1,q),L(-21.3,-19.6,q),L(7.6,6.5,q)),(1.0,-4.0,3.0),21,9.0)
            else:
                q=cl(t/dur('R_low')); camset((L(10.6,10.1,q),L(-4.3,-3.9,q),L(.7,.9,q)),(L(2.0,2.6,q),L(-12.5,-10.0,q),1.4),23,5.6)
        return dict(upd=upd)
    if view=='T_throat':
        XA,XB=4.5,6.35; CY=-2.78; SY=-1.92; XM=(XA+XB)/2
        B.box((XM,CY,PL+TBL-.02),(1.95,.27,.02),BLK,.01)
        for sx in (-1.8,1.8):
            for sy in (-.2,.2): B.box((XM+sx,CY+sy,PL+(TBL-.04)/2),(.02,.02,(TBL-.04)/2),BLK,.004)
        for sx in (XA,XB): stool(sx,SY,PL,h=SH)
        B.done('counter')
        A_=person((0,0,0),0,LA3,'o',name='t0'); B_=person((0,0,0),0,PEHL,'o',name='t1')
        for i,sx in enumerate((XA,XB)): b_=fries_bowl(food=False,seed=20+i); b_.location=(sx,CY+.02,PL+TBL+.002)
        mouth_fry(A_); mouth_fry(B_); tW=wt('THROATS','T_throat'); ra=rest_up(A_); rb=rest_up(B_)
        def upd(t):
            staff2(st1,st2,t,away=True)
            for H,sx in ((A_,XA),(B_,XB)): reset(H); seat(H,t,sx,SY,0,sh=SH,z=PL)
            A_['root'].rotation_euler[0]=R(-4); GEST(A_,1,ra+5,0); GEST(A_,-1,ra+5,0); A_['head'].rotation_euler[0]=R(-8+3*math.sin(t*2.4)); face(A_,mouth='o',brow=.05); blink(A_,t,force=1)
            k=sm(t,tW-.55,tW-.1); GEST(B_,-1,rb,0); GEST(B_,1,L(rb,88+3*math.sin(t*10),k),-48*k)
            B_['head'].rotation_euler[0]=R(-4*k); face(B_,mouth='o' if t<tW+.3 else 'smile',brow=.06,eyes=1.12)
            q=ease(cl((t-.3)/.85)); x=L(XA,XB,q); p=sm(t,1.2,2.3)
            camset((x+.15,SY-L(2.65,2.45,p),PL+1.8),(x,SY,PL+1.62),35,4.0,focus=(x,SY-.25,PL+1.75))
        return dict(upd=upd)
    # ---- F_full: golden hour, every Lahori around the branch is finally full
    FP=[]; r=random.Random(12)
    SPOTS=[('sit',3.6,-5.6,95,PEHL),('lie',-.2,-7.2,-85,LA3),('sit',6.1,-4.4,-35,LA2),('sit',1.3,-4.7,-30,LA1),
           ('sit',-1.5,-4.8,105,None),('lie',-3.0,-6.5,95,None),('sit',-4.5,-4.2,-15,None),('stand',8.3,-4.1,35,None),('lie',4.6,-8.6,80,None),('sit',-1.9,-8.6,115,None),
           ('stand',-4.6,-8.2,-22,None),('sit',7.6,-6.9,70,None),('sit',-6.9,-7.2,0,None),('sit',1.2,-9.25,-10,None),('stand',-6.9,-4.3,-30,None)]
    emp=fries_bowl(food=False,seed=31); emp.location=(0,0,-50)
    for i,(kind,x,y,rz,C) in enumerate(SPOTS):
        H=person((0,0,0),rz,C or lahori(i+40),'smile',name='f%d'%i); FP.append((H,kind,x,y,rz,r.random()))
        a=R(rz); fx_,fy_=math.sin(a),-math.cos(a)
        if kind=='sit': dup(emp,loc=(x+fx_*1.3,y+fy_*1.3,.002),rz=rz+20)
        elif kind=='lie': sd=-1 if i==8 else 1; dup(emp,loc=(x-sd*fy_*1.25+fx_*.2,y+sd*fx_*1.25+fy_*.2,.002),rz=rz)
    def upd(t):
        staff2(st1,st2,t,wave=False)
        for i,(H,kind,x,y,rz,ph) in enumerate(FP):
            if kind=='sit':
                gsit(H,t,x,y,rz); H['root'].rotation_euler[0]=R(-9); GEST(H,1,-22,24); GEST(H,-1,-22,24); H['head'].rotation_euler[0]=R(-8+4*math.sin(t*1.2+ph*6)); face(H,mouth='smile' if i%3 else 'grin',brow=.02)
                if i==0: GEST(H,1,54+7*math.sin(t*6),-30); face(H,mouth='grin',brow=.05,eyes=1.08)
            elif kind=='lie':
                lie(H,t,x,y,rz); H['arm'][1].rotation_euler=(R(-34+5*math.sin(t*2.2+ph*6)),0,R(-30)); H['arm'][-1].rotation_euler=(R(-8),0,0); face(H,mouth='smile' if i%2 else 'o',brow=.03); blink(H,t,force=1 if i%4==1 else None)
            else:
                put_at(H,t,x,y,rz); GEST(H,1,36+4*math.sin(t*2+ph*5),-30); GEST(H,-1,36+4*math.sin(t*2+ph*5+1),-30); H['root'].rotation_euler[0]=R(-5); face(H,mouth='grin',brow=.03); H['head'].rotation_euler[0]=R(-8)
        q=ease(cl((t-.3)/2.6)); cam=(L(6.3,9.8,q),L(-9.0,-15.8,q),L(1.15,4.8,q)); camset(cam,(L(3.5,1.0,q),L(-5.4,-2.2,q),L(1.3,3.3,q)),L(26,23,q),9.0)
        for i,(H,kind,x,y,rz,ph) in enumerate(FP):
            if kind!='lie': pit=H['head'].rotation_euler[0]; look_at(H,cam,.85,maxyaw=62); H['head'].rotation_euler[0]=pit
    return dict(upd=upd)
for v in ('B_reveal','B_fries','R_wide','R_low','T_throat','F_full'): SHOTS[v]=(lambda v=v: SH_BR2(v))

# ================================================================ helpers for the new shots
def bump(t,a,b,c):
    """0 -> 1 between a..b, back to 0 between b..c"""
    if t<=a or t>=c: return 0.0
    return ease((t-a)/(b-a)) if t<b else 1-ease((t-b)/(c-b))
def wk_make(specs,seed0):
    return [person((0,0,0),0,lahori(seed0+i*2),'smile',name='w%d_%d'%(seed0,i)) for i in range(len(specs))]
def wk_upd(WKS,specs,t,speed=1.25):
    for H,(x,y0,dr) in zip(WKS,specs):
        reset(H); H['z0']=0; H['root'].location=(x,y0+dr*speed*t,.008); H['root'].rotation_euler=(0,0,R(180 if dr>0 else 0)); walk(H,speed*t+H['seed']*3,step=.55,arm=24); blink(H,t)
def sun_dir(S,rx,rz,e=None):
    S.rotation_euler=(R(rx),0,R(rz))
    if e is not None: S.data.energy=e
def in_hand(H,s,builder,off=(0,-.14,-2.0)): return prop_hand(H,s,builder,off)
def b_naan(e): ocyl((0,-.02,-.02),.085,.014,NAANM,e,rot=(R(70),0,0),seg=10)
def b_samosa(e): oico((0,-.03,-.03),.07,GOLDF,e,sc=(1,.75,.85),sub=1,smooth=False)
def b_kebab(e): obox((0,-.03,.05),(.008,.008,.2),STEEL,.002,e); [obox((0,-.03,-.02+.075*k),(.035,.035,.03),M(('#8E3A1E','#A8521E')[k%2],.7),.012,e) for k in range(3)]
def b_cup(e): ocyl((0,-.06,-.02),.05,.07,M('#F4F1EA',.35),e,rot=(0,0,0),seg=12); ocyl((0,-.06,.013),.042,.008,M('#8E5A2E',.5),e,rot=(0,0,0),seg=10)
def b_ladle(e): obox((0,-.02,-.27),(.012,.012,.25),STEEL,.004,e); oico((0,-.02,-.55),.06,STEEL,e,sc=(1,1,.55),sub=2)
def b_jamun(e): oico((0,-.03,-.03),.06,M('#5A2A14',.35,spec=.7),e,sub=2)
MOODS['lhr_st']=dict(sun=(40,-15),e=3.1,col=(1,.94,.84),top='#3A86E0',bot='#BFE0FF',sky=.9,mist='#E6DECE',cloud='#FFFFFF',cov=.56)
MOODS['lhr_morn']=dict(sun=(62,0),e=2.4,col=(1,.8,.6),top='#7FA6DA',bot='#FFD9B0',sky=.85,mist='#F2D6BC',cloud='#FFE9D6',cov=.5)
MOODS['lhr_noon']=dict(sun=(24,-45),e=3.6,col=(1,.97,.9),top='#4A90E2',bot='#D9ECFF',sky=1.0,mist='#E6EEF5',cloud='#FFFFFF',cov=.6)
MOODS['lhr_night']=dict(sun=(55,200),e=.45,col=(.62,.72,1.0),top='#0F1836',bot='#2A3764',sky=.6,mist='#1A2240',cloud='#1A2238',cov=.5,cstr=.6)
VEND1=dict(skin='#A8714A',hair='#14110F',hairstyle='cap',cap='#F4F1EA',mustache='#14110F',brow_c='#14110F',top='#EFE9DA',trim='#DDD5C2',pants='#EFE9DA',kameez='#EFE9DA',apron='#B8302A',shoes='#3A2A1E',h=1.0)
VEND2=dict(skin='#B9835C',hair='#2A2420',hairstyle='short',beard='#2A2420',brow_c='#2A2420',top='#3E6FA8',trim='#2F5A8A',pants='#D8D2C2',apron='#F4F1EA',shoes='#22242B',h=.98,short=True)
VEND3=dict(skin='#9A6A48',hair='#14110F',hairstyle='curly',mustache='#14110F',brow_c='#14110F',top='#2B2C33',trim='#C9302C',pants='#2B2C33',apron='#C9302C',shoes='#22242B',h=1.02,short=True)
VEND4=dict(skin='#B98560',hair='#D8D6D0',hairstyle='old',beard='#D8D6D0',mustache='#D8D6D0',brow_c='#C9C6C0',top='#8A9A6A',trim='#76865A',pants='#8A9A6A',kameez='#8A9A6A',shoes='#5A3A22',h=.95)
VEND5=dict(skin='#C68A5E',hair='#14110F',hairstyle='cap',cap='#B8456A',brow_c='#14110F',top='#F4F1EA',trim='#E0DCD0',pants='#3A3E48',apron='#B8456A',shoes='#22242B',h=.97,short=True)
CUST1=dict(skin='#C08A62',hair='#15110E',hairstyle='fringe',brow_c='#15110E',top='#3E8E6A',trim='#2F7256',pants='#3E8E6A',kameez='#3E8E6A',shoes='#5A3A22',h=1.0)
CUST2=dict(skin='#B07A52',hair='#14110F',hairstyle='quiff',mustache='#14110F',brow_c='#14110F',top='#E8DCC0',jacket='#7A4A2A',trim='#63391E',pants='#3B4F78',shoes='#F2F2EE',sole='#C9C9C2',h=1.02,watch=True)
CUST3=dict(skin='#C89468',hair='#17120F',hairstyle='short',beard='#17120F',brow_c='#17120F',top='#8E5CC2',trim='#7648A8',pants='#22242B',shoes='#F2F2EE',sole='#C9C9C2',h=1.0,short=True)
HDAD=dict(sole='#EAE4D2',skin='#B9835C',hair='#1A1512',hairstyle='short',mustache='#1A1512',brow_c='#1A1512',top='#EAE4D2',trim='#D6CFBA',pants='#EAE4D2',kameez='#EAE4D2',waistcoat='#2F4A6A',wc_trim='#C9A24A',shoes='#EAE4D2',h=1.0)
HMOM=dict(sole='#C2591E',skin='#D6A07A',hair='#1E1A18',hairstyle='dupatta',dupatta='#F2C9D2',brow_c='#1E1A18',top='#C2591E',trim='#A0481A',pants='#C2591E',kameez='#C2591E',kameez_border='#F2C9D2',lashes=True,earrings='#E8C25A',shoes='#C2591E',h=.9)
GAUN=dict(skin='#E0AA80',hair='#1E1A18',hairstyle='dupatta',dupatta='#E8C25A',brow_c='#1E1A18',top='#7A3FA0',trim='#63308A',pants='#7A3FA0',kameez='#7A3FA0',kameez_border='#E8C25A',glasses=True,lashes=True,shoes='#C9A24A',h=.89)
GUNC=dict(skin='#A8714A',hair='#3A3430',hairstyle='old',beard='#D8D6D0',mustache='#D8D6D0',brow_c='#C9C6C0',top='#D8D2C2',trim='#C4BDAA',pants='#D8D2C2',kameez='#D8D2C2',waistcoat='#4A3A2C',wc_trim='#2E241A',shoes='#3A2A1E',glasses=True,h=.98)
# ================================================================ FOOD STREET (TOWN, ALLDAY, EAT3, TEENDAY, ELSE, PAYE, CHANAY, BBQ, TWO, DESSERT)
WK_A=[(-2.1,y,1) for y in (-6.0,-1.5,2.6,9.6,13.9,23.0)]; WK_B=[(.05,y,-1) for y in (-1.0,4.0,9.0,14.5,20.0,26.0)]; WK_C=[(2.0,y,1) for y in (6.5,15.0,20.0)]
def SH_STREET(view):
    night=view in ('BBQ','TWO','DESSERT')
    ST=street(night=night)
    mood={'PAYE':'lhr_morn','CHANAY':'lhr_noon'}.get(view,'lhr_night' if night else 'lhr_st')
    S,w,rp,bg=set_day(mood,expo=(.6 if night else 0.0),shadow=80)
    for vw,nm in (('PAYE','SIRI PAYE'),('CHANAY','CHANAY'),('BBQ','BBQ TIKKA'),('TEENDAY','TEENDAY')):
        if view==vw: SIGNT[nm]['keep']=1
    T=TBL_H
    def eaters():
        E=[person((0,0,0),-90,C,'smile',name=n) for C,n in ((LA2,'e0'),(PEHL,'pehl'),(LA1,'e2'))]
        for H in E: H['lo']=reach_up(H,T+.2); H['hi']=chin_up(H); H['rest']=rest_up(H)
        return E
    def eat_upd(E,t,skip=(),ys=(.4,2.3,4.2)):
        for i,(H,y) in enumerate(zip(E,ys)):
            reset(H); seat(H,t,2.79,y,-90)
            if i in skip: continue
            GEST(H,-1,H['rest'],0); munch(H,t,ph=i*.41,lo=H['lo'],hi=H['hi'],per=1.15+.12*i)
    if view=='TOWN':
        sun_dir(S,40,-15); E=eaters(); specs=WK_A[2:]+WK_B[1:]+WK_C; WKS=wk_make(specs,400)
        v1=person((-4.27,7.5,0),90,VEND1,'smile',name='vend1'); v2=person((4.27,13.25,0),-90,VEND2,'smile',name='vend2')
        def upd(t):
            eat_upd(E,t); wk_upd(WKS,specs,t); put_at(v1,t,-4.27,7.5,90); put_at(v2,t,4.27,13.25,-90)
            q=ease_out(cl(t/2.1)); camset((0,L(-10.5,-7.4,q),L(8.2,3.6,q)),(0,L(10,13,q),L(2.2,2.6,q)),L(19,22,q),9.0)
        return dict(upd=upd)
    if view in ('ALLDAY','EAT3','ELSE'):
        sun_dir(S,28,-70); E=eaters(); pe=E[1]
        nr=in_hand(pe,1,b_naan); kl=in_hand(pe,-1,b_kebab)
        specs=[(-2.1,24.0,1)]+[(.05,y,-1) for y in (13.0,19.0,25.5)]; WKS=wk_make(specs,460) if view=='ELSE' else []
        if view=='ALLDAY':
            def upd(t):
                eat_upd(E,t); munch(pe,t,ph=.3,s=-1,lo=pe['lo'],hi=pe['hi'],per=.9)
                q=ease(cl(t/dur('ALLDAY'))); y=L(1.30,1.25,q); camset((L(-1.95,-1.8,q),y,1.8),(2.79,y,1.5),24,5.6)      # two of them, both whole in frame
            return dict(upd=upd)
        if view=='EAT3':
            TB=[wt('EAT','EAT3',0),wt('EAT','EAT3',1),wt('EAT','EAT3',2)]
            # one plate pops up above his head on each "eat": the wrap, the burger, the fries + tenders (animated, on plates)
            PLT=[(food_plate('wrap',3),(2.42,2.86,2.74),10),(food_plate('karahi',5),(2.42,2.3,3.03),0),(food_plate('biryani',7),(2.42,1.74,2.74),-20)]      # the Ouii wrap, a karahi, a biryani
            for i,(o,pp,ps) in enumerate(PLT): sparkles(pp,.34,TB[i]-.02,TB[i]+.35,n=7,size=.03,seed=20+i,rise=.25,mat=M('#FFE7A8',.3,emit=5)); o.scale=(0,0,0)
            spot((.9,2.3,3.5),(2.42,2.3,2.9),70,size=62,blend=.7,col=(1,.97,.92),r=.6,shadow=False)
            def upd(t):
                eat_upd(E,t,skip=(1,),ys=(.05,2.3,4.55))      # (the neighbours sit just out of this close frame)
                for i,(o,pp,ps) in enumerate(PLT):
                    k=pop(t-TB[i]+.03); o.scale=(k,k,k); o.location=(pp[0],pp[1],pp[2]+.025*math.sin(t*2.4+i*1.9)); o.rotation_euler=(0,R(-58),R(ps+9*math.sin(t*1.8+i*2.1)))
                k1=bump(t,TB[0]-.2,TB[0]+.02,TB[0]+.3); k2=bump(t,TB[1]-.2,TB[1]+.02,TB[1]+.3); k3=bump(t,TB[2]-.2,TB[2]+.02,TB[2]+.42)
                GEST(pe,1,L(pe['lo'],pe['hi'],max(k1,k3)),-45); GEST(pe,-1,L(pe['lo'],pe['hi'],max(k2,k3)),-45)
                kk=max(k1,k2,k3); pe['head'].rotation_euler[0]=R(5*kk); face(pe,mouth='O' if kk>.55 else ('flat' if int(t*9)%2 else 'smile'),brow=.05,eyes=1.08)
                q=ease(cl(t/dur('EAT3'))); camset((L(-.5,-.3,q),2.3,1.92),(2.79,2.3,1.76),28,4.0,focus=(2.5,2.3,1.9))
            return dict(upd=upd)
        def upd(t):
            eat_upd(E,t*1.5); munch(pe,t*1.5,ph=.3,s=-1,lo=pe['lo'],hi=pe['hi'],per=.9); wk_upd(WKS,specs,t)
            q=ease(cl(t/dur('ELSE'))); camset((L(.9,1.1,q),L(-3.6,-3.0,q),L(3.5,3.2,q)),(2.6,2.8,1.0),24,7.5)      # down the whole table from up high: all three of them in frame, the street beyond
        return dict(upd=upd)
    if view=='TEENDAY':
        sun_dir(S,36,-150)
        vd=person((4.27,26.5,0),-90,VEND4,'flat',name='vend4'); A1=person((0,0,0),0,lahori(505),'frown',name='av1'); KD=person((0,0,0),0,local(371,kid=True,female=False),'o',name='kid')
        PATH=[(1.7,29.3,0),(1.5,28.3,0),(.7,26.6,0),(.7,24.8,0),(1.9,22.6,0),(1.9,14.0,0)]; LT=path_len(PATH); KP=[(1.25,25.6,0),(1.45,24.6,0),(1.9,22.0,0),(1.9,15.0,0)]
        specs=[]; WKS=[]      # (lane walkers up the street are never in this frame)
        tZ=wt('TEENDAY','TEENDAY')-.12
        puff((3.15,26.5,1.75),tZ+.05,size=.2,n=6,col=M('#9DBF5A',.9,alpha=.55),rise=.7,life=1.0,seed=3)
        fly=oico((0,0,0),.03,M('#1B1B22',.5),sub=1)
        def upd(t):
            put_at(vd,t,4.27,26.5,-90); GEST(vd,1,34+10*math.sin(t*2.2),20); face(vd,mouth='flat',brow=-.01,brow_r=-8); vd['head'].rotation_euler[0]=R(8+3*math.sin(t*1.1))
            wk_upd(WKS,specs,t)
            H=A1; reset(H); d=max(0,min(LT-.01,.3+2.1*t)); p,h=path_pos(PATH,d); p2,h2=path_pos(PATH,min(LT,d+.6)); h=lerp_angle(h,h2,.5)
            H['z0']=0; H['root'].location=(p.x,p.y,.008); H['root'].rotation_euler=(0,0,R(h)); walk(H,d,step=.6,arm=22); blink(H,t)
            near=sm(cl(1-abs(p.y-26.2)/2.3),0,.6); GEST(H,1,L(0,118,near),L(0,-58,near)); H['head'].rotation_euler[2]=R(-48*near); face(H,mouth='frown',brow=-.02,brow_r=9)
            # the kid takes one sniff and runs for it
            if t<.7: put_at(KD,t,1.25,25.6,-115); face(KD,mouth='o' if t<.45 else 'frown',brow=.06,eyes=1.15); GEST(KD,1,110*sm(t,.3,.6),-50)
            else: reset(KD); walk_path(KD,KP,t,.7,3.3,step=.5,ease_in=.12,ease_out_=.05,run_=True); blink(KD,t); face(KD,mouth='shout',brow=.06)
            fly.location=(3.15+.45*math.cos(t*7),26.5+.45*math.sin(t*9),1.75+.15*math.sin(t*13))
            k=ease_out(cl((t-tZ)/.22)); SHAKE[0]=.012*bump(t,tZ+.15,tZ+.24,tZ+.6)
            pq=ease(cl(t/3.0)); camset((L(-2.6,-1.2,k),L(22.3,23.3,k),L(2.0,1.85,k)),(L(L(2.6,3.0,pq),3.55,k),L(L(27.6,26.6,pq),26.85,k),L(1.45,1.7,k)),L(24,36,k),L(6.3,4.5,k),focus=(3.3,26.5,1.5))
        return dict(upd=upd)
    if view=='PAYE':
        v1=person((0,0,0),90,VEND1,'smile',name='vend1'); c1=person((0,0,0),60,CUST1,'smile',name='cust1'); in_hand(v1,1,b_ladle)
        c1['lo']=reach_up(c1,T+.2); c1['hi']=chin_up(c1); c1['rest']=rest_up(c1)
        steam((-3.4,6.05,2.1),-.6,dur('PAYE')+.2,n=14,seed=6,size=.12); steam((-1.72,7.26,T+.12),-.4,dur('PAYE'),n=6,seed=8,size=.05)
        area((-2.2,6.0,3.2),160,(2.5,2.0),(1,.9,.78),shadow=False)
        def upd(t):
            put_at(v1,t,-4.27,7.5,90); GEST(v1,1,72+8*math.sin(t*5),-8); face(v1,mouth='smile',brow=.03); v1['head'].rotation_euler[0]=R(10)
            reset(c1); seat(c1,t,-2.3,7.6,60); GEST(c1,-1,c1['rest'],0); munch(c1,t,ph=.2,lo=c1['lo'],hi=c1['hi'],per=.8)
            q=ease(cl(t/dur('PAYE'))); camset((L(1.1,.9,q),L(4.9,5.2,q),1.6),(-2.75,7.0,1.75),27,5.6,focus=(-2.3,7.6,1.8))
        return dict(upd=upd)
    if view=='CHANAY':
        v2=person((0,0,0),-90,VEND2,'smile',name='vend2'); c2=person((0,0,0),-57,CUST2,'smile',name='cust2'); in_hand(v2,1,b_naan)
        u=c2['u']; pl=empty((-1.05*u,-1.75*u,3.02*u),c2['root']); ocyl((0,0,0),.15,.016,STEEL,pl,rot=(0,0,0),seg=16); ocyl((0,0,.014),.125,.016,M('#C9953A',.6),pl,rot=(0,0,0),seg=14); in_hand(c2,1,b_naan)
        hi=chin_up(c2)
        def upd(t):
            put_at(v2,t,4.27,13.25,-90); GEST(v2,1,78+6*math.sin(t*5.5),-6); face(v2,mouth='grin',brow=.03); v2['head'].rotation_euler[0]=R(9)
            put_at(c2,t,1.5,11.45,-105); GEST(c2,-1,62,-12); munch(c2,t,ph=.15,lo=58,hi=hi,per=.8,inw=30)
            q=ease(cl(t/dur('CHANAY'))); camset((L(-2.3,-2.1,q),L(12.25,12.1,q),1.62),(3.0,12.1,1.5),26,5.6,focus=(1.5,11.45,1.8))
        return dict(upd=upd)
    if view=='BBQ':
        v3=person((0,0,0),90,VEND3,'grin',name='vend3'); c3=person((0,0,0),31,CUST3,'smile',name='cust3'); in_hand(c3,1,b_kebab)
        c3['hi']=chin_up(c3); c3['rest']=rest_up(c3)
        u=v3['u']; fan=empty((.5*u,-.14*u,-2.0*u),v3['arm'][1]); obox((0,-.02,-.02),(.012,.012,.14),WOODM,.003,fan); obox((0,-.02,-.28),(.16,.008,.14),M('#D9B27A',.8,kind='fabric'),.01,fan)
        fl=point((-3.0,19.5,1.6),420,(1,.55,.25),r=.25,shadow=True); area((-2.2,20.2,3.5),420,(3.2,2.6),(1,.84,.62),shadow=False); point((-.6,19.0,2.6),160,(1,.85,.62),r=.3,shadow=False)
        for k in range(7): flame(lambda t,k=k: (-3.0+.12*math.sin(k*2.1),19.0+.17*k,1.12),-.2+.27*k,dur=.55,size=.07,seed=k,dirv=(0,0,1))
        sparkles((-3.0,19.5,1.5),.55,-.3,dur('BBQ'),n=46,size=.028,seed=5,rise=1.3)
        puff((-3.0,19.6,2.0),-.5,size=.22,n=5,col=M('#5A5A62',.95,alpha=.22),rise=1.6,life=2.8,seed=2)
        def upd(t):
            put_at(v3,t,-3.95,19.5,90); GEST(v3,1,86+12*math.sin(t*11),-6); GEST(v3,-1,40,10); face(v3,mouth='grin',brow=.03); v3['head'].rotation_euler[0]=R(10)
            reset(c3); seat(c3,t,-1.75,21.55,31); GEST(c3,-1,c3['rest'],0); munch(c3,t,ph=.2,lo=62,hi=c3['hi'],per=.8,inw=30)
            fl.data.energy=420*(1+.25*math.sin(t*23)+.15*math.sin(t*37))
            q=ease(cl(t/dur('BBQ'))); camset((L(1.0,.9,q),L(17.0,17.15,q),1.6),(-2.66,20.41,1.5),20,5.6,focus=(-3.0,19.5,1.4))
        return dict(upd=upd)
    # ---- TWO / DESSERT: the two stomachs, beside the mithai cart at night
    PX,PY=-1.2,31.7; SIGNT['MITHAI']['keep']=1
    pe=person((0,0,0),90,PEHL,'smile',name='pehl'); v5=person((0,0,0),90,VEND5,'smile',name='vend5'); X=xray(pe); u=pe['u']
    pl=empty((2.34*u,-1.12*u,3.2*u),pe['root']); ocyl((0,0,0),.16,.016,STEEL,pl,rot=(0,0,0),seg=16)
    JM=[oico((.07*math.cos(k*2.1),.07*math.sin(k*2.1),.06),.055,M('#5A2A14',.35,spec=.7),pl,sub=2) for k in range(3)]
    jh=in_hand(pe,-1,b_jamun); hi=chin_up(pe)
    area((-.6,32.2,3.5),330,(3.0,2.6),(1,.86,.66),shadow=False); point((-3.15,33.0,2.25),150,(1,.8,.55),r=.3,shadow=False); point((1.2,31.2,2.6),90,(.7,.8,1.0),r=.3,shadow=False)
    def cam(t,key):
        q=ease(cl(t/dur(key))); a_,b_=((2.5,2.35) if key=='TWO' else (2.35,2.15)); camset((L(a_,b_,q),32.2,1.72),(-1.8,32.2,1.42),22,5.6,focus=(PX,PY,1.4))      # (aimed a little left: he is whole in the frame)
    if view=='TWO':
        tP=wt('TWO','TWO')-.22
        def upd(t):
            put_at(v5,t,-4.27,33.0,90); face(v5,mouth='smile',brow=.02)
            put_at(pe,t,PX,PY,90); k=pop(t-tP); X['pe'].scale=(k,k,k); X['f1'].scale=(1,1,1); X['f2'].scale=(1,1,0.001); pl.scale=(0,0,0); jh.scale=(0,0,0)
            X['full'].scale=(1,1,1) if int(t*5)%2 else (.85,.85,.85)
            if t<tP: GEST(pe,1,52+8*math.sin(t*9),-34); GEST(pe,-1,10,8)
            else: GEST(pe,1,24,26); GEST(pe,-1,24,26)
            face(pe,mouth='grin' if t>tP else 'smile',brow=.05,eyes=1.06); pe['head'].rotation_euler[0]=R(8*cl((t-tP)/.3)); cam(t,'TWO')
        return dict(upd=upd)
    tD=wt('DESSERT','DESSERT')
    def upd(t):
        put_at(v5,t,-4.27,33.0,90); face(v5,mouth='grin',brow=.03); GEST(v5,1,40+6*math.sin(t*4),10)
        put_at(pe,t,PX,PY,90); X['pe'].scale=(1,1,1); X['f1'].scale=(1,1,1); X['full'].scale=(1,1,1)
        GEST(pe,1,62,35); pl.scale=(1,1,1)
        b1=bump(t,.45,.72,1.02); b2=bump(t,1.1,1.37,1.67); b3=bump(t,tD-.1,tD+.17,tD+.47); kk=max(b1,b2,b3)
        GEST(pe,-1,L(34,hi,kk),-30); jh.scale=(1,1,1) if kk>.05 else (0,0,0)
        eaten=(t>.72)+(t>1.37)+(t>tD+.17)
        for i,o in enumerate(JM): o.scale=(0,0,0) if i<eaten else (1,1,1)
        fill=cl((t-.72)/(dur('DESSERT')-.9)); X['f2'].scale=(1,1,max(.001,.85*ease(fill)))
        for i,b in enumerate(X['bits']):
            tb=(.78,1.0,1.43,1.6,tD+.23,tD+.4)[i]; q=(t-tb)/.3
            if 0<q<1: b.scale=(1,1,1); b.location=(.2+.05*math.sin(i*2.3),-.05,L(.36,-.2,q*q))
            else: b.scale=(0,0,0)
        face(pe,mouth='O' if kk>.6 else ('grin' if int(t*8)%2 else 'smile'),brow=.06,eyes=1.08); pe['head'].rotation_euler[0]=R(5*kk); cam(t,'DESSERT')
    return dict(upd=upd)
for v in ('TOWN','ALLDAY','EAT3','TEENDAY','ELSE','PAYE','CHANAY','BBQ','TWO','DESSERT'): SHOTS[v]=(lambda v=v: SH_STREET(v))
# ================================================================ DRAWING ROOM (GUESTS, AFTER)
def SH_LOUNGE(view):
    LG=lounge(); S,A,w,bg=setup_interior('day',room=(0,0,3.55),res=PCT,samples=SAMPLES); S.data.energy=0.0; A.data.energy=70; bg.inputs[1].default_value=.2
    bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','0'))
    area((0,.6,3.3),260,(3.2,2.4),(1,.93,.82),shadow=True); spot((0,-5.4,3.0),(0,1.6,1.3),700,size=70,blend=.6,col=(1,.95,.88),r=.6,shadow=False)
    area((-5.2,-1.6,1.9),170,(2.2,1.8),(.74,.86,1.0),rot=(0,R(-90),0),shadow=False); point((-4.6,3.0,1.7),40,(1,.78,.5),r=.2,shadow=False); area((3.65,5.2,3.2),90,(1.5,1.5),(1,.9,.76),shadow=False)
    dad=person((0,0,0),0,HDAD,'smile',name='dad'); mom=person((0,0,0),0,HMOM,'smile',name='mom'); ga=person((0,0,0),180,GAUN,'smile',name='gaun'); gu=person((0,0,0),180,GUNC,'smile',name='gunc')
    DX,MX=-.9,.9; DR=LG['door']
    def doors(k):
        for d,sgn in DR: d.rotation_euler[2]=R(100*sgn*k)
    if view=='GUESTS':
        ga['root'].scale=(0,0,0); gu['root'].scale=(0,0,0)
        C0=Vector((0,-1.9,2.4)); TG=Vector((0,1.6,1.0)); dv=(TG-C0).normalized(); rv=Vector((1,0,0)); uv_=rv.cross(dv)
        SK=M(GAUN['skin'],.55,spec=.3); SL=M(GAUN['top'],.8,kind='fabric',spec=.2); HND=[]
        for sgn in (-1,1):
            e=empty((0,0,0)); obox((0,0,0),(.085,.1,.07),SK,.03,e); obox((sgn*.03,-.34,-.02),(.1,.26,.09),SL,.03,e); obox((sgn*.015,-.1,-.01),(.105,.03,.095),M(GAUN['kameez_border'],.6),.01,e)
            if sgn<0: ocyl((0,.02,.085),.12,.014,M('#F4F1EA',.35),e,rot=(0,0,0),seg=16); ocyl((0,.02,.135),.062,.085,M('#F4F1EA',.35),e,rot=(0,0,0),seg=14); ocyl((0,.02,.172),.052,.01,M('#8E5A2E',.5),e,rot=(0,0,0),seg=12)
            else: oico((0,.06,.085),.085,GOLDF,e,sc=(1,.75,.85),sub=1,smooth=False)
            e.rotation_euler=(R(-18),0,R(-sgn*24)); HND.append((e,sgn))
        def upd(t):
            doors(0)
            for H,x,rz_ in ((dad,DX,14),(mom,MX,-14)): reset(H); seat(H,t,x,2.3,rz_); GEST(H,1,26,6); GEST(H,-1,26,6)
            for e,sgn in HND:
                bob=bump((t+(.0 if sgn>0 else .9))%1.8,.15,.55,1.0); p=C0+dv*(.78-.1*bob)+rv*(sgn*.25)+uv_*(-.44+.07*bob); e.location=p
            # dad's hand creeps toward the samosas, mom's glare snaps it back; both keep staring at the guest's samosa
            k=bump(t,.55,1.45,1.8); dad['root'].rotation_euler[0]=R(13*k); GEST(dad,1,L(26,74,k),-L(6,30,k)); dad['head'].rotation_euler[0]=R(6+10*k)
            g=bump(t,1.3,1.5,2.3); mom['head'].rotation_euler[2]=R(-58*g); mom['head'].rotation_euler[0]=R(6*(1-g)); face(mom,mouth='flat' if g>.3 else 'smile',brow=-.03*g+.03,brow_r=14*g)
            face(dad,mouth='o' if .9<t<1.6 else 'grin',brow=.05,eyes=1.12 if t>1.5 else 1.04)
            q=ease(cl(t/dur('GUESTS'))); camset(tuple(C0+dv*(.25*q)),tuple(TG),22,6.3,focus=(0,2.3,1.6))
        return dict(upd=upd)
    FD=LG['food']; r=random.Random(3); ORD=list(range(len(FD))); r.shuffle(ORD)
    for H,s_,b in ((dad,1,b_samosa),(dad,-1,b_samosa),(mom,1,b_samosa),(mom,-1,b_naan)): in_hand(H,s_,b)
    def upd(t):
        doors(1-ease(cl((t-.55)/.4)))
        walk_path(ga,[(3.65,2.9,0),(3.65,5.5,0)],t,-.2,.9,step=.5,arm=18); ga['root'].scale=(0,0,0) if t>.95 else (1,1,1); gu['root'].scale=(0,0,0)
        tp=1.0; k=ease(cl((t-tp)/.3))
        for i,(H,x) in enumerate(((dad,DX),(mom,MX))):
            reset(H); blink(H,t)
            if t<tp:
                put_at(H,t,x,1.42,L(-38,-28,i)); GEST(H,1,118+10*math.sin(t*10+i),24); face(H,mouth='grin',brow=.05); look_at(H,(3.65,3.7,1.9),.7)
            else:
                H['z0']=0; H['root'].location[0]=x; H['root'].location[1]=1.5; H['root'].rotation_euler[2]=0; kneel(H,k,bow=1.2)
                ph=(t-tp)*5.2+i*1.7; a=.5+.5*math.sin(ph*2); b=.5+.5*math.sin(ph*2+pi)
                GEST(H,1,L(50,93,a),-36); GEST(H,-1,L(50,93,b),-36); face(H,mouth='O' if max(a,b)>.8 else ('grin' if int(t*10)%2 else 'flat'),brow=.06,eyes=1.12); H['head'].rotation_euler[0]=R(14)
        n=int(len(FD)*cl((t-tp-.15)/1.3))
        for j,idx in enumerate(ORD): FD[idx].scale=(0,0,0) if j<n else (1,1,1)
        q=ease(cl((t-tp+.1)/.5)); camset((L(-.3,0,q),L(-3.9,-3.15,q),L(2.1,2.05,q)),(L(.9,0,q),L(2.6,1.3,q),L(1.4,.95,q)),L(21,23,q),6.3,focus=(0,1.5,1.2))
    return dict(upd=upd)
for v in ('GUESTS','AFTER'): SHOTS[v]=(lambda v=v: SH_LOUNGE(v))
# ================================================================ DINING ROOM — meet Hamza (HAMZA1, AMMI)
def SH_HAMZA(view):
    DN=dining(ceil=True,chairs=('hamza','dadi','zoya')); S,A,w,bg=setup_interior('evening',room=(0,0,3.55),res=PCT,samples=SAMPLES); S.data.energy=0.0; A.data.energy=80; bg.inputs[1].default_value=.14
    bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','-.05'))
    area((0,.1,3.3),190,(1.5,3.0),(1,.9,.76),shadow=True); spot((.9,-5.6,3.1),(.9,1.6,1.4),640,size=66,blend=.6,col=(1,.94,.86),r=.6,shadow=False)
    area((-5.9,.4,1.9),160,(2.2,1.8),(.72,.84,1.0),rot=(0,R(-90),0),shadow=False); point((2.95,2.9,1.6),40,(1,.78,.5),r=.2,shadow=False)
    TZ=DIN['TZ']; fan=DN['fan']; ham=person((0,0,0),0,HAMZA2,'smile',name='hamza'); ammi=person((0,0,0),-70,AMMI_H,'grin',name='ammi'); in_hand(ammi,1,b_ladle)
    rest=rest_up(ham,TZ,.52); u=ham['u']
    master=tinday_dish(); master.location=(0,0,-50); HY=DIN['seat']['hamza'][1]; DP=[(-.45,1.02),(0,.8),(.45,1.02)]; DS=[dup(master,loc=(x,y,TZ),rz=40*i,s=.75) for i,(x,y) in enumerate(DP)]
    def base(t):
        fan.rotation_euler[2]=t*7.5; reset(ham); seat(ham,t,0,HY,0,sh=.52); GEST(ham,1,rest,0); GEST(ham,-1,rest,0)
        put_at(ammi,t,2.05,1.65,-60); GEST(ammi,1,48+5*math.sin(t*3),18); GEST(ammi,-1,30,-20); face(ammi,mouth='grin',brow=.04); ammi['head'].rotation_euler[0]=R(6+4*math.sin(t*5))
    if view=='HAMZA1':
        tag=nametag('HAMZA',size=.19); tH=wt('HAMZA','HAMZA1'); TD=[wt('DAY','HAMZA1')-.25,wt('LIFE','HAMZA1')-.25,wt('JUST','HAMZA1')-.25]
        for i,(x,y) in enumerate(DP): puff((x,y,TZ+.05),TD[i]+.25,size=.1,n=4,col=M('#F2EEEA',.9,alpha=.5),rise=.2,life=.5,seed=i)
        def upd(t):
            base(t); n=sum(1 for td in TD if t>td+.25)
            for i,(o,(x,y)) in enumerate(zip(DS,DP)):
                tt=t-TD[i]
                if tt<=0: o.scale=(0,0,0)
                else: o.scale=(.75,.75,.75); o.location=(x,y,fall(tt,TZ+1.9,TZ,g=60,e=.22))
            if n==0:
                GEST(ham,-1,150+10*math.sin(t*12),30) if t<tH+.75 else None; face(ham,mouth='grin',brow=.05,eyes=1.05)
            else:
                face(ham,mouth=('o','flat','frown')[n-1],brow=(.06,-.01,-.03)[n-1],brow_r=(0,6,-12)[n-1],eyes=1.12 if n==1 else 1.0); ham['head'].rotation_euler[0]=R((6,10,16)[n-1]); ham['root'].rotation_euler[0]=R((0,2,5)[n-1])
            hp=headpos(ham); k=pop(t-tH+.05) if t<tH+1.5 else 1.0; tag_face(tag,(hp.x,hp.y-.45,hp.z+1.2*u+.36),k)
            q=ease(cl(t/dur('HAMZA1'))); camset((.9,L(-2.5,-2.1,q),L(2.3,2.2,q)),(.9,2.0,L(1.62,1.52,q)),21,6.3,focus=(0,2.1,1.9))
        return dict(upd=upd)
    def upd(t):
        base(t)
        for o,(x,y) in zip(DS,DP): o.scale=(.75,.75,.75); o.location=(x,y,TZ)
        look_at(ham,(2.05,1.65,2.0),.55,maxyaw=70); GEST(ham,1,92+7*math.sin(t*9),8); mouth_talk(ham,t,.1,dur('AMMI')-.2,shapes=('o','flat','O','smile'),rate=9,rest='frown')
        face(ham,brow=-.02,brow_r=-12); ham['head'].rotation_euler[0]=R(4)
        look_at(ammi,(0,2.164,1.9),.8); ammi['head'].rotation_euler[0]=R(4+5*math.sin(t*6))
        q=ease(cl(t/dur('AMMI'))); camset((.4,L(-2.35,-2.25,q),2.0),(.95,1.9,1.72),19,6.3,focus=(.6,2.0,1.8))      # wide enough that both of them are whole in frame
    return dict(upd=upd)
for v in ('HAMZA1','AMMI'): SHOTS[v]=(lambda v=v: SH_HAMZA(v))
# ================================================================ HOLIDAY (calendar) + FIESTA (festival at the branch)
def SH_HOLIDAY():
    CW=calwall(); S,A,w,bg=setup_interior('day',room=(0,-1.5,3.6),res=PCT,samples=SAMPLES); S.data.energy=0.0; A.data.energy=18; bg.inputs[1].default_value=.15
    area((0,-2.4,2.9),75,(2.6,1.6),(1,.95,.88),rot=(R(55),0,0),shadow=True); area((-2.6,-1.2,2.2),22,(1.5,1.5),(.75,.86,1.0),rot=(0,R(-70),0),shadow=False)
    pg=CW['page']; tN=wt('NATIONAL','HOLIDAY')
    sparkles((0,-.3,2.0),.9,tN-.15,tN+1.0,n=34,size=.035,seed=7,rise=.3,mat=M('#FFE7A8',.3,emit=6)); confetti(-1.2,1.2,-1.4,-.2,3.4,70,seed=4,size=.04,t0=tN-.3)
    def upd(t):
        a=sm(t,tN-.75,tN-.4); b=cl((t-(tN-.4))/.5)
        pg.rotation_euler=(R(-28*a)-R(40)*b,R(30)*b,R(25)*b); pg.location=(-1.6*b*b,-.075-.6*b,2.62+1.3*b-2.4*b*b)
        if b>=1: pg.scale=(0,0,0)
        else: pg.scale=(1,1,1)
        q=ease(cl(t/dur('HOLIDAY'))); camset((0,L(-2.9,-2.5,q),L(1.85,1.9,q)),(0,0,1.6),35,8.0)      # the calendar sits in the upper two thirds: the caption line stays clear of its text
    return dict(upd=upd)
SHOTS['HOLIDAY']=SH_HOLIDAY
def SH_FIESTA():
    V=branch2(tables=False,cars=True,arch=False); fiesta_dress(); S,w,rp,bg=set_day('ouii',expo=0.0)
    st1=person((0,0,0),0,STAFF1,'grin',name='staff1'); st2=person((0,0,0),0,STAFF2,'grin',name='staff2')
    big=fries_bowl(hero=True,seed=3); big.location=(0,-7.2,.97); big.scale=(4,4,4); big.rotation_euler=(0,0,R(8))
    small=fries_bowl(hero=False,seed=6); small.location=(0,0,-50)
    SP=[(-2.3,-9.3,8),(2.3,-9.3,-8),(-2.6,-7.2,10),(2.6,-7.2,-10),(-4.2,-9.3,14),(4.2,-9.3,-14),(-2.4,-5.3,8),(2.4,-5.3,-8),(-4.5,-7.2,16),(4.5,-7.2,-16),(-4.4,-5.3,14),(4.4,-5.3,-14)]
    CR=[]
    for i,(x,y,rz) in enumerate(SP):
        C=(PEHL,LA1,LA2,LA3)[i] if i<4 else lahori(70+i*3); H=person((0,0,0),rz,C,'grin',name='c%d'%i); bw=dup(small) if i%3==0 else None; CR.append((H,x,y,rz,bw))
    sparkles((0,-7.2,3.0),1.6,.1,3.2,n=50,size=.06,seed=4,rise=.8,mat=M('#FFE7A8',.3,emit=6)); confetti(-9,9,-13,-2.5,11.5,190,seed=5); balloons(26,-11,11,-8,3,7.6,17,seed=3)
    def upd(t):
        staff2(st1,st2,t)
        for i,(H,x,y,rz,bw) in enumerate(CR):
            put_at(H,t,x,y,rz); hop=abs(math.sin(t*5.2+i*1.1))*.16; H['root'].location[2]=.008+hop
            if bw is not None: hold(H,bw,up=78)
            else: GEST(H,1,150+14*math.sin(t*10+i),4); GEST(H,-1,150+14*math.sin(t*10+i+1.6),4)
            face(H,mouth=('grin','shout','grin','O')[i%4],brow=.06); H['head'].rotation_euler[0]=R(-8)
        q=ease(cl(t/dur('FIESTA'))); camset((L(.5,0,q),L(-21.0,-21.4,q),L(2.3,3.5,q)),(0,L(-6.5,-4.5,q),L(5.0,5.9,q)),L(21,20,q),9.0)      # far enough back that the whole crowd is in frame from the first frame
    return dict(upd=upd)
SHOTS['FIESTA']=SH_FIESTA
