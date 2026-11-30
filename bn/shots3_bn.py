# ================================================================ THE NEIGHBOUR'S SON — 41 narration-timed shots
MOODS['bdusk']=dict(sun=(80,-60),e=1.4,col=(1,.62,.44),top='#34477A',bot='#F0A070',sky=.75,mist='#8A7484',cloud='#A07A94',cov=.45,cstr=.8)
MOODS['bmorn']=dict(sun=(64,96),e=3.0,col=(1,.9,.76),top='#5A9BE6',bot='#FFE6C8',sky=.9,mist='#EADFD2',cloud='#FFFFFF',cov=.55)
MOODS['bnight']=dict(sun=(52,-130),e=.6,col=(.6,.72,1.0),top='#0E1734',bot='#2A3864',sky=.8,mist='#18203C',cloud='#1C2540',cov=.5,cstr=.55)
MOODS['smorn']=dict(sun=(56,28),e=3.0,col=(1,.92,.8),top='#4A90E2',bot='#FFE6CC',sky=.9,mist='#E6E2DA',cloud='#FFFFFF',cov=.56)
MOODS['dream']=dict(sun=(40,30),e=1.3,col=(1,.95,.92),top='#E89AC4',bot='#FFD9B0',sky=.55,mist='#FFE8EE',cloud='#FFFFFF',cov=.45)
# ---------------------------------------------------------------- cast (all new for this film)
BUNTY_PJ=dict(skin='#C98F62',hair='#1A1411',hairstyle='curly',brow_c='#1A1411',top='#9CC3E6',trim='#86AED2',pants='#5E86B4',shoes='#5E86B4',sole='#5E86B4',accent='#5E86B4',short=True,stripe='#F4F1EA',h=.8)
BUNTY=dict(skin='#C98F62',hair='#1A1411',hairstyle='curly',brow_c='#1A1411',top='#D9443A',trim='#B83A30',pants='#2F3A52',shoes='#F2F2EE',sole='#C9C9C2',accent='#D9443A',short=True,watch=True,h=.8)
BUNTY_N=dict(skin='#C98F62',hair='#1A1411',hairstyle='cap',cap='#1E1E24',brow_c='#1A1411',top='#2A2C34',hoodie=True,trim='#1F2128',pants='#1E2028',shoes='#3A3A40',sole='#22242B',accent='#3A3A40',strings='#F2C14E',h=.8)
NSON=dict(skin='#D9A47E',hair='#14110F',hairstyle='quiff',brow_c='#14110F',top='#F4F4F2',trim='#E2E2DE',waistcoat='#2C3E6A',wc_trim='#1F2C4E',tie='#B8302A',pants='#5A5F6A',shoes='#3A2A1E',sole='#2A1E14',accent='#3A2A1E',glasses=True,h=.81)
MUMMY=dict(skin='#D6A07A',hair='#1E1A18',hairstyle='dupatta',dupatta='#F2B8C6',brow_c='#1E1A18',top='#2E8B8B',trim='#237272',pants='#2E8B8B',kameez='#2E8B8B',kameez_border='#F2B8C6',shoes='#8A5A2A',lashes=True,earrings='#C9A24A',h=.9)
PAPA=dict(skin='#B98560',hair='#2A2420',hairstyle='short',mustache='#2A2420',brow_c='#2A2420',top='#A9C7E8',trim='#8FB0D4',pants='#3A3E48',shoes='#3A2A1E',sole='#2A1E14',accent='#3A2A1E',watch=True,glasses=True,h=.99)
NMUM=dict(skin='#E0AA80',hair='#1E1A18',hairstyle='dupatta',dupatta='#E8D8F2',brow_c='#1E1A18',top='#7A4FA8',trim='#643E8E',pants='#7A4FA8',kameez='#7A4FA8',kameez_border='#E8D8F2',shoes='#C9A24A',lashes=True,glasses=True,h=.89)
SIS=dict(skin='#D9A47E',hair='#1E1612',hairstyle='ponytail',tie_c='#F28AB2',lashes=True,brow_c='#1E1612',top='#F28AB2',trim='#D9709A',pants='#F28AB2',kameez='#F28AB2',shoes='#F2F2EE',short=True,h=.62)
DOODH=dict(skin='#A8714A',hair='#2A2420',hairstyle='old',topi='#F4F1EA',mustache='#2A2420',brow_c='#2A2420',top='#F2EFE8',trim='#E2DED4',pants='#F2EFE8',kameez='#F2EFE8',scarf='#C9302C',shoes='#5A3A22',h=1.0)
NEWKID=dict(skin='#E4B08A',hair='#14100E',hairstyle='fringe',brow_c='#14100E',top='#F4F4F2',trim='#E2E2DE',waistcoat='#1E1E24',wc_trim='#C9A24A',tie='#C9302C',pants='#1E1E24',shoes='#22242B',h=.66)
# ---------------------------------------------------------------- small helpers
def hand_prop(H,s,dz=-2.05):
    u=H['u']; return empty((s*.5*u,0,dz*u),H['arm'][s])
def torch(H,s=1,on=False):
    e=hand_prop(H,s); ocyl((0,0,-.02),.035,.2,M('#2A2C34',.4),e,rot=(0,0,0),seg=10); ocyl((0,0,-.13),.05,.05,M('#2A2C34',.4),e,rot=(0,0,0),seg=10)
    ocyl((0,0,-.157),.043,.004,M('#FFF6D8',.3,emit=9.0 if on else 0.0),e,rot=(0,0,0),seg=10)
    if on:
        bpy.ops.object.light_add(type='SPOT'); p=bpy.context.object; p.parent=e; p.location=(0,0,-.18); p.rotation_euler=(0,0,0)
        p.data.energy=160; p.data.spot_size=R(32); p.data.spot_blend=.6; p.data.color=(1,.95,.82); p.data.shadow_soft_size=.02
    return e
def razai(x0,x1,y0,y1,z0,z1,col='#E0574A',col2='#F2C14E'):
    """a thick desi quilt"""
    e=empty((0,0,0)); obox(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),M(col,.9,kind='fabric'),min(.09,(z1-z0)/2-.01),e)
    for k in range(5): obox(((x0+x1)/2,y0+(y1-y0)*(k+.5)/5,z1+.002),((x1-x0)/2-.08,.03,.004),M(col2,.9,kind='fabric'),0,e)
    for k in range(4): obox((x0+(x1-x0)*(k+.5)/4,(y0+y1)/2,z1+.003),(.03,(y1-y0)/2-.08,.004),M(col2,.9,kind='fabric'),0,e)
    return e
def zzz(base,toward):
    """three Z's drifting up from a sleeper"""
    n=(toward[0]-base[0],toward[1]-base[1],0); mt=M('#E8F2FF',.4,emit=1.5); Z=[]
    for i in range(3): z_=text('Z',base,n,.16+.04*i,mt,.012); z_['keep']=1; Z.append(z_)
    def f(t):
        for i,z_ in enumerate(Z):
            ph=(t*.55+i/3)%1.0; z_.location=(base[0]+.25*ph+.04*math.sin(ph*9),base[1]-.12*ph,base[2]+.6*ph); s_=math.sin(pi*ph)**.6; z_.scale=(s_,s_,s_)
    return f
def talk(H,t,t0,t1,rest='flat',rate=7.5,shapes=('o','flat','O','flat')):
    if t0<=t<t1: face(H,mouth=shapes[int((t-t0)*rate)%len(shapes)])
    else: face(H,mouth=rest)
def chair_obj(x,y,rz,col):
    """plastic chair as one object, seat top .525; the back is on the side the sitter's back faces"""
    e=empty((x,y,0),rot=(0,0,R(rz))); m=M(col,.35,spec=.4)
    obox((0,0,.5),(.3,.3,.025),m,.02,e); obox((0,.3,.85),(.3,.03,.32),m,.03,e,rot=(R(-8),0,0))
    for lx,ly in ((-.26,-.26),(.26,-.26),(-.26,.26),(.26,.26)): obox((lx,ly,.24),(.035,.035,.24),m,.01,e)
    return e
def drum_obj(x,y):
    """the blue water drum Bunty climbs from; top at .945"""
    e=empty((x,y,0)); ocyl((0,0,.45),.3,.9,M('#2E6FB8',.5),e,rot=(0,0,0),seg=20); ocyl((0,0,.93),.31,.03,M('#2A5EA0',.5),e,rot=(0,0,0),seg=20)
    for zz in (.22,.62): ocyl((0,0,zz),.306,.035,M('#2A5EA0',.5),e,rot=(0,0,0),seg=20)
    return e
DRUM=.952
def hide(H): H['root'].scale=(0,0,0)
def books_stack(x,y,z,n=4):
    e=empty((x,y,z))
    for k in range(n): obox((.01*(k%2),.008*((k+1)%2),.05+k*.1),(.2,.15,.048),M(('#3E6FA8','#C8302A','#2E7D5A','#F2C14E')[k%4],.6),.006,e,rot=(0,0,R(4*(k%3-1))))
    return e
# ---------------------------------------------------------------- HOOK + REVEAL (dusk): Bunty glares from his window at the neighbour's glowing one
def SH_DUSK(view):
    O=exterior('dusk',room='bunty',study=True,legend=2.6); S,w,rp,bg=set_day('bdusk',expo=-.1)
    area((-5.0,3.3,7.4),220,(3.0,3.0),(1,.85,.66),shadow=False)                    # Bunty's ceiling light
    area((5.0,3.3,3.7),160,(3.6,4.0),(1,.84,.62),shadow=False)                     # the study glows below
    b=person((0,0,0),90,BUNTY,'flat',name='bunty')
    if view=='HOOK':
        spot((-1.9,3.0,6.0),(-3.55,3.2,5.75),90,size=14,blend=.6,col=(1,.82,.55),r=.2,shadow=False)  # the neighbour's golden light on his face
        TE=wt('ENEMY','HOOK'); TM=wt('MET','HOOK')
        def upd(t):
            reset(b); put_at(b,t,-3.62,3.2,90,z=FL2+.012); GEST(b,1,4,3); GEST(b,-1,4,3)
            k=sm(t,TE-.3,TE+.25); face(b,mouth='flat',brow=L(-.03,-.06,k),brow_r=L(12,22,k)); look_at(b,(2.9,3.6,5.9),L(.3,.9,sm(t,TM-.4,TM+.2)),maxyaw=40)
            q=ease(cl(t/dur('HOOK'))); camset((L(-2.45,-.95,q),L(3.0,2.4,q),L(5.74,5.82,q)),(L(-3.45,-3.42,q),L(3.2,3.18,q),L(5.74,5.62,q)),L(40,28,q),5.6,focus=(-3.45,3.2,5.72))
    else:
        sparkles((2.75,3.2,5.95),.9,.05,1.5,n=26,size=.03,seed=4,rise=.35,mat=M('#FFE7A8',.3,emit=6))
        def upd(t):
            reset(b); put_at(b,t,-3.62,3.2,90,z=FL2+.012); GEST(b,1,4,3); GEST(b,-1,4,3); face(b,mouth='flat',brow=-.05,brow_r=20); look_at(b,(2.9,3.2,5.9),.85,maxyaw=40)
            q=ease(cl(t/dur('REVEAL'))); camset((L(-4.75,-4.5,q),L(2.92,2.96,q),L(6.1,6.06,q)),(2.85,3.3,5.85),L(28,34,q),5.6,focus=(2.85,3.2,5.95))
    return dict(upd=upd)
for _k in ('HOOK','REVEAL'): SHOTS[_k]=(lambda k=_k:SH_DUSK(k))
# ---------------------------------------------------------------- Bunty's bedroom: morning (MEET, HEARS, MUMMY, ELEVEN) and evening (NOBODY, LEGEND, KAUN)
MAT_TOP=FL2+.64
def SH_BED(view):
    morning=view in ('MEET','HEARS','MUMMY','ELEVEN')
    cur={'MEET':'closed','HEARS':None}.get(view,'open')
    O=exterior('morning' if morning else 'dusk',room='bunty',across=False,board=not morning,curtains=cur)
    S,w,rp,bg=set_day('bmorn' if morning else 'bdusk',expo=.1 if morning else .2)
    if morning:
        area((-5.0,3.3,7.45),130,(3.4,4.0),(1,.97,.92),shadow=False); win=area((-2.6,3.2,6.0),60 if view=='MEET' else 150,(1.4,1.6),(1,.92,.8),rot=(0,R(90),0),shadow=False)
        b=person((0,0,0),0,BUNTY_PJ,'smile',name='bunty')
        if view!='ELEVEN': razai(-6.9,-5.5,3.42,4.9,MAT_TOP+.005,MAT_TOP+.4)
        else: razai(-6.9,-5.5,3.44,3.98,MAT_TOP+.005,MAT_TOP+.34)
        alarm_clock(-5.1,5.22,FL2+.62,'7:00' if view!='ELEVEN' else '11:00'); clock_hands(7 if view!='ELEVEN' else 11,0)
    else:
        area((-5.0,3.3,7.45),170,(3.4,4.0),(1,.85,.66),shadow=False); point((-3.65,1.55,5.4),40,(1,.8,.55),r=.2)
    if view=='MEET':
        tag=nametag('BUNTY','#D9443A',.17); TB=wt('BUNTY','MEET'); Z=zzz((-5.95,5.15,5.3),(-4.5,2.2))
        def upd(t):
            reset(b); lie(b,t,-6.2,3.55,0,z=MAT_TOP+.035); blink(b,t,force=1); face(b,mouth='O' if int(t*1.4)%2 else 'o'); b['head'].rotation_euler[2]=R(10)*math.sin(t*1.4)
            tag_face(tag,(-6.2,5.1,5.85),pop(t-TB+.05),yaw_to=(-4.4,2.2)); Z(t)
            q=ease(cl(t/dur('MEET'))); camset((L(-4.45,-4.65,q),L(2.05,2.3,q),L(6.55,6.45,q)),(-5.95,4.6,4.98),24,5.6,focus=(-6.2,4.9,4.95))
    elif view=='HEARS':
        mm=person((0,0,0),90,MUMMY,'smile',name='mummy')
        CU=M('#F2C14E',.9,kind='fabric'); cl1=obox((-3.2,2.8,6.0),(.04,.4,.85),CU,.02); cl2=obox((-3.2,3.6,6.0),(.04,.4,.85),CU,.02)
        def upd(t):
            reset(b); lie(b,t,-6.2,3.55,0,z=MAT_TOP+.035); k=sm(t,1.0,1.8); blink(b,t,force=1 if t<1.3 else None)
            face(b,mouth='frown' if t>1.3 else 'o',brow=-.04*k); b['head'].rotation_euler[2]=R(-28)*k
            reset(mm); put_at(mm,t,-4.0,3.2,90,z=FL2+.012); o=sm(t,.35,1.25)
            cl1.location=(-3.2,L(2.8,2.25,o),6.0); cl1.scale=(1,L(1,.35,o),1); cl2.location=(-3.2,L(3.6,4.15,o),6.0); cl2.scale=(1,L(1,.35,o),1)
            GEST(mm,1,L(92,40,o),L(-4,24,o)); GEST(mm,-1,L(92,40,o),L(-4,24,o)); win.data.energy=L(30,180,o)
            look_at(mm,(-6.2,5.0,4.9),sm(t,1.5,2.3)*.8,maxyaw=70)
            q=ease(cl(t/dur('HEARS'))); camset((L(-6.62,-6.55,q),L(5.38,5.35,q),L(6.95,6.9,q)),(-5.0,3.55,5.05),L(18,19,q),6.3,focus=(-4.6,3.4,5.3))
    elif view=='MUMMY':
        mm=person((0,0,0),-135,MUMMY,'shout',name='mummy'); T0=wt('PADOSI','MUMMY'); T1=wt('HAI','MUMMY',end=True)
        def upd(t):
            reset(b); lie(b,t,-6.2,3.55,0,z=MAT_TOP+.035); blink(b,t,force=1); face(b,mouth='frown',brow=-.05); b['head'].rotation_euler[2]=R(-25)
            reset(mm); put_at(mm,t,-4.1,2.8,-135,z=FL2+.012); talk(mm,t,T0,T1,rest='flat'); face(mm,brow=.05)
            k=sm(t,.1,.5); GEST(mm,1,L(8,84,k)+5*math.sin(t*9)*k,-8); GEST(mm,-1,8,6); look_at(mm,(-6.2,5.1,4.95),.9,maxyaw=60)
            q=ease(cl(t/dur('MUMMY'))); camset((L(-5.75,-5.55,q),L(4.75,4.6,q),L(6.15,6.05,q)),(-4.1,2.85,5.6),L(24,27,q),5.6,focus=(-4.1,2.8,5.7))
    elif view=='ELEVEN':
        TE=wt('ELEVEN','ELEVEN')
        def upd(t):
            reset(b); seat(b,t,-6.2,4.85,0,sh=MAT_TOP+.02,legs=90); k=sm(t,.15,.9)
            GEST(b,1,L(20,168,k),L(0,-8,k)); GEST(b,-1,L(20,168,k),L(0,-8,k)); face(b,mouth='O' if .2<t<1.35 else 'flat',brow=.03,eyes=L(1,1.3,k))
            blink(b,t,force=1 if t<.3 else 0); b['head'].rotation_euler[0]=R(-12)*k
            w_=sm(t,TE-.28,TE+.02); tg=(L(-6.15,-5.1,w_),L(4.85,5.2,w_),L(5.3,4.86,w_)); camset((-4.55,3.7,5.35),tg,L(26,34,w_),4.0,focus=tg)
    elif view=='NOBODY':
        b=person((0,0,0),180,BUNTY,'flat',name='bunty')
        def upd(t):
            reset(b); x=L(-4.0,-4.45,sm(t,0,1.4)); put_at(b,t,x,4.55,180,z=FL2+.012); GEST(b,1,L(0,108,sm(t,1.3,1.8)),12); face(b,mouth='flat',brow=-.04,brow_r=14)
            b['head'].rotation_euler[0]=R(-10)
            q=ease(cl(t/dur('NOBODY'))); camset((L(-5.6,-5.35,q),L(2.45,2.7,q),L(6.25,6.15,q)),(-4.3,5.5,5.75),24,5.6,focus=(-4.3,5.4,5.7))
    elif view=='LEGEND':
        TP=wt('PHOTO','LEGEND'); TN=wt('NAME','LEGEND'); TL=wt('LEGEND','LEGEND')
        glo=obox((-4.25,5.522,5.8),(.22,.002,.29),M('#FFE2A8',.5,emit=2.4),0); glo.scale=(0,0,0)
        sparkles((-4.25,5.45,5.85),.45,TL,TL+1.2,n=20,size=.02,seed=8,rise=.2,mat=M('#FFE7A8',.3,emit=6))
        def upd(t):
            a=sm(t,TP-.35,TP+.1); c_=sm(t,TN-.35,TN+.1); d_=sm(t,TL-.6,TL)
            tx=L(-4.75,-4.25,d_); tz=L(L(5.98,5.46,c_),5.8,d_)
            camset((tx+.05,L(4.45,4.6,a),tz+.05),(tx,5.5,tz),L(42,40,d_),4.0,focus=(tx,5.52,tz))
            glo.scale=(1,1,1) if t>TL-.05 else (0,0,0)
    elif view=='KAUN':
        b=person((0,0,0),0,BUNTY_N,'flat',name='bunty'); torch(b,1,on=True); T0=wt('YEH','KAUN'); T1=wt('RAHUNGA','KAUN',end=True); TA=wt('AAJ','KAUN')
        def upd(t):
            reset(b); put_at(b,t,-4.25,4.6,0,z=FL2+.012); talk(b,t,T0,T1,rest='smirk'); face(b,brow=-.05,brow_r=20)
            GEST(b,-1,L(10,72,sm(t,.1,.5)),-22); GEST(b,1,L(10,58,sm(t,TA-.2,TA+.3)),8)
            q=ease(cl(t/dur('KAUN'))); camset((L(-4.3,-4.28,q),L(2.1,2.45,q),L(5.6,5.6,q)),(-4.25,4.6,5.35),L(26,30,q),5.6,focus=(-4.25,4.5,5.6))
    return dict(upd=upd)
for _k in ('MEET','HEARS','MUMMY','ELEVEN','NOBODY','LEGEND','KAUN'): SHOTS[_k]=(lambda k=_k:SH_BED(k))
# ---------------------------------------------------------------- the kitchen: result day, the electricity-bill look, the perfect roti vs Bunty's
def SH_KIT(view):
    kitchen(); S,w,rp,bg=set_day('bmorn',expo=-.4)
    area((0,1.0,3.45),150,(4.0,4.0),(1,.96,.9),shadow=False); area((.1,4.1,2.6),45,(1.6,1.2),(.9,.96,1.0),rot=(R(-90),0,0),shadow=False)
    pp=person((0,0,0),90,PAPA,'flat',name='papa'); bb=person((0,0,0),-90,BUNTY,'flat',name='bunty'); mm=person((0,0,0),180,MUMMY,'flat',name='mummy')
    card=report_card(None,(0,0,0),marks='62')
    if view in ('RESULT','PAPA99','SIX2','BILL'):
        def base(t,low=0.0,face_papa=True):
            reset(pp); seat(pp,t,-1.0,.9,90,sh=SH+.008); reset(bb); seat(bb,t,1.4,.9,-90,sh=SH+.008); reset(mm); put_at(mm,t,-1.65,3.25,180); GEST(mm,1,78,-10); GEST(mm,-1,78,-10)
            mm['head'].rotation_euler[0]=R(14)
            hold(pp,card,up=92,inw=11,grip=.08); card.location[2]-=low; card.rotation_euler=(0,0,R(180) if face_papa else 0)
        if view=='RESULT':
            def upd(t):
                base(t); card.scale=(1,1,L(.12,1,sm(t,.9,1.6)))
                look_at(pp,(-.3,.9,1.45),.7); face(pp,brow=.02); face(bb,mouth='strain',brow=.04); look_at(bb,(-.3,.9,1.45),.5)
                q=ease(cl(t/dur('RESULT'))); camset((L(2.75,2.55,q),L(-1.55,-1.35,q),L(2.45,2.35,q)),(.05,1.5,1.25),L(18,19,q),6.3,focus=(.2,.9,1.5))
        elif view=='PAPA99':
            T0=wt('PADOSI','PAPA99'); T1=wt('TUMHARE','PAPA99',end=True); TA=wt('AUR','PAPA99')
            def upd(t):
                k=sm(t,TA-.3,TA+.1); base(t,low=.1*k); talk(pp,t,T0,T1,rest='flat'); face(pp,brow=L(-.02,.06,k),brow_r=L(-8,10,k))
                look_at(pp,(L(-.3,1.4,k),.9,L(1.45,1.85,k)),.95,maxpitch=25)
                face(bb,mouth='strain'); look_at(bb,(-1.0,.9,1.9),.8)
                q=ease(cl(t/dur('PAPA99'))); camset((L(.85,.7,q),L(.1,.15,q),1.95),(-.95,.9,1.62),L(21,23,q),4.0,focus=(-1.0,.9,1.8))
        elif view=='SIX2':
            def upd(t):
                base(t,low=.1,face_papa=False); card.rotation_euler=(0,0,R(L(180,0,sm(t,0,.35)))); look_at(pp,(1.4,.9,1.8),.8)
                bpy.context.view_layer.update(); c=card.matrix_world.translation
                q=ease(cl(t/dur('SIX2'))); camset((c.x+L(.95,.82,q),c.y+.03,c.z+L(.14,.1,q)),(c.x,c.y+.02,c.z-.01),L(30,33,q),2.8,focus=(c.x,c.y+.02,c.z))
        elif view=='BILL':
            def upd(t):
                base(t,low=.1,face_papa=False)
                k=sm(t,.4,1.4); look_at(pp,(1.4,.9,1.8),1.0,maxpitch=20); pp['head'].rotation_euler[2]+=R(5)*math.sin(t*5)*k
                face(pp,mouth='frown' if t>.6 else 'flat',brow=L(0,-.06,k),brow_r=L(0,22,k),eyes=L(1,.8,k))
                look_at(bb,(-1.0,.9,1.9),L(.8,.2,k)); bb['head'].rotation_euler[0]+=R(16)*k; face(bb,mouth='frown',brow=.05)
                q=ease(cl(t/dur('BILL'))); camset((L(2.1,2.0,q),L(.34,.37,q),L(1.95,1.92,q)),(-1.0,.92,1.8),L(30,34,q),5.6,focus=(-1.0,.92,1.85))
    else:
        hide(pp); card.scale=(0,0,0)
        if view=='ROTI':
            rt=roti(None,(0,0,0),True,seed=2); T0=wt('AUR','ROTI'); T1=wt('HAI','ROTI',end=True)
            sparkles((-1.55,3.0,1.75),.3,wt('GOL','ROTI')-.1,dur('ROTI'),n=14,size=.018,seed=3,rise=.2,mat=M('#FFE7A8',.3,emit=6))
            def upd(t):
                reset(mm); put_at(mm,t,-2.1,3.0,0); GEST(mm,1,L(10,118,sm(t,.1,.6)),L(0,48,sm(t,.1,.6))); GEST(mm,-1,8,6); talk(mm,t,T0,T1,rest='smile'); face(mm,brow=.05)
                bpy.context.view_layer.update(); hp=hand_pos(mm,1); rt.location=(hp.x+.05,hp.y-.08,hp.z+.17); rt.rotation_euler=(R(82),0,R(-8))
                reset(bb); put_at(bb,t,-.55,3.2,180); GEST(bb,1,88,-22); GEST(bb,-1,88,-22); look_at(bb,(-1.6,3.0,1.9),L(0,.7,sm(t,.8,1.4)),maxyaw=70); face(bb,mouth='flat',brow=-.03)
                look_at(mm,(-.6,1.0,1.5),.5)
                q=ease(cl(t/dur('ROTI'))); camset((L(-1.25,-1.35,q),L(.2,.4,q),L(2.05,2.0,q)),(-1.35,3.1,1.62),L(20,22,q),5.6,focus=(-1.6,3.0,1.7))
        else:
            ocyl((0,3.75,.995),.2,.03,STEELG,rot=(0,0,0),seg=28); rb=roti(None,(0,3.75,1.02),False,seed=7)
            puff((0,3.75,1.08),.15,size=.1,n=6,col=M('#F4F1EA',.8),rise=.3,life=1.4,seed=2); puff((.05,3.7,1.08),1.3,size=.08,n=4,col=M('#E8E2DA',.8),rise=.3,life=1.2,seed=5)
            def upd(t):
                reset(bb); put_at(bb,t,-.35,3.12,180); sh_=sm(t,1.0,1.5); GEST(bb,1,L(4,16,sh_),L(4,28,sh_)); GEST(bb,-1,L(4,16,sh_),L(4,28,sh_)); bb['head'].rotation_euler[0]=R(18)
                face(bb,mouth='strain' if t>1.0 else 'flat',brow=.05)
                reset(mm); hide(mm)
                q=ease(cl(t/dur('ACCIDENT'))); camset((L(.5,.46,q),L(4.12,4.1,q),L(1.95,1.9,q)),(-.15,3.42,1.3),L(22,25,q),4.5,focus=(0,3.7,1.06))
    return dict(upd=upd)
for _k in ('RESULT','PAPA99','SIX2','BILL','ROTI','ACCIDENT'): SHOTS[_k]=(lambda k=_k:SH_KIT(k))
# ---------------------------------------------------------------- the legend, as described: milk, sister, doodhwala
def SH_DREAM(view):
    S,w,rp,bg=set_day('dream',expo=-.35); dream_stage()
    area((0,-3.0,4.5),160,(5,5),(1,.95,.96),rot=(R(35),0,0),shadow=False); area((0,4,3.5),80,(6,3),(1,.85,.92),rot=(R(-120),0,0),shadow=False)
    g=person((0,0,0),0,NSON,'smile',name='legend'); glowify(g); halo(g)
    sparkles((0,0,1.4),1.3,0,3.0,n=40,size=.025,seed=11,rise=.6,mat=M('#FFFFFF',.3,emit=6))
    if view=='MILK':
        gl=hand_prop(g,-1); ocyl((0,0,.1),.06,.2,M('#FFFFFF',.2,emit=1.2),gl,rot=(0,0,0),seg=14)
        def upd(t):
            reset(g); put_at(g,t,0,0,0); k=sm(t,.15,.7); GEST(g,-1,L(20,128,k),L(0,-32,k)); g['head'].rotation_euler[0]=R(-14)*k
            q=ease(cl(t/dur('MILK'))); camset((0,L(-3.6,-3.2,q),L(1.55,1.6,q)),(0,0,1.25),28,5.6,focus=(0,0,1.3))
    elif view=='SISTER':
        s_=person((0,0,0),0,SIS,'smile',name='sis'); ted=hand_prop(g,1)
        TB=M('#B87A4A',.9,kind='fabric'); oico((0,0,-.02),.11,TB,ted,sc=(1,.8,1.1),sub=2); oico((0,0,.15),.08,TB,ted,sub=2)
        for sx in (-1,1): oico((sx*.06,0,.22),.03,TB,ted,sub=1)
        def upd(t):
            reset(g); put_at(g,t,-.8,0,25); k=sm(t,.1,.6); GEST(g,1,L(10,70,k),-30); reset(s_); put_at(s_,t,.85,-.15,-35)
            GEST(s_,1,L(0,62,sm(t,.6,1.1)),-28); GEST(s_,-1,L(0,62,sm(t,.6,1.1)),-28); face(s_,mouth='grin' if t>.7 else 'smile',brow=.04)
            look_at(s_,(-.8,0,1.6),.8); look_at(g,(.85,-.15,1.0),.7,maxpitch=35)
            q=ease(cl(t/dur('SISTER'))); camset((L(.1,.0,q),L(-3.7,-3.4,q),1.45),(0,0,1.05),26,5.6,focus=(0,0,1.1))
    else:
        dw=person((0,0,0),0,DOODH,'smile',name='doodh')
        bk=empty((0,0,0)); BK=M('#26282C',.4,metal=.4)
        for sx in (-.55,.55): ocyl((sx,0,.36),.36,.04,BK,bk,rot=(R(90),0,0),seg=24); ocyl((sx,0,.36),.04,.06,STEELG,bk,rot=(R(90),0,0),seg=8)
        obox((0,0,.62),(.5,.02,.02),BK,0,bk,rot=(0,R(-20),0)); obox((-.3,0,.75),(.02,.02,.3),BK,0,bk); obox((.45,0,.85),(.02,.02,.25),BK,0,bk); obox((.45,0,1.12),(.02,.22,.02),BK,0,bk)
        for sy in (-1,1): ocyl((-.55,sy*.24,.72),.14,.42,STEELG,bk,rot=(0,0,0),seg=16,r2=.1); ocyl((-.55,sy*.24,.97),.07,.08,STEELG,bk,rot=(0,0,0),seg=12)
        bk.location=(1.7,1.3,0); bk.rotation_euler=(0,0,R(-20))
        def upd(t):
            reset(g); put_at(g,t,-.8,0,60); k=sm(t,.4,1.0); g['root'].rotation_euler[0]=R(22)*k; GEST(g,-1,L(0,70,k),-38)
            reset(dw); put_at(dw,t,1.0,.2,-70); look_at(dw,(-.8,0,1.4),.7); face(dw,mouth='grin' if t>1.0 else 'smile',brow=.05)
            q=ease(cl(t/dur('DOODH'))); camset((L(.1,.0,q),L(-4.3,-4.0,q),L(1.55,1.5,q)),(.1,.3,1.15),26,5.6,focus=(0,0,1.2))
    return dict(upd=upd)
for _k in ('MILK','SISTER','DOODH'): SHOTS[_k]=(lambda k=_k:SH_DREAM(k))
# ---------------------------------------------------------------- midnight mission: the wall, the yard, the window
CHX=-.46; CHY=2.0
def climb(b,t,t0):
    """standing on the drum -> hauled up -> legs over -> astride the wall top, facing the street"""
    u=b['u']; tt=t-t0
    if tt<.8:
        put_at(b,t,CHX,CHY,90,z=DRUM); k=sm(tt,0,.5); b['root'].location[2]+=.03*math.sin(tt*14)*k
        for s in (1,-1): arm_reach(b,s,(-.06,CHY+s*.5,WTOP+.2),k=k)
        face(b,mouth='strain',brow=.03); return 0
    if tt<2.0:
        q=sm(tt,.8,2.0); z=L(DRUM,WTOP-1.5*u,q); put_at(b,t,CHX,CHY,90,z=z)
        for s in (1,-1): b['leg'][s].rotation_euler[0]=R(7*s)*math.sin(tt*11)*(1-q)
        for s in (1,-1): arm_reach(b,s,(-.06,CHY+s*.5,WTOP+.2))
        face(b,mouth='strain',brow=.03); return 1
    q=sm(tt,2.0,2.6); r=sm(tt,2.6,3.3); z=WTOP-1.5*u+.01
    b['z0']=z; b['root'].location=(L(CHX,0,r),CHY,z+.008); b['root'].rotation_euler=(0,0,R(L(90,0,r)))
    for s in (1,-1): b['leg'][s].rotation_euler[0]=-R(90)*q; b['leg'][s].location[2]=2.0*u
    for s in (1,-1): GEST(b,s,L(80,10,r),L(0,6,r))
    face(b,mouth='smirk' if r>.6 else 'strain',brow=.02); return 2
def hop_off(b,t,t0):
    """astride the wall facing the street -> turn to the neighbour's side -> hop down -> crouch landing"""
    u=b['u']; tt=t-t0; zt=WTOP-1.5*u+.01
    a=sm(tt,0,.4); b['z0']=zt; b['root'].location=(0,CHY,zt+.008); b['root'].rotation_euler=(0,0,R(L(0,90,a)))
    for s in (1,-1): b['leg'][s].rotation_euler[0]=-R(90); b['leg'][s].location[2]=2.0*u
    if tt<.4: return
    h=cl((tt-.4)/.95)
    if h<.25: x=L(0,.3,h/.25); z=zt+.15*math.sin(h/.25*pi/2)
    else: f=(h-.25)/.75; x=L(.3,.9,f); z=(zt+.15)*(1-f*f)+.025*f
    b['root'].location=(x,CHY,z+.008); b['z0']=max(0,z)
    lg=L(90,0,cl((h-.18)/.32))
    for s in (1,-1): b['leg'][s].rotation_euler[0]=-R(lg)
    for s in (1,-1): GEST(b,s,L(60,125,min(1,h*1.6)),20)
    if tt>=1.35:
        kn=sm(tt,1.35,1.42)*(1-sm(tt,1.5,1.85)); b['root'].location=(.9,CHY,.033); b['z0']=.025; b['root'].scale=(1+.07*kn,1+.07*kn,1-.14*kn)
        for s in (1,-1): GEST(b,s,L(125,30,sm(tt,1.35,1.7)),L(20,8,sm(tt,1.35,1.7)))
SPATH=[(.9,CHY),(1.35,2.3),(1.65,2.6),(1.8,2.75)]
SON=(4.8,4.4)
def son_desk(son,t,head=18.0):
    reset(son); seat(son,t,SON[0],SON[1],180,sh=.545,z=FL1)
    w_=.04*math.sin(t*7); arm_reach(son,-1,(5.1+w_,4.98,1.57)); arm_reach(son,1,(4.52,4.92,1.56))
    son['head'].rotation_euler[0]=R(head)
def son_turned(son,t,k=1.0,tgt=(2.5,3.2,1.62)):
    reset(son); seat(son,t,SON[0],SON[1],L(180,282,k),sh=.545,z=FL1); look_at(son,tgt,.95*k,maxyaw=70)
def SH_NIGHT(view):
    O=exterior('night',room='bunty',study=True); S,w,rp,bg=set_day('bnight',expo=.55); area((0,2.6,6.5),260,(6,9),(.62,.72,1.0),shadow=False)
    area((5.0,3.3,3.7),260,(3.6,4.0),(1,.84,.62),shadow=False); point((5.45,5.1,1.9),25,(1,.85,.6),r=.15)       # the study's light (spills out of the window)
    area((-5.0,3.3,7.45),90,(3.0,3.0),(1,.85,.66),shadow=False)
    drum_obj(CHX,CHY)
    b=person((0,0,0),90,BUNTY_N,'flat',name='bunty')
    son=person((0,0,0),180,NSON,'flat',name='son')
    if view=='MIDNIGHT':
        def upd(t):
            reset(b); climb(b,t,0.0); son_desk(son,t)
            q=ease(cl(t/dur('MIDNIGHT'))); camset((L(-2.15,-1.95,q),L(-2.0,-1.6,q),L(2.35,2.45,q)),(-.3,2.1,1.75),L(22,24,q),6.3,focus=(-.35,2.0,1.8))
    elif view=='STEP1':
        def upd(t):
            reset(b); hop_off(b,t,0.0); son_desk(son,t); face(b,mouth='strain' if t<1.35 else 'smirk',brow=.03)
            q=ease(cl(t/dur('STEP1'))); camset((L(2.55,2.5,q),L(-.15,0,q),L(2.0,1.85,q)),(.35,2.05,1.5),L(22,24,q),6.3,focus=(.4,2.0,1.6))
    elif view=='STEP2':
        def upd(t):
            reset(b); walk_path(b,SPATH,t,0.0,dur('STEP2')-.15,z=.045,step=.32,arm=14,mood=10); b['root'].rotation_euler[0]=R(12)
            for s in (1,-1): GEST(b,s,40+6*math.sin(t*7+s),-6)
            face(b,mouth='smirk',brow=-.03); son_desk(son,t)
            p=b['root'].location; camset((p.x-1.05,p.y-2.3,1.6),(p.x+.15,p.y,1.3),24,5.6,focus=(p.x,p.y,1.3))
    elif view=='STEP3':
        def upd(t):
            reset(b); put_at(b,t,1.8,2.75,L(0,90,sm(t,2.05,2.6)),z=.025); son_desk(son,t)
            k=sm(t,.2,.6)*(1-sm(t,2.0,2.5)); GEST(b,1,L(0,150,k),L(0,-40,k)); b['arm'][1].rotation_euler[1]=R(20*math.sin(t*12))*k
            look=math.sin(cl((t-.7)/1.2)*pi*2); b['head'].rotation_euler[2]=R(38)*look*(1-sm(t,1.9,2.3))
            face(b,mouth='flat' if t<1.6 else 'smirk',brow=L(0,.04,k),brow_r=L(0,-12,k))
            q=ease(cl(t/dur('STEP3'))); camset((L(1.72,1.76,q),L(1.05,1.2,q),L(1.68,1.66,q)),(1.8,2.75,1.48),L(28,31,q),5.6,focus=(1.8,2.75,1.55))
    elif view=='MILGAYA':
        def upd(t):
            reset(b); put_at(b,t,2.4,3.2,90,z=.025); son_desk(son,t); face(b,mouth='o' if t<.45 else 'smirk',brow=-.04,brow_r=12); b['head'].rotation_euler[0]=R(-4)
            q=ease(cl(t/dur('MILGAYA'))); camset((L(3.75,3.65,q),L(2.95,3.0,q),1.7),(2.42,3.2,1.6),L(30,34,q),2.8,focus=(2.42,3.2,1.6))
    elif view=='FROZE':
        TW=wt('WHAT','FROZE')
        def upd(t):
            reset(b); put_at(b,t,2.4,3.2,90,z=.025); blink(b,t,force=0); son_desk(son,t); k=sm(t,.05,.3); face(b,mouth='O',brow=.06*k,eyes=L(1,1.35,k)); GEST(b,1,L(0,15,k),L(0,35,k)); GEST(b,-1,L(0,15,k),L(0,35,k))
            q=ease(cl(t/dur('FROZE'))); z=sm(t,TW-.1,TW+.1); camset((L(3.95,3.75,z),L(3.08,3.14,z),1.7),(2.42,3.2,1.6),L(L(24,28,q),46,z),2.8,focus=(2.42,3.2,1.6))
    elif view=='AUR':
        T0=wt('AUR','AUR'); T1=wt('BETA','AUR',end=True)
        def upd(t):
            reset(b); put_at(b,t,2.4,3.2,90,z=.025); talk(b,t,T0,T1,rest='O'); face(b,brow=.06,eyes=1.25); GEST(b,1,L(10,120,sm(t,.05,.35)),-4)
            son_turned(son,t); face(son,mouth='O',brow=.06,eyes=1.25)
            q=ease(cl(t/dur('AUR'))); camset((L(3.7,3.6,q),L(3.0,3.05,q),1.7),(2.42,3.2,1.58),L(34,38,q),3.2,focus=(2.42,3.2,1.58))
    return dict(upd=upd)
for _k in ('MIDNIGHT','STEP1','STEP2','STEP3','MILGAYA','FROZE','AUR'): SHOTS[_k]=(lambda k=_k:SH_NIGHT(k))
# ---------------------------------------------------------------- inside the study: trophies, the boy, his mother, his own detective board
def SH_STUDY(view):
    dopen=view in ('VOICE','NMUM')
    O=exterior('night',room=None,study=True); S,w,rp,bg=set_day('bnight',expo=.55); area((0,2.6,6.5),260,(6,9),(.62,.72,1.0),shadow=False)
    area((5.0,3.3,3.72),230,(3.6,4.0),(1,.84,.62),shadow=False); point((5.45,5.1,1.9),30,(1,.85,.6),r=.15)
    if dopen: area((5.7,.6,3.5),140,(1.2,.6),(1,.9,.75),shadow=False)
    dr=O['door']
    son=person((0,0,0),180,NSON,'flat',name='son'); bd=board('x',3.21,1,4.93,2.25,label='BUNTY'); bd.scale=(.75,.75,.75)
    b=person((0,0,0),90,BUNTY_N,'flat',name='bunty')
    def bunty_peek(t,mouth='smirk'): reset(b); put_at(b,t,2.4,3.2,90,z=.025); face(b,mouth=mouth,brow=-.03); b['head'].rotation_euler[0]=R(-4)
    if view=='WINDOW':
        T1=wt('TROPHIES','WINDOW'); T2=wt('MEDALS','WINDOW'); T3=wt('CERTIFICATES','WINDOW')
        def upd(t):
            bunty_peek(t); son_desk(son,t)
            a=sm(t,T1-.5,T1); b_=sm(t,T2-.35,T2+.05); c_=sm(t,T3-.35,T3+.05)
            P=[(5.2,3.6,2.2),(6.85,3.3,1.9),(6.9,1.9,2.95),(6.9,3.3,3.12)]
            tg=P[0]
            for f_,pp_ in ((a,P[1]),(b_,P[2]),(c_,P[3])): tg=tuple(L(x0,x1,f_) for x0,x1 in zip(tg,pp_))
            camset((2.62,3.2,1.72),tg,L(30,34,ease(cl(t/dur('WINDOW')))),5.6,focus=tg)
    elif view=='BOY':
        def upd(t):
            bunty_peek(t); son_desk(son,t); q=ease(cl(t/dur('BOY')))
            camset((L(6.75,6.7,q),L(4.98,4.92,q),L(2.4,2.35,q)),(4.85,4.55,1.72),L(21,24,q),4.0,focus=(4.8,4.3,1.9))
    elif view=='VOICE':
        nm=person((0,0,0),180,NMUM,'flat',name='nmum')
        def upd(t):
            bunty_peek(t); son_desk(son,t,head=18*(1-sm(t,1.2,1.8)))
            o_=sm(t,.05,.7); dr.rotation_euler[2]=R(-100*o_); O['door2'].rotation_euler[2]=R(100*o_); reset(nm); put_at(nm,t,5.7,L(.55,.66,sm(t,.4,1.0)),180,z=FL1+.012); face(nm,mouth='frown',brow=-.04)
            q=ease(cl(t/dur('VOICE'))); camset((L(3.6,3.65,q),L(5.15,5.1,q),L(2.7,2.65,q)),(5.6,1.2,1.85),L(22,24,q),5.6,focus=(5.6,1.2,1.8))
    elif view=='NMUM':
        nm=person((0,0,0),180,NMUM,'flat',name='nmum'); T0=wt('PADOSI','NMUM'); T1=wt('HO','NMUM',end=True); TE=wt('AUR','NMUM')
        def upd(t):
            dr.rotation_euler[2]=R(-100); O['door2'].rotation_euler[2]=R(100); bunty_peek(t,mouth='flat'); son_desk(son,t,head=L(0,22,sm(t,TE-.2,TE+.4)))
            reset(nm); put_at(nm,t,5.7,.66,180,z=FL1+.012); talk(nm,t,T0,T1,rest='frown'); face(nm,brow=-.04,brow_r=16)
            GEST(nm,1,L(0,30,sm(t,.2,.6)),-4); GEST(nm,-1,L(6,86,sm(t,TE-.2,TE+.2)),-6); look_at(nm,(4.8,4.4,1.9),.8)
            q=ease(cl(t/dur('NMUM'))); camset((L(5.05,5.0,q),L(3.6,3.45,q),L(1.95,1.92,q)),(5.7,.7,1.8),L(30,33,q),5.6,focus=(5.7,.62,1.85))
    elif view=='ENEMY1':
        def upd(t):
            bunty_peek(t,mouth='flat'); k=sm(t,.15,1.1)
            reset(son); seat(son,t,SON[0],SON[1],L(180,200,k),sh=.545,z=FL1); look_at(son,(3.25,4.93,2.25),.95*k,maxyaw=70,maxpitch=20)
            face(son,mouth='flat',brow=L(0,-.05,k),brow_r=L(0,18,k)); GEST(son,1,40,-10); GEST(son,-1,40,-10)
            q=ease(cl(t/dur('ENEMY1'))); camset((L(4.6,4.55,q),L(5.42,5.4,q),L(2.2,2.15,q)),(4.7,4.4,1.85),L(20,23,q),4.0,focus=(4.8,4.25,1.95))
    elif view=='ENEMY2':
        TB=wt('BUNTY','ENEMY2')
        def upd(t):
            bunty_peek(t,mouth='flat'); reset(son); seat(son,t,SON[0],SON[1],200,sh=.545,z=FL1); look_at(son,(3.25,4.93,2.25),.95,maxyaw=70,maxpitch=20); face(son,mouth='flat',brow=-.05,brow_r=18)
            GEST(son,1,40,-10); GEST(son,-1,40,-10)
            k=sm(t,0,TB+.2); camset((L(5.75,5.45,k),L(3.25,3.4,k),L(2.25,2.15,k)),(3.1,3.95,1.82),L(22,27,k),5.6,focus=(3.3,4.3,1.9))
    elif view=='EYES':
        def upd(t):
            k=sm(t,0,.6); son_turned(son,t,k); face(son,mouth='O' if t>.8 else 'flat',brow=.06*sm(t,.7,1.0),eyes=L(1,1.3,sm(t,.7,1.0)))
            bunty_peek(t,mouth='O' if t>.8 else 'smirk'); face(b,brow=.06*sm(t,.7,1.0),eyes=L(1,1.3,sm(t,.7,1.0)))
            q=ease(cl(t/dur('EYES'))); camset((L(5.8,5.72,q),L(4.25,4.2,q),L(2.2,2.15,q)),(2.65,3.05,1.68),L(22,25,q),6.3,focus=(3.6,3.7,1.7))
    elif view=='TUM':
        T0=wt('TUM','TUM'); T1=wt('HO','TUM',end=True)
        def upd(t):
            bunty_peek(t,mouth='O'); face(b,brow=.06,eyes=1.3)
            son_turned(son,t); GEST(son,1,L(20,80,sm(t,0,.3)),-8); talk(son,t,T0,T1,rest='O'); face(son,brow=.06,eyes=1.3)
            q=ease(cl(t/dur('TUM'))); camset((L(3.4,3.5,q),L(3.62,3.68,q),1.98),(4.8,4.4,1.92),L(30,34,q),3.2,focus=(4.8,4.3,1.95))
    return dict(upd=upd)
for _k in ('WINDOW','BOY','VOICE','NMUM','ENEMY1','ENEMY2','EYES','TUM'): SHOTS[_k]=(lambda k=_k:SH_STUDY(k))
# ---------------------------------------------------------------- two enemies, one wall: the handshake
BXY=(-.5,2.85); SXY=(.5,2.35)
def SH_WALL(view):
    O=exterior('night',room='bunty',study=True); S,w,rp,bg=set_day('bnight',expo=.55); area((0,2.6,6.5),260,(6,9),(.62,.72,1.0),shadow=False)
    area((5.0,3.3,3.7),230,(3.6,4.0),(1,.84,.62),shadow=False); area((-5.0,3.3,7.45),90,(3.0,3.0),(1,.85,.66),shadow=False)
    area((0,1.4,3.8),90,(2.5,2.0),(.75,.82,1.0),shadow=False)
    drum_obj(*BXY); chair_obj(SXY[0],SXY[1],-90,'#2E6FB8'); books_stack(SXY[0],SXY[1],.525)
    b=person((0,0,0),90,BUNTY_N,'flat',name='bunty'); son=person((0,0,0),-90,NSON,'flat',name='son')
    SZ=.525+.4
    def stand_both(t):
        reset(b); put_at(b,t,BXY[0],BXY[1],90,z=DRUM); reset(son); put_at(son,t,SXY[0],SXY[1],-90,z=SZ)
    if view=='WALL':
        def upd(t):
            stand_both(t); face(b,mouth='flat',brow=-.04,brow_r=16); face(son,mouth='flat',brow=-.04,brow_r=16)
            for H_ in (b,son): GEST(H_,1,0,3); GEST(H_,-1,0,3)
            look_at(b,(0,2.35,2.55),.6); look_at(son,(0,2.85,2.55),.6)
            q=ease(cl(t/dur('WALL'))); camset((0,L(-2.4,-1.95,q),L(2.95,2.9,q)),(0,2.6,2.3),L(24,27,q),6.3,focus=(0,2.6,2.35))
    elif view=='SHAKE':
        def upd(t):
            stand_both(t); k=sm(t,.2,1.3); bob=math.sin(max(0,t-1.4)*10)*.035*(1-sm(t,2.6,3.2))
            arm_reach(b,-1,(-.13,2.6,L(2.0,2.34+bob,k)),k=k); arm_reach(son,-1,(.13,2.6,L(2.0,2.34+bob,k)),k=k)
            for H_ in (b,son): GEST(H_,1,0,3)
            look_at(b,(0,2.35,2.55),.6); look_at(son,(0,2.85,2.55),.6)
            for H_ in (b,son): face(H_,mouth='flat' if t<1.6 else 'smirk',brow=L(-.04,.01,sm(t,1.4,2.2)))
            q=ease(cl(t/dur('SHAKE'))); camset((L(.06,0,q),L(.3,.45,q),L(2.85,2.8,q)),(0,2.6,2.42),L(21,24,q),4.0,focus=(0,2.6,2.38))
    else:
        def upd(t):
            stand_both(t); k=sm(t,.05,.45)
            b['root'].rotation_euler[2]=R(L(90,0,sm(t,0,.3))); son['root'].rotation_euler[2]=R(L(-90,0,sm(t,0,.3)))
            for H_ in (b,son):
                GEST(H_,1,L(0,165,k),L(3,8,k)); GEST(H_,-1,L(0,165,k),L(3,8,k)); face(H_,mouth='grin',brow=.05)
                H_['root'].location[2]+=.06*abs(math.sin(t*7))*k
            q=ease(cl(t/dur('TEAM'))); camset((0,L(.55,.35,q),L(2.9,2.95,q)),(0,2.6,2.7),L(22,21,q),5.6,focus=(0,2.6,2.6))
    return dict(upd=upd)
for _k in ('WALL','SHAKE','TEAM'): SHOTS[_k]=(lambda k=_k:SH_WALL(k))
# ---------------------------------------------------------------- next morning: the truck, the two mums, the new neighbour's son
TRK_X=-5.4; TRK_Y=-8.95; TSC=1.25; KID=(1.15,-10.92)
def SH_MORN(view):
    O=exterior('morning',room=None); S,w,rp,bg=set_day('smorn',expo=-.3)
    tk,WH=truck(); tk.scale=(TSC,TSC,TSC)
    b=person((0,0,0),0,BUNTY,'smile',name='bunty'); son=person((0,0,0),0,NSON,'smile',name='son')
    nk=person((0,0,0),180,NEWKID,'smile',name='newkid'); bks=hand_prop(nk,-1,-1.95)
    for k_,col in enumerate(('#C8302A','#3E6FA8','#2E7D5A','#F2C14E')): obox((0,-.05,.02+k_*.05),(.12,.09,.024),M(col,.6),.004,bks)
    mm=person((0,0,0),0,MUMMY,'smile',name='mummy'); nm=person((0,0,0),0,NMUM,'smile',name='nmum')
    def wall_sit(t):
        reset(b); seat(b,t,-1.0,-4.6,0,sh=FWT+.012,legs=90); reset(son); seat(son,t,1.0,-4.6,0,sh=FWT+.012,legs=90)
    def truck_at(t,arrive=True):
        d=0.0 if not arrive else max(0,1-sm(t,0,2.4))*22.0; x=TRK_X-d; tk.location=(x,TRK_Y,0)
        for wh in WH: wh.rotation_euler=(0,(x-TRK_X)/(.42*TSC),0)
    def kid_at(t,wave=0.0,hide=False):
        reset(nk); put_at(nk,t,KID[0],KID[1],180,z=.08); GEST(nk,-1,58,-10)
        if hide: globals()['hide'](nk)
        GEST(nk,1,L(0,150,wave),20+14*math.sin(t*9)*wave)
    def mums(t,point=0.0,hide=False):
        reset(mm); reset(nm); d=0
        put_at(mm,t,2.9+d,-5.76,-18); put_at(nm,t,4.75+d,-5.76,-34)
        GEST(mm,1,L(8,90,point),L(4,-6,point)); GEST(mm,-1,8,5); GEST(nm,-1,L(8,90,point),L(4,-6,point)); GEST(nm,1,8,5)
        if hide: globals()['hide'](mm); globals()['hide'](nm)
    if view=='TRUCK':
        def upd(t):
            wall_sit(t); truck_at(t); kid_at(t,hide=True); mums(t,hide=True)
            look_at(b,(tk.location.x,TRK_Y,1.5),.7,maxyaw=70); look_at(son,(tk.location.x,TRK_Y,1.5),.7,maxyaw=70); face(b,mouth='smile'); face(son,mouth='smile')
            q=ease(cl(t/dur('TRUCK'))); camset((L(.3,.2,q),L(-1.2,-1.5,q),3.05),(L(-6.0,-4.6,q),-9.0,1.5),L(20,22,q),8.0,focus=(-1.0,-5.0,1.9))
    elif view=='MUMS':
        T0=wt('NAYE','MUMS')
        def upd(t):
            wall_sit(t); truck_at(t,False); kid_at(t); mums(t,sm(t,.3,.9)); talk(mm,t,T0,99,rest='grin'); talk(nm,t,T0+.1,99,rest='grin')
            look_at(mm,(4.0,-5.6,2.0),.5); look_at(nm,(2.9,-5.6,2.0),.5)
            q=ease(cl(t/dur('MUMS'))); camset((3.8,L(-9.3,-9.1,q),1.95),(3.8,-5.6,1.7),L(21,22,q),6.3,focus=(3.8,-5.65,1.8))
    elif view=='NEWKID':
        def upd(t):
            wall_sit(t); truck_at(t,False); mums(t,1.0); kid_at(t,sm(t,.3,.8)*(1-sm(t,1.7,2.2))); face(nk,mouth='grin' if t>.4 else 'smile',brow=.03)
            q=ease(cl(t/dur('NEWKID'))); camset((L(2.2,2.0,q),L(-6.4,-6.7,q),L(1.55,1.5,q)),(1.15,-10.85,1.1),L(30,34,q),5.6,focus=(1.15,-10.85,1.2))
    elif view=='AGAIN':
        def upd(t):
            wall_sit(t); truck_at(t,False); kid_at(t); mums(t,hide=True)
            k=sm(t,.1,.7); look_at(b,(1.0,-4.6,2.6),k,maxyaw=70); look_at(son,(-1.0,-4.6,2.6),k,maxyaw=70)
            s_=sm(t,1.9,2.6)
            for H_ in (b,son):
                face(H_,mouth='flat',brow=L(0,-.04,k)-.02*s_,brow_r=L(0,12,k)); H_['head'].rotation_euler[0]+=R(14)*s_
            q=ease(cl(t/dur('AGAIN'))); camset((0,L(-8.3,-7.9,q),2.45),(0,-4.6,2.25),L(20,21,q),6.3,focus=(0,-4.6,2.25))
    else:
        TW=wt('WRITE','CTA'); TY=wt('YOUR','CTA')
        def upd(t):
            wall_sit(t); truck_at(t,False); kid_at(t); mums(t,hide=True)
            k=sm(t,.1,.6); q=sm(t,TW-.3,TW+1.3); cx=L(-1.0,0,q); cy=L(-6.9,-8.6,q)
            look_at(b,(cx,cy,2.7),k,maxyaw=60); face(b,mouth='smirk',brow=.03,brow_r=L(0,10,k)); look_at(son,(L(-1.0,cx,q),L(-4.6,cy,q),2.6),L(.7,.8,q),maxyaw=70); face(son,mouth='flat',brow=-.03)
            GEST(b,-1,L(10,92,sm(t,TY-.3,TY+.15))-L(0,60,sm(t,TW+1.2,TW+1.8)),L(-10,-4,q))
            camset((cx,cy,L(2.68,2.95,q)),(L(-1.0,0,q),-4.6,L(2.72,2.35,q)),L(30,22,q),5.6,focus=(L(-1.0,0,q),-4.6,2.6))
    return dict(upd=upd)
for _k in ('TRUCK','MUMS','NEWKID','AGAIN','CTA'): SHOTS[_k]=(lambda k=_k:SH_MORN(k))
