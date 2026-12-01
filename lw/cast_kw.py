# Cast + props for "Everyone in Karachi is freezing at 22 degrees" (project kw). Waleed keeps his fixed look (WALEED from cast_kz).
# Everyone else is new. Karachi people dress for a polar expedition; Hasnain (Murree) wears a T-shirt and chappals.
ABBU_K=dict(skin='#B98056',hair='#3A3A40',hairstyle='short',receding=True,mustache='#3A3A40',top='#8A6A3A',trim='#6A4E2A',kurta=True,shalwar=True,pants='#8A6A3A',
        waistcoat='#3A4A6A',scarf='#7A1F2E',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.45,brow_c='#2A2A30',h=1.03,wide=1.14)
AMMI_K=dict(skin='#D29A6C',hair='#1E1612',hairstyle='bun',top='#2E7A6A',trim='#E6B93A',kurta=True,pants='#F4E9C8',jacket='#9A3A6A',dupatta='#E6B93A',dupatta_trim='#9A3A6A',
        lashes=True,earrings=True,shoes='#5A3A22',sole='#2A1A12',accent='#E6B93A',eye='#2A1A12',brow_t=1.35,h=.95,wide=1.08)
DADI_K=dict(skin='#C08A5E',hair='#ECECF0',hairstyle='bun',glasses=True,top='#E8E2D0',trim='#B8AE90',kurta=True,pants='#F4F1EA',dupatta='#6A5A8A',dupatta_trim='#E8E2D0',
        lashes=True,shoes='#E8E2D0',sole='#8A8070',accent='#6A5A8A',eye='#2A1A12',brow_t=1.15,brow_c='#C8C8CC',h=.88,wide=1.12)
HASNAIN=dict(skin='#E8B48E',hair='#4A2A18',hairstyle='curly',cheeks=True,top='#F2C14E',trim='#D9A230',stripe='#2B58C9',short=True,pants='#4A6A9A',sandals='#5A3A22',
        eye='#3A2A1A',brow_t=1.25,brow_c='#3A2214',h=1.02,wide=1.0)
UNCLE_K=dict(skin='#A8744E',hair='#2A1E16',hairstyle='short',mustache='#2A1E16',top='#1E2A5A',trim='#F4F1EA',stripe='#F4F1EA',jacket='#1E2A5A',pants='#1E2A5A',
        scarf='#C8372D',gloves='#F2C14E',shades=True,shoes='#F4F5FA',sole='#F0F1F5',accent='#C8372D',eye='#2A1A12',brow_t=1.4,h=1.0,wide=1.22)
ANDA_K=dict(skin='#9E6A44',hair='#15110E',hairstyle='short',stache='#15110E',topi='#E8E2D0',top='#5A6A7A',trim='#3A4A5A',kurta=True,shalwar=True,pants='#5A6A7A',
        scarf='#8A6A3A',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.35,h=.98,wide=1.08)
MURREE_F=dict(skin='#E0AA84',hair='#2A1B14',hairstyle='fringe',cheeks=True,top='#2E6B4F',trim='#1E4A36',jacket='#5A3A22',scarf='#C8372D',pants='#2A2C34',boots='#3A2A1E',
        eye='#2A1A12',brow_t=1.2,h=1.0,wide=1.04)
WINTER=['#7A1F2E','#2B58C9','#2E8A4A','#E8742A','#6A4C93','#16909E','#C8372D','#5A3A22','#3A4A6A','#D9A230']
def street_k(i,female=None):
    """a Karachi local dressed for the 'cold wave': jacket, muffler, maybe gloves / monkey cap"""
    r=random.Random(700+i); f=(i%3==1) if female is None else female; sk=r.choice(['#C58C5E','#B98056','#D29A6C','#9E6A44','#E0AA84','#A8744E'])
    c=dict(skin=sk,hair=r.choice(['#15110E','#2A1B14','#3A2418']),eye='#2A1A12',brow_t=r.uniform(1.1,1.45),h=r.uniform(.94,1.04),wide=r.uniform(.98,1.12),
           top=r.choice(WINTER),jacket=r.choice(WINTER),scarf=r.choice(WINTER),pants=r.choice(['#22283A','#3A3D47','#F4F1EA','#5A4A3A']),shoes=r.choice(['#16171C','#5A3A22','#F4F5FA']),sole='#2A2C34')
    if f: c.update(hairstyle=r.choice(['long','bun','ponytail']),kurta=True,lashes=True,earrings=r.random()<.6,dupatta=r.choice(WINTER),dupatta_trim='#F2C14E')
    else: c.update(hairstyle=r.choice(['short','fringe','quiff','curly']),mustache=c['hair'] if r.random()<.4 else None)
    if r.random()<.45: c['gloves']=r.choice(WINTER)
    c={k:v for k,v in c.items() if v is not None}; return c
# ---------------------------------------------------------------- winter gear on a character (all parented to the avatar)
def monkey_cap(H,col='#7A1F2E',big=1.0,dz=0.0,pom='#F4F1EA',name='mcap'):
    """knitted balaclava: dome + sides + back + chin band, face opening shows eyes and mouth. big>1 = the second cap over the first"""
    u=H['u']; hd=H['head']; km=M(col,.95,kind='fabric',sc=.6); e=empty((0,0,dz*u),hd); e.name=name
    def K(c,s,bv=.08): obox(tuple(v*u for v in c),tuple(v*u*big if i<2 else v*u*big for i,v in enumerate(s)),km,bv*u,e)
    K((0,.04,1.42*big),(.76,.76,.3),bv=.26); K((0,.04,1.22),(.76,.76,.12),bv=.06)
    for s in (-1,1): K((s*.71*big,.08,.6),(.09,.62,.72),bv=.06); K((s*.6*big,-.66*big,.62),(.1,.07,.4),bv=.04)
    K((0,.68*big,.6),(.74,.1,.72),bv=.06); K((0,-.66*big,1.06),(.72,.07,.1),bv=.04); K((0,-.66*big,.02),(.72,.07,.12),bv=.05); K((0,0,-.12),(.66,.66,.12),bv=.06)
    for k in range(5): obox(((-.6+k*.3)*u*big,(-.735*big)*u,1.06*u),(.03*u,.01*u,.08*u),M(shade(col,.75),.95),0,e)
    oico((0,.04*u,(1.78*big)*u),.2*u*big,M(pom,.95,kind='fabric'),e,sub=2)
    return e
def tiny_sweater(H,col='#8A1F2E',k=1.0):
    """the class-5 sweater: squeezed over the torso, sleeves stop above the elbow, belly showing"""
    u=H['u']; root=H['root']; m=M(col,.95,kind='fabric',sc=.5); e=empty((0,0,0),root); e.name='tinysw'
    obox((0,0,3.42*u),(1.04*u,.54*u,.6*u),m,.08*u,e); obox((0,-.56*u,3.0*u),(1.0*u,.02*u,.07*u),M(shade(col,.7),.9),0,e)
    for z_ in (3.3,3.55): obox((0,-.56*u,z_*u),(1.0*u,.012*u,.04*u),M('#F2C14E',.9),0,e)
    for s in (-1,1):
        a=empty((0,0,0),H['arm'][s]); obox((s*.5*u,0,-.42*u),(.54*u,.54*u,.42*u),m,.08*u,a); a.name='tinysl%d'%s; e['sl%d'%s]=a.name
    return e
def muffler_big(H,col='#C8372D'):
    """an enormous wrap muffler up to the nose (the Murree ending)"""
    u=H['u']; m=M(col,.95,kind='fabric',sc=.5); e=empty((0,0,0),H['head'])
    for k in range(3): obox((0,0,(.12+k*.17)*u),((.75+.03*k)*u,(.75+.03*k)*u,.11*u),m,.08*u,e)
    obox((.35*u,-.78*u,-.5*u),(.18*u,.06*u,.55*u),m,.05*u,e); obox((.35*u,-.8*u,-1.05*u),(.2*u,.07*u,.06*u),M(shade(col,.7),.9),.02*u,e)
    return e
def blanket_on(H,col='#2B58C9',col2='#F2C14E'):
    """a razai thrown over the shoulders like a cape (back + sides), head out"""
    u=H['u']; m=M(col,.95,kind='fabric',sc=.4); m2=M(col2,.9,kind='fabric',sc=.4); e=empty((0,0,0),H['root'])
    obox((0,.62*u,2.6*u),(1.28*u,.12*u,1.55*u),m,.12*u,e); obox((0,0,4.12*u),(1.3*u,.66*u,.14*u),m,.12*u,e)
    for s in (-1,1): obox((s*1.22*u,0,3.1*u),(.12*u,.66*u,1.0*u),m,.1*u,e); obox((s*1.22*u,-.67*u,3.1*u),(.12*u,.02*u,1.0*u),m2,0,e)
    return e
def vicks(e,s=1.0):
    ocyl((0,0,0),.07*s,.09*s,M('#1E5AA8',.25,spec=.8),e,rot=(R(90),0,0),seg=14); ocyl((0,0,-.055*s),.075*s,.03*s,M('#2A8A3A',.35),e,rot=(R(90),0,0),seg=14)
def glass_milk(e,s=1.0,col='#F2C14E'):
    ocyl((0,0,0),.055*s,.16*s,M('#DDEBF2',.05,spec=1.0,alpha=.45),e,rot=(R(90),0,0),seg=12); ocyl((0,0,-.01*s),.048*s,.13*s,M(col,.4,emit=.1),e,rot=(R(90),0,0),seg=12)
def icecream(e,s=1.0):
    ocyl((0,0,.07*s),.06*s,.16*s,M('#C98A4A',.8),e,rot=(R(180),0,0),seg=10,r2=.008); oico((0,0,.17*s),.07*s,M('#F6E0C8',.5),e,sub=2); oico((0,.02*s,.23*s),.055*s,M('#E86A9A',.5),e,sub=2)
def thermos(e,s=1.0):
    ocyl((0,0,0),.06*s,.3*s,M('#C8372D',.3,metal=.4),e,rot=(R(90),0,0),seg=12); ocyl((0,0,-.17*s),.05*s,.05*s,M('#C9CED8',.25,metal=.9),e,rot=(R(90),0,0),seg=12)
def hotbottle(e,s=1.0):
    obox((0,0,0),(.12*s,.05*s,.17*s),M('#E8742A',.5),.05*s,e); ocyl((0,0,-.2*s),.035*s,.06*s,M('#3A3A40',.4),e,rot=(R(90),0,0),seg=8)
def soup_bowl(e,s=1.0):
    ocyl((0,0,0),.12*s,.08*s,M('#F4F1EA',.3),e,rot=(R(90),0,0),seg=16,r2=.08*s); ocyl((0,0,-.035*s),.11*s,.01,M('#D9811A',.5),e,rot=(R(90),0,0),seg=16)
def jacket_held(e,s=1.0,col='#3A4A6A'):
    obox((0,0,-.25*s),(.32*s,.06*s,.38*s),M(col,.9,kind='fabric'),.05*s,e)
def phone_screen(e,lines,col='#2B6FD8',s=1.0,icon='snow'):
    """phone with a big readable app screen. lines = [(text,size,colour,dz)] in phone units; returns the phone root"""
    obox((0,0,0),(.13*s,.012*s,.25*s),M('#16171C',.2,spec=.9),.02*s,e); obox((0,-.013*s,0),(.12*s,.002,.235*s),M(col,.35,emit=1.8),.004,e)
    for body,sz,c,dz in lines:
        o=text(body,(0,-.017*s,dz*s),(0,-1,0),sz*s,M(c,.4,emit=2.4),ex=.0015,parent=e)
    if icon=='snow':
        sm=M('#FFFFFF',.4,emit=2.6)
        for a in range(3): obox((0,-.017*s,.135*s),(.004*s,.0015,.05*s),sm,0,e,rot=(0,R(a*60),0))
    return e
