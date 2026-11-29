# ================================================================ OUII loaded fries — sample film (13 shots, narration-timed)
ROOT='/home/claude/ouii'
_SJ=json.load(open(ROOT+'/audio/seq.json')); SEQ=[(k,t) for k,t in _SJ['seq']]; END=_SJ['end']; SHOTS={}
WJ=json.load(open(ROOT+'/audio/words.json'))
def TK(key): return [t for k,t in SEQ if k==key][0]
def dur(key):
    i=[k for k,_ in SEQ].index(key); return (SEQ[i+1][1] if i+1<len(SEQ) else END)-SEQ[i][1]
def wt(word,key,nth=0,end=False):
    """time (seconds into shot `key`) when the narrator says WORD (nth occurrence inside that shot)"""
    c=[w_ for w_ in WJ if w_['key']==key and w_['w']==word.upper()]
    return (c[nth]['t1'] if end else c[nth]['t0'])-TK(key)
def cl(x): return max(0.0,min(1.0,x))
def L(a,b,q): return a+(b-a)*q
def sm(t,a,b): return ease(cl((t-a)/max(1e-6,b-a)))
def headpos(H):
    bpy.context.view_layer.update(); return H['head'].matrix_world.translation.copy()
def cf(H,d=2.2,lat=.35,dz=0.0,lens=30,fs=3.5,tgt_dz=-.05):
    hp_=headpos(H); a=H['root'].rotation_euler[2]; fwd=Vector((math.sin(a),-math.cos(a),0)); rt=Vector((math.cos(a),math.sin(a),0))
    pos=hp_+fwd*d+rt*lat+Vector((0,0,dz)); tg=hp_+Vector((0,0,tgt_dz)); camset(tuple(pos),tuple(tg),lens,fs,focus=tuple(hp_))
def put_at(H,t,x,y,rz,z=.0):
    H['root'].location=(x,y,z+.008); H['z0']=z; stand(H,t); H['root'].location[2]=z+.008; H['root'].rotation_euler[2]=R(rz); blink(H,t)
SH=SEAT_H; TBL=TBL_H
def seat(H,t,x,y,rz,sh=SH,z=0.0,legs=90):
    blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,sh+z,legs)
def reach_up(H,topz,sh=SH):
    """arm angle (deg from hanging) that puts the hand of a seated avatar on something whose top is at topz"""
    u=H['u']; c=(sh+2.4*u-topz-.09)/(1.8*u); return math.degrees(math.acos(max(-.6,min(.8,c))))
def spot(loc,tg,e,size=70,blend=.5,col=(1,1,1),r=.5,shadow=True):
    bpy.ops.object.light_add(type='SPOT',location=loc); p=bpy.context.object; p.data.energy=e; p.data.color=col; p.data.spot_size=R(size); p.data.spot_blend=blend; p.data.shadow_soft_size=r; p.data.use_shadow=shadow
    p.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return p
def rest_up(H,topz=None,sh=SH):
    """arm angle for a hand lying ON a table top (the hand block's lowest corner just above topz)"""
    return reach_up(H,(TBL if topz is None else topz)+.135,sh)
def chin_up(H):
    """arm angle that brings the hand up to just under the chin (so the mouth stays visible while eating)"""
    u=H['u']; return math.degrees(math.acos((-.25*u+.05)/(1.8*u)))
PEOPLE=[]
_person0=person
def person(loc,rz,C,mouth='smile',name=None):
    H=_person0(loc,rz,C,mouth,name); H['nm']=name or 'p%d'%len(PEOPLE); PEOPLE.append(H); return H
def GEST(H,s,up=50,out=15): H['arm'][s].rotation_euler=(R(-up),0,R(out*s))
def side(H,s,a=85): H['arm'][s].rotation_euler=(0,R(-a*s),0)
def reset(H):
    H['arm'][1].rotation_euler=(0,0,0); H['arm'][-1].rotation_euler=(0,0,0); H['head'].rotation_euler=(0,0,0); H['root'].rotation_euler[0]=0; H['root'].rotation_euler[1]=0; H['root'].scale=(1,1,1)
def gsit(H,t,x,y,rz,z=0.0):
    reset(H); blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,.015+z,88)
def lie(H,t,x,y,rz,z=0.0):
    """flat on the back, head toward the direction the avatar's back faced"""
    reset(H); blink(H,t); legs0(H); u=H['u']; H['z0']=z; H['root'].location=(x,y,z+.5*u+.012); H['root'].rotation_euler=(R(-90),0,R(rz))
def hold(H,bw,up=72,inw=11,grip=.25):
    """hold a bowl in both hands in front of the chest (bowl parented to the body, hands on its sides)"""
    u=H['u']; GEST(H,1,up,-inw); GEST(H,-1,up,-inw); a=R(up); f=R(inw)
    y=-(.5*u*math.sin(f)+1.8*u*math.sin(a)*math.cos(f)); z=3.9*u-1.8*u*math.cos(a)-grip
    if bw.parent is not H['root']: bw.parent=H['root']
    bw.location=(0,y,z); bw.rotation_euler=(0,0,0); bw.scale=(1,1,1)
def munch(H,t,ph=0.0,s=1,per=1.2,lo=60,hi=94,fry=None,inw=45):
    """hand goes from the food (lo) up to the chin (hi) and back; the arm is yawed inward so the hand travels on the body's centre line"""
    q=((t+ph)%per)/per
    if q<.3: k=ease(q/.3)
    elif q<.48: k=1
    elif q<.72: k=1-ease((q-.48)/.24)
    else: k=0
    GEST(H,s,L(lo,hi,k),-inw); H['head'].rotation_euler[0]=R(5*k)
    face(H,mouth='O' if .26<q<.5 else ('flat' if int((t+ph)*8)%2 else 'smile'))
    if fry is not None: fry.scale=(1,1,1) if .04<q<.44 else (0,0,0)
    return q
FRYM=M('#E6B146',.55,kind='fabric',spec=.25,sc=.5)
def mouth_fry(H):
    """two fries that will not go down any more, poking out of the mouth"""
    u=H['u']; return [obox(((-.07+.15*i)*u,-.62*u-.05,(.29+.03*i)*u),(.018,.06,.018),FRYM,.005,H['head'],rot=(R(-14+10*i),0,R(-16+34*i))) for i in range(2)]
def nametag(lab,col='#F06A22',size=.2):
    e=empty((0,0,0)); w=size*.62*len(lab)+.2; obox((0,.03,0),(w/2,.012,size*.78),M(col,.5,emit=.9),.03,e); text(lab,(0,0,-.005),(0,-1,0),size,M('#FFFFFF',.4,emit=2.4),.008,e); e.scale=(0,0,0); return e
def tag_face(e,pos,k=1.0,yaw_to=None):
    e.location=pos; e.scale=(k,k,k)
    if yaw_to is not None: e.rotation_euler=(0,0,math.atan2(yaw_to[0]-pos[0],-(yaw_to[1]-pos[1])))
MOODS['lhr']=dict(sun=(50,-36),e=3.1,col=(1,.94,.84),top='#5C9BE2',bot='#E3ECF2',sky=.9,mist='#E6DECE',cloud='#FFFFFF',cov=.56)
MOODS['lhr_gold']=dict(sun=(70,-52),e=2.7,col=(1,.74,.48),top='#5E84CC',bot='#FFC08A',sky=.8,mist='#F2C9A2',cloud='#F4B0A0',cov=.47,cstr=.8)
# ---------------------------------------------------------------- cast (all new outfits for this film)
PEHL=dict(skin='#B9835C',hair='#17120F',hairstyle='short',mustache='#17120F',brow_c='#17120F',top='#EFE9DA',trim='#DDD5C2',pants='#EFE9DA',kameez='#EFE9DA',waistcoat='#1F5A4A',wc_trim='#D9B24A',shoes='#5A3A22',h=1.04)
WAITR=dict(skin='#A8714A',hair='#14110F',hairstyle='cap',cap='#7A1E2E',brow_c='#14110F',top='#F4F1EA',trim='#E0DCD0',pants='#2B2C33',apron='#7A1E2E',shoes='#22242B',h=.97)
STAFF1=dict(skin='#C68A5E',hair='#14110F',hairstyle='cap',cap='#F06A22',brow_c='#14110F',top='#F06A22',trim='#D85A18',pants='#22242B',shoes='#F2F2EE',sole='#C9C9C2',short=True,h=.98)
STAFF2=dict(skin='#D6A07A',hair='#1E1612',hairstyle='ponytail',tie_c='#F06A22',lashes=True,brow_c='#1E1612',top='#F06A22',trim='#D85A18',pants='#22242B',shoes='#F2F2EE',sole='#C9C9C2',short=True,h=.9)
HAMZA2=dict(skin='#C98F62',hair='#17120E',hairstyle='quiff',brow_c='#17120E',top='#2F6F8F',trim='#F4F1EA',pants='#E8DCC0',shoes='#F2F2EE',sole='#C9C9C2',accent='#2F6F8F',short=True,watch=True,h=1.03)
AMMI_H=dict(skin='#D09A72',hair='#1E1A18',hairstyle='dupatta',dupatta='#F2D9A0',brow_c='#1E1A18',top='#B8456A',trim='#9A3556',pants='#B8456A',kameez='#B8456A',kameez_border='#F2D9A0',shoes='#8A5A2A',lashes=True,h=.9)
ABBU_H=dict(skin='#B98560',hair='#4A4540',hairstyle='short',mustache='#2E2A26',brow_c='#2E2A26',top='#D8D2C2',trim='#C4BDAA',pants='#D8D2C2',kameez='#D8D2C2',waistcoat='#5A4632',wc_trim='#3E3022',shoes='#3A2A1E',glasses=True,h=.985)
DADI_H=dict(skin='#C89070',hair='#E8E8E8',hairstyle='dupatta',dupatta='#EDE6D6',brow_c='#D8D8D8',top='#6F8FA8',trim='#5C7A92',pants='#6F8FA8',kameez='#6F8FA8',kameez_border='#EDE6D6',glasses=True,shoes='#5A3A22',h=.85)
ZOYA=dict(skin='#D9A47E',hair='#1E1612',hairstyle='ponytail',tie_c='#F28AB2',lashes=True,brow_c='#1E1612',top='#F2C14E',trim='#D9A82E',pants='#3B4F78',shoes='#F2F2EE',h=.76,short=True)
LA1=dict(skin='#C08A62',hair='#15110E',hairstyle='quiff',beard='#15110E',brow_c='#15110E',top='#7A2E3A',trim='#F4F1EA',pants='#2F3440',shoes='#F2F2EE',sole='#C9C9C2',h=1.0,watch=True,short=True)
LA2=dict(skin='#D8A07A',hair='#1E1A18',hairstyle='dupatta',dupatta='#BFE0D6',brow_c='#1E1A18',top='#3E7FA8',trim='#2F6688',pants='#3E7FA8',kameez='#3E7FA8',kameez_border='#BFE0D6',lashes=True,glasses=True,shoes='#C9A24A',h=.9)
LA3=dict(skin='#A8714A',hair='#2A2420',hairstyle='old',topi='#F4F1EA',beard='#D8D6D0',mustache='#D8D6D0',brow_c='#C9C6C0',top='#C9B48A',trim='#B8A27E',pants='#C9B48A',kameez='#C9B48A',shoes='#3A2A1E',h=.97)
def lahori(i):
    """a varied Lahori crowd: shalwar kameez, modern clothes, aunties, kids"""
    if i%6==5: return local(300+i*7,kid=True,female=False)
    if i%4==1: return local(310+i*5,female=True)
    if i%4==3: return plocal(330+i*3)
    return local(350+i*9,female=False)
def set_day(mood='lhr',expo=0.0,shadow=110):
    S,w,rp,bg=setup_render(mood,res=PCT,samples=SAMPLES,shadow_dist=shadow,cascades=4); bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO',str(expo))); return S,w,rp,bg
# ================================================================ THE BRANCH (B_reveal, B_fries, R_wide, R_low, T_throat, F_full)
LANES=[(-5.4,-12.6),(-3.7,-14.9),(-2.1,-12.9),(-.4,-15.4),(1.2,-13.2),(2.9,-15.0),(4.5,-12.7),(6.2,-14.8),(7.9,-13.1),(-4.6,-17.6),(-2.9,-19.4),(-1.2,-17.9),(.5,-19.9),(2.1,-17.5),(3.8,-19.6),(5.4,-17.8),(7.1,-19.5),(-6.0,-21.2),(-.3,-22.4),(4.6,-22.0),(8.6,-17.0),(9.6,-20.8)]
def SH_BRANCH(view):
    gold=view=='F_full'
    V=branch(side_tables=(view!='T_throat')); S,w,rp,bg=set_day('lhr_gold' if gold else 'lhr',expo=-.05 if not gold else 0.0)
    vl=45 if view=='B_fries' else 150
    for (lx,ly) in ((1.5,1.3),(4.7,1.2),(-3.6,1.3)): area((lx,ly,ZF0-.25),vl,(2.4,1.2),(1,.93,.82),shadow=False)
    area((8.0,4.6,ZF0-.4),vl,(1.2,5.0),(1,.93,.82),shadow=False)
    st1=person((0,0,0),0,STAFF1,'grin',name='staff1'); st2=person((0,0,0),0,STAFF2,'grin',name='staff2')
    master=fries_bowl(hero=(view=='B_fries'),seed=3); master.location=(0,0,-50)
    def staff(t,wave=True,mouth='grin',away=False):
        if away: put_at(st1,t,-9.5,4.2,0,z=PL); put_at(st2,t,-12.5,4.2,0,z=PL); return
        put_at(st1,t,.6,-1.25,6,z=PL); put_at(st2,t,2.9,-1.3,-10,z=PL)
        if wave: GEST(st1,-1,78+9*math.sin(t*9),26); GEST(st2,1,76+9*math.sin(t*9+1),26)      # each waves with the outer hand
        face(st1,mouth=mouth,brow=.04); face(st2,mouth=mouth,brow=.04)
    if view=='B_reveal':
        sparkles((1.0,-2.0,6.0),6.5,.25,2.6,n=70,size=.07,seed=4,rise=1.4,mat=M('#FFE7A8',.3,emit=5))
        sparkles((4.0,-2.4,7.5),4.0,.5,2.6,n=40,size=.06,seed=9,rise=1.2,mat=M('#FF9A4A',.3,emit=5))
        def upd(t):
            staff(t)
            q=ease_out(cl(t/2.3))
            camset((L(8.4,7.7,q),L(-8.0,-13.6,q),L(1.0,1.9,q)),(L(4.0,1.1,q),0,L(8.3,5.0,q)),L(34,24,q),8.0)
        return dict(upd=upd)
    if view=='B_fries':
        hero=master; hero.location=(4.75,1.18,PL+.8); hero.rotation_euler=(0,0,R(8))
        area((3.7,-.5,2.5),95,(1.4,1.0),(1,.95,.86),rot=(R(58),0,R(-38)),shadow=True); area((6.0,.2,2.1),30,(1.0,.8),(1,.85,.7),rot=(R(70),0,R(50)),shadow=False)
        def upd(t):
            staff(t,away=True)
            q=ease(cl(t/1.75)); a=R(L(-16,10,q)); d=L(1.75,1.3,q)
            camset((4.75+d*math.sin(a),1.18-d*math.cos(a),PL+L(1.36,1.3,q)),(4.75,1.18,PL+.98),35,2.8,focus=(4.75,1.0,PL+1.0))
        return dict(upd=upd)
    if view in ('R_wide','R_low'):
        RN=[person((0,0,0),180,lahori(i),'grin',name='r%d'%i) for i in range(len(LANES))]
        rk=rick(-30,-13.2,90,'#2E8B6E'); mb=mbike(30,-16.8,270,'#B8232E')
        def upd(t):
            g=t+(0.0 if view=='R_wide' else .15)
            staff(t,mouth='O')
            for i,(H,(x0,y0)) in enumerate(zip(RN,LANES)):
                v=5.6+.5*math.sin(i*2.3); d=accel(g+.25+.04*(i%5),v,.2); reset(H); H['z0']=0
                H['root'].location=(x0+(1.6-x0)*.03*d,y0+d,.008); H['root'].rotation_euler=(0,0,R(180)); run(H,d+i*.37,arm=50); blink(H,t)
                face(H,mouth=('O','grin','shout','grin')[i%4],brow=.05)
            rk.location=(-30+7.5*g+4,-13.2,0); mb.location=(30-9*g-6,-16.8,0)
            if view=='R_wide':
                q=ease_out(cl(t/1.5)); camset((L(3.6,3.1,q),L(-21.3,-19.6,q),L(7.6,6.5,q)),(1.3,-4.0,3.3),21,9.0)
            else:
                q=cl(t/1.35); camset((L(10.4,9.9,q),L(-3.9,-3.5,q),L(.7,.9,q)),(L(2.0,2.6,q),L(-11.5,-9.0,q),1.4),23,5.6)
        return dict(upd=upd)
    if view=='T_throat':
        # long counter under the side awning (the mural wall behind); the camera travels from the old man to the hungry man of the rooftop
        YA,YB=2.5,4.65; CX=7.95
        B.box((CX,3.6,PL+TBL-.02),(.27,3.2,.02),BLK,.01)
        for sy in (.5,6.7):
            for sx in (-.2,.2): B.box((CX+sx,sy,PL+(TBL-.04)/2),(.02,.02,(TBL-.04)/2),BLK,.004)
        for sy in (YA,YB,6.2,.9): stool(7.1,sy,PL,h=SH)
        B.done('counter')
        A_=person((0,0,0),90,LA3,'o',name='t0'); B_=person((0,0,0),90,PEHL,'o',name='t1')
        for i,sy in enumerate((YA,YB)): b_=fries_bowl(food=False,seed=20+i); b_.location=(CX-.02,sy,PL+TBL+.002); b_.rotation_euler=(0,0,R(90))
        mouth_fry(A_); mouth_fry(B_); tW=wt('THROATS','T_throat'); ra=rest_up(A_); rb=rest_up(B_)
        def upd(t):
            staff(t,away=True)
            for H,sy in ((A_,YA),(B_,YB)): reset(H); seat(H,t,7.1,sy,90,sh=SH,z=PL)
            # the old man: leaning back, hands flat on the counter, eyes shut, cannot take one more
            A_['root'].rotation_euler[0]=R(-4); GEST(A_,1,ra+5,0); GEST(A_,-1,ra+5,0); A_['head'].rotation_euler[0]=R(-8+3*math.sin(t*2.4)); face(A_,mouth='o',brow=.05); blink(A_,t,force=1)
            # the hungry man: "up to here" - flat hand held at throat height
            k=sm(t,tW-.55,tW-.1); GEST(B_,-1,rb,0); GEST(B_,1,L(rb,88+3*math.sin(t*10),k),-48*k)
            B_['head'].rotation_euler[0]=R(-4*k); face(B_,mouth='o' if t<tW+.3 else 'smile',brow=.06,eyes=1.12)
            q=ease(cl((t-.3)/.85)); y=L(YA,YB,q); p=sm(t,1.2,2.23)
            camset((L(9.75,9.55,p),y+.15,PL+1.8),(7.1,y,PL+1.62),35,4.0,focus=(7.35,y,PL+1.75))
        return dict(upd=upd)
    # ---- F_full: golden hour, every Lahori around the branch is finally full
    FP=[]; r=random.Random(12)
    SPOTS=[('sit',3.6,-5.6,95,PEHL),('lie',-.2,-7.2,-85,LA3),('sit',6.1,-4.2,-35,LA2),('sit',1.3,-4.0,-30,LA1),
           ('sit',-1.5,-4.4,105,None),('lie',-3.0,-6.4,95,None),('sit',-4.5,-3.75,-15,None),('stand',8.3,-3.9,35,None),('lie',4.6,-8.6,80,None),('sit',-1.9,-8.5,115,None),
           ('stand',-4.6,-8.2,-22,None),('sit',7.6,-6.9,70,None),('sit',-6.9,-7.2,0,None),('sit',1.2,-9.15,-10,None),('stand',-6.9,-4.0,-30,None)]
    emp=fries_bowl(food=False,seed=31); emp.location=(0,0,-50)
    for i,(kind,x,y,rz,C) in enumerate(SPOTS):
        H=person((0,0,0),rz,C or lahori(i+40),'smile',name='f%d'%i); FP.append((H,kind,x,y,rz,r.random()))
        a=R(rz); fx_,fy_=math.sin(a),-math.cos(a)
        if kind=='sit': dup(emp,loc=(x+fx_*1.3,y+fy_*1.3,.002),rz=rz+20)
        elif kind=='lie': sd=-1 if i==8 else 1; dup(emp,loc=(x-sd*fy_*1.25+fx_*.2,y+sd*fx_*1.25+fy_*.2,.002),rz=rz)
    def upd(t):
        staff(t,wave=False)
        for i,(H,kind,x,y,rz,ph) in enumerate(FP):
            if kind=='sit':
                gsit(H,t,x,y,rz); H['root'].rotation_euler[0]=R(-9); GEST(H,1,-22,24); GEST(H,-1,-22,24); H['head'].rotation_euler[0]=R(-8+4*math.sin(t*1.2+ph*6)); face(H,mouth='smile' if i%3 else 'grin',brow=.02)
                if i==0: GEST(H,1,54+7*math.sin(t*6),-30); face(H,mouth='grin',brow=.05,eyes=1.08)       # the once-hungry man pats his belly
            elif kind=='lie':
                lie(H,t,x,y,rz); H['arm'][1].rotation_euler=(R(-34+5*math.sin(t*2.2+ph*6)),0,R(-30)); H['arm'][-1].rotation_euler=(R(-8),0,0); face(H,mouth='smile' if i%2 else 'o',brow=.03); blink(H,t,force=1 if i%4==1 else None)
            else:
                put_at(H,t,x,y,rz); GEST(H,1,36+4*math.sin(t*2+ph*5),-30); GEST(H,-1,36+4*math.sin(t*2+ph*5+1),-30); H['root'].rotation_euler[0]=R(-5); face(H,mouth='grin',brow=.03); H['head'].rotation_euler[0]=R(-8)
        q=ease(cl((t-.3)/2.6)); cam=(L(6.3,9.8,q),L(-9.0,-15.8,q),L(1.15,4.8,q)); camset(cam,(L(3.5,1.4,q),L(-5.4,-2.2,q),L(1.3,3.4,q)),L(26,23,q),9.0)
        for i,(H,kind,x,y,rz,ph) in enumerate(FP):
            if kind!='lie': pit=H['head'].rotation_euler[0]; look_at(H,cam,.85,maxyaw=62); H['head'].rotation_euler[0]=pit
    return dict(upd=upd)
for v in ('B_reveal','B_fries','R_wide','R_low','T_throat','F_full'): SHOTS[v]=(lambda v=v: SH_BRANCH(v))

# ================================================================ ROOFTOP EATERY (H_wide, H_close, O_once, O_box)
MOODS['roof']=dict(sun=(54,-42),e=3.0,col=(1,.93,.8),top='#3F86DE',bot='#CFE3F6',sky=.95,mist='#DCE6EE',cloud='#FFFFFF',cov=.5)
def hx3(h): return [lin(int(h.lstrip('#')[i:i+2],16)/255) for i in (0,2,4)]
def mix3(a,b,k): return tuple(L(x,y,k) for x,y in zip(a,b))
def SH_ROOF(view):
    late=view in ('O_once','O_box')
    RT=rooftop(towers=not late); S,w,rp,bg=setup_render('roof',res=PCT,samples=SAMPLES,shadow_dist=70,cascades=4,mist=not late); bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','0'))
    man=person((0,0,0),0,PEHL,'flat',name='pehl'); wtr=person((0,0,0),-75,WAITR,'flat',name='waiter')
    DPOS=[(-5.65,5.24),(-3.75,5.24),(3.55,5.64),(5.45,5.64)]; D=[person((0,0,0),0,lahori(61+i*3),'smile',name='d%d'%i) for i in range(4)]
    tray=empty((0,0,0),wtr['root']); obox((0,0,0),(.4,.26,.012),STEEL,.008,tray)
    for k,(bx,by) in enumerate(((-.19,.02),(.19,-.02))): ocyl((bx,by,.045),.11,.07,STEEL,tray,rot=(0,0,0),seg=14,r2=.13); ocyl((bx,by,.085),.12,.012,M(('#C2591E','#D9A82E')[k],.6),tray,rot=(0,0,0),seg=14)
    lamp=area((0,-1.4,3.0),0.0,(1.6,1.0),(1,.88,.74),rot=(R(28),0,0),shadow=True); rim=area((2.6,2.6,2.6),0.0,(1.0,1.0),(.6,.72,1.0),rot=(R(-50),0,R(-40)),shadow=False)
    DLO=[reach_up(H,TBL+.2) for H in D]; DHI=[chin_up(H) for H in D]; DRS=[rest_up(H) for H in D]; rest=rest_up(man)
    def background(t):
        for i,(H,(dx,dy)) in enumerate(zip(D,DPOS)):
            reset(H); seat(H,t,dx,dy,0); GEST(H,-1,DRS[i],0); munch(H,t,ph=i*.37,lo=DLO[i],hi=DHI[i],per=1.4+.1*i)
    def waiter_hold(t):
        u=wtr['u']; GEST(wtr,1,62,-12); GEST(wtr,-1,62,-12); tray.location=(0,-1.66*u,3.0*u)
    def sit_man(t):
        reset(man); seat(man,t,0,.84,0); GEST(man,1,rest,0); GEST(man,-1,rest,0)
    if view in ('H_wide','H_close'):
        pl=empty((0,0,0)); ocyl((0,0,0),.2,.014,STEEL,pl,rot=(0,0,0),seg=18); ocyl((0,0,.008),.165,.008,M('#AEB4BC',.3,metal=.9),pl,rot=(0,0,0),seg=16)
        fd=oico((0,0,.03),.09,M('#D9902E',.7),pl,sc=(1,1,.45),sub=2)
        P0=Vector((-.04,.13,TBL+.012)); P1=Vector((-1.3,.9,RT['topz']+.012)); lo=reach_up(man,TBL+.19); hi=chin_up(man)
        def upd(t):
            g=t+(0.0 if view=='H_wide' else dur('H_wide'))
            background(g); sit_man(g)
            # eats with the right hand -> flicks the empty plate on top of the tower beside him -> calls for more with the left
            if g<.6:
                munch(man,g,ph=.12,s=-1,lo=lo,hi=hi,per=.6); fd.scale=(1,1,.45*max(0,1-g/.5)); pl.location=P0; pl.rotation_euler=(0,0,0)
            elif g<1.1:
                q=(g-.6)/.5; p=P0.lerp(P1,ease(q)); p.z+=.5*4*q*(1-q); pl.location=p; pl.rotation_euler=(0,0,q*9); fd.scale=(0,0,0)
                GEST(man,-1,L(lo,100,math.sin(pi*min(1,q*1.2))),L(-45,34,cl(q*1.6))); face(man,mouth='flat',brow=-.01,brow_r=6); look_at(man,tuple(p),.35)
            else:
                pl.location=P1; pl.rotation_euler=(0,0,.4); fd.scale=(0,0,0)
                k=sm(g,1.15,1.5); GEST(man,1,L(rest,70,k)+5*math.sin(g*9)*k,-6*k)
                talk=g>1.5 and int(g*7)%2==0; face(man,mouth='shout' if talk else 'flat',brow=-.015,brow_r=8,eyes=1.08); look_at(man,(1.95,.3,1.9),.7*k)
            # the waiter trudges in with yet another tray
            if g<1.5: walk_path(wtr,[(4.4,.9,0),(1.95,.3,0)],g,.15,1.5,step=.5,arm=0)
            else: put_at(wtr,g,1.95,.3,-75.5)
            waiter_hold(g); face(wtr,mouth='frown' if g<1.6 else 'o',brow=.03,brow_r=-10); look_at(wtr,(0,.84,1.9),.8)
            if view=='H_wide':
                q=ease(cl(t/1.95)); camset((L(.9,.56,q),L(-5.5,-4.75,q),L(1.9,1.7,q)),(.5,.5,L(1.6,1.52,q)),26,6.3)
            else:
                q=ease(cl(t/1.7)); camset((L(.3,.2,q),L(-1.8,-1.4,q),1.95),(0,.84,1.9),34,3.2,focus=(0,.6,1.95))
        return dict(upd=upd)
    hb=fries_bowl(hero=(view=='O_box'),seed=5)
    DAY=dict(rx=50,rz=-60,e=3.0,col=(1,.93,.8),top=hx3('#3F86DE'),bot=hx3('#CFE3F6'),sky=.95); SET=dict(rx=80,rz=25,e=1.9,col=(1,.6,.38),top=hx3('#5A6CB8'),bot=hx3('#FF9C68'),sky=.75); NGT=dict(rx=58,rz=110,e=.28,col=(.6,.72,1.0),top=hx3('#0F1836'),bot=hx3('#2A3764'),sky=.3)
    def sky(k):
        a,b,f=(DAY,SET,k/.5) if k<.5 else (SET,NGT,(k-.5)/.5); f=ease(cl(f))
        S.rotation_euler=(R(L(a['rx'],b['rx'],f)),0,R(L(a['rz'],b['rz'],f))); S.data.energy=L(a['e'],b['e'],f); S.data.color=mix3(a['col'],b['col'],f)
        rp.color_ramp.elements[0].color=mix3(a['bot'],b['bot'],f)+(1,); rp.color_ramp.elements[1].color=mix3(a['top'],b['top'],f)+(1,); bg.inputs[1].default_value=L(a['sky'],b['sky'],f)
        n=sm(k,.55,.85); set_emit(RT['bulb'],.02+7*n); lamp.data.energy=125*n; rim.data.energy=55*n
        if RT.get('marb'): set_emit(RT['marb'],.001+.1*n)
    if view=='O_once':
        def upd(t):
            k=cl(t/(dur('O_once')-.14)); sky(k); background(t*3); sit_man(t); hb.location=(0,.13,TBL+.002)
            # twice the waiter turns up with a full tray; twice he is waved away
            vis=0
            for (a,b) in ((.10,.34),(.50,.74)):
                if a<=k<=b: vis=min(1,(k-a)/.05,(b-k)/.05)
            put_at(wtr,t,L(5.2,2.3,ease(vis)),.3,-75.5); waiter_hold(t); face(wtr,mouth='smile' if vis<.9 else 'o',brow=.03); look_at(wtr,(0,.84,1.9),.8)
            if vis>.4:
                GEST(man,1,56,44+12*math.sin(t*16)); man['head'].rotation_euler[2]=R(13*math.sin(t*16)); face(man,mouth='smile',brow=.02)
            else:
                face(man,mouth='grin' if k>.8 else 'smile',brow=.03); man['head'].rotation_euler[0]=R(-4)
            q=ease(cl(t/dur('O_once'))); camset((L(.9,.82,q),L(-5.0,-4.5,q),L(1.85,1.75,q)),(.78,.4,L(1.6,1.55,q)),25,6.3)
        return dict(upd=upd)
    sparkles((0,-.1,1.6),.55,2.1,3.3,n=16,size=.035,seed=7,rise=.25,mat=M('#FFE7A8',.3,emit=6))
    def upd(t):
        sky(1.0); background(t); sit_man(t); put_at(wtr,t,-6.3,6.6,40); waiter_hold(t)
        if t>2.0: blink(man,t,force=0)
        k=sm(t,.2,.9); hold(man,hb,up=L(72,80,k)); face(man,mouth='grin' if t>.6 else 'smile',brow=.04*k,eyes=1.05); man['head'].rotation_euler[0]=R(3*k)
        q=ease(cl(t/3.1)); camset((L(.45,.18,q),L(-3.2,-2.1,q),L(1.8,1.62,q)),(0,L(.3,.1,q),L(1.55,1.5,q)),L(32,36,q),6.3,focus=(0,.1,1.5))
    return dict(upd=upd)
for v in ('H_wide','H_close','O_once','O_box'): SHOTS[v]=(lambda v=v: SH_ROOF(v))

# ================================================================ FAMILY DINING ROOM (D_table, D_bowls, Z_hamza)
def SH_DINE(view):
    DN=dining(ceil=(view!='D_bowls')); S,A,w,bg=setup_interior('evening',room=(0,0,3.55),res=PCT,samples=SAMPLES); S.data.energy=0.0; A.data.energy=80; bg.inputs[1].default_value=.14
    bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','-.05'))
    area((0,.1,3.3),190,(1.5,3.0),(1,.9,.76),shadow=True)                                  # warm pool over the table
    spot((0,-5.6,3.1),(0,.7,1.35),620,size=66,blend=.6,col=(1,.94,.86),r=.6,shadow=False)   # front fill for the faces (a spot: nothing spills on the ceiling)
    area((-5.9,.4,1.9),160,(2.2,1.8),(.72,.84,1.0),rot=(0,R(-90),0),shadow=False)          # cool window light from the left
    point((2.95,2.9,1.6),40,(1,.78,.5),r=.2,shadow=False)
    TZ=DIN['TZ']; BT=TZ+BH_+.075; fan=DN['fan']
    CAST={'hamza':(HAMZA2,90,1),'dadi':(DADI_H,90,1),'zoya':(ZOYA,62,1),'abbu':(ABBU_H,90,-1),'ammi':(AMMI_H,90,-1)}
    FAM={}
    for nm,(C,lg,s_) in CAST.items():
        x,y,rz=DIN['seat'][nm]; H=person((0,0,0),rz,C,'smile',name=nm); FAM[nm]=dict(H=H,x=x,y=y,rz=rz,sh=DIN['sh'][nm],lg=lg,s=s_)
    def pose(d,t):
        H=d['H']; reset(H); seat(H,t,d['x'],d['y'],d['rz'],sh=d['sh'],legs=d['lg']); GEST(H,1,d['rest'],0); GEST(H,-1,d['rest'],0)
    master=fries_bowl(hero=(view!='D_table'),seed=11); master.location=(0,0,-50); BW={}
    for nm,d in FAM.items():
        H=d['H']; d['rest']=rest_up(H,TZ,d['sh']); d['lo']=reach_up(H,BT,d['sh']); d['hi']=reach_up(H,TZ+.47,d['sh']); pose(d,0); GEST(H,d['s'],d['lo'],-45)
        bpy.context.view_layer.update(); hp=H['arm'][d['s']].matrix_world@Vector((d['s']*.5*H['u'],0,-1.8*H['u'])); d['bowl']=(max(-.5,min(.5,hp.x)),hp.y); BW[nm]=dup(master,loc=(d['bowl'][0],d['bowl'][1],TZ),rz=(-6,5,-9,8,3)[len(BW)])
    def bite(d,tb,dur=1.0):
        """one bite: the hand lifts off the table, swings in above the bowl, dips into the fries, comes up to the chin, swings back out and settles beside the bowl"""
        H=d['H']; s_=d['s']; q=tb/dur
        if q<=0 or q>=1: return False
        R0,LO,HI=d['rest'],d['lo'],d['hi']
        if q<.12: up=L(R0,HI,ease(q/.12)); yaw=0
        elif q<.26: up=HI; yaw=45*ease((q-.12)/.14)
        elif q<.36: up=L(HI,LO,ease((q-.26)/.1)); yaw=45
        elif q<.44: up=LO; yaw=45
        elif q<.56: up=L(LO,HI,ease((q-.44)/.12)); yaw=45
        elif q<.7: up=HI; yaw=45
        elif q<.86: up=HI; yaw=45*(1-ease((q-.7)/.16))
        else: up=L(HI,R0,ease((q-.86)/.14)); yaw=0
        GEST(H,s_,up,-yaw); H['head'].rotation_euler[0]=R(5 if .3<q<.7 else 0); face(H,mouth='O' if .54<q<.72 else ('flat' if int(tb*8)%2 else 'smile'))
        return True
    def family(t,skip=(),eat=True,per=2.3,order=('hamza','ammi','dadi','abbu','zoya')):
        fan.rotation_euler[2]=t*7.5
        for i,nm in enumerate(order):
            d=FAM[nm]; H=d['H']; pose(d,t)
            if nm in skip: continue
            busy=eat and bite(d,(t+per-i*per/5.0+.25)%per)
            if not busy: face(H,mouth=('smile','grin','smile','flat','smile')[int(t*1.7+i)%5] if eat else 'smile',brow=.03)
            if nm!='hamza': pit=H['head'].rotation_euler[0]; look_at(H,(0,-4.5,2.3) if eat else (0,2.1,1.9),.6,maxyaw=50); H['head'].rotation_euler[0]=pit
    if view=='D_table':
        def upd(t):
            family(t)
            q=ease(cl(t/1.98)); camset((0,L(-6.0,-5.3,q),L(3.1,3.0,q)),(0,.15,L(.95,.8,q)),26,8.0)
        return dict(upd=upd)
    if view=='D_bowls':
        def upd(t):
            family(t+dur('D_table'),per=2.3); fan.scale=(0,0,0); q=ease(cl(t/2.02))
            camset((0,L(-.75,-.5,q),L(6.55,6.2,q)),(0,L(0,.1,q),TZ),30,8.0)
        return dict(upd=upd)
    # ---- Z_hamza: the tinday get shoved away for good
    td=tinday_dish(); td.scale=(.75,.75,.75); tag=nametag('HAMZA',size=.19); hb=BW['hamza']; tH=wt('HAMZA','Z_hamza'); dH=FAM['hamza']; ham=dH['H']; u=ham['u']
    bx,by=dH['bowl']; up_d=reach_up(ham,TZ+.215,dH['sh']); lo=dH['lo']; hi=dH['hi']; rest=dH['rest']; WX,WY=bx+.46,by-.09; DY0=by-.3
    def upd(tr):
        t=tr*3.66/dur('Z_hamza'); family(tr,skip=('hamza',),eat=False); dA=FAM['abbu']; GEST(dA['H'],dA['s'],dA['lo'],-45)      # Abbu keeps his hand in his own fries, clear of Hamza's waiting bowl
        a=ease_out(cl((t-.92)/.5)); b=sm(t,1.45,1.95)
        td.location=(0,L(DY0,.68,a),TZ); td.rotation_euler=(0,0,a*1.1)
        hb.location=(L(WX,bx,b),L(WY,by,b),TZ)
        # right hand: lifts, comes onto the rim of the tinday dish, one shove; left hand: already on the waiting bowl, drags it in, one bite, then rests
        if t<.92: k1=sm(t,.15,.42); k2=sm(t,.38,.74); GEST(ham,-1,L(rest,up_d,k1),-45*k2); face(ham,mouth='frown',brow=-.02,brow_r=10); ham['head'].rotation_euler[0]=R(13)
        elif t<1.45:
            q=(t-.92)/.53; GEST(ham,-1,up_d+13*math.sin(pi*min(1,q*1.6)),-45); ham['root'].rotation_euler[0]=R(6*math.sin(pi*min(1,q*1.4))); face(ham,mouth='flat',brow=-.02,brow_r=10); ham['head'].rotation_euler[0]=R(10)
        else: k=sm(t,1.45,1.75); k2=sm(t,1.7,1.95); GEST(ham,-1,L(up_d,rest,k2),-45*(1-k))
        if t<1.95:
            GEST(ham,1,lo,-L(8.5,45,b))
            if t>=1.45: face(ham,mouth='smile',brow=.03); ham['head'].rotation_euler[0]=R(L(10,4,b))
        elif t<2.85:
            q=(t-1.95)/.9
            if q<.28: up=L(lo,hi,ease(q/.28)); yaw=45
            elif q<.5: up=hi; yaw=45
            elif q<.74: up=hi; yaw=45*(1-ease((q-.5)/.24))
            else: up=L(hi,rest,ease((q-.74)/.26)); yaw=0
            GEST(ham,1,up,-yaw); face(ham,mouth='O' if .22<q<.55 else 'smile',brow=.04); ham['head'].rotation_euler[0]=R(4 if q<.6 else 0)
        else:
            face(ham,mouth='grin',brow=.055,eyes=1.08); ham['head'].rotation_euler[0]=R(-2); ham['head'].rotation_euler[1]=R(4*math.sin((t-2.85)*5))
        hp=headpos(ham); k=pop(tr-tH+.05) if tr<tH+1.5 else 1.0
        tag_face(tag,(hp.x,hp.y-.45,hp.z+1.2*u+.36),k)
        q=sm(t,1.95,3.5); camset((0,L(-1.15,-.2,q),L(1.98,1.92,q)),(0,2.1,L(1.92,1.78,q)),35,L(5.6,4.5,q),focus=(0,2.1,1.9))
    return dict(upd=upd)
for v in ('D_table','D_bowls','Z_hamza'): SHOTS[v]=(lambda v=v: SH_DINE(v))
