# Cast + costume kit for "Karachi family vs Quetta, minus 8" (project qw). Waleed keeps his fixed look (WALEED from cast_kz).
# The Karachi family from the 22-degrees film returns in new clothes; everyone in Quetta is new.
ABBU_Q=dict(ABBU_K,top='#DCD6C4',trim='#BDB59C',pants='#DCD6C4',waistcoat='#4A3A2A',scarf='#2E4A7A')
AMMI_Q=dict(AMMI_K,top='#6E3A8A',trim='#F2C14E',jacket='#2E6B4F',dupatta='#F2C14E',dupatta_trim='#6E3A8A',accent='#F2C14E')
DADI_Q=dict(DADI_K,top='#E6D6DE',trim='#B898A8',dupatta='#3A6A7A',dupatta_trim='#E8E2D0',accent='#3A6A7A')
def light(C,**k):
    """the same person at home in Karachi: no jacket / scarf / waistcoat / gloves"""
    c=dict(C); [c.pop(q,None) for q in ('jacket','scarf','gloves','waistcoat')]; c.update(k); return c
ZARAK=dict(skin='#E4B890',hair='#1A1410',hairstyle='short',mustache='#1A1410',top='#F1ECDD',trim='#D8D0B8',kurta=True,shalwar=True,pants='#F1ECDD',
        waistcoat='#7A1F2E',sandals='#5A3A22',eye='#3A2A1A',brow_t=1.3,brow_c='#16110C',cheeks=True,h=1.05,wide=1.02)
AGHA=dict(skin='#D9A77E',hair='#E8E8EA',hairstyle='old',beard='#F1F1F1',mustache='#E4E4E6',turban='#F4F1EA',top='#E9E4D4',trim='#C9C2AA',kurta=True,shalwar=True,pants='#E9E4D4',
        waistcoat='#2A3A2E',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.25,brow_c='#D8D8DC',h=1.03,wide=1.14)
SAJJIW=dict(skin='#B8845A',hair='#15110E',hairstyle='short',mustache='#15110E',top='#9AA8B0',trim='#7A8890',kurta=True,shalwar=True,pants='#9AA8B0',apron='#F4F1EA',
        sandals='#3A2A1E',eye='#2A1A12',brow_t=1.5,brow_c='#16110C',h=1.0,wide=1.2)
GROOM_Q=dict(skin='#DDAE86',hair='#15110E',hairstyle='short',beard='#15110E',mustache='#15110E',turban='#B8232E',kalgi=True,garland=True,top='#F4EBD0',trim='#D9B24A',kurta=True,shalwar=True,
        pants='#F4EBD0',waistcoat='#D9B24A',shoes='#5A3A22',sole='#2A1A12',eye='#2A1A12',brow_t=1.3,h=1.04,wide=1.04)
QCOL=['#F1ECDD','#D9D2BC','#8FA8B8','#6A7A8A','#8A9A7A','#C9B48A','#5A6A8A','#A89A8A','#E6DCC6','#7A8A9A']
QWC=['#7A1F2E','#2A3A2E','#3A2A4A','#5A3A22','#1E2A4A','#4A4A52','#6A2A2A','#2A4A5A']
QSH=['#8A6A4A','#5A4632','#9A8A70','#55555E','#6A5038','#3A4A6A','#7A6A5A','#A89878']
QFC=['#B8232E','#1E6A5A','#7A2A8A','#C2378A','#2B58C9','#D9811A','#2E8A4A','#8A1F5A']
def quetta_c(i,female=None,kid=False):
    """a Quetta wedding guest: shalwar kameez + waistcoat (men), bright embroidered dress + chadar (women)"""
    r=random.Random(1300+i); f=(i%4==1) if female is None else female; sk=r.choice(['#E4B890','#D9A77E','#C99670','#E8C09A','#BE8E66','#D2A27A'])
    c=dict(skin=sk,eye='#2A1A12',brow_t=r.uniform(1.15,1.45),h=(r.uniform(.66,.76) if kid else r.uniform(.96,1.06)),wide=r.uniform(1.0,1.14),kurta=True)
    if f:
        col=r.choice(QFC); c.update(hair=r.choice(['#15110E','#2A1B14','#3A2418']),hairstyle=r.choice(['long','bun','ponytail']),top=col,trim='#F2C14E',pants=r.choice(['#F4F1EA',shade(col,.7),'#2A2C34']),
            dupatta=r.choice(['#F2C14E','#F4F1EA','#E86AA8','#6FC3D8']),dupatta_trim='#F2C14E',lashes=True,earrings=True,shoes=r.choice(['#5A3A22','#B8232E','#16171C']),sole='#2A1A12')
        if not kid: c['h']=r.uniform(.9,.97)
    else:
        col=r.choice(QCOL); hc=r.choice(['#15110E','#2A1B14','#3A2418','#D0D0D4'])
        c.update(hair=hc,hairstyle=r.choice(['short','fringe','short']),top=col,trim=shade(col,.82),pants=col,shalwar=True,sandals=r.choice(['#3A2A1E','#5A3A22']))
        if not kid:
            if r.random()<.75: c['waistcoat']=r.choice(QWC)
            q=r.random()
            if q<.45: c['beard']=hc; c['mustache']=hc
            elif q<.8: c['mustache']=hc
            if hc=='#D0D0D4': c['hairstyle']='old'; c['brow_c']='#C8C8CC'
    return c
def pakol(H,col='#8A7A5A',name='pakol'):
    """flat woollen cap with a rolled rim"""
    u=H['u']; e=empty((0,0,0),H['head']); e.name=name
    obox((0,.02*u,1.4*u),(.7*u,.7*u,.11*u),M(col,.95,kind='fabric',sc=.6),.09*u,e); obox((0,.02*u,1.26*u),(.75*u,.75*u,.09*u),M(shade(col,.84),.95,kind='fabric',sc=.6),.08*u,e); return e
def qp(i,x,y,rz,name,female=None,kid=False,shawl=None,cap=None):
    """build a Quetta guest at a mark; men get a shawl and/or a pakol by seed"""
    C=quetta_c(i,female,kid); H=mk(C,x,y,rz,name); r=random.Random(77+i); fem=C.get('lashes')
    if not fem and not kid:
        if (shawl if shawl is not None else r.random()<.6): shawl_on(H,QSH[i%8],'#E6DCC6',name+'sh')
        if not C.get('turban') and (cap if cap is not None else r.random()<.55): pakol(H,QSH[(i*3+1)%8],name+'pk')
    H['mark']=(x,y,rz); return H
# ---------------------------------------------------------------- "everything they owned": Karachi winter armour
def puffer(H,col,col2=None,name='puff'):
    """a huge quilted puffer over everything: stacked torso rolls, fat sleeve rolls, collar up to the chin"""
    u=H['u']; m=M(col,.55,kind='fabric',sc=.4,spec=.45); m2=M(col2 or shade(col,.72),.5); e=empty((0,0,0),H['root']); e.name=name
    for i in range(4): obox((0,0,(2.3+i*.47)*u),((1.2+.06*(1.5-abs(i-1.5)))*u,(.72+.04*(1.5-abs(i-1.5)))*u,.26*u),m,.15*u,e)
    obox((0,0,4.13*u),(.78*u,.66*u,.15*u),m,.12*u,e); obox((0,-.79*u,3.0*u),(.035*u,.02*u,.95*u),m2,0,e)
    for s in (1,-1):
        a=empty((0,0,0),H['arm'][s]); a.name=name+'sl%d'%s
        for i in range(3): obox((s*.5*u,0,(-.28-i*.48)*u),(.62*u,.62*u,.25*u),m,.15*u,a)
        obox((s*.5*u,0,-1.6*u),(.55*u,.55*u,.07*u),m2,.03*u,a)
    return e
def starfish(H,t,k=1.0,ang=42):
    """arms that cannot bend: held stiffly out to the sides, wobbling a little"""
    for s in (1,-1): H['arm'][s].rotation_euler=(R(3*math.sin(t*3+s)),R(-s*(ang+3*math.sin(t*2.3+s))*k),0)
def waddle(H,t,amp=5.0,f=7.0):
    H['root'].rotation_euler[1]=R(amp*math.sin(t*f+H['seed']))
def karachi_armour(H,col,caps=('#7A1F2E',),muff=None,glove='#2A2C30',blanket=None,name='ka'):
    """puffer + stacked monkey caps (+ muffler, gloves, blanket cape). returns dict of the parts"""
    P=dict(puff=puffer(H,col,name=name+'pf'),caps=[])
    for k,c in enumerate(caps): P['caps'].append(monkey_cap(H,c,big=1.0+.13*k,dz=.0,name=name+'mc%d'%k))
    if muff: P['muff']=muffler_low(H,muff)
    if glove: P['gloves']=gloves_on(H,glove)
    if blanket: P['blanket']=blanket_on(H,blanket[0],blanket[1])
    return P
def razai_wrap(H,col='#B8232E',col2='#E6B93A',name='rz'):
    """Dadi wrapped head to toe in a razai. From the front it looks like a bride under a red veil.
    returns dict(root=..., veil=hinge empty: rotate x negative to lift the veil off the face)"""
    u=H['u']; m=M(col,.9,kind='fabric',sc=.35); t=M(col2,.5,metal=.4); e=empty((0,0,0),H['root']); e.name=name
    obox((0,.05*u,2.15*u),(1.5*u,.95*u,2.1*u),m,.3*u,e)                                  # body cone
    for z_ in (.35,1.0): obox((0,.05*u,z_*u),(1.52*u,.97*u,.06*u),t,.02*u,e)             # gold bands near the hem
    hd=empty((0,0,0),H['head'])                                                            # hood round the head, open at the face
    obox((0,.05*u,1.5*u),(.86*u,.82*u,.12*u),m,.1*u,hd); obox((0,.8*u,.7*u),(.86*u,.1*u,.8*u),m,.08*u,hd); obox((0,.05*u,-.14*u),(.86*u,.82*u,.1*u),m,.08*u,hd)
    for s in (-1,1): obox((s*.77*u,.05*u,.7*u),(.1*u,.82*u,.8*u),m,.08*u,hd)
    hg=empty((0,-.8*u,1.56*u),H['head']); hg.name=name+'veil'
    obox((0,-.03*u,-.85*u),(.84*u,.04*u,.88*u),m,.03*u,hg); obox((0,-.08*u,-1.62*u),(.84*u,.02*u,.07*u),t,0,hg)
    for k in range(5): oico(((-.6+k*.3)*u,-.08*u,-.9*u),.05*u,t,hg,sub=1)
    return dict(root=e,hood=hd,veil=hg)
def razai_cape(H,col='#B8232E',col2='#E6B93A',name='rzc'):
    """the same razai thrown open: hood + shoulders + back, arms free"""
    u=H['u']; m=M(col,.9,kind='fabric',sc=.35); t=M(col2,.5,metal=.4); e=empty((0,0,0),H['root']); e.name=name
    obox((0,.8*u,2.3*u),(1.38*u,.14*u,2.0*u),m,.12*u,e); obox((0,.3*u,4.22*u),(1.3*u,.6*u,.15*u),m,.12*u,e)
    for z_ in (.5,1.0): obox((0,.82*u,z_*u),(1.4*u,.15*u,.06*u),t,.02*u,e)
    hd=empty((0,0,0),H['head']); obox((0,.05*u,1.5*u),(.86*u,.82*u,.12*u),m,.1*u,hd); obox((0,.8*u,.7*u),(.86*u,.1*u,.8*u),m,.08*u,hd)
    for s in (-1,1): obox((s*.77*u,.3*u,.7*u),(.1*u,.56*u,.8*u),m,.08*u,hd)
    obox((0,-.72*u,1.5*u),(.86*u,.04*u,.06*u),t,.01,hd)
    return e
def pillow_belly(H,col='#F2E6D0'):
    u=H['u']; e=empty((0,0,0),H['root']); obox((0,-.95*u,2.9*u),(.8*u,.26*u,.6*u),M(col,.9,kind='fabric',sc=.4),.2*u,e)
    obox((0,-.9*u,2.9*u),(1.3*u,.06*u,.06*u),M('#8A6A4A',.8),.01,e); return e
def breath(H,t0=0.0,t1=30.0,every=1.7,size=.06,ph=None):
    """visible breath in the cold: faint puffs drifting forward and down from the mouth every `every` seconds (stateless)"""
    ph=(H['seed']%every) if ph is None else ph; m=M('#F4F8FC',.9,alpha=.2); n=int((t1-t0)/every)+1
    for i in range(n):
        ts=t0+ph+i*every
        for j in range(3):
            o=oico((0,0,-60),1.0,m,sub=2); o.scale=(0,0,0)
            def fn(o,t,ts=ts,j=j):
                q=(t-ts-j*.07)/.9
                if q<=0 or q>=1: o.scale=(0,0,0); return
                p=mouthw(H,1.25,-.62)+fwdv(H)*(.5*q)+Vector((0,0,-.12*q+.03*j)); g=size*(.5+1.5*q)*math.sin(pi*q)**.5; o.location=p; o.scale=(g,g,g*.8)
            fx.add(o,fn)
def muffler_low(H,col='#C8372D'):
    """a thick muffler round the neck and chin only: the mouth stays visible"""
    u=H['u']; m=M(col,.95,kind='fabric',sc=.5); e=empty((0,0,0),H['head'])
    for k in range(2): obox((0,0,(-.14+k*.17)*u),((.74+.03*k)*u,(.74+.03*k)*u,.1*u),m,.08*u,e)
    obox((.35*u,-.76*u,-.62*u),(.17*u,.06*u,.5*u),m,.05*u,e); obox((.35*u,-.78*u,-1.14*u),(.19*u,.07*u,.06*u),M(shade(col,.7),.9),.02*u,e); return e
def chin_beard(H,col='#1A1410'):
    """short trimmed beard along the jaw (below the mouth) + sideburns"""
    u=H['u']; fy=-.62*u-.004; m=M(col,.7)
    obox((0,fy,.07*u),(.52*u,.012,.085*u),m,.01,H['head'])
    for s in (-1,1): obox((s*.5*u,fy,.3*u),(.07*u,.012,.24*u),m,.01,H['head']); obox((s*.625*u,-.3*u,.2*u),(.012,.3*u,.2*u),m,.005,H['head'])
# ---------------------------------------------------------------- props
def wedding_card(e,s=1.0,open_=None):
    """gold-edged wedding card lying flat (text faces +z). e = parent empty at the card centre"""
    obox((0,0,0),(.36*s,.25*s,.012*s),M('#F6ECD2',.45),.01*s,e); obox((0,0,.006*s),(.33*s,.22*s,.008*s),M('#B8232E',.5),.006*s,e)
    for q in (-1,1): obox((0,q*.2*s,.016*s),(.3*s,.008*s,.003*s),M('#E6B93A',.3,metal=.8),0,e)
    o=text('SHAADI MUBARAK',(0,.09*s,.018*s),(0,-1,0),.062*s,M('#F6D878',.3,metal=.6,emit=.4),ex=.002,parent=e); o.rotation_euler=(0,0,0)
    o2=text('QUETTA',(0,-.03*s,.018*s),(0,-1,0),.12*s,M('#FFFFFF',.4,emit=.6),ex=.002,parent=e); o2.rotation_euler=(0,0,0)
    o3=text('DECEMBER  -  OUTDOOR',(0,-.14*s,.018*s),(0,-1,0),.045*s,M('#F6D878',.3,emit=.4),ex=.002,parent=e); o3.rotation_euler=(0,0,0)
    return e
def suitcase(x,y,rz=0,col='#2B58C9',s=1.0,open_=False):
    e=empty((x,y,0),rot=(0,0,R(rz))); m=M(col,.45,spec=.5)
    obox((0,0,.22*s),(.62*s,.42*s,.22*s),m,.06*s,e)
    lid=empty((0,.42*s,.44*s),e); obox((0,-.42*s,.07*s),(.62*s,.42*s,.07*s),m,.05*s,lid); obox((0,-.84*s,.07*s),(.14*s,.02*s,.03*s),M('#C9CED8',.3,metal=.8),.01,lid)
    return dict(root=e,lid=lid)
def milk_bottle(e,s=1.0,frozen=False):
    g=M('#E8F4FA',.05,spec=1.0,alpha=.5 if not frozen else .95,emit=.1 if frozen else 0)
    ocyl((0,0,.16*s),.07*s,.32*s,M('#FBFBF6',.4) if not frozen else M('#DCEFFC',.12,spec=1.0,emit=.2),e,rot=(0,0,0),seg=14); ocyl((0,0,.36*s),.04*s,.1*s,g,e,rot=(0,0,0),seg=10); ocyl((0,0,.43*s),.045*s,.04*s,M('#2B58C9',.5),e,rot=(0,0,0),seg=10)
    if frozen:
        for k in range(5): obox(((-.06+k*.03)*s,-.06*s,(.05+.05*(k%3))*s),(.012*s,.012*s,.05*s),M('#EAF6FF',.1,spec=1.0,emit=.3),0,e)
def kulfi_chai(e,s=1.0):
    """a cup-shaped block of frozen chai on a spoon handle"""
    ocyl((0,-.07,.2*s),.07*s,.15*s,M('#B5713A',.25,spec=.9,emit=.15),e,rot=(R(180),0,0),seg=14,r2=.052*s); ocyl((0,-.07,.06*s),.012*s,.16*s,M('#C9CED8',.3,metal=.8),e,rot=(0,0,0),seg=6)
    for k in range(3): obox(((-.03+k*.03)*s,-.07-.06*s,(.16+.03*k)*s),(.008*s,.008*s,.03*s),M('#EAF6FF',.1,spec=1.0,emit=.3),0,e)
def icicle(e,s=1.0,n=1):
    m=M('#D6EEFF',.06,spec=1.0,alpha=.82,emit=.22)
    ocyl((0,0,-.22*s),.05*s,.44*s,m,e,rot=(R(180),0,0),seg=8,r2=.008*s)
def ice_cup(e,s=1.0,col='#F6E0C8'):
    ocyl((0,-.07,.06*s),.06*s,.11*s,M('#F4F1EA',.5),e,rot=(R(180),0,0),seg=12,r2=.045*s); oico((0,-.07,.14*s),.062*s,M(col,.5),e,sub=2); oico((0,-.06,.2*s),.045*s,M('#E86A9A',.5),e,sub=2)
    obox((.03*s,-.07,.24*s),(.006*s,.006*s,.06*s),M('#C8372D',.5),0,e,rot=(0,R(20),0))
def hot_bottle_q(e,s=1.0): hotbottle(e,s)
