# ================================================================ OUII loaded fries — sample film (13 shots, narration-timed)
ROOT='/home/claude/ouii'
_SJ=json.load(open(ROOT+'/audio/seq.json')); SEQ=[(k,t) for k,t in _SJ['seq']]; END=_SJ['end']; SHOTS={}
WJ=json.load(open(ROOT+'/audio/words.json'))
def TK(key): return [t for k,t in SEQ if k==key][0]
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
def seat(H,t,x,y,rz,sh=.47,z=0.0):
    blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,sh+z,90)
PEOPLE=[]
_person0=person
def person(loc,rz,C,mouth='smile',name=None):
    H=_person0(loc,rz,C,mouth,name); H['nm']=name or 'p%d'%len(PEOPLE); PEOPLE.append(H); return H
def GEST(H,s,up=50,out=15): H['arm'][s].rotation_euler=(R(-up),0,R(out*s))
def side(H,s,a=85): H['arm'][s].rotation_euler=(0,R(-a*s),0)
def reset(H):
    H['arm'][1].rotation_euler=(0,0,0); H['arm'][-1].rotation_euler=(0,0,0); H['head'].rotation_euler=(0,0,0); H['root'].rotation_euler[0]=0; H['root'].rotation_euler[1]=0; H['root'].scale=(1,1,1)
def gsit(H,t,x,y,rz,z=0.0):
    reset(H); blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,.07+z,88); H['root'].location[2]+=.004*math.sin(t*2+H['seed'])
def lie(H,t,x,y,rz,z=0.0):
    """flat on the back, head toward the direction the avatar's back faced"""
    reset(H); blink(H,t); legs0(H); u=H['u']; H['z0']=z; H['root'].location=(x,y,z+.5*u+.012); H['root'].rotation_euler=(R(-90),0,R(rz))
def hold(H,bw,up=60,inw=14,dz=-.10):
    """carry a bowl in both hands in front of the chest (bowl is parented to the body)"""
    u=H['u']; GEST(H,1,up,-inw); GEST(H,-1,up,-inw); a=R(up); f=R(inw)
    y=-.5*u*math.sin(f)-1.8*u*math.sin(a)*math.cos(f); z=3.9*u-1.8*u*math.cos(a)+dz
    if bw.parent is not H['root']: bw.parent=H['root']
    bw.location=(0,y,z); bw.rotation_euler=(0,0,0); bw.scale=(1,1,1)
def munch(H,t,ph=0.0,s=1,per=1.2,lo=44,hi=100,fry=None):
    q=((t+ph)%per)/per
    if q<.3: k=ease(q/.3)
    elif q<.48: k=1
    elif q<.72: k=1-ease((q-.48)/.24)
    else: k=0
    GEST(H,s,L(lo,hi,k),-8); H['head'].rotation_euler[0]=R(5*k)
    face(H,mouth='O' if .26<q<.5 else ('flat' if int((t+ph)*8)%2 else 'smile'))
    if fry is not None: fry.scale=(1,1,1) if .04<q<.44 else (0,0,0)
    return q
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
    if view=='B_reveal':
        sparkles((1.0,-2.0,6.0),6.5,.25,2.6,n=70,size=.07,seed=4,rise=1.4,mat=M('#FFE7A8',.3,emit=5))
        sparkles((4.0,-2.4,7.5),4.0,.5,2.6,n=40,size=.06,seed=9,rise=1.2,mat=M('#FF9A4A',.3,emit=5))
        def upd(t):
            put_at(st1,t,2.3,-1.25,8,z=PL); put_at(st2,t,3.5,-1.35,-14,z=PL)
            GEST(st1,1,104+10*math.sin(t*9),22); GEST(st2,-1,102+10*math.sin(t*9+1),22); face(st1,mouth='grin',brow=.04); face(st2,mouth='grin',brow=.04)
            q=ease_out(cl(t/2.3))
            camset((L(9.2,7.7,q),L(-8.0,-13.6,q),L(1.0,1.9,q)),(L(4.6,1.1,q),0,L(7.6,5.0,q)),L(26,24,q),8.0)
        return dict(upd=upd)
    if view=='B_fries':
        hero=master; hero.location=(4.75,1.18,PL+.8); hero.rotation_euler=(0,0,R(8))
        area((3.7,-.5,2.5),95,(1.4,1.0),(1,.95,.86),rot=(R(58),0,R(-38)),shadow=True); area((6.0,.2,2.1),30,(1.0,.8),(1,.85,.7),rot=(R(70),0,R(50)),shadow=False)
        def upd(t):
            put_at(st1,t,-8,3.2,0,z=PL); put_at(st2,t,-9,3.2,0,z=PL)
            q=ease(cl(t/1.75)); a=R(L(-16,10,q)); d=L(1.7,1.25,q)
            camset((4.75+d*math.sin(a),1.18-d*math.cos(a),PL+L(1.3,1.22,q)),(4.75,1.18,PL+.93),35,2.8,focus=(4.75,1.0,PL+.98))
        return dict(upd=upd)
    if view in ('R_wide','R_low'):
        RN=[person((0,0,0),180,lahori(i),'grin',name='r%d'%i) for i in range(len(LANES))]
        rk=rick(-30,-13.2,90,'#2E8B6E'); mb=mbike(30,-16.8,270,'#B8232E')
        def upd(t):
            g=t+(0.0 if view=='R_wide' else .15)
            put_at(st1,t,2.3,-1.25,8,z=PL); put_at(st2,t,3.5,-1.35,-14,z=PL); GEST(st1,1,104+10*math.sin(t*9),22); GEST(st2,-1,60,10); face(st1,mouth='O',brow=.06); face(st2,mouth='O',brow=.06)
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
        # long counter table under the side awning, pattern wall behind
        B.box((7.95,4.6,PL+.78),(.27,1.95,.02),BLK,.01)
        for sy in (-1.85,1.85): B.box((8.15,4.6+sy,PL+.38),(.02,.02,.38),BLK,.004); B.box((7.75,4.6+sy,PL+.38),(.02,.02,.38),BLK,.004)
        for sy in (-1.2,0,1.2): stool(7.1,4.6+sy,PL)
        B.done('counter')
        TT=[person((0,0,0),90,C,'smile',name='t%d'%i) for i,C in enumerate((LA1,PEHL,LA2))]
        bw=[fries_bowl(food=False,seed=20+i) for i in range(3)]
        for b_,sy in zip(bw,(-1.2,0,1.2)): b_.location=(7.93,4.6+sy,PL+.802)
        def upd(t):
            put_at(st1,t,-8,3.2,0,z=PL); put_at(st2,t,-9,3.2,0,z=PL)
            k=sm(t,.25,.75); k2=sm(t,.9,1.5)
            for i,(H,sy) in enumerate(zip(TT,(-1.2,0,1.2))):
                reset(H); seat(H,t,7.1,4.6+sy,90,sh=.47,z=PL)
                H['root'].rotation_euler[0]=R(-7)*k2 if i!=1 else R(-5)*k2
            a,b,c=TT
            # middle: the hungry man from the rooftop shows where the food reached: flat hand at the throat
            b['arm'][1].rotation_euler=(R(-104*k),0,R(-52*k)); face(b,mouth='o' if t<1.1 else 'smile',brow=.06*k,eyes=1.15); b['head'].rotation_euler[0]=R(-6*k)
            b['arm'][1].rotation_euler[0]+=R(4*math.sin(t*7))*k
            GEST(a,-1,34+5*math.sin(t*5),-30); face(a,mouth='o' if int(t*3)%2 else 'flat',brow=.03); a['head'].rotation_euler[0]=R(-14*k2)
            GEST(c,1,30,-34); GEST(c,-1,30,-34); face(c,mouth='smile',brow=-.01); c['head'].rotation_euler[1]=R(8*k2); c['head'].rotation_euler[0]=R(6*k2)
            q=ease(cl(t/2.2)); camset((L(12.6,11.6,q),4.6+L(.5,.15,q),PL+L(1.5,1.42,q)),(7.1,4.6,PL+1.38),30,5.6)
        return dict(upd=upd)
    # ---- F_full: golden hour, every Lahori around the branch is finally full
    FP=[]; r=random.Random(12)
    SPOTS=[('sit',-1.6,-3.5,172),('sit',-.2,-3.6,188),('lie',1.9,-5.2,96),('sit',3.6,-3.5,176),('lie',-3.4,-6.0,262),('sit',5.3,-3.7,196),('stand',6.6,-4.6,150),('lie',4.6,-6.6,80),('sit',-4.9,-3.6,170),
           ('stand',-6.4,-4.3,205),('lie',.2,-7.6,274),('sit',7.6,-3.6,188),('stand',2.6,-8.8,168),('sit',-2.6,-8.4,200),('lie',7.2,-8.2,268),('stand',-.9,-10.2,186),('sit',9.6,-5.6,214)]
    emp=fries_bowl(food=False,seed=31); emp.location=(0,0,-50)
    for i,(kind,x,y,rz) in enumerate(SPOTS):
        H=person((0,0,0),rz,lahori(i+40) if i%5 else (LA1,LA2,LA3,PEHL)[(i//5)%4],'smile',name='f%d'%i); FP.append((H,kind,x,y,rz,r.random()))
        a=R(rz); fx_,fy_=math.sin(a),-math.cos(a)
        if kind=='sit': dup(emp,loc=(x+fx_*1.25+.3*fy_,y+fy_*1.25-.3*fx_,.002),rz=rz+20)
        elif kind=='lie': dup(emp,loc=(x-fy_*.85,y+fx_*.85,.002),rz=rz)
    def upd(t):
        put_at(st1,t,2.3,-1.25,8,z=PL); put_at(st2,t,3.5,-1.35,-14,z=PL); face(st1,mouth='grin'); face(st2,mouth='grin'); GEST(st1,1,30,-30); GEST(st1,-1,30,-30)
        for i,(H,kind,x,y,rz,ph) in enumerate(FP):
            if kind=='sit':
                gsit(H,t,x,y,rz); H['root'].rotation_euler[0]=R(-9); GEST(H,1,-22,24); GEST(H,-1,-22,24); H['head'].rotation_euler[0]=R(-10+4*math.sin(t*1.2+ph*6)); face(H,mouth='smile' if i%3 else 'grin',brow=.02)
            elif kind=='lie':
                lie(H,t,x,y,rz); H['arm'][1].rotation_euler=(R(-34+5*math.sin(t*2.2+ph*6)),0,R(-30)); H['arm'][-1].rotation_euler=(R(-8),0,0); face(H,mouth='smile' if i%2 else 'o',brow=.03); blink(H,t,force=1 if i%4==0 else None)
            else:
                put_at(H,t,x,y,rz); GEST(H,1,32+4*math.sin(t*2+ph*5),-34); GEST(H,-1,32+4*math.sin(t*2+ph*5+1),-34); H['root'].rotation_euler[0]=R(-5); face(H,mouth='grin',brow=.03); H['head'].rotation_euler[0]=R(-8)
        q=ease(cl(t/3.2)); camset((L(9.6,10.4,q),L(-13.5,-17.0,q),L(1.5,4.2,q)),(L(1.6,1.2,q),L(-2.5,-1.5,q),L(2.6,3.9,q)),L(24,22,q),9.0)
    return dict(upd=upd)
for v in ('B_reveal','B_fries','R_wide','R_low','T_throat','F_full'): SHOTS[v]=(lambda v=v: SH_BRANCH(v))

# ================================================================ ROOFTOP EATERY (H_wide, H_close, O_once, O_box)
MOODS['roof']=dict(sun=(54,-42),e=3.0,col=(1,.9,.74),top='#4E8EDC',bot='#FFE2BC',sky=.85,mist='#EBD8C0',cloud='#FFFFFF',cov=.55)
def hx3(h): return [lin(int(h.lstrip('#')[i:i+2],16)/255) for i in (0,2,4)]
def mix3(a,b,k): return tuple(L(x,y,k) for x,y in zip(a,b))
def SH_ROOF(view):
    late=view in ('O_once','O_box')
    RT=rooftop(towers=not late); S,w,rp,bg=setup_render('roof',res=PCT,samples=SAMPLES,shadow_dist=70,cascades=4,mist=not late); bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','0'))
    man=person((0,0,0),0,PEHL,'flat',name='pehl'); wtr=person((0,0,0),-107,WAITR,'flat',name='waiter')
    DPOS=[(-5.15,5.24),(-4.25,5.24),(4.05,5.64),(4.95,5.64)]; D=[person((0,0,0),0,lahori(61+i*3),'smile',name='d%d'%i) for i in range(4)]
    tray=empty((0,0,0),wtr['root']); obox((0,0,0),(.34,.24,.012),STEEL,.008,tray)
    for k,(bx,by) in enumerate(((-.16,.02),(.16,-.02))): ocyl((bx,by,.045),.11,.07,STEEL,tray,rot=(0,0,0),seg=14,r2=.13); ocyl((bx,by,.085),.12,.012,M(('#C2591E','#D9A82E')[k],.6),tray,rot=(0,0,0),seg=14)
    lamp=area((0,-1.4,2.9),0.0,(1.6,1.0),(1,.82,.6),rot=(R(28),0,0),shadow=True); rim=area((2.6,2.6,2.6),0.0,(1.0,1.0),(.6,.72,1.0),rot=(R(-50),0,R(-40)),shadow=False)
    def background(t):
        for i,(H,(dx,dy)) in enumerate(zip(D,DPOS)):
            reset(H); seat(H,t,dx,dy,0,sh=.47); munch(H,t,ph=i*.37,lo=64,hi=100,per=1.4+.1*i)
    def waiter_hold(t):
        u=wtr['u']; GEST(wtr,1,62,-12); GEST(wtr,-1,62,-12); tray.location=(0,-1.62*u,3.0*u)
    def sit_man(t):
        reset(man); seat(man,t,0,.84,0,sh=.47)
    if view in ('H_wide','H_close'):
        pl=empty((0,0,0)); ocyl((0,0,0),.2,.014,STEEL,pl,rot=(0,0,0),seg=18); ocyl((0,0,.008),.165,.008,M('#AEB4BC',.3,metal=.9),pl,rot=(0,0,0),seg=16)
        fd=oico((0,0,.03),.09,M('#D9902E',.7),pl,sc=(1,1,.45),sub=2)
        P0=Vector((0,-.2,.834)); P1=Vector((-.58,-.02,RT['topz']+.01))
        def upd(t):
            g=t+(0.0 if view=='H_wide' else 1.95)
            background(g); sit_man(g)
            # eat -> toss the empty plate on the tower -> ask for more
            if g<.55:
                munch(man,g,ph=.15,lo=58,hi=104,per=.55); fd.scale=(1,1,.45*max(0,1-g/.5)); pl.location=P0; pl.rotation_euler=(0,0,0)
            elif g<1.05:
                q=(g-.55)/.5; p=P0.lerp(P1,ease(q)); p.z+=.36*4*q*(1-q); pl.location=p; pl.rotation_euler=(0,0,q*9); fd.scale=(0,0,0)
                GEST(man,-1,L(52,96,math.sin(pi*q)),8); face(man,mouth='flat',brow=-.01,brow_r=6); look_at(man,tuple(p),.6)
            else:
                pl.location=P1; pl.rotation_euler=(0,0,.4); fd.scale=(0,0,0)
                k=sm(g,1.1,1.45); GEST(man,1,L(0,66,k)+5*math.sin(g*9)*k,-6); GEST(man,-1,26*k,-34*k)
                talk=g>1.5 and int(g*7)%2==0; face(man,mouth='shout' if talk else 'flat',brow=-.015,brow_r=8,eyes=1.08); look_at(man,(1.6,.4,1.7),.7*k)
            # the waiter trudges in with yet another tray
            if g<1.5: walk_path(wtr,[(3.6,.9,0),(1.75,.42,0)],g,.15,1.5,step=.5,arm=0)
            else: put_at(wtr,g,1.75,.42,-75.5)
            waiter_hold(g); face(wtr,mouth='frown' if g<1.6 else 'o',brow=.03,brow_r=-10); look_at(wtr,(0,.84,1.6),.8)
            if view=='H_wide':
                q=ease(cl(t/1.95)); camset((L(1.0,.55,q),L(-5.9,-4.5,q),L(2.0,1.62,q)),(L(.1,.05,q),.3,L(1.3,1.22,q)),26,6.3)
            else:
                q=ease(cl(t/1.7)); camset((L(.5,.36,q),L(-1.95,-1.5,q),L(1.8,1.84,q)),(0,.84,L(1.78,1.83,q)),34,3.2,focus=(0,.56,1.85))
        return dict(upd=upd)
    hb=fries_bowl(hero=(view=='O_box'),seed=5); gl=empty((.5,-.2,.82)); ocyl((0,0,.08),.05,.16,STEEL,gl,rot=(0,0,0),seg=12)
    DAY=dict(rx=50,rz=-60,e=3.0,col=(1,.93,.8),top=hx3('#4E8EDC'),bot=hx3('#FFE2BC'),sky=.85); SET=dict(rx=80,rz=25,e=1.9,col=(1,.6,.38),top=hx3('#5A6CB8'),bot=hx3('#FF9C68'),sky=.75); NGT=dict(rx=58,rz=110,e=.28,col=(.6,.72,1.0),top=hx3('#0F1836'),bot=hx3('#2A3764'),sky=.5)
    def sky(k):
        a,b,f=(DAY,SET,k/.5) if k<.5 else (SET,NGT,(k-.5)/.5); f=ease(cl(f))
        S.rotation_euler=(R(L(a['rx'],b['rx'],f)),0,R(L(a['rz'],b['rz'],f))); S.data.energy=L(a['e'],b['e'],f); S.data.color=mix3(a['col'],b['col'],f)
        rp.color_ramp.elements[0].color=mix3(a['bot'],b['bot'],f)+(1,); rp.color_ramp.elements[1].color=mix3(a['top'],b['top'],f)+(1,); bg.inputs[1].default_value=L(a['sky'],b['sky'],f)
        n=sm(k,.55,.85); set_emit(RT['bulb'],.02+9*n); lamp.data.energy=330*n; rim.data.energy=120*n
    if view=='O_once':
        def upd(t):
            k=cl(t/2.45); sky(k); background(t*3); sit_man(t); hb.location=(0,-.12,.823)
            # twice the waiter turns up with a full tray; twice he is waved away
            vis=0
            for (a,b) in ((.10,.34),(.50,.74)):
                if a<=k<=b: vis=min(1,(k-a)/.05,(b-k)/.05)
            put_at(wtr,t,L(4.4,1.7,ease(vis)),.42,-75.5); waiter_hold(t); face(wtr,mouth='smile' if vis<.9 else 'o',brow=.03); look_at(wtr,(0,.84,1.6),.8)
            if vis>.4:
                GEST(man,1,74,26*math.sin(t*16)); man['head'].rotation_euler[2]=R(13*math.sin(t*16)); face(man,mouth='smile',brow=.02)
            else:
                GEST(man,1,24,-32); GEST(man,-1,24,-32); face(man,mouth='grin' if k>.8 else 'smile',brow=.03); man['head'].rotation_euler[0]=R(-4)
            q=ease(cl(t/2.59)); camset((L(.6,.45,q),L(-4.9,-4.4,q),L(1.75,1.66,q)),(.05,.4,L(1.5,1.42,q)),25,6.3)
        return dict(upd=upd)
    sparkles((0,-.3,1.3),.5,2.1,3.3,n=16,size=.035,seed=7,rise=.25,mat=M('#FFE7A8',.3,emit=6))
    def upd(t):
        sky(1.0); background(t); sit_man(t); put_at(wtr,t,-6.3,6.4,40); waiter_hold(t)
        k=sm(t,.15,.8); hold(man,hb,up=L(46,70,k),inw=14,dz=-.13); face(man,mouth='grin' if t>.6 else 'smile',brow=.04*k,eyes=1.05); man['head'].rotation_euler[0]=R(4*k)
        q=ease(cl(t/3.1)); camset((L(.55,.22,q),L(-2.9,-1.55,q),L(1.62,1.5,q)),(0,L(.5,.2,q),L(1.5,1.27,q)),L(32,36,q),2.8,focus=(0,.05,1.25))
    return dict(upd=upd)
for v in ('H_wide','H_close','O_once','O_box'): SHOTS[v]=(lambda v=v: SH_ROOF(v))
# ================================================================ FAMILY DINING ROOM (D_table, D_bowls, Z_hamza)
def reach_up(H,topz,seat_h=.47):
    u=H['u']; c=(seat_h+2.4*u-topz-.09)/(1.8*u); return math.degrees(math.acos(max(-.5,min(.75,c))))
def SH_DINE(view):
    DN=dining(); S,A,w,bg=setup_interior('evening',room=(0,0,3.55),res=PCT,samples=SAMPLES); bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO','0'))
    area((0,-4.6,2.9),300,(4.5,2.0),(1,.9,.78),rot=(R(56),0,0),shadow=True); area((-4.5,-2.5,2.4),90,(2,1.5),(.85,.9,1.0),rot=(R(60),0,R(-55)),shadow=False)
    dadi=person((0,0,0),0,DADI_H,'smile',name='dadi'); ham=person((0,0,0),0,HAMZA2,'smile',name='hamza'); zoy=person((0,0,0),0,ZOYA,'smile',name='zoya'); abu=person((0,0,0),90,ABBU_H,'smile',name='abbu'); ami=person((0,0,0),-90,AMMI_H,'smile',name='ammi')
    FAM=[(dadi,-.95,1.02,0),(ham,0,1.02,0),(zoy,.95,1.02,0),(abu,-2.37,0,90),(ami,2.37,0,-90)]
    master=fries_bowl(hero=(view!='D_table'),seed=11); master.location=(0,0,-50); TZ=.829; BT=TZ+BH_+.11
    BP={'dadi':(-.95,.36),'hamza':(0,.36),'zoya':(.95,.36),'abbu':(-1.5,0),'ammi':(1.5,0)}
    BW={k:dup(master,loc=(x,y,TZ),rz=(0 if k in ('dadi','hamza','zoya') else (90 if k=='abbu' else -90))) for k,(x,y) in BP.items()}
    LO={H['nm']:reach_up(H,BT) for H,_,_,_ in FAM}
    fan=DN['fan']
    def family(t,skip=()):
        fan.rotation_euler[2]=t*7.5
        for i,(H,x,y,rz) in enumerate(FAM):
            reset(H); seat(H,t,x,y,rz,sh=.47)
            if H['nm'] in skip: continue
            lo=LO[H['nm']]; munch(H,t,ph=i*.43,lo=lo,hi=lo+24,per=1.25+.07*i,s=1 if i%2==0 else -1)
    if view=='D_table':
        def upd(t):
            family(t); look_at(abu,(0,1.0,1.7),.35); look_at(ami,(.9,1.0,1.4),.35)
            q=ease(cl(t/1.98)); camset((0,L(-7.7,-7.0,q),L(2.05,1.86,q)),(0,.45,L(1.3,1.22,q)),24,7.0)
        return dict(upd=upd)
    if view=='D_bowls':
        def upd(t):
            family(t+.6); q=cl(t/2.02); x=L(-1.25,1.25,ease(q))
            camset((x,-1.55,3.0),(x,.22,.95),27,4.0,focus=(x,.3,1.1))
        return dict(upd=upd)
    # ---- Z_hamza: the tinday get pushed away for good
    td=tinday_dish(); tag=nametag('HAMZA',size=.19); hb=BW['hamza']; tH=wt('HAMZA','Z_hamza'); u=ham['u']
    def upd(t):
        family(t,skip=('hamza',)); look_at(dadi,(0,1.0,1.6),.5); look_at(zoy,(0,1.0,1.7),.6)
        a=sm(t,.75,1.25); b=sm(t,1.4,1.9)
        td.location=(L(0,-.42,a),L(.36,-.36,a),TZ); td.rotation_euler=(0,0,a*1.2)
        hb.location=(L(.5,0,b),L(-.33,.36,b),TZ)
        up=reach_up(ham,TZ+.2)
        if t<.75: GEST(ham,1,L(0,up,sm(t,.35,.7)),-6); face(ham,mouth='frown',brow=-.02,brow_r=10); ham['head'].rotation_euler[0]=R(14)
        elif t<1.4: GEST(ham,1,up+10*a,-6-10*a); ham['root'].rotation_euler[0]=R(7*math.sin(pi*a)); face(ham,mouth='flat',brow=-.02,brow_r=10); ham['head'].rotation_euler[0]=R(12)
        elif t<1.95: GEST(ham,-1,L(up+16,up,b),-8); GEST(ham,1,L(up,10,b),0); face(ham,mouth='smile',brow=.03); ham['head'].rotation_euler[0]=R(L(12,6,b))
        else:
            lo=reach_up(ham,BT); munch(ham,t-1.95,ph=.0,lo=lo,hi=lo+24,per=1.1); GEST(ham,-1,26,-30)
            if t>2.75: face(ham,mouth='grin',brow=.05,eyes=1.08); ham['head'].rotation_euler[0]=R(-3)
        hp=headpos(ham); k=pop(t-tH+.05) if t<3.4 else 1.0
        tag_face(tag,(hp.x,hp.y-.05,hp.z+.95),k)
        q=sm(t,2.0,3.5); camset((L(.25,.12,q),L(-3.5,-2.25,q),L(1.8,1.72,q)),(0,L(.7,.9,q),L(1.42,1.62,q)),30,L(5.6,4.0,q),focus=(0,.9,1.6))
    return dict(upd=upd)
for v in ('D_table','D_bowls','Z_hamza'): SHOTS[v]=(lambda v=v: SH_DINE(v))
