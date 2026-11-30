# ================================================================ AJ FUTURE FEST — PART 1 "The Germany Conspiracy": 42 dialogue-timed shots
MOODS['ajday']=dict(sun=(42,-38),e=3.2,col=(1,.95,.86),top='#4F93E4',bot='#E2EEF8',sky=.95,mist='#E4E2DA',cloud='#FFFFFF',cov=.5)
MOODS['ajin']=dict(sun=(48,-25),e=2.6,col=(1,.93,.82),top='#5C9BE2',bot='#E3ECF2',sky=.75,mist='#E6DECE',cloud='#FFFFFF',cov=.5)
MOODS['ajdusk']=dict(sun=(78,-60),e=1.5,col=(1,.66,.46),top='#3A4C86',bot='#F0A878',sky=.7,mist='#8A7484',cloud='#A07A94',cov=.45,cstr=.8)
# ---------------------------------------------------------------- cast (from the client's brief)
BEIGE='#D9C9A3'; WHITE='#F2F2EE'; KHAKI='#CDB892'; ORANGE_S='#F07A1E'; BLACK_S='#17171B'
def girl(**k):
    d=dict(skin='#E8BFA0',hair='#17120F',brow_c='#17120F',top=BEIGE,trim='#C4B28A',pants=WHITE,shoes='#22242B',sole='#3A3A40',accent='#22242B',lashes=True,buttons='#B8A47C',h=.86); d.update(k); return d
def boy(**k):
    d=dict(skin='#E2B592',hair='#17120F',brow_c='#17120F',top=WHITE,trim='#DCDCD6',pants=KHAKI,shoes='#22242B',sole='#3A3A40',accent='#22242B',buttons='#C9C9C2',h=.9); d.update(k); return d
ZAINA=girl(skin='#EBC3A4',hairstyle='braidfront',h=.88)
JASWANT=boy(skin='#E6B894',hairstyle='messy',sash=BLACK_S,h=.92)
NETIK=boy(skin='#8E5B3C',hair='#120E0C',brow_c='#120E0C',hairstyle='umbrella',sash=ORANGE_S,h=.9)
SIMRITHI=girl(skin='#EDC6A8',hairstyle='halfup',sash=ORANGE_S,h=.81,tie_c='#1B1B22')
DNK=dict(skin='#E0B08C',hair='#141110',brow_c='#141110',hairstyle='quiff',beard='#141110',mustache='#141110',top='#1E1E23',trim='#2C2C33',buttons='#4A4A52',pants='#6C6F78',shoes='#1A1A1E',sole='#2A2A2E',accent='#1A1A1E',watch=True,h=1.0)
ARYAN=dict(skin='#E6BB98',hair='#221A14',brow_c='#221A14',hairstyle='wavy',glasses=True,top='#F2A9C6',trim='#DE92B2',buttons='#F8E8EE',pants=WHITE,shoes='#3A2A1E',sole='#2A1E14',accent='#3A2A1E',h=.97)
PRIYANKA=girl(skin='#E9C0A0',hairstyle='longstraight',h=.85)
SINIHA=girl(skin='#EEC8AA',hairstyle='longbangs',h=.84)
_BH=['short','quiff','fringe','curly','short','quiff']; _GH=['ponytail','bob','bun','halfup','ponytail','bob']
_SK=['#E6B894','#D9A47E','#EBC3A4','#C98F62','#E0AA80','#EDC6A8','#B98560','#E8BFA0']
def student(i,female=None,**k):
    """background student in uniform (boys: white shirt + beige trousers; girls: beige shirt + white trousers)"""
    r=random.Random(500+i); f=(i%2==1) if female is None else female; sk=_SK[i%len(_SK)]
    base=girl(skin=sk,hairstyle=_GH[i%len(_GH)],tie_c=('#2E6FB8','#C8302A','#F2C14E')[i%3],h=r.uniform(.8,.86)) if f else boy(skin=sk,hairstyle=_BH[i%len(_BH)],h=r.uniform(.85,.92))
    if not f and r.random()<.25: base['glasses']=True
    base.update(k); return base
# ---------------------------------------------------------------- helpers
def hide(H): H['root'].scale=(0,0,0)
def talk(H,t,t0,t1,rest='flat',rate=7.5,shapes=('o','flat','O','flat')):
    if t0<=t<t1: face(H,mouth=shapes[int((t-t0)*rate)%len(shapes)])
    else: face(H,mouth=rest)
def LN(lid):
    """(t0,t1) of a dialogue line in film time"""
    l=[x for x in TL['lines'] if x['id']==lid][0]; return l['t0'],l['t1']
TL=json.load(open(ROOT+'/audio/timeline.json'))
def lt(lid,key):
    """line start/end in seconds into shot `key`"""
    a,b=LN(lid); return a-TK(key),b-TK(key)
def phone_obj(parent=None,loc=(0,0,0),rot=(0,0,0),lit=True,ring=False):
    """a phone with the call screen: 'Calling...' / 'Germany' (keep-tagged text)"""
    e=empty(loc,parent,rot=rot); obox((0,0,0),(.045,.006,.09),M('#15161A',.3,spec=.7),.008,e)
    obox((0,-.0065,0),(.041,.0015,.084),M('#1F3D7A',.3,emit=1.4 if lit else 0),0,e)
    t1=text('Calling...',(0,-.0085,.045),(0,-1,0),.011,M('#FFFFFF',.4,emit=3.0),.0006,e)
    t2=text('Germany',(0,-.0085,.022),(0,-1,0),.017,M('#FFFFFF',.4,emit=3.0),.0006,e)
    oico((0,-.008,-.004),.013,M('#F4F1EA',.5,emit=1.0),e,sc=(1,.15,1),sub=2)
    obox((-.018,-.0085,-.06),(.011,.001,.011),M('#E03A30',.4,emit=2.0),.004,e); obox((.018,-.0085,-.06),(.011,.001,.011),M('#2EB84A',.4,emit=2.0),.004,e)
    return e
def hold_phone(H,s=-1,up=78,inw=24,parent_only=False):
    """a phone held up in front of the chest in hand s, screen facing away from the holder (so others/camera can read it)"""
    u=H['u']; GEST(H,s,up,-inw); e=empty((s*.5*u,-.05*u,-2.02*u),H['arm'][s]); return e
def stand_at(H,t,x,y,rz,z=0.0): reset(H); put_at(H,t,x,y,rz,z=z)
def wave(H,t,s=1,k=1.0,ph=0.0): GEST(H,s,L(8,150,k),20+16*math.sin(t*10+ph)*k)
def scratch(H,t,s=-1,k=1.0):
    """hand up to the side of the head, scratching"""
    GEST(H,s,L(8,158,k),L(6,-28,k)+4*math.sin(t*16)*k)
def hands_head(H,k):
    for s in (1,-1): GEST(H,s,L(8,165,k),L(5,-24,k))
def thumbs(H,s,k): GEST(H,s,L(8,85,k),L(4,-12,k))
def cut(t,marks):
    """index of the sub-shot that time t falls in (marks = start times of cuts 2..n)"""
    i=0
    for m_ in marks:
        if t>=m_: i+=1
    return i
def wait_q(t,a,b): return sm(t,a,b)
# ================================================================ THE OFFICE (a visa department in disguise)
def office_scene(applicant=False,s3=False,globe=False,mood='ajin',expo=-.25,view_=''):
    O=office(); S,w,rp,bg=set_day(mood,expo=expo)
    for (x,y) in ((-4.5,3.5),(3.5,3.5),(-4.5,8.5),(4.5,8.5),(0,6.0)): area((x,y,4.9),300,(3.0,3.0),(1,.96,.9),shadow=False)
    area((0,12.6,4.9),420,(10.0,2.4),(1,.95,.88),shadow=True)
    area((0,4.0,2.8),180,(10.0,4.0),(1,.97,.94),rot=(R(-80),0,0),shadow=False)          # soft front fill on the faces
    d=person((0,11.55,0),0,DNK,'smile',name='dnk')
    Q=[]
    for i,(x,y,rz) in enumerate(QUEUE): Q.append(person((x,y,0),rz,student(i+3,watch=(i==13)),'flat',name='q%d'%i))
    CH={}
    for i,(x,y) in enumerate(((-3.4,12.75),(-6.6,14.1),(-5.0,12.75))): CH['a%d'%i]=person((x,y,0),0,student(40+i),'grin',name='app%d'%i)
    for i,(x,y) in enumerate(((5.0,12.75),(3.4,14.1),(6.6,12.75),(5.0,14.1))): CH['d%d'%i]=person((x,y,0),0,student(50+i,female=(i==0)),'frown',name='den%d'%i)
    ap=person((-.9,9.3,0),180,student(16,watch=True),'flat',name='applicant'); ap0=person((-.9,9.3,0),180,student(31,female=False,hairstyle='quiff'),'flat',name='served')
    paper,mark=application(False,loc=(-.55,10.95,1.367))
    G=None
    if globe:
        G=empty((1.85,10.75,1.36)); ocyl((0,0,.02),.12,.04,M('#C9A24A',.3,metal=.9),G,rot=(0,0,0),seg=16); ocyl((0,0,.16),.015,.28,M('#C9A24A',.3,metal=.9),G,rot=(0,0,0),seg=8)
        gb=empty((0,0,.5),G,rot=(0,R(-23),0)); oico((0,0,0),.24,M('#2F7FC8',.35,spec=.6),gb,sub=4)
        r_=random.Random(7)
        for k in range(26):
            a=r_.uniform(0,2*pi); b=r_.uniform(-1.0,1.1); p_=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)))*.236
            oico(tuple(p_),r_.uniform(.04,.08),M(('#4FA84A','#6DB84E','#C9B46A')[k%3],.7),gb,sc=(1,1,.45),sub=2,rot=tuple(p_.to_track_quat('Z','Y').to_euler()))
        pin=oico((.0,-.235,.13),.025,M('#E0302A',.4,emit=1.5),gb,sub=2); ocyl((0,-.2,.115),.004,.06,STEELG,gb,rot=(R(70),0,0),seg=6)
        G['gb']=gb.name
        obox((0,0,.5),(.012,.26,.012),M('#C9A24A',.3,metal=.9),.004,G,rot=(R(90),R(-23),0))
    def base(t,serve=None):
        if serve is None: serve=view_ in ('QUEUE','EYES','SIGNS','S1','S2','S3','GERMANY')
        reset(d); seat(d,t,0,11.55,0,sh=.67)
        for i,H in enumerate(Q):
            x,y,rz=QUEUE[i]; stand_at(H,t,x,y,rz); face(H,mouth='flat',brow=-.02,brow_r=-6); GEST(H,1,6,6); GEST(H,-1,6,6)
            H['head'].rotation_euler[0]=R(8+4*math.sin(t*.5+i)); H['head'].rotation_euler[2]=R(10*math.sin(t*.3+i*1.7))
        for k_,H in CH.items():
            p_=H['root'].location; seat(H,t,p_.x,p_.y,0,sh=.535)
            if k_[0]=='a': face(H,mouth='grin',brow=.04); GEST(H,1,30+10*math.sin(t*3+p_.x),-6); GEST(H,-1,30+10*math.cos(t*3+p_.x),-6)
            else: face(H,mouth='frown',brow=-.04,brow_r=-14); H['head'].rotation_euler[0]=R(24); GEST(H,1,reach_up(H,.9,.535),-24); GEST(H,-1,reach_up(H,.9,.535),-24)
        stand_at(ap,t,-.9,9.3,180); stand_at(ap0,t,-.9,9.3,180); GEST(ap0,-1,30,-12); face(ap0,mouth='strain',brow=-.03,brow_r=-10); look_at(ap0,(0,11.55,2.0),.6)
        if serve: hide(ap)
        else: hide(Q[13]); hide(ap0)
    return dict(d=d,Q=Q,CH=CH,ap=ap,paper=paper,mark=mark,G=G,base=base,O=O)
def SH_OFFICE(view):
    E=office_scene(globe=(view=='GERMANY'),view_=view); d=E['d']; Q=E['Q']; ap=E['ap']; base=E['base']; st=E['O']['stamp']; paper=E['paper']; mark=E['mark']
    STAMP0=Vector((1.6,10.85,1.36))
    def grip(p):
        """DNK holds the stamp by its knob at his fingertips (the arm never passes through it)"""
        st.location=p; st.rotation_euler=(0,0,0); bpy.context.view_layer.update(); shp=d['arm'][-1].matrix_world.translation.copy()
        K=Vector(p)+Vector((0,0,.44)); arm_reach(d,-1,K,1.0)                 # the blocky hand closes round the knob
    def stamp_rest(): st.location=STAMP0; st.rotation_euler=(0,0,0)
    if view=='QUEUE':
        def upd(t):
            base(t); stamp_rest(); look_at(d,(-3.0,6.0,1.8),.6); face(d,mouth='smile')
            q=ease(cl(t/dur('QUEUE'))); camset((L(-6.2,-.4,q),L(.8,8.4,q),L(4.6,4.5,q)),(L(-4.0,0,q),L(4.2,11.3,q),L(.3,1.2,q)),30,8.0)
    elif view=='EYES':
        def upd(t):
            base(t); stamp_rest(); face(d,mouth='smile',brow=.02); blink(d,t,force=0)
            ph=sm(t,.15,.55)-2*sm(t,.7,1.1)+sm(t,1.2,1.42); d['head'].rotation_euler[2]=R(14)*ph; d['head'].rotation_euler[0]=R(-3)
            cf(d,d=1.7,lat=0,dz=.26,lens=L(46,54,cl(t/1.45)),fs=2.8,tgt_dz=.26)
    elif view=='SIGNS':
        def upd(t):
            base(t); stamp_rest(); look_at(d,(0,4,1.8),.4)
            c_=cut(t,(1.2,)); sx=-1 if c_==0 else 1; q=ease(cl((t-(0 if c_==0 else 1.2))/1.3))
            camset((sx*L(3.0,3.5,q),L(8.4,8.9,q),2.9),(sx*4.6,15,3.0),24,8.0)
    elif view=='S1':
        s1=Q[13]; T0,T1=lt('S1','S1')
        def upd(t):
            base(t); stamp_rest(); h=s1; k=sm(t,.0,.35)*(1-sm(t,T0+.45,T0+.85))
            GEST(h,1,L(6,96,k),L(6,-38,k)); h['arm'][1].rotation_euler[1]=R(-35)*k
            look_at(h,hand_pos(h,1),k*.9,maxpitch=45) if t<T0+.45 else look_at(h,(-2.0,8.95,1.85),.9)
            talk(h,t,T0,T1,rest='frown'); face(h,brow=-.04,brow_r=-12)
            camset((-2.0,8.95,1.85),(-2.33,7.6,1.82),36,3.2,focus=(-2.35,7.6,1.85))
    elif view=='S2':
        s2=Q[7]; T0,T1=lt('S2','S2')
        def upd(t):
            base(t); stamp_rest(); hide(Q[8]); h=s2; gsit(h,t,-4.45,3.6,0); blink(h,t,force=0)
            lift=sm(t,T0-.45,T0+.1); face(h,eyes=L(.45,.6,lift),brow=-.05,brow_r=-16); talk(h,t,T0,T1,rest='frown',rate=5.5)
            h['head'].rotation_euler[0]=R(L(28,6,lift)+3*math.sin(t*1.3)); h['head'].rotation_euler[1]=R(L(-14,-6,lift))
            GEST(h,1,40,-10); GEST(h,-1,40,-10); h['root'].rotation_euler[0]=R(L(14,6,lift))
            camset((-4.3,2.05,1.95),(-4.45,3.6,1.05),32,3.0,focus=(-4.45,3.6,1.2))
    elif view=='S3':
        s3=E['CH']['d0']; T0,T1=lt('S3','S3'); CUT=2.35
        def upd(t):
            base(t); stamp_rest(); h=s3; seat(h,t,5.0,12.75,0,sh=.535); talk(h,t,T0,T1,rest='frown',rate=6.5)
            face(h,brow=-.05,brow_r=-18); look_at(h,(5.0,10.0,1.6),.8); GEST(h,1,reach_up(h,.95,.535),-26); GEST(h,-1,reach_up(h,.95,.535),-26)
            if t<CUT: camset((4.85,11.05,2.1),(5.0,12.75,1.45),40,3.0,focus=(5.0,12.75,1.6))
            else:
                q=ease(cl((t-CUT)/(dur('S3')-CUT))); camset((L(4.6,4.7,q),L(7.6,8.2,q),1.25),(4.65,14.0,2.45),19,9.0)
    elif view=='APPROACH':
        def upd(t):
            base(t); stamp_rest(); q=sm(t,0,.9)
            reset(ap); walk_path(ap,[(-2.35,7.6),(-1.6,8.6),(-.9,9.3)],t,-.25,.95); ap['z0']=0
            if t>.95: stand_at(ap,t,-.9,9.3,180)
            GEST(ap,-1,L(20,40,q),-14); face(ap,mouth='strain',brow=-.04,brow_r=-10)
            look_at(d,(-.9,9.3,2.0),.8); face(d,mouth='smile')
            camset((-.75,12.75,2.35),(-1.25,9.0,1.75),34,3.5,focus=(-1.2,8.9,1.8))
    elif view=='STAMPEYE':
        def upd(t):
            base(t); stamp_rest(); face(d,mouth='flat',brow=L(0,-.03,sm(t,0,.4)),brow_r=L(0,16,sm(t,0,.35)),eyes=L(1,.72,sm(t,0,.35))); blink(d,t,force=0)
            look_at(d,(-.55,10.95,1.37),.7)
            hp=headpos(d); camset((hp.x+.03,hp.y-1.45,hp.z+.32),(hp.x,hp.y,hp.z+.3),L(40,46,t/.5),2.2,focus=(hp.x,hp.y-.25,hp.z+.29))
    elif view=='STAMPHAND':
        def upd(t):
            base(t); q=ease(cl(t/1.2)); p=Vector((-.6,L(11.0,10.98,q),L(1.62,1.52,q))); grip(p); look_at(d,(-.55,10.95,1.37),.8); face(d,mouth='smirk',brow=-.02,brow_r=12)
            camset((-1.85,11.25,2.0),(-.55,10.95,1.85),32,2.8,focus=(-.6,11.0,1.85))
    elif view=='BAM':
        T0,T1=lt('D2','BAM'); CUT=.42
        def upd(t):
            base(t); hit=t>=.06; z=L(1.52,1.368,sm(t,0,.06)) if not hit else 1.368+L(0,.15,sm(t,.22,.5))
            p=Vector((L(-.6,-.55,sm(t,0,.06)),L(10.98,10.95,sm(t,0,.06)) if not hit else 10.95,z)); grip(p)
            mark.scale=(1,1,1) if hit else (0,0,0)
            look_at(d,(-.55,10.95,1.37),.8) if t<CUT else look_at(d,(0,8.6,1.9),.9)
            face(d,mouth='grin' if t>CUT else 'flat',brow=.03 if t>CUT else -.02,brow_r=0 if t>CUT else 12); talk(d,t,T0,T1,rest='smile')
            if t>CUT+.05: thumbs(d,1,sm(t,CUT,CUT+.3))
            SHAKE[0]=.03*max(0,1-(t-.06)/.25) if hit else 0
            if t<CUT: camset((-.3,9.7,2.3),(-.55,10.95,1.37),40,2.6,focus=(-.55,10.95,1.4))
            else:
                SHAKE[0]=0; cf(d,d=2.1,lat=-.35,dz=.42,lens=40,fs=3.5,tgt_dz=.15)
    elif view=='ONESTAMP':
        def upd(t):
            base(t); mark.scale=(1,1,1)
            q=ease(cl(t/dur('ONESTAMP'))); camset((-.53,L(10.66,10.72,q),L(2.3,2.15,q)),(-.53,10.84,1.37),40,4.0)
            grip(Vector((-.15,10.95,1.36)))
    elif view=='CELEB':
        s=1.0
        def upd(t):
            base(t); mark.scale=(1,1,1); stamp_rest(); look_at(d,(-.9,9.0,2.2),.8); face(d,mouth='grin'); thumbs(d,1,1.0)
            reset(ap); stand_at(ap,t,L(-.9,-.4,sm(t,0,.7)),9.3,L(180,-10,sm(t,0,.7)))
            jmp=math.sin(pi*cl((t-.7)/1.6)); ap['root'].location[2]=.008+.3*jmp
            for s_ in (1,-1): GEST(ap,s_,L(10,170,sm(t,.5,1.1)),L(5,24,sm(t,.5,1.1)))
            face(ap,mouth='shout' if .6<t<2.6 else 'grin',brow=.05,eyes=1.15)
            for k_,H in E['CH'].items():
                if k_[0]=='d': H['head'].rotation_euler[0]=R(30+6*math.sin(t*2))
            camset((L(-.95,-.85,cl(t/3.6)),6.0,1.3),(1.44,13.65,2.2),20,5.0,focus=(-.4,9.4,1.8))
    elif view=='GERMANY':
        G=E['G']; gb=bpy.data.objects[G['gb']]
        def upd(t):
            base(t); stamp_rest(); face(d,mouth='smirk',brow=.03); look_at(d,(1.85,10.75,1.9),.7)
            spin=L(0,1,1-(1-cl(t/.85))**3); gb.rotation_euler=(0,R(-23),R(-140)+R(720)*(1-spin)+R(0)); 
            camset((1.85+.12,L(9.95,10.12,cl(t/1.15)),1.98),(1.85,10.75,1.86),45,2.2,focus=(1.85,10.51,1.95))
    return dict(upd=upd)
for _k in ('QUEUE','EYES','SIGNS','S1','S2','S3','APPROACH','STAMPEYE','STAMPHAND','BAM','ONESTAMP','CELEB','GERMANY'): SHOTS[_k]=(lambda k=_k:SH_OFFICE(k))
# ================================================================ THE CORRIDOR (the friends, the phone call, the suspect)
FR=dict(J=(20.45,-1.6),Z=(21.8,-.82),N=(21.8,.82),S=(20.45,1.6))
FRAMES_CAM=(19.4,0.0)
def corridor_scene(mood='ajin',expo=-.15,dim=False,door=0.0,queue=True,walkers=True):
    O=corridor(office_open=door); S,w,rp,bg=set_day(mood,expo=expo)
    for x in range(4,44,8): area((x,0,3.9),(50 if dim else 150),(5.0,3.6),(1,.96,.9),shadow=False)
    if dim:
        for o in bpy.data.objects:
            if o.type=='MESH' and o.active_material and o.active_material.name.startswith('#FFFFFF') and o.location.z>3.5: pass
    P={}
    P['Z']=person((0,0,0),-90,ZAINA,'smile','zaina'); P['J']=person((0,0,0),-90,JASWANT,'smile','jaswant'); P['N']=person((0,0,0),-90,NETIK,'smile','netik'); P['S']=person((0,0,0),-90,SIMRITHI,'smile','simrithi')
    QS=[]
    if queue:
        for i,x in enumerate((28.4,27.0,25.6,24.2)): QS.append(person((x,1.6,0),90,student(70+i,female=(i==3)),'flat',name='cq%d'%i))
    BG=[]
    for i,(x,y,rz) in enumerate(((8.0,1.6,180),(9.3,-1.55,0),(10.6,1.6,200),(13.9,-1.55,-20),(13.2,1.6,160),(15.5,-1.55,10),(16.6,1.6,175))):
        BG.append(person((x,y,0),rz,student(90+i),'smile',name='bg%d'%i))
    d=person((0,0,0),90,DNK,'smile','dnk')
    ph=phone_obj(); ph.scale=(0,0,0)
    return dict(P=P,QS=QS,BG=BG,d=d,ph=ph,O=O)
def friends(E,t,face_to=None,amt=.8):
    """the four friends standing together; each looks toward face_to (or the group centre)"""
    P=E['P']; c=(20.4,.25,1.6)
    for k,(x,y) in FR.items():
        H=P[k]; tg=face_to or (FRAMES_CAM[0],FRAMES_CAM[1]); rz=math.degrees(math.atan2(tg[0]-x,-(tg[1]-y)))
        if face_to is None and k in 'ZN': rz=-90
        stand_at(H,t,x,y,rz); GEST(H,1,7,6); GEST(H,-1,7,6); face(H,mouth='smile')
def queue_idle(E,t):
    for i,H in enumerate(E['QS']):
        stand_at(H,t,(28.4,27.0,25.6,24.2)[i],1.6,90); GEST(H,1,6,6); GEST(H,-1,6,6); face(H,mouth='flat',brow=-.03,brow_r=-8)
        H['head'].rotation_euler[0]=R(6); H['head'].rotation_euler[2]=R(12*math.sin(t*.4+i*2))
def bg_idle(E,t,hide_all=False):
    for i,H in enumerate(E['BG']):
        x,y=H['x'],H['y']; stand_at(H,t,x,y,H['rz']); GEST(H,1,6,6); GEST(H,-1,6,6)
        if hide_all: hide(H)
def zphone(E,t,k=1.0,lift=0.0):
    """Zaina holds the phone flat on her palm (speaker on), screen up, top pointing away from her"""
    Z=E['P']['Z']; ph=E['ph']; u=Z['u']; up=L(8,L(62,78,lift),k); GEST(Z,-1,up,L(6,-30,k)); bpy.context.view_layer.update()
    hp=hand_pos(Z,-1); a=Z['root'].rotation_euler[2]; f=Vector((math.sin(a),-math.cos(a),0))
    ph.location=hp+f*.21+Vector((0,0,.03)); ph.rotation_euler=(R(-90),0,math.atan2(f.x,-f.y)); s_=1.0 if k>.5 else 0.0; ph.scale=(s_,s_,s_)      # top toward Zaina: the group reads it
def SH_CORR(view):
    dim=view in ('SHADOW',); E=corridor_scene(mood='ajdusk' if dim else 'ajin',expo=-1.2 if dim else -.15,dim=dim,door=1.0 if view in ('DNKWALK',) else 0.0)
    P=E['P']; Z,J,N,S_=P['Z'],P['J'],P['N'],P['S']; d=E['d']; ph=E['ph']
    def off_friends():
        for H in P.values(): hide(H)
    if view=='CORRIDOR':
        T=dur('CORRIDOR'); tag=nametag('DNK',col='#1E1E23',size=.24)
        def upd(t):
            reset(d); q=walk_path(d,[(5.6,.05),(14.0,.05)],t,0,T,z=0,step=.62,arm=18); face(d,mouth='grin' if (t%2.2)<1.3 else 'smile',brow=.03)
            x=d['root'].location.x
            for i,H in enumerate(E['BG']):
                hx,hy=H['x'],H['y']; stand_at(H,t,hx,hy,math.degrees(math.atan2(x-hx,-(0-hy)))); k=sm(-abs(x-hx),-2.6,-1.2)
                wave(H,t,1 if hy>0 else -1,k,ph=i); face(H,mouth='grin' if k>.3 else 'smile'); look_at(H,(x,0,2.0),.8)
            near=[H for H in E['BG'] if abs(H['x']-x)<2.2]
            if near: look_at(d,(near[0]['x'],near[0]['y'],1.8),.7,maxyaw=55)
            GEST(d,1 if (near and near[0]['y']>0) else -1,L(6,70,sm(-abs(near[0]['x']-x),-2.2,-1.0)) if near else 6,10) if near else None
            off_friends(); queue_idle(E,t)
            hp=headpos(d); bpy.context.view_layer.update(); tag_face(tag,(hp.x,hp.y,hp.z+.95),1.0,yaw_to=(x+3,-.3))
            camset((x+4.4,-.45,.55),(x,.05,1.75),26,4.5,focus=(x,0,1.7))
    elif view=='YAYA1':
        T0,T1=lt('D1','YAYA1')
        def upd(t):
            reset(d); stand_at(d,t,14.3,.05,L(90,58,sm(t,0,.3))); talk(d,t,T0,T1,rest='grin'); face(d,brow=.04,eyes=1.05)
            thumbs(d,1,sm(t,.0,.25)); thumbs(d,-1,sm(t,.05,.3)); d['head'].rotation_euler[0]=R(8*math.sin(max(0,t-T0)*13)*(T0<t<T1))
            look_at(d,(17.0,-1.2,1.6),.6)
            bg_idle(E,t); off_friends(); queue_idle(E,t)
            camset((16.55,-1.15,1.15),(14.3,.05,2.0),34,3.2,focus=(14.3,.05,2.05))
    elif view in ('OUTSIDE','GROUPLOOK'):
        sp=E['QS'][3]; sg=E['QS'][3]
        TO=lt('S1b','OUTSIDE') if view=='OUTSIDE' else lt('S3b','GROUPLOOK')
        tags=[nametag(n,col=c,size=.17) for n,c in (('ZAINA','#2E6FB8'),('JASWANT','#2A2A30'),('NETIK','#E06A1A'),('SIMRITHI','#E06A1A'))] if view=='GROUPLOOK' else []
        def upd(t):
            bg_idle(E,t,hide_all=True); queue_idle(E,t); reset(d); hide(d); friends(E,t,face_to=(25.0,1.2))
            h=E['QS'][0] if view=='OUTSIDE' else E['QS'][3]; hx=28.4 if view=='OUTSIDE' else 24.2; stand_at(h,t,hx,1.6,L(90,-120,sm(t,0,.4))); talk(h,t,TO[0],TO[1],rest='flat')
            if view=='OUTSIDE':
                face(h,brow=-.04,brow_r=-14); GEST(h,1,L(6,70,sm(t,TO[0],TO[0]+.3)),20)
                for H in P.values(): look_at(H,(28.4,1.6,2.0),.8); face(H,mouth='o' if t>TO[1]-.3 else 'smile')
                q=ease(cl(t/dur(view))); camset((L(24.0,24.5,q),-1.7,1.8),(29.0,1.7,2.15),L(26,28,q),5.0,focus=(28.4,1.6,2.0))
            else:
                face(h,brow=.04,brow_r=4); GEST(h,-1,L(6,80,sm(t,TO[0]+.2,TO[0]+.6)),-10)
                for i_,(k,H) in enumerate(P.items()):
                    q_=sm(t,.2+.15*i_,.6+.15*i_); others=[P[o] for o in 'ZJSN' if o!=k]; tg=others[int(t*1.3+i_)%3]['root'].location
                    look_at(H,(tg.x,tg.y,1.9) if t<TO[0]+.3 else (24.2,1.6,2.0),.8); face(H,mouth='smile' if t<TO[0] else 'o',brow=.02)
                bpy.context.view_layer.update()
                for tg_,k in zip(tags,'ZJNS'):
                    hp=headpos(P[k]); tag_face(tg_,(hp.x,hp.y,hp.z+{'Z':.75,'J':1.05,'N':.86,'S':1.08}[k]),sm(t,.15,.45),yaw_to=(29.4,-1.8))
                q=ease(cl(t/dur(view))); camset((L(29.6,29.2,q),-1.8,2.15),(21.2,0,1.95),L(24,25,q),5.0,focus=(21.2,0,1.9))
    elif view in ('JASCONF','GATHER','JCONF','RING','HELLO','YES','RECEIVED','NOONE','F1','F2','F3','F4','WHAT','WHERE','ZAINAZ'):
        def group(t,k_ph=1.0,lean=0.0,shock_=0.0):
            bg_idle(E,t,hide_all=True); queue_idle(E,t); reset(d); hide(d); friends(E,t)
            zx,zy=FR['Z']; pc=Vector((zx-.55,zy+.2,1.45))
            for k,H in P.items():
                if k!='Z':
                    x,y=FR[k]; rz=math.degrees(math.atan2(pc.x-x,-(pc.y-y))); H['root'].rotation_euler[2]=R(rz); look_at(H,pc,.85,maxpitch=40)
                    H['root'].rotation_euler[0]=R(6*lean)
            Z['root'].rotation_euler[2]=R(math.degrees(math.atan2(pc.x-zx,-(pc.y-zy)))); zphone(E,t,k_ph); look_at(Z,ph.location,.85,maxpitch=45)
            if shock_:
                for H in P.values(): face(H,mouth='O',eyes=L(1,1.3,shock_),brow=L(0,.06,shock_),brow_r=L(0,-14,shock_)); blink(H,t,force=0)
        if view=='JASCONF':
            TS=54.439-TK('JASCONF')
            def upd(t):
                group(t,k_ph=0); ph.scale=(0,0,0)
                for H in P.values(): face(H,mouth='flat',brow=-.02,brow_r=-8)
                look_at(J,(17.0,-1.4,2.2),L(.3,.8,sm(t,TS-.15,TS+.05)))
                scratch(J,t,-1,sm(t,.2,.6)*(1-sm(t,TS-.1,TS)))
                if t>TS: hands_head(J,sm(t,TS,TS+.18))
                face(J,mouth='O' if t>TS else 'flat',brow=-.03 if t<TS else .06,brow_r=-14,eyes=1.0 if t<TS else 1.35)
                q=ease(cl(t/dur('JASCONF'))); cf(J,d=L(2.2,1.6,q),lat=.25,dz=-.15,lens=32,fs=3.0,tgt_dz=.15)
        elif view=='GATHER':
            T0,T1=lt('Z1','GATHER')
            def upd(t):
                group(t,k_ph=sm(t,.1,.5)); talk(Z,t,T0,T1,rest='smile'); face(Z,brow=.03)
                q=ease(cl(t/dur('GATHER'))); camset((L(16.0,16.4,q),-.05,2.25),(21.0,0,1.55),18,4.5,focus=(21.4,-.4,1.75))
        elif view=='JCONF':
            T0,T1=lt('J1','JCONF')
            def upd(t):
                group(t); J['root'].rotation_euler[2]=R(-80); look_at(J,(17.2,-1.6,1.9),.7); talk(J,t,T0,T1,rest='smirk'); face(J,brow=.05,brow_r=6)
                for s_ in (1,-1): GEST(J,s_,L(7,4,sm(t,.2,.6)),L(6,18,sm(t,.2,.6)))
                J['root'].rotation_euler[0]=R(-5*sm(t,.2,.6)); J['head'].rotation_euler[0]+=R(-8*sm(t,.2,.6))
                q=ease(cl(t/dur('JCONF'))); cf(J,d=L(2.6,1.4,q),lat=L(.25,.1,q),dz=L(-.5,-.1,q),lens=L(26,34,q),fs=3.0,tgt_dz=.15)
        elif view=='RING':
            def upd(t):
                group(t,lean=.6); vib=.006*math.sin(t*90)*(int(t*2.2)%2==0); ph.location.x+=vib; ph.rotation_euler[2]+=R(4)*math.sin(t*70)*(int(t*2.2)%2==0)
                for H in P.values(): face(H,mouth='smile',brow=.03)
                bpy.context.view_layer.update(); p=ph.location.copy(); a=Z['root'].rotation_euler[2]; f=Vector((math.sin(a),-math.cos(a),0)); sd=Vector((-f.y,f.x,0))
                camset(tuple(p+f*.34+sd*.04+Vector((0,0,.42))),tuple(p-f*.02),L(30,36,cl(t/1.6)),2.6,focus=tuple(p))
        elif view=='HELLO':
            T0,T1=lt('Z2','HELLO')
            def upd(t):
                group(t,lean=.4); talk(Z,t,T0,T1,rest='smile'); face(Z,brow=.04,eyes=1.05); look_at(Z,ph.location,.6)
                cf(Z,d=1.55,lat=.45,dz=.05,lens=36,fs=2.8,tgt_dz=.15)
        elif view=='YES':
            def upd(t):
                group(t,lean=.6)
                for H in P.values(): face(H,mouth='o',brow=.05,eyes=1.1)
                bpy.context.view_layer.update(); p=ph.location.copy(); a=Z['root'].rotation_euler[2]; f=Vector((math.sin(a),-math.cos(a),0)); sd=Vector((-f.y,f.x,0))
                camset(tuple(p+f*.3-sd*.03+Vector((0,0,.36))),tuple(p),L(40,46,cl(t)),2.4,focus=tuple(p))
        elif view=='RECEIVED':
            T0,T1=lt('Z3','RECEIVED')
            def upd(t):
                group(t,lean=.6); talk(Z,t,T0,T1,rest='flat'); face(Z,brow=-.01,brow_r=-4); look_at(Z,ph.location,.7)
                for k in 'JNS': face(P[k],mouth='flat',brow=.02)
                q=ease(cl(t/dur('RECEIVED'))); cf(Z,d=L(2.3,1.9,q),lat=-.35,dz=-.05,lens=30,fs=3.2,tgt_dz=-.12)
        elif view=='NOONE':
            def upd(t):
                k=sm(t,1.9,2.6); group(t,lean=.6*(1-k),shock_=k)
                for H in P.values():
                    if k<.05: face(H,mouth='flat',brow=-.01,brow_r=-6)
                q=ease(cl(t/dur('NOONE'))); camset((L(16.0,16.6,q),0,L(2.2,2.1,q)),(21.0,0,1.65),18,4.0,focus=(21.3,0,1.85))
        elif view in ('F1','F2','F3','F4'):
            who={'F1':'Z','F2':'J','F3':'N','F4':'S'}[view]
            def upd(t):
                group(0.0,lean=0,shock_=1.0); H=P[who]                              # a true freeze: everyone holds one pose
                cf(H,d=L(1.9,1.45,sm(t,0,.12)),lat=.06,dz=.22,lens=40,fs=2.2,tgt_dz=.22)
        elif view=='WHAT':
            T0,T1=lt('J2','WHAT')
            def upd(t):
                group(t,shock_=1.0); hands_head(J,sm(t,.0,.35)); look_at(J,(18.0,-1.4,2.0),.6)
                talk(J,t,T0,T1,rest='O',shapes=('O','shout','O','shout'),rate=6)
                face(J,eyes=1.35,brow=.06,brow_r=-18); J['root'].location[2]=.008+.18*math.sin(pi*cl((t-.55)/.45))
                cf(J,d=1.6,lat=.3,dz=-.2,lens=L(30,38,sm(t,0,.3)),fs=3.0,tgt_dz=.15)
        elif view=='WHERE':
            T0,T1=lt('NT','WHERE')
            def upd(t):
                group(t,shock_=.5); look_at(N,(18.0,.4,2.0),.7)
                for s_ in (1,-1): GEST(N,s_,L(7,55,sm(t,.1,.45)),L(6,52,sm(t,.1,.45)))
                talk(N,t,T0,T1,rest='frown'); face(N,brow=-.04,brow_r=-20,eyes=1.1)
                cf(N,d=1.75,lat=-.25,dz=-.15,lens=34,fs=3.0,tgt_dz=.15)
        elif view=='ZAINAZ':
            def upd(t):
                group(t); k=sm(t,1.2,2.4); face(Z,mouth=('o' if t<1.2 else 'flat'),brow=L(.03,-.03,k),brow_r=L(-10,18,k),eyes=L(1.0,.78,k)); blink(Z,t,force=0)
                look_at(Z,(16.0,-.6,1.95),L(.4,.85,k)); ph.scale=(0,0,0); GEST(Z,-1,8,6)
                for H in (J,N,S_): face(H,mouth='flat',brow=-.02)
                q=ease(cl(t/dur('ZAINAZ'))); cf(Z,d=L(2.4,1.05,q),lat=L(.25,.05,q),dz=-.05,lens=L(30,40,q),fs=2.6,tgt_dz=.18)
    elif view=='DNKWALK':
        T0,T1=lt('D3','DNKWALK')
        def upd(t):
            bg_idle(E,t,hide_all=True); queue_idle(E,t); friends(E,t)
            reset(d); walk_path(d,[(30.0,3.9),(30.0,1.0),(28.8,.2),(26.4,.2)],t,-.25,1.55,z=0,step=.6,arm=16)
            if t>1.55: stand_at(d,t,26.4,.2,-90)
            x=d['root'].location.x
            for H in P.values(): look_at(H,(x,d['root'].location.y,2.1),.9,maxyaw=80); face(H,mouth='flat',brow=-.02,brow_r=8)
            talk(d,t,T0,T1,rest='grin'); face(d,brow=.04); look_at(d,(20.8,.3,1.9),.7,maxyaw=70); GEST(d,-1,L(6,150,sm(t,T0-.2,T0+.1))*(1-sm(t,T1,T1+.3)),22+14*math.sin(t*10))
            camset((19.3,-.55,2.05),(26.5,.8,2.0),26,6.0,focus=(26.6,.4,1.95))
    elif view=='SHADOW':
        sp=spot((25.2,-1.9,.45),(19.5,2.6,2.2),5200,size=55,blend=.25,col=(1,.82,.6),r=.08)
        def upd(t):
            bg_idle(E,t,hide_all=True); off_friends()
            for H in E['QS']: hide(H)
            reset(d); walk_path(d,[(23.6,.55),(20.6,.55)],t,-.4,1.8,z=0,step=.6,arm=16); face(d,mouth='smirk',brow=.02)
            x=d['root'].location.x; sp.location=(x+3.4,-1.95,.45); sp.rotation_euler=(Vector((x-2.5,2.6,2.0))-Vector(sp.location)).to_track_quat('-Z','Y').to_euler()
            camset((x-1.2,-2.15,1.3),(x-3.2,2.6,2.3),20,8.0)
    elif view=='WATCH':
        def upd(t):
            bg_idle(E,t,hide_all=True); queue_idle(E,t); reset(d); hide(d); friends(E,t)
            for H in P.values(): face(H,mouth='flat',brow=-.03,brow_r=16,eyes=.8); blink(H,t,force=0); look_at(H,(15.0,-.4,2.0),.6)
            q=ease(cl(t/dur('WATCH'))); camset((L(16.0,16.8,q),0,L(2.1,2.0,q)),(21.0,0,1.75),L(18,20,q),3.8,focus=(21.3,0,1.9))
    return dict(upd=upd)
for _k in ('CORRIDOR','YAYA1','OUTSIDE','GROUPLOOK','JASCONF','GATHER','JCONF','RING','HELLO','YES','RECEIVED','NOONE','F1','F2','F3','F4','WHAT','WHERE','ZAINAZ','DNKWALK','SHADOW','WATCH'): SHOTS[_k]=(lambda k=_k:SH_CORR(k))
# ================================================================ THE CAMPUS (opening aerial, the suitcase montage)
def SH_CAMPUS(view):
    campus(); S,w,rp,bg=set_day('ajday',expo=-.2,shadow=160)
    W=[]
    paths=[((-2.0,-12.5),(-2.0,7.4)),((1.8,7.2),(1.8,-12.0)),((-7.5,-5.5),(7.5,-5.5)),((6.5,3.0),(-6.5,3.0)),((-1.0,-2.0),(-1.0,7.0)),((.8,-10),(9.0,-10)),((-9.5,-9.0),(-3.0,-12.6)),((10.0,1.0),(10.0,-9.0))]
    for i,(a,b) in enumerate(paths): W.append((person((a[0],a[1],0),0,student(120+i),'smile',name='w%d'%i),a,b,.9+.25*(i%3)))
    if view=='AERIAL':
        def upd(t):
            for i,(H,a,b,v) in enumerate(W):
                reset(H); L_=(Vector(b)-Vector(a)).length; dd=(t*v+i*1.7)%L_; p_=Vector(a).lerp(Vector(b),dd/L_)
                H['root'].location=(p_.x,p_.y,.025) if (p_.y>-3.5 or abs(p_.x)>3.5) else (p_.x,p_.y+40,.025); H['z0']=.02; H['root'].rotation_euler[2]=math.atan2(b[0]-a[0],-(b[1]-a[1])); walk(H,dd,step=.55,arm=22); blink(H,t)
            q=ease(cl(t/dur('AERIAL'))); camset((L(9.0,0,q),L(-46,-5.2,q),L(30,4.2,q)),(L(0,0,q),L(6,7.6,q),L(2,4.6,q)),L(24,26,q),16)
    else:
        # three quick cuts: students rolling suitcases out of the gate / wheels close-up / one turns and waves
        L3=[person((0,0,0),0,student(140+i,female=(i!=1)),'grin',name='lug%d'%i) for i in range(3)]
        SC=[suitcase(c) for c in ('#2E6FB8','#C8302A','#F2C14E')]
        X0=(-1.6,.2,1.9)
        def pull(H,sc,t,x,y0,v,wave_=0.0,turn=0.0):
            reset(H); y=y0-v*t; H['root'].location=(x,y,.025); H['z0']=.02; H['root'].rotation_euler[2]=R(L(0,180,turn)); walk(H,v*t+H['seed'],step=.55,arm=20 if not wave_ else 0); blink(H,t)
            if turn>0: stand_at(H,t,x,y,L(0,170,turn),z=.02)
            GEST(H,-1,-24,14); bpy.context.view_layer.update(); hp=hand_pos(H,-1)
            place_case(sc,hp,24,math.degrees(H['root'].rotation_euler[2]) if turn<.5 else 0,floor=.02)
            if wave_: wave(H,t,1,wave_)
        def upd(t):
            c_=cut(t,(1.0,2.0))
            for i,(H,sc) in enumerate(zip(L3,SC)): pull(H,sc,t,X0[i],-12.2+(.0,-.9,.6)[i],1.05,wave_=(sm(t,2.2,2.5) if i==2 else 0),turn=(sm(t,2.0,2.4) if i==2 else 0))
            for H,a,b,v in W: hide(H)
            if c_==0: camset((2.2,-21.0,1.6),(0,-14.0,1.8),26,6.0)
            elif c_==1: camset((0,-17.6,.45),(0,-14.4,.55),24,4.0,focus=(0,-13.8,.4))
            else: camset((1.4,-11.2,1.75),(1.9,-14.3,1.7),30,4.0,focus=(1.9,-14.3,1.8))
    return dict(upd=upd)
for _k in ('AERIAL','LUGGAGE'): SHOTS[_k]=(lambda k=_k:SH_CAMPUS(k))
# ================================================================ THE CLASSROOM (the empty chair, the flashbacks, the German teacher)
DESKS=[(1.8+c*2.7,1.5+r*1.55) for r in range(3) for c in range(3)]
def SH_CLASS(view):
    C_=classroom(); ch=C_['chair']; S,w,rp,bg=set_day('ajin',expo=-.25)
    for (x,y) in ((2.5,2.5),(6.5,2.5),(2.5,5.5),(6.5,5.5)): area((x,y,3.5),170,(3.0,2.4),(1,.96,.9),shadow=False)
    area((4.5,.6,2.2),120,(8,3),(1,.97,.94),rot=(R(80),0,0),shadow=False)
    kids=[]
    for i,(dx,dy) in enumerate(DESKS):
        if i==7: kids.append(None); continue
        kids.append(person((dx,dy-.25,0),180,student(160+i),'smile',name='k%d'%i))
    ex={}
    if view in ('PRIYANKA','SINIHA'):
        who=PRIYANKA if view=='PRIYANKA' else SINIHA; ex['g']=person((0,0,0),0,who,'grin',name=view.lower()); ex['sc']=suitcase('#7A4FA8' if view=='PRIYANKA' else '#2E8B8B')
        ex['tag']=nametag(view,col='#7A4FA8' if view=='PRIYANKA' else '#2E8B8B',size=.18)
    if view=='ARYAN':
        ex['a']=person((6.3,7.15,0),0,ARYAN,'grin',name='aryan'); ex['tag']=nametag('ARYAN',col='#D9709A',size=.18)
        e=empty((5.15,6.5,.92)); ex['open']=e; obox((0,0,.07),(.36,.24,.07),M('#5A3420',.45),.02,e); obox((0,0,.135),(.33,.21,.012),M('#E8D9B8',.8,kind='fabric'),0,e)
        lid=empty((0,.24,.14),e,rot=(R(-105),0,0)); obox((0,-.24,.0),(.36,.24,.035),M('#5A3420',.45),.02,lid)
        for k in range(3): obox((-.15+k*.15,0,.16),(.06,.18,.025+k*.004),M(('#F2A9C6','#F4F1EA','#3E6FA8')[k],.8,kind='fabric'),.008,e)
        ex['shirt']=obox((0,0,0),(.13,.17,.022),M('#F4F1EA',.8,kind='fabric'),.008)
    def kids_idle(t,lookat=None):
        for i,H in enumerate(kids):
            if H is None: continue
            dx,dy=DESKS[i]; reset(H); seat(H,t,dx,dy-.25,180,sh=.57); GEST(H,1,6,4); GEST(H,-1,6,4)
            if lookat: look_at(H,lookat,.7,maxyaw=80)
            else: H['head'].rotation_euler[0]=R(-4+4*math.sin(t*.5+i))
    if view=='EMPTYCHAIR':
        sp=spot((4.5,4.1-1.2,3.5),(4.5,4.1,.4),700,size=26,blend=.4,col=(1,.95,.82),r=.15)
        def upd(t):
            kids_idle(t)
            q=ease(cl(t/dur('EMPTYCHAIR'))); camset((L(8.3,6.7,q),L(7.2,5.85,q),L(2.9,1.95,q)),(4.5,4.1,L(.9,.62,q)),L(22,28,q),4.0,focus=(4.5,4.1,.6))
    elif view in ('PRIYANKA','SINIHA'):
        g=ex['g']; sc=ex['sc']; tag=ex['tag']; gx,gy=(2.55,5.6) if view=='PRIYANKA' else (6.45,5.6)
        def upd(t):
            kids_idle(t,lookat=(gx,gy,1.9)); stand_at(g,t,gx,gy,L(10,-5,sm(t,0,.5))); wave(g,t,1,sm(t,.1,.4)); face(g,mouth='grin',brow=.04)
            GEST(g,-1,10,14); bpy.context.view_layer.update(); hp=hand_pos(g,-1); place_case(sc,hp,0,90)
            cx=3.15 if view=='PRIYANKA' else 5.85; hp2=headpos(g); tag_face(tag,(hp2.x,hp2.y,hp2.z+.72),sm(t,.05,.35),yaw_to=(cx,.6))
            camset((cx,.6,2.6),((3.6 if view=='PRIYANKA' else 5.1),6.0,1.95),28,5.0,focus=(gx,gy,1.8))
    elif view=='ARYAN':
        a=ex['a']; tag=ex['tag']; sh_=ex['shirt']
        def upd(t):
            kids_idle(t,lookat=(6.3,7.1,2.0)); stand_at(a,t,6.3,7.15,-35); face(a,mouth='grin',brow=.05); look_at(a,(5.15,6.5,1.0),L(.4,.7,sm(t,0,1)))
            ph_=(t%1.9)/1.9; GEST(a,-1,8,6); arm_reach(a,1,Vector((L(5.45,5.25,ph_),6.55,L(1.42,1.22,ease(ph_)))),1.0)
            bpy.context.view_layer.update(); hp=hand_pos(a,1); sh_.location=(hp.x,hp.y,hp.z-.13)
            hp2=headpos(a); tag_face(tag,(hp2.x,hp2.y,hp2.z+.72),sm(t,.1,.4),yaw_to=(4.9,1.6))
            q=ease(cl(t/dur('ARYAN'))); camset((L(5.0,5.2,q),L(1.4,2.0,q),L(2.55,2.45,q)),(5.55,7.4,L(2.0,1.95,q)),L(24,26,q),5.0,focus=(5.8,7.0,1.9))
    return dict(upd=upd)
for _k in ('EMPTYCHAIR','PRIYANKA','SINIHA','ARYAN'): SHOTS[_k]=(lambda k=_k:SH_CLASS(k))
def SH_TBC():
    S,w,rp,bg=set_day('ajin'); S.data.energy=0                                  # covered by black in the edit
    def upd(t): camset((0,0,1),(0,1,1),30,16)
    return dict(upd=upd)
SHOTS['TBC']=SH_TBC
