# Worlds for "Who Will Ride the Bike?" (Lahore winter, project lw). All new sets:
#   lane_lw()   an old Lahori mohalla lane in dawn fog: attached red-brick houses, jharokas, wires, chai khokha, mosque minaret fading in the fog
#   room_lw()   Waleed's room: wooden bed buried under a razai, foggy window, wall clock at 6, almirah
#   house_lw()  Waleed's house: open courtyard (vehra) with arched verandah, kitchen, bathroom + geyser, wash basin, the CD-70, breakfast table
#   road_lw()   GT Road in thick fog: fields, trees, km stones, the decorated truck, the donkey cart
#   guj_lw()    Gujranwala in sunshine: WELCOME arch, a paratha dhaba
MOODS['lw_fog']=dict(sun=(64,-38),e=1.55,col=(1,.92,.8),top='#A9B3BF',bot='#E4DED4',sky=1.0,mist='#CFCFCB',cloud='#E4E4E0',cov=.2,cstr=.3)
MOODS['lw_room']=dict(sun=(60,-50),e=.5,col=(1,.96,.9),top='#C4C8CC',bot='#E0DED8',sky=.55,mist='#D6D4CE',cloud='#E8E8E4',cov=.2,cstr=.3)
MOODS['lw_sun']=dict(sun=(48,-35),e=3.0,col=(1,.95,.86),top='#3C86DC',bot='#CFE6FA',sky=.95,mist='#DDE6EE',cloud='#FFFFFF',cov=.45,cstr=.85)
MOODS['lw_noon']=dict(sun=(44,-30),e=2.9,col=(1,.95,.86),top='#4A8FDC',bot='#DCEAF4',sky=.9,mist='#E2E6E8',cloud='#FFFFFF',cov=.5,cstr=.8)
def fog(start=1.0,depth=26.0,k=.9,col='#CFCFCB',fall='LINEAR'):
    """depth fog through the compositor mist mix (setup_render builds it): k = strength at full depth"""
    sc=bpy.context.scene; w=sc.world; w.mist_settings.start=start; w.mist_settings.depth=depth; w.mist_settings.falloff=fall
    if not sc.use_nodes or not sc.node_tree: return
    for n in sc.node_tree.nodes:
        if n.type=='MATH': n.inputs[1].default_value=k
        if n.type in ('MIX_RGB','MIX'):
            try: n.inputs[2].default_value=hexc(col)
            except Exception: pass
    FOGK[0]=k
FOGK=[0.0]
def fog_k(k):
    for n in bpy.context.scene.node_tree.nodes:
        if n.type=='MATH': n.inputs[1].default_value=k
BRICK=M('#9C4A32',.85,kind='siding',sc=3.2); BRICK2=M('#A8583C',.85,kind='siding',sc=3.2); PLAST=M('#E4DCCB',.85,kind='wall',sc=.5)
TRIMW=M('#F0EADC',.7); WOODD=M('#5A3A22',.55,kind='wood',sc=.5); IRON=M('#2A2C30',.45,metal=.55); GREENG=M('#1E5A46',.45,metal=.4)
def lamp_post(x,y,h=5.2,rz=0,name='lamp',lit=1.0):
    """street light: pole, arm, sodium head; returns the head object (flicker by scaling its glow)"""
    e=empty((x,y,0),rot=(0,0,R(rz))); ocyl((0,0,h/2),.09,h,M('#5A5E66',.5,metal=.5),e,rot=(0,0,0),seg=10); ocyl((0,0,.3),.18,.6,M('#5A5E66',.5,metal=.5),e,rot=(0,0,0),seg=10)
    obox((0,-.55,h-.05),(.05,.6,.05),M('#5A5E66',.5,metal=.5),.02,e); obox((0,-1.1,h-.12),(.22,.32,.1),M('#3A3C42',.5),.04,e)
    hd=obox((0,-1.1,h-.24),(.18,.27,.03),M('#FFC870',.3,emit=6.0*lit),.01,e); hd.name=name
    gl=point((0,0,0),0,(1,.78,.45),r=.3,shadow=False); gl.parent=e; gl.location=(0,-1.1,h-.6); gl.data.energy=260*lit
    return dict(root=e,head=hd,glow=gl)
SIGNS=[]
def mohalla_house(cx,side,w,floors,seed,door=True,shop=False,hero=False):
    """attached Lahori house on the lane: brick or plaster face at y=side*3.6, jharoka balcony, wooden door, roof parapet + water tank"""
    r=random.Random(seed); s=side; y0=s*3.6; Hh=floors*3.4+.6; face=r.choice([BRICK,BRICK2,PLAST,BRICK]) if not hero else BRICK
    B.box((cx,y0+s*4.0,Hh/2),(w/2,4.0,Hh/2),face,0)
    for f in range(floors):
        B.box((cx,y0-s*.03,f*3.4+.06),(w/2,.06,.06),TRIMW,0)
    B.box((cx,y0-s*.06,Hh-.1),(w/2+.05,.12,.12),TRIMW,.02);
    for k in range(int(w/.9)): B.box((cx-w/2+.45+k*.9,y0-s*.02,Hh+.35),(.32,.12,.35),face,.02)
    if r.random()<.75 or hero: B.cyl((cx+r.uniform(-w/3,w/3),y0+s*2.5,Hh+1.1),.7,1.4,M(r.choice(['#16171C','#2E6B9A','#E8E2D0']),.5),seg=16)
    if shop:
        B.box((cx,y0-s*.04,1.4),(w/2-.5,.05,1.35),M('#8A9096',.4,metal=.6,kind='siding',sc=6),0); sc_=r.choice(['#C8372D','#2B58C9','#2E8A4A','#E8742A']); B.box((cx,y0-s*.2,3.0),(w/2-.3,.2,.3),M(sc_,.5),.03)
        SIGNS.append((cx,y0-s*.41,3.0,s,r.choice(['ALI GENERAL STORE','BUTT NAAN SHOP','MADINA MEDICAL','KHAN TAILORS','LAHORI CHARGHA','SHEIKH MILK SHOP','BISMILLAH KARYANA','FAISAL MOBILES'])))
    elif door:
        dx=cx+(0 if hero else r.uniform(-w/4,w/4)); dc=r.choice(['#5A3A22','#2E5A46','#7A2A1A','#3A4A6A']) if not hero else '#1E5A46'
        B.box((dx,y0-s*.05,1.25),(.75,.06,1.25),M(dc,.5,kind='wood',sc=.5),.02); B.box((dx,y0-s*.1,2.62),(.95,.1,.12),TRIMW,.02)
        for q in (-1,1): B.box((dx+q*.38,y0-s*.12,1.25),(.03,.03,1.1),M('#C9A24A',.3,metal=.8),0)
        B.ico((dx+.25,y0-s*.14,1.2),.05,M('#C9A24A',.3,metal=.8),sub=1)
    for f in range(1,floors):
        z=f*3.4+1.5
        for k in range(max(1,int(w/2.6))):
            x=cx-w/2+1.3+k*2.6
            if r.random()<.45 and k==0:      # jharoka balcony
                B.box((x,y0-s*.6,z-1.05),(1.0,.6,.08),TRIMW,.02); B.box((x,y0-s*1.18,z-.6),(1.0,.04,.42),IRON,0)
                for j in range(9): B.box((x-.9+j*.225,y0-s*1.18,z-.6),(.02,.02,.42),IRON,0)
                B.box((x,y0-s*.6,z+1.0),(1.1,.65,.07),M(shade('#9C4A32',.8),.7),.02)
            B.box((x,y0-s*.03,z),(.55,.04,.75),M('#C9D4DA',.12,spec=1.0,emit=.15),0); B.box((x,y0-s*.07,z),(.62,.03,.82),M(r.choice(['#3A4A6A','#5A3A22','#2E5A46']),.5),0)
            B.box((x,y0-s*.1,z+.88),(.7,.12,.06),TRIMW,.01)
            for j in range(4): B.box((x-.4+j*.27,y0-s*.09,z),(.015,.015,.72),IRON,0)
    if r.random()<.5: B.box((cx+w/2-.6,y0-s*.25,2.9),(.35,.22,.3),M('#E8E2D0',.4),.04); B.box((cx+w/2-.6,y0-s*.28,2.82),(.28,.01,.03),M('#5A5E66',.4),0)
    if floors>1 and r.random()<.55: B.cyl((cx-w/2+.8,y0-s*.3,Hh+.2),.32,.06,M('#E8E8EC',.4,metal=.3),rot=(R(s*70),0,0),seg=14)
    if r.random()<.6:
        for k in range(r.randint(2,4)): B.cyl((cx+r.uniform(-w/2+.4,w/2-.4),y0-s*.22,.2),.16,.4,M(r.choice(['#B4552E','#C9A27A','#2E6B9A']),.7),seg=10,r2=.12); B.ico((cx+r.uniform(-w/2+.4,w/2-.4),y0-s*.22,.55),.2,M('#3F7A3A',.8),sub=1)
    B.box((cx,y0-s*.05,.18),(w/2,.06,.18),M(shade('#8A867C',.9),.9),0)
    if r.random()<.4: B.box((cx+r.uniform(-w/3,w/3),y0-s*.08,1.6),(.18,.03,.24),M('#D8D4C8',.5),.01)
def lane_lw(fogk=.93,fogd=24.0,seed=11):
    """lane along x. road y -3..3, house faces at y=+-3.6. Waleed's green door at x=0 north side. returns dict"""
    S=setup_world('lw_fog',shadow=40); fog(1.0,fogd,fogk,'#CFCFCB'); r=random.Random(seed)
    B.box((0,0,-.06),(70,30,.06),M('#7E7A72',.95,kind='concrete',sc=.5),0)
    B.box((0,0,.005),(70,3.0,.01),M('#4A4C50',.9,kind='asphalt',sc=.6),0)
    for s in (-1,1): B.box((0,s*3.3,.06),(70,.3,.06),M('#8A867C',.9,kind='concrete',sc=.8),0); B.box((0,s*3.02,.04),(70,.05,.04),M('#3A3A3A',.9),0)
    i=0
    for (x0,x1) in ((-46.0,-3.5),(3.5,46.0)):
        x=x0
        while x<x1-.5:
            w=min(r.choice([5.6,6.4,7.2,8.0]),x1-x); mohalla_house(x+w/2,1,w,r.choice([2,2,3]),seed*13+i,shop=r.random()<.25); x+=w+.02; i+=1
    mohalla_house(0.0,1,6.96,2,seed*13+99,door=False,hero=True)
    x=-46.0
    while x<46:
        w=r.choice([5.6,6.4,7.2,8.0]); mohalla_house(x+w/2,-1,w,r.choice([2,3,3]),seed*17+i,shop=r.random()<.3); x+=w+.02; i+=1
    # Waleed's house: green iron gate + nameplate, a light over the door
    B.box((0,3.52,1.4),(1.5,.06,1.4),GREENG,.02)
    for k in range(7): B.box((-1.2+k*.4,3.47,1.4),(.025,.025,1.3),IRON,0)
    B.box((2.1,3.5,2.0),(.32,.02,.14),M('#F4F1EA',.5),.01); stext('WALEED HOUSE',(2.1,3.48,2.0),.075,'#1E5A46')
    for x in (-24,-8,9,26): ke_pole(x,-3.25,h=8.2)
    for k in range(5): wires_kw(-24+k*12.5,-11.5+k*12.5,-3.25,7.6,4,seed+k)
    for k in range(4): wires_kw(-20+k*12,-8+k*12,1.5,6.9,2,seed+30+k)
    # chai khokha with a steaming pot, a parked bike, a handcart
    stall_chai(-12.5,-2.75) ; steam((-12.95,-2.75,1.38),0,8,n=8,seed=3)
    motorbike((14.0,2.4,0),180,'#2B58C9'); motorbike((-19,-2.5,0),0,'#16171C')
    # mosque minaret at the far end, half lost in the fog
    B.cyl((52,6,10),1.2,20,M('#E8E2D0',.7,kind='wall'),seg=12); B.cyl((52,6,20.6),1.6,.6,M('#E8E2D0',.7),seg=12); B.ico((52,6,22.0),1.25,M('#E8E2D0',.6),sub=2); B.cyl((52,6,23.6),.08,1.4,M('#C9A24A',.3,metal=.8),seg=6)
    for x in (-30,17): neem(x,-4.5,s=1.1,seed=int(x)+7)
    B.done('lane_lw')
    for (x,y,z,sd,txt) in SIGNS: stext(txt,(x,y,z),.2 if len(txt)<15 else .17,'#F4F1EA',n=(0,-sd,0))
    SIGNS.clear()
    LP=lamp_post(-5.5,-3.25,rz=180,name='lampU')
    L2=[lamp_post(x,-3.25,rz=180,name='lamp%d'%k,lit=.8) for k,x in enumerate((-20,13,30))]
    point((0,0,9),400,(.9,.92,.95),r=3,shadow=False)
    return dict(S=S,lamp=LP)
# ================================================================ Waleed's room
RM=dict(BED=(-1.6,2.2),DOOR=(4.0,-1.6),WIN=(.9,3.62),CLOCK=(-3.2,3.6,3.25))
def room_lw():
    NIGHT[0]=0.0; S=setup_world('lw_room',shadow=20); wl=M('#E8C9A8',.9,kind='wall',sc=.5); wd=WOODD
    B.box((0,0,-.1),(7,8,.1),M('#C8C2B6',.45,kind='concrete',sc=1.5,spec=.6),0)
    B.box((0,3.7,2.25),(4.3,.1,2.25),wl,0)
    B.box((-4.3,0,2.25),(.1,4.4,2.25),wl,0)
    for (y0,y1) in ((-4.4,-2.35),(-.85,4.4)): B.box((4.3,(y0+y1)/2,2.25),(.1,(y1-y0)/2,2.25),wl,0)
    B.box((4.3,-1.6,3.55),(.1,.75,.95),wl,0); B.box((4.24,-1.6,2.62),(.06,.82,.06),wd,.01)
    for yy in (-2.38,-.82): B.box((4.24,yy,1.3),(.06,.06,1.32),wd,.01)
    B.box((0,-4.45,2.25),(4.3,.1,2.25),wl,0); B.box((-2.6,-4.33,2.6),(.45,.02,.6),M('#16171C',.6),.01); B.box((-2.6,-4.32,2.6),(.38,.01,.52),M('#C8372D',.6),0)
    B.box((6.0,-1.6,2.25),(.1,2.0,2.25),M('#D8CBA8',.9,kind='wall',sc=.5),0); B.box((5.15,-1.6,.01),(.9,2.0,.01),M('#B8B0A0',.6),0); B.box((5.15,-1.6,4.4),(.9,2.0,.1),M('#F4F1EA',.9),0)
    B.box((0,0,4.55),(4.4,4.4,.1),M('#F4F1EA',.9),0); B.box((0,3.58,.45),(4.2,.03,.45),M('#C89A78',.8),0)
    # bed with the razai mountain
    bx,by=RM['BED']; B.box((bx,by,.32),(1.1,1.45,.3),wd,.03); B.box((bx,3.5,1.25),(1.15,.1,.95),wd,.05); B.box((bx,by,.68),(1.05,1.4,.08),M('#F4F1EA',.8,kind='fabric'),.05)
    B.box((bx,3.15,.86),(.75,.25,.12),M('#E8E2D0',.85,kind='fabric'),.08)
    # foggy window, wall clock, almirah, table with phone, posters
    wx,wy=RM['WIN']; B.box((wx,3.62,2.4),(1.0,.02,.85),M('#E8E8E4',.4,emit=1.9),0)
    for q in (-1,0,1): B.box((wx+q*.98,3.58,2.4),(.05,.05,.9),wd,0)
    B.box((wx,3.58,3.27),(1.05,.06,.05),wd,0); B.box((wx,3.58,1.53),(1.05,.08,.05),wd,0)
    for q in (-1,1): B.box((wx+q*1.3,3.5,2.3),(.28,.06,1.3),M('#7A2A3A',.85,kind='fabric'),.04)
    B.box((3.2,3.2,1.4),(.75,.4,1.4),wd,.03); B.box((3.2,2.79,1.4),(.01,.01,1.3),M('#2A1A10',.5),0); B.ico((3.12,2.77,1.4),.04,M('#C9A24A',.3,metal=.8),sub=1)
    B.box((-3.55,1.2,.42),(.4,.4,.42),wd,.02); B.box((-3.55,1.2,.86),(.12,.24,.015),M('#16171C',.3,emit=.6),.01)
    B.box((-1.0,-3.3,.85),(.9,.4,.04),wd,.02)
    for sx in (-.85,.85):
        for sy in (-.35,.35): B.box((-1.0+sx,-3.3+sy,.42),(.04,.04,.42),wd,0)
    for k,c in enumerate(('#C8372D','#2B58C9','#2E8A4A','#F2C14E','#7A3A8A')): B.box((-1.6+k*.09,-3.45,1.05),(.04,.14,.18+.02*(k%2)),M(c,.6),.01)
    B.cyl((-.2,-3.3,.92),.1,.06,M('#2A2C30',.4),seg=10); B.cyl((-.2,-3.3,1.18),.02,.5,M('#2A2C30',.4),seg=6); B.cyl((-.2,-3.3,1.44),.14,.14,M('#F2C14E',.5,emit=.5),seg=12,r2=.06)
    B.box((-.9,-3.4,.9),(.25,.18,.01),M('#F4F1EA',.6),0)
    B.box((4.2,-1.5,2.6),(.1,.9,.03),wd,.01)
    for k in range(6): B.box((4.18,-2.2+k*.26,2.75),(.08,.04,.14),M(['#C8372D','#2B58C9','#F2C14E','#2E8A4A','#F4F1EA','#16171C'][k],.6),.005)
    B.box((4.25,1.4,1.9),(.02,.45,.6),M('#2B58C9',.6),.01); B.box((4.24,1.4,2.1),(.01,.38,.12),M('#F4F1EA',.6),0)
    for k,(x,c) in enumerate(((-2.6,'#2E8A4A'),(2.4,'#2B58C9'))): B.box((x,3.6,2.9),(.4,.02,.55),M(c,.7),.01); B.box((x,3.58,2.9),(.3,.01,.42),M(shade(c,1.4),.7),0)
    B.box((0,3.6,.12),(4.2,.02,.12),M('#5A3A22',.6),0)
    B.box((-.4,1.0,.012),(1.6,1.1,.012),M('#7A2A3A',.9,kind='fabric'),0)
    B.done('room_lw')
    cx,cy,cz=RM['CLOCK']; clk=empty((cx,cy,cz)); ocyl((0,0,0),.34,.05,M('#F4F1EA',.5),clk,rot=(R(90),0,0),seg=22); ocyl((0,.01,0),.37,.04,M('#8A6A3A',.4,metal=.5),clk,rot=(R(90),0,0),seg=22)
    for k in range(12): a=k*pi/6; obox((.28*math.sin(a),-.03,.28*math.cos(a)),(.012,.005,.035 if k%3 else .055),M('#16171C',.5),0,clk,rot=(0,a,0))
    hh=empty((0,-.04,0),clk); obox((0,0,.09),(.02,.01,.11),M('#16171C',.5),0,hh); mm=empty((0,-.045,0),clk); obox((0,0,.13),(.014,.01,.16),M('#16171C',.5),0,mm)
    hh.rotation_euler=(0,R(180),0)
    for (x,y,z,e_) in ((0,.6,3.6,70),(-2,1.4,3.0,40)): point((x,y,z),e_,(1,.9,.76),r=.8,shadow=False)
    point((wx,2.7,2.4),70,(.9,.94,1.0),r=1.2,shadow=False)
    fan=empty((0,1.2,4.1)); ocyl((0,0,.25),.04,.5,M('#F4F1EA',.4),fan,rot=(0,0,0),seg=8); ocyl((0,0,0),.16,.12,M('#F4F1EA',.4),fan,rot=(0,0,0),seg=14)
    bl=empty((0,0,-.02),fan)
    for k in range(3): obox((.45,0,0),(.42,.07,.008),M('#F4F1EA',.4),.01,empty((0,0,0),bl,rot=(0,0,R(k*120))))
    dr=empty((4.28,-2.32,0)); obox((0,.7,1.27),(.04,.7,1.25),M('#7A4A2A',.5,kind='wood',sc=.5),.02,dr); oico((.0,1.25,1.2),.05,M('#C9A24A',.3,metal=.8),dr,sub=1)
    point((5.2,-1.6,3.4),90,(1,.9,.76),r=.5,shadow=False)
    return dict(S=S,clock=(hh,mm),fan=bl,door=dr)
def razai(x,y,z,col='#C8372D',col2='#F2C14E',hx=1.08,hy=1.45,hz=.42):
    """a fat quilt lump; returns the empty (scale.z breathes)"""
    e=empty((x,y,z)); m=M(col,.95,kind='fabric',sc=.4)
    oico((0,0,.3*hz/.42),1.0,m,e,sc=(hx,hy,hz),sub=3); oico((.2*hx,-.4*hy,.32*hz/.42),.55,m,e,sc=(hx/1.08,hy/1.45*.7,hz/.42*.55),sub=2)
    for k in range(5): obox((0,-hy*.76+k*hy*.38,.02),(hx*.98,.02,hz*.7),M(col2,.9,kind='fabric'),.05,e)
    return e
# ================================================================ Waleed's house: the courtyard
HS=dict(GATE=(5.95,-2.2),BIKE=(3.0,-2.0),TABLE=(-1.2,5.6),BASIN=(2.0,3.62),GEYSER=(4.6,7.45,3.2),BATHDOOR=(4.6,7.5),KITCHEN=(-6.0,1.0),CHARPAI=(-4.6,-1.2))
def house_lw(sunny=False,fogk=.7):
    """courtyard x -6..6, y -6..4 (brick tiles); verandah y 4..7.7 with three arches; kitchen x<-6 (opening y .2..3.4 + hatch); gate in the right wall y -3.6..-0.8"""
    NIGHT[0]=0.0; S=setup_world('lw_noon' if sunny else 'lw_fog',shadow=40)
    if not sunny: fog(2.0,30.0,fogk,'#CFCFCB')
    else: fog(30.0,110.0,.25,'#E2E6E8')
    r=random.Random(4); wl=M('#E2D6BC',.9,kind='wall',sc=.5); wl2=M('#D8CBA8',.9,kind='wall',sc=.5); TOP=4.2
    B.box((0,0,-.1),(30,30,.1),M('#B8AC98',.8,kind='concrete',sc=.6),0)
    for i in range(24):
        for j in range(20): B.box((-5.75+i*.5,-5.75+j*.5,.005),(.245,.245,.005),M(['#C9A27A','#BF9670','#C49C74'][(i*7+j*3)%3],.75,kind='concrete',sc=2),0)
    B.box((0,5.9,.012),(6.2,1.7,.012),M('#D9D2C4',.6,kind='concrete',sc=.8),0)
    B.box((0,7.7,2.5),(6.2,.12,2.5),wl,0); B.box((0,5.9,4.35),(6.25,1.85,.12),wl2,.02); B.box((0,4.06,4.0),(6.2,.08,.25),wl2,0)
    B.box((0,4.0,4.62),(6.25,.08,.16),M('#C9BC98',.8),0)
    for x in (-5.9,-2.0,2.0,5.9): B.box((x,4.15,2.1),(.22,.22,2.0),wl,.03)
    for (a_,b_) in ((-5.68,-2.22),(-1.78,1.78),(2.22,5.68)):
        c=(a_+b_)/2; hw=(b_-a_)/2
        for k in range(13):
            f=k/12; ang=pi*f; B.box((c-math.cos(ang)*hw*.98,4.1,3.2+math.sin(ang)*.62),(.1,.15,.07),wl,.02)
    # back wall: two room doors, a window, a calendar
    for x in (-3.9,0.0): B.box((x,7.62,1.35),(.7,.05,1.35),WOODD,.02); B.box((x,7.58,2.85),(.85,.05,.12),M('#C9A27A',.6),.01)
    B.box((-2.0,7.62,2.0),(.6,.03,.55),M('#E0E4E8',.3,emit=.5),0); B.box((1.9,7.62,2.3),(.22,.01,.3),M('#F4F1EA',.6),.005); B.box((1.9,7.61,2.55),(.22,.01,.06),M('#2E8A4A',.6),0)
    # bathroom door + geyser
    gx,gy,gz=HS['GEYSER']; B.box((gx,7.62,1.3),(.6,.05,1.3),M('#3A6A8A',.55,kind='wood',sc=.5),.02)
    B.cyl((gx-1.35,7.3,gz),.42,1.5,M('#F4F1EA',.35,spec=.7),seg=18); B.cyl((gx-1.35,7.3,gz-.85),.06,.4,M('#C9CED8',.3,metal=.8),seg=8)
    B.box((gx-1.35,6.9,gz-.3),(.12,.04,.1),M('#16171C',.4),.02); B.cyl((gx-1.35,7.3,gz+.85),.05,.4,M('#C9CED8',.3,metal=.8),seg=8)
    B.box((gx-.6,7.62,2.75),(.9,.04,.04),M('#C9CED8',.3,metal=.8),0)
    # wash basin + mirror on the right arch pillar (faces the courtyard)
    bx_,by_=HS['BASIN']; B.box((bx_,by_,1.0),(.34,.28,.08),M('#F4F5FA',.25,spec=.8),.06); B.cyl((bx_,by_+.05,.55),.08,1.0,M('#F4F5FA',.25),seg=10)
    B.box((bx_,3.92,1.95),(.2,.02,.36),M('#BFD8E8',.04,spec=1.0,metal=.6),.01); B.box((bx_,3.925,1.95),(.215,.012,.38),WOODD,.01); B.cyl((bx_+.16,by_+.12,1.15),.025,.16,M('#C9CED8',.3,metal=.8),seg=8)
    # kitchen (left): wall x=-6 with a door opening y .2..3.4 and a hatch y -1.4...2 above a low wall
    for (y0,y1) in ((-6.1,-1.4),(3.4,4.05)): B.box((-6.05,(y0+y1)/2,TOP/2),(.12,(y1-y0)/2,TOP/2),wl,0)
    B.box((-6.05,1.0,3.6),(.12,2.4,.6),wl,0); B.box((-6.05,-.6,.6),(.12,.8,.6),wl,0)
    B.box((-6.05,-.6,1.24),(.2,.85,.04),M('#C9C2B4',.5),.01)
    B.box((-8.6,1.0,4.25),(2.7,2.6,.1),wl2,0); B.box((-11.2,1.0,2.1),(.1,2.6,2.1),wl2,0); B.box((-8.6,3.5,2.1),(2.7,.1,2.1),wl2,0); B.box((-8.6,-1.5,2.1),(2.7,.1,2.1),wl2,0)
    B.box((-8.6,1.0,.01),(2.6,2.5,.01),M('#C9C2B4',.6),0)
    B.box((-10.6,1.2,.5),(.55,1.9,.5),M('#C9C2B4',.5),.02); B.box((-10.6,1.2,1.02),(.6,1.95,.04),M('#8A8E96',.3,metal=.4),.01)
    for k in range(4): B.cyl((-10.6,.1+k*.5,1.08),.12,.04,M('#2A2C30',.4),seg=12)
    B.cyl((-10.5,.6,1.22),.22,.26,M('#C9CED8',.25,metal=.85),seg=16)
    for k in range(3):
        B.box((-11.0,1.2,2.0+k*.55),(.15,1.8,.025),WOODD,0)
        for j in range(7): B.cyl((-10.95,.1+j*.35,2.12+k*.55),.11,.18,M('#C9CED8',.22,metal=.9),seg=12)
    B.box((-8.6,3.38,2.4),(.5,.02,.45),M('#E0E4E8',.3,emit=.6),0)
    B.box((-6.75,3.0,1.0),(.42,.36,1.0),M('#E8E8EC',.3,spec=.6),.05); B.box((-6.75,2.62,1.45),(.4,.02,.02),M('#9AA0A8',.3,metal=.6),0); B.box((-6.42,2.62,1.2),(.02,.02,.3),M('#9AA0A8',.3,metal=.6),0)
    B.box((-7.0,3.2,2.1),(.3,.2,.3),M('#2E8A4A',.6),.02)
    B.box((-9.6,3.32,1.95),(.9,.14,.025),WOODD,0)
    for k in range(8): B.cyl((-10.35+k*.21,3.3,2.08),.06,.2,M(['#C8372D','#F2C14E','#E8742A','#7AA84A','#F4F1EA','#8A4A2A','#C8372D','#2B58C9'][k],.4,alpha=.9),seg=10)
    B.cyl((-10.0,-1.0,.45),.24,.9,M('#C8372D',.4),seg=16); B.ico((-10.0,-1.0,.95),.2,M('#C8372D',.4),sc=(1,1,.5),sub=2)
    B.cyl((-8.0,3.36,2.9),.2,.04,M('#F4F1EA',.4),rot=(R(90),0,0),seg=16); B.cyl((-8.0,3.37,2.9),.22,.03,M('#2A2C30',.4),rot=(R(90),0,0),seg=16)
    B.box((-8.6,-1.38,2.1),(.25,.02,.32),M('#F4F1EA',.6),.01); B.box((-8.6,-1.385,2.34),(.25,.015,.07),M('#C8372D',.6),0)
    for k in range(3): B.box((-9.2+k*.35,-1.35,1.5),(.12,.08,.012),M('#C9CED8',.3,metal=.8),0) 
    # right wall with the gate opening y -3.6..-0.8, lintel; front wall; neighbours beyond
    for (y0,y1) in ((-6.1,-3.6),(-.8,4.05)): B.box((6.05,(y0+y1)/2,TOP/2),(.12,(y1-y0)/2,TOP/2),wl,0)
    B.box((6.05,-2.2,3.5),(.12,1.4,.7),wl,0)
    B.box((0,-6.05,TOP/2),(6.2,.12,TOP/2),wl,0)
    for (x0,x1) in ((-6.2,6.2),): B.box((0,-6.05,TOP+.08),(6.25,.16,.08),M('#C9BC98',.8),0)
    for (y0,y1) in ((-6.1,4.05),): 
        for sx in (-6.05,6.05): B.box((sx,(y0+y1)/2,TOP+.08),(.16,(y1-y0)/2,.08),M('#C9BC98',.8),0)
    # stairs to the roof along the front wall (left), with an iron rail
    for k in range(10): B.box((-5.55+k*.34,-5.6,(k+1)*.21),(.17,.42,(k+1)*.21),M('#D9D2C4',.6,kind='concrete',sc=.8),0)
    for k in range(6): B.box((-5.4+k*.62,-5.15,.95+k*.73),(.02,.02,.5),IRON,0)
    B.box((-3.9,-5.15,1.5+2.1),(1.9,.02,.02),IRON,0,rot=(0,R(-50.5),0))
    # charpai, plants, clothesline
    cx_,cy_=HS['CHARPAI']; B.box((cx_,cy_,.42),(.8,1.25,.06),M('#C9A27A',.7,kind='fabric',sc=4),.02)
    for sx in (-.78,.78):
        for sy in (-1.2,1.2): B.box((cx_+sx,cy_+sy,.22),(.05,.05,.22),WOODD,.01)
    for (x,y) in ((5.4,3.4),(-5.4,3.4),(-1.2,-5.4),(1.2,-5.4),(4.6,-5.4)):
        B.cyl((x,y,.3),.28,.6,M('#B4552E',.8),seg=12,r2=.22); B.ico((x,y,.95),.45,M(r.choice(['#3F7A3A','#4F8A3A']),.8),sub=2)
    B.box((0,-1.0,3.55),(5.9,.008,.008),M('#E8E2D0',.5),0)
    for k,(c,kind) in enumerate(() if sunny else (('#F4F1EA','k'),('#2B58C9','s'),('#C8372D','t'),('#5E9BD6','t'),('#F2C14E','d'))):
        x=-4.0+k*1.6; m=M(c,.95,kind='fabric',sc=.6)
        if kind=='k': B.box((x,-1.0,3.0),(.32,.02,.55),m,.02); B.box((x,-1.0,3.42),(.55,.02,.12),m,.02)
        elif kind=='t': B.box((x,-1.0,3.15),(.28,.02,.38),m,.02); B.box((x,-1.0,3.42),(.46,.02,.11),m,.02)
        elif kind=='s':
            for q in (-1,1): B.box((x+q*.13,-1.0,3.0),(.12,.02,.52),m,.02,rot=(0,R(q*6),0))
        else: B.box((x,-1.0,2.9),(.22,.015,.65),m,.01)
        for q in (-1,1): B.box((x+q*.2,-1.0,3.56),(.02,.03,.03),M('#E86A2E',.5),0)
    # neighbours rising behind the walls (lost in the fog unless it's sunny)
    for k in range(7): nb_block(-13+k*4.4,12.0,2.1,3.0,r.choice((6.5,8.5,10.0)),r.choice(['#B8865A','#D8CBA8','#9C4A32','#E2D6BC']),(0,-1),seed=k)
    for k in range(5): nb_block(-13+k*6,-13.0,2.8,3.0,r.choice((6.5,8.5)),r.choice(['#B8865A','#D8CBA8','#9C4A32']),(0,1),seed=10+k)
    for k in range(4): nb_block(13.0,-10+k*6.5,3.0,3.0,r.choice((6.5,8.5)),r.choice(['#B8865A','#D8CBA8','#9C4A32']),(-1,0),seed=20+k)
    for k in range(3): nb_block(-15.0,-6+k*7,3.0,3.0,r.choice((6.5,8.5)),r.choice(['#B8865A','#D8CBA8','#E2D6BC']),(1,0),seed=30+k)
    # verandah dressing: tube light, wall clock, electric board, framed photo, ceiling fan, cooler, shoe rack, broom, bucket + lota by the bathroom
    B.box((-1.0,7.57,3.55),(.6,.03,.035),M('#FFFFFF',.3,emit=4.0),.01); B.box((-1.0,7.6,3.55),(.65,.02,.05),M('#E8E8EC',.4),0)
    B.cyl((-2.0,7.56,3.4),.2,.04,M('#F4F1EA',.4),rot=(R(90),0,0),seg=18); B.cyl((-2.0,7.58,3.4),.22,.03,M('#8A6A3A',.4,metal=.4),rot=(R(90),0,0),seg=18)
    B.box((3.0,7.6,1.7),(.2,.02,.28),M('#F4F1EA',.5),.01)
    for k in range(4): B.box((2.88+k*.08,7.58,1.78),(.02,.01,.04),M('#2A2C30',.4),0)
    B.box((-3.0,7.6,2.15),(.3,.02,.24),M('#8A6A3A',.5),.01); B.box((-3.0,7.58,2.15),(.25,.01,.19),M('#7AA8C8',.4),0)
    B.cyl((0,5.9,4.15),.06,.3,M('#F4F1EA',.4),seg=8); B.cyl((0,5.9,3.98),.14,.1,M('#F4F1EA',.4),seg=12)
    for k in range(3): B.box((0,5.9,3.95),(.75,.07,.01),M('#F4F1EA',.4),.01,rot=(0,0,R(k*120)))
    B.box((-5.2,7.2,.7),(.4,.35,.7),M('#3A6A9A',.4),.04); B.box((-5.2,6.84,.85),(.32,.02,.42),M('#2A2C30',.5,kind='siding',sc=8),0)
    B.box((-6.6+1.0,4.6,.35),(.4,.2,.35),WOODD,.02)
    for k in range(3): B.box((-5.6,4.42,.18+k*.25),(.36,.02,.01),M('#16171C',.5),0)
    B.box((5.7,6.7,.75),(.03,.03,.75),M('#C9A27A',.7),0,rot=(R(10),0,0)); B.box((5.7,6.58,.15),(.12,.06,.18),M('#C8A050',.8,kind='fabric',sc=4),.02)
    B.cyl((4.0,7.2,.25),.22,.5,M('#2B58C9',.45),seg=14,r2=.18); B.cyl((4.5,7.25,.15),.09,.3,M('#2E8A4A',.4),seg=10,r2=.07)
    # breakfast table on the verandah
    tx,ty=HS['TABLE']; B.box((tx,ty,.92),(1.1,.55,.04),WOODD,.02)
    for sx in (-1,1):
        for sy in (-1,1): B.box((tx+sx*1.0,ty+sy*.45,.45),(.05,.05,.45),WOODD,.01)
    B.box((tx,ty,.965),(1.0,.48,.005),M('#F4F1EA',.7,kind='fabric'),0)
    for (cx2,cy2,crz,cc) in ((-1.75,6.3,0,'#C8372D'),(-.65,6.3,0,'#C8372D'),(-2.62,5.6,90,'#2B58C9'),(.22,5.6,-90,'#2B58C9')): pchair(cx2,cy2,crz,cc)
    B.done('house_lw')
    G=[]
    for (hy,sgn) in ((-3.6,1),(-.8,-1)):
        e=empty((6.0,hy,0),rot=(0,0,R(sgn*100))); obox((0,sgn*.7,1.3),(.04,.7,1.25),GREENG,.02,e)
        for k in range(5): obox((-.05,sgn*(.15+k*.27),1.3),(.02,.02,1.15),IRON,0,e)
        G.append(e)
    for (x,y,z,e_) in ((0,5.9,3.9,160),(-8.6,1.0,3.6,150)): point((x,y,z),e_,(1,.9,.75),r=.6,shadow=False)
    return dict(S=S,gate=G)
HSB=[False]
def nb_block(x,y,hw,hd,h,col,face,seed=0):
    """a neighbour's house seen over the wall: brick/plaster mass, windows + grilles on the face toward us, parapet, water tank, AC"""
    r=random.Random(seed); fx_,fy_=face; m=M(col,.85,kind='wall',sc=.5); B.box((x,y,h/2),(hw,hd,h/2),m,0)
    B.box((x,y,h+.25),(hw+.05,hd+.05,.25),M(shade(col,.9),.85,kind='wall'),0); B.box((x,y,h+.18),(hw-.15,hd-.15,.2),m,0)
    if r.random()<.8: B.cyl((x+r.uniform(-hw/2,hw/2),y+r.uniform(-hd/2,hd/2),h+1.0),.6,1.2,M(r.choice(['#16171C','#2E6B9A','#E8E2D0']),.5),seg=14)
    span=hw if fy_ else hd
    for f in range(int((h-1.5)/3.0)+1):
        z=2.0+f*3.0
        if z>h-1.0: break
        for k in range(max(1,int(span/1.6))):
            o=-span+.9+k*1.6
            if fy_: wx,wy=x+o,y+fy_*(hd+.02); B.box((wx,wy,z),(.5,.03,.6),M('#3A4A5A',.2,spec=.8,emit=.05),0); B.box((wx,wy+fy_*.03,z+.68),(.6,.06,.06),M('#F0EADC',.7),0)
            else: wx,wy=x+fx_*(hw+.02),y+o; B.box((wx,wy,z),(.03,.5,.6),M('#3A4A5A',.2,spec=.8,emit=.05),0); B.box((wx+fx_*.03,wy,z+.68),(.06,.6,.06),M('#F0EADC',.7),0)
    if r.random()<.6:
        ax,ay=(x+r.uniform(-hw/2,hw/2),y+fy_*(hd+.25)) if fy_ else (x+fx_*(hw+.25),y+r.uniform(-hd/2,hd/2)); B.box((ax,ay,r.choice((3.2,5.8))),(.4,.22,.28) if fy_ else (.22,.4,.28),M('#E8E2D0',.4),.04)
def pchair(x,y,rz,col='#C8372D'):
    """plastic chair (batched): seat top .58, back on the far side of the facing direction"""
    m=M(col,.35,spec=.6); a=R(rz); f=(math.sin(a),-math.cos(a))
    B.box((x,y,.55),(.27,.27,.03),m,.03,rot=(0,0,a))
    for sx in (-.22,.22):
        for sy in (-.22,.22): B.box((x+sx*math.cos(a)-sy*math.sin(a),y+sx*math.sin(a)+sy*math.cos(a),.27),(.025,.025,.27),m,0)
    B.box((x-f[0]*.27,y-f[1]*.27,.92),(.27 if abs(f[1])>.5 else .03,.03 if abs(f[1])>.5 else .27,.34),m,.03)
def table_food(tx,ty):
    """parathas, omelette, chai cups on the breakfast table"""
    for q,(dx,dy) in enumerate(((-.6,-.15),(.6,-.15),(0,.2))):
        ocyl((tx+dx,ty+dy,.985),.24,.02,M('#F4F5FA',.3),None,rot=(0,0,0),seg=20); ocyl((tx+dx,ty+dy,1.01),.19,.03,M('#D9A24A',.7,kind='fabric',sc=3),None,rot=(0,0,0),seg=18)
    e=empty((tx+.25,ty-.25,.97)); chai_cup(e,1.3); e2=empty((tx-.25,ty-.28,.97)); chai_cup(e2,1.3)
    ocyl((tx,ty-.2,1.04),.11,.14,M('#C9CED8',.25,metal=.85),None,rot=(0,0,0),seg=14)
# ================================================================ the CD-70 (stretched for a whole family)
def cd70(x,y,rotz,col='#C8372D',name='cd70',lit=0.0):
    """long-seat family CD-70 in avatar scale. local +x = forward. seat top z=1.0. slots: driver x=.05, middle -.5, back -.98"""
    e=empty((x,y,0),rot=(0,0,R(rotz))); e.name=name; red=M(col,.32,metal=.3,spec=.7); ch=M('#C9CED8',.25,metal=.85); bk=M('#16171C',.6); W=[]
    for wx in (1.2,-1.2):
        w=empty((wx,0,.46),e); ocyl((0,0,0),.46,.16,M('#141418',.85),w,rot=(R(90),0,0),seg=22); ocyl((0,0,0),.34,.17,ch,w,rot=(R(90),0,0),seg=18)
        ocyl((0,0,0),.29,.175,M('#2A2C30',.5),w,rot=(R(90),0,0),seg=18); ocyl((0,0,0),.07,.2,ch,w,rot=(R(90),0,0),seg=10)
        for k in range(6): obox((0,0,0),(.29,.006,.012),ch,0,w,rot=(0,k*pi/6,0))
        W.append(w)
    obox((1.2,0,.82),(.42,.11,.05),red,.04,e,rot=(0,R(8),0)); obox((-1.2,0,.88),(.48,.12,.05),red,.04,e,rot=(0,R(-6),0))
    for s in (-1,1): ocyl((1.08,s*.1,.95),.035,1.1,ch,e,rot=(0,R(-20),0),seg=8)
    obox((.92,0,1.55),(.05,.5,.035),ch,.01,e);
    for s in (-1,1): ocyl((.92,s*.52,1.55),.05,.18,bk,e,rot=(R(90),0,0),seg=8); obox((.9,s*.42,1.85),(.02,.02,.25),ch,0,e,rot=(R(s*-15),0,0)); oico((.9,s*.5,2.1),.1,M('#2A2C30',.2,spec=1.0),e,sc=(.4,1,.7),sub=2)
    hl=oico((1.18,0,1.35),.17,M('#FFF3D0',.2,emit=4.0*lit+.2),e,sc=(.6,1,1),sub=2); ocyl((1.14,0,1.35),.19,.12,ch,e,rot=(0,R(90),0),seg=16)
    obox((.48,0,1.18),(.36,.17,.16),red,.12,e); obox((.5,0,1.25),(.28,.172,.025),M('#F4F1EA',.5),0,e)
    obox((-.55,0,.97),(.85,.17,.06),M('#1E1E22',.75,kind='fabric',sc=2),.05,e); obox((-1.15,0,.75),(.32,.14,.18),red,.06,e)
    obox((.25,0,.58),(.3,.15,.2),M('#8A8E96',.4,metal=.6),.05,e); obox((.25,0,.36),(.24,.13,.06),M('#5A5E66',.5,metal=.5),.03,e)
    ocyl((-.4,.2,.45),.06,1.4,ch,e,rot=(0,R(84),0),seg=10); ocyl((-1.15,.2,.52),.08,.3,ch,e,rot=(0,R(84),0),seg=10)
    obox((-.25,0,.7),(.6,.05,.05),bk,.01,e,rot=(0,R(-14),0))
    for (px,py) in ((.35,.3),(-.62,.27),(-1.02,.27)):
        for s in (-1,1): obox((px,s*py,.44),(.09,.08,.02),bk,.01,e)
    obox((-1.5,0,.98),(.2,.2,.02),ch,.01,e); obox((-1.62,0,.86),(.04,.18,.1),M('#E8301A',.3,emit=2.5),.02,e)
    pl=obox((-1.5,0,.62),(.02,.22,.11),M('#F4F1EA',.5),.01,e); t=text('LEC-2147',(-1.53,0,.62),(-1,0,0),.085,M('#16171C',.5),ex=.003,parent=e)
    return dict(root=e,wheels=W,r=.46,head=hl)
SLOT=dict(D=(.05,1.0),M=(-.5,1.0),B=(-.98,1.0))
LEGS=dict(D=(48,15),M=(36,18),B=(30,18))
def ride(H,V,slot,t,grip=None,bob=0.0,legs=None,lean=0.0):
    """seat H on bike V (world space, call every frame). slot D/M/B. thighs on the seat, legs straddle down to the pegs; grip=True: hands on the bars"""
    sx=SLOT[slot][0]; r_=V['root']; m=Matrix.Translation(r_.location)@r_.rotation_euler.to_matrix().to_4x4(); p=m@Vector((sx,0,0)); rz=math.degrees(r_.rotation_euler[2])+90; u=H['u']
    place(H,p.x,p.y,rz); lg,sp=LEGS[slot] if legs is None else legs
    for q in (1,-1): H['leg'][q].rotation_euler=(-R(lg),-q*R(sp),0); H['leg'][q].location[2]=2.0*u
    H['root'].location[2]=p.z+1.0-2.0*u+.03+bob; H['root'].rotation_euler[0]=R(lean); H['root'].rotation_euler[1]=0
    if grip:
        for s_ in (1,-1): arm_to(H,s_,m@Vector((.92,s_*.5,1.55)),1.0 if grip is True else grip,base=(0,0,0))
    blink(H,t)
def bike_roll(V,x,y,rotz,dist):
    V['root'].location=(x,y,0); V['root'].rotation_euler[2]=R(rotz)
    for w in V['wheels']: w.rotation_euler[1]=dist/V['r']
# ================================================================ the decorated Pakistani truck
def truck_pk(x,y,rotz,name='truck'):
    """local +x forward; long body, wooden cargo sides painted in panels, crown over the cab, tail lights + 'Dekh Magar Pyar Se'"""
    e=empty((x,y,0),rot=(0,0,R(rotz))); e.name=name; r=random.Random(8); W=[]
    P=['#E8301A','#F2C14E','#2E8A4A','#2B58C9','#E86AA8','#F4F1EA','#16909E','#E8742A']
    for wx in (2.6,-1.6,-2.9):
        for s in (-1,1): w=empty((wx,s*1.15,.62),e); ocyl((0,0,0),.62,.42,M('#141418',.85),w,rot=(R(90),0,0),seg=20); ocyl((0,s*.05,0),.36,.44,M('#C9CED8',.3,metal=.8),w,rot=(R(90),0,0),seg=14); W.append(w)
    obox((0,0,1.0),(4.0,1.0,.15),M('#2A2C30',.5),.03,e)
    obox((2.85,0,2.05),(1.1,1.25,1.0),M('#F2C14E',.45),.1,e); obox((3.96,0,2.3),(.03,1.0,.5),M('#1A2433',.08,spec=1.0),.03,e)
    for k in range(9): oico((3.4,-1.15+k*.29,3.25+.12*math.sin(k)),.16,M(P[k%8],.4,emit=.3),e,sc=(.6,1,1.5),sub=1)
    obox((3.4,0,3.12),(.7,1.3,.08),M('#C8372D',.4),.03,e)
    obox((-.75,0,2.55),(3.1,1.28,1.45),M('#7A4A22',.6,kind='wood',sc=.5),.04,e)
    for s in (-1,1):
        for i in range(6):
            for j in range(2): obox((-3.4+i*1.06,s*1.29,1.8+j*1.3),(.48,.02,.58),M(P[(i+j*3+(s>0))%8],.45),.02,e)
    obox((-3.86,0,2.55),(.04,1.25,1.42),M('#2B58C9',.45),.02,e)
    for i in range(3): obox((-3.89,-.8+i*.8,3.4),(.01,.36,.36),M(P[(i*2+1)%8],.4),.01,e)
    t=text('DEKH MAGAR',(-3.91,0,2.3),(-1,0,0),.26,M('#F2C14E',.4,emit=.6),ex=.004,parent=e); t2=text('PYAR SE',(-3.91,0,1.95),(-1,0,0),.3,M('#F4F1EA',.4,emit=.6),ex=.004,parent=e)
    TL=[]
    for s in (-1,1): TL.append(obox((-3.92,s*1.0,1.25),(.03,.16,.12),M('#FF2A1A',.3,emit=7.0),.02,e))
    for s in (-1,1): oico((-3.95,s*1.0,1.25),.35,M('#FF3A2A',.3,emit=2.0,alpha=.25),e,sc=(.3,1,1),sub=2)
    for k in range(10): obox((-3.95,-1.1+k*.24,.98),(.02,.02,.1+.05*(k%2)),M('#C9CED8',.3,metal=.8),0,e); oico((-3.95,-1.1+k*.24,.84-.05*(k%2)),.05,M('#E6B93A',.3,metal=.8),e,sub=1)
    for i in range(12): obox((-3.9,-1.2+i*.218,3.92),(.02,.1,.06),M(P[i%8],.4),0,e); obox((-3.9,-1.2+i*.218,1.15),(.02,.1,.06),M(P[(i+3)%8],.4),0,e)
    for s in (-1,1):
        oico((-3.93,s*.62,2.92),.2,M(P[(s+2)%8],.4),e,sc=(.12,1,1),sub=2); oico((-3.95,s*.62,2.92),.11,M('#F4F1EA',.4),e,sc=(.12,1,1),sub=2)
    obox((-3.92,0,3.4),(.01,.85,.02),M('#F2C14E',.4),0,e)
    return dict(root=e,wheels=W,r=.62,tail=TL)
# ================================================================ the donkey cart
def donkey_cart(x,y,rotz,name='gadha'):
    """local +x forward: a grey cartoon donkey (big head, long ears, white muzzle) pulling a two-wheel cart of cabbages and sacks"""
    e=empty((x,y,0),rot=(0,0,R(rotz))); e.name=name; gr=M('#8C8782',.85,kind='fabric',sc=.3); dk=M('#3E3a36',.8); wh=M('#ECE8E0',.85); pk=M('#D89A98',.8)
    body=empty((1.6,0,1.2),e); obox((0,0,0),(.78,.3,.33),gr,.22,body); obox((0,0,-.2),(.6,.26,.14),wh,.1,body); obox((0,0,.33),(.66,.035,.012),dk,0,body)
    obox((.52,0,.0),(.045,.32,.35),M('#C8372D',.6),.02,body); obox((.2,0,.34),(.3,.33,.03),M('#C8372D',.6),.02,body)
    nk=empty((.62,0,.15),body); obox((.08,0,.32),(.16,.15,.36),gr,.12,nk,rot=(0,R(30),0)); obox((-.07,0,.38),(.045,.035,.33),dk,.02,nk,rot=(0,R(30),0))
    hd=empty((.3,0,.66),nk); obox((.24,0,-.05),(.33,.15,.16),gr,.12,hd,rot=(0,R(25),0)); obox((.5,0,-.19),(.13,.145,.13),wh,.08,hd,rot=(0,R(25),0))
    for s_ in (-1,1):
        oico((.6,s_*.065,-.26),.028,dk,hd,sub=1); oico((.1,s_*.15,.07),.075,M('#FFFFFF',.3),hd,sc=(.7,.5,1),sub=2); oico((.14,s_*.185,.07),.036,M('#16171C',.2),hd,sub=1)
        obox((-.04,s_*.085,.36),(.05,.035,.25),gr,.03,hd,rot=(R(s_*-14),R(-12),0)); obox((-.02,s_*.105,.34),(.03,.015,.19),pk,.01,hd,rot=(R(s_*-14),R(-12),0))
    obox((.0,0,.17),(.07,.05,.05),dk,.02,hd)
    L=[]
    for (lx,ly) in ((.55,.18),(.55,-.18),(-.55,.18),(-.55,-.18)):
        lg=empty((lx,ly,-.2),body); obox((0,0,-.48),(.07,.07,.48),gr,.03,lg); obox((0,0,-.95),(.08,.08,.05),dk,.02,lg); L.append(lg)
    tail=empty((-.78,0,.15),body); obox((-.05,0,-.25),(.03,.03,.28),gr,.01,tail,rot=(0,R(15),0)); obox((-.12,0,-.55),(.06,.05,.1),dk,.03,tail)
    wd=M('#8A5A36',.65,kind='wood',sc=.5); obox((-.9,0,.95),(1.3,.85,.06),wd,.02,e)
    for s_ in (-1,1): obox((-.9,s_*.85,1.15),(1.3,.04,.2),wd,.01,e); obox((.85,s_*.36,1.02),(1.1,.03,.03),wd,0,e,rot=(0,R(-6),0))
    W=[]
    for s_ in (-1,1): w=empty((-.9,s_*.98,.62),e); ocyl((0,0,0),.62,.1,M('#3A2A1E',.7),w,rot=(R(90),0,0),seg=18); ocyl((0,0,0),.1,.14,M('#5A5E66',.5),w,rot=(R(90),0,0),seg=8); W.append(w)
    for k in range(7): oico((-1.6+k*.25,(-.4+(k%3)*.4),1.25),.24,M(['#7AA84A','#9AC86A','#D8C8A0'][k%3],.8),e,sc=(1,1,.8),sub=2)
    return dict(root=e,legs=L,head=hd,neck=nk,body=body,tail=tail,wheels=W,r=.62)
def donkey_trot(D,t,speed=1.0):
    for i,lg in enumerate(D['legs']): lg.rotation_euler=(0,R(24*math.sin(t*7*speed+(i%2)*pi+(i//2)*.7)),0)
    D['body'].location[2]=1.2+.03*abs(math.sin(t*7*speed)); D['tail'].rotation_euler=(R(18*math.sin(t*5)),0,0)
# ================================================================ GT Road in the fog
def road_lw(fogk=.95,fogd=20.0,seed=21,clear=0.0):
    """road along +y from y=-20 to 360. lanes x -4..4. fields both sides, trees, km stones, poles"""
    S=setup_world('lw_fog' if clear<.5 else 'lw_sun',shadow=40); fog(1.0,fogd,fogk,'#CFCFCB'); r=random.Random(seed)
    B.box((0,170,-.06),(60,200,.06),M('#5E8A3E',.9,kind='grass',sc=.4),0)
    B.box((0,170,.005),(4.2,200,.01),M('#46484C',.9,kind='asphalt',sc=.6),0)
    for s in (-1,1): B.box((s*4.6,170,.02),(.45,200,.02),M('#8A7A62',.95,kind='concrete',sc=.8),0)
    for y in range(-20,370,6): B.box((0,y,.016),(.08,1.4,.004),M('#F4F1EA',.7),0)
    for s in (-1,1): B.box((s*3.9,170,.016),(.06,200,.004),M('#F2C14E',.7),0)
    for k in range(70):
        y=-20+k*5.5; s=-1 if k%2 else 1
        tree(s*r.uniform(7,11),y+r.uniform(-1,1),r.uniform(1.0,1.5),seed=k) if False else neem(s*r.uniform(7.5,11),y+r.uniform(-1,1),s=r.uniform(.9,1.3),seed=k)
    for k in range(20): ke_pole(-5.6,-10+k*19,h=8.0)
    for k in range(19): wires_kw(-5.6,-5.6,-10+k*19,7.4,1,seed+k) if False else None
    for k,y in enumerate(range(10,360,45)):
        B.box((5.4,y,.45),(.28,.14,.45),M('#F4F1EA',.6),.08); B.box((5.4,y,.8),(.29,.145,.12),M('#E8C030',.6),.06)
        stext('GUJRANWALA',(5.4,y-.16,.55),.075,'#16171C'); stext('%d KM'%max(1,58-k*7),(5.4,y-.16,.4),.09,'#C8372D')
    for k in range(30): B.box((r.choice((-1,1))*r.uniform(14,30),r.uniform(-20,360),.4),(r.uniform(1,3),r.uniform(1,3),.4),M(r.choice(['#C8B060','#7AA84A','#9AB86A']),.9,kind='grass'),0)
    B.done('road_lw')
    return dict(S=S)
# ================================================================ Gujranwala
GSIGN=[]
def guj_lw(seed=31):
    """sunny roadside: WELCOME TO GUJRANWALA arch over the road (y=14), paratha dhaba on the right (x 7..12, y 2..8)"""
    S=setup_world('lw_sun',shadow=60); fog(40.0,140.0,.2,'#DDE6EE'); r=random.Random(seed)
    B.box((0,40,-.06),(70,80,.06),M('#8A8070',.95,kind='concrete',sc=.5),0)
    B.box((0,40,.005),(4.2,80,.01),M('#46484C',.9,kind='asphalt',sc=.6),0)
    for y in range(-20,120,6): B.box((0,y,.016),(.08,1.4,.004),M('#F4F1EA',.7),0)
    for s in (-1,1):
        B.box((s*5.6,14,4.0),(.6,.6,4.0),M('#C8372D',.6),.05); B.box((s*5.6,14,8.2),(.75,.75,.25),M('#F2C14E',.5),.05)
    B.box((0,14,7.0),(6.2,.4,1.0),M('#2E8A4A',.5),.06); B.box((0,13.58,7.0),(5.9,.02,.85),M('#F4F1EA',.5),0)
    stext('WELCOME TO GUJRANWALA',(0,13.55,7.25),.62,'#1E5A46'); stext('CITY OF PEHLWANS',(0,13.55,6.6),.42,'#C8372D')
    # the dhaba
    wd=M('#8A5A36',.65,kind='wood',sc=.5)
    B.box((11.5,6,1.8),(3.2,3.0,1.8),M('#E8DCC0',.85,kind='wall'),0); B.box((9.2,5.5,3.7),(2.8,3.2,.08),M('#C8372D',.8,kind='fabric'),.02,rot=(0,R(-6),0))
    for y in (3.0,8.0): B.cyl((6.6,y,1.8),.06,3.6,wd,seg=8)
    B.box((8.3,1.5,3.1),(2.6,.12,.45),M('#F2C14E',.6),.03); stext('PEHLWAN DHABA',(8.3,1.36,3.12),.4,'#C8372D')
    B.cyl((7.4,6.0,.6),.6,1.2,M('#C9A27A',.8,kind='concrete'),seg=16,r2=.48); B.cyl((7.4,6.0,1.22),.4,.05,M('#2A1A10',.6),seg=14)
    B.box((8.6,4.2,.5),(1.0,.5,.5),wd,.03); B.box((8.6,4.2,1.02),(1.05,.55,.03),M('#F4F1DE',.6),.01)
    for k,(x,y) in enumerate(((7.0,-1.0),(8.6,-1.6),(10.2,-1.0))):
        c=M(['#C8372D','#2B58C9','#2E8A4A'][k],.5); B.box((x,y,.48),(.24,.24,.04),c,.03)
        for sx in (-.2,.2):
            for sy in (-.2,.2): B.box((x+sx,y+sy,.24),(.025,.025,.24),c,0)
        B.box((x,y+.24,.78),(.24,.03,.3),c,.03)
    for k in range(12):
        s=r.choice((-1,1)); x=s*r.uniform(16,40); y=r.uniform(-15,90); h=r.choice((6,8,10,12))
        B.box((x,y,h/2),(r.uniform(3,6),r.uniform(3,6),h/2),M(r.choice(['#E2D6BC','#C9A27A','#D8B890','#B8865A']),.85,kind='wall'),0)
    for k in range(8): neem(r.choice((-1,1))*r.uniform(8,14),r.uniform(18,70),s=r.uniform(1,1.3),seed=k+40)
    for k,y in enumerate((20,27,34,41)):
        w=6.5; B.box((-8.2,y,3.4),(1.6,w/2-.1,3.4),M(['#E2D6BC','#C9A27A','#D8B890','#B8865A'][k],.85,kind='wall'),0)
        B.box((-6.55,y,1.3),(.05,w/2-.6,1.25),M('#8A9096',.4,metal=.6,kind='siding',sc=6),0); B.box((-6.45,y,3.0),(.18,w/2-.4,.32),M(['#C8372D','#2B58C9','#2E8A4A','#E8742A'][k],.5),.03)
        GSIGN.append((-6.25,y,3.0,['PEHLWAN SWEETS','GUJRANWALA CHARGHA','AKHARA GYM','PAYE HOUSE'][k]))
    for (x,y,rz) in ((3.2,-2.0,180),(4.4,-1.2,200)): motorbike((x,y,0),rz,'#16171C')
    B.box((7.4,6.0,1.15),(.02,.02,.02),M('#FF7A2A',.4,emit=6),0)
    B.done('guj_lw')
    for (x,y,z,txt) in GSIGN: stext(txt,(x,y,z),.22,'#F4F1EA',n=(1,0,0))
    GSIGN.clear()
    return dict(S=S)
