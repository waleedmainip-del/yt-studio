# Cast + props for "Who Will Ride the Bike?" (Lahore winter, project lw). Waleed keeps his fixed look (WALEED from cast_kz); everyone else is new.
# Lahori winter dress: shawls (loi), cardigans over kurtas, mufflers, monkey caps — different people from the Karachi film.
ABBU_L=dict(skin='#C0865A',hair='#1A1410',hairstyle='short',mustache='#1A1410',glasses=True,top='#E6DDC8',trim='#C8BCA0',kurta=True,shalwar=True,pants='#E6DDC8',
        jacket='#5A4632',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.55,brow_c='#16110C',h=1.04,wide=1.18)
AMMI_L=dict(skin='#D6A074',hair='#1A1210',hairstyle='bun',top='#8A2A3A',trim='#E6B93A',kurta=True,pants='#F2E6D2',dupatta='#2E4A7A',dupatta_trim='#E6B93A',
        lashes=True,earrings=True,shoes='#3A2418',sole='#1E140E',accent='#E6B93A',eye='#2A1A12',brow_t=1.35,h=.95,wide=1.1)
PHUPPO=dict(skin='#E2AE84',hair='#2A1610',hairstyle='long',highlights='#8A4A2A',top='#C2378A',trim='#F2C14E',kurta=True,pants='#F4E2EE',dupatta='#F2C14E',dupatta_trim='#C2378A',
        lashes=True,earrings=True,shades=True,shoes='#C2378A',sole='#7A1E56',accent='#F2C14E',eye='#2A1A12',brow_t=1.3,h=.93,wide=1.16)
AIZA=dict(skin='#DDA67C',hair='#1A1210',hairstyle='ponytail',cheeks=True,top='#5E9BD6',trim='#F4F1EA',kurta=True,pants='#F4F1EA',jacket='#1F2E5A',dupatta='#F4F1EA',
        lashes=True,shoes='#16171C',sole='#0E0E10',accent='#F4F1EA',eye='#2A1A12',brow_t=1.1,h=.7,wide=.98)
BILAL=dict(skin='#D49C70',hair='#16110C',hairstyle='fringe',glasses=True,top='#F4F5FA',trim='#C9CED8',stripe='#2B58C9',jacket='#22305A',pants='#5A5E68',
        shoes='#16171C',sole='#0E0E10',accent='#2B58C9',eye='#2A1A12',brow_t=1.2,h=1.0,wide=1.0)
PEHLWAN=dict(skin='#A8704A',hair='#1A1410',hairstyle='short',receding=True,mustache='#1A1410',top='#F4F1EA',trim='#D8D2C0',kurta=True,shalwar=True,pants='#F4F1EA',
        waistcoat='#2E6B3A',scarf='#C8372D',sandals='#5A3A22',eye='#2A1A12',brow_t=1.6,brow_c='#16110C',h=1.08,wide=1.38)
UNCLE_L=dict(skin='#B47C52',hair='#C9C9CF',hairstyle='short',receding=True,mustache='#C9C9CF',top='#D8CBB0',trim='#B8A888',kurta=True,shalwar=True,pants='#D8CBB0',
        jacket='#6A5038',scarf='#3A4A6A',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.3,brow_c='#B8B8C0',h=.98,wide=1.12)
CARTWALA=dict(skin='#94603C',hair='#1A1410',hairstyle='short',stache='#1A1410',topi='#E8E2D0',top='#7A6A4A',trim='#5A4A30',kurta=True,shalwar=True,pants='#7A6A4A',
        scarf='#8A6A3A',sandals='#3A2A1E',eye='#2A1A12',brow_t=1.35,h=.98,wide=1.06)
WINTER_L=['#5A4632','#7A1F2E','#2E4A7A','#3A5A3A','#8A6A3A','#4A4A52','#6A3A5A','#2A6A6A','#9A5A2A','#3A3A44']
def lahori_w(i,female=None):
    """a Lahori morning walker in winter: shawl / cardigan, maybe a muffler or a woolly cap"""
    r=random.Random(900+i); f=(i%3==1) if female is None else female; sk=r.choice(['#C58C5E','#B98056','#D29A6C','#9E6A44','#E0AA84','#A8744E'])
    c=dict(skin=sk,hair=r.choice(['#15110E','#2A1B14','#3A2418','#C9C9CF']),eye='#2A1A12',brow_t=r.uniform(1.1,1.45),h=r.uniform(.94,1.04),wide=r.uniform(1.0,1.15),
           top=r.choice(['#E6DDC8','#D8CBB0','#F4F1EA','#8A8070','#5A6A7A']),kurta=True,jacket=r.choice(WINTER_L),pants=r.choice(['#E6DDC8','#D8CBB0','#3A3D47','#F4F1EA']),
           sandals=r.choice(['#3A2A1E','#5A3A22']))
    if f: c.update(hairstyle=r.choice(['long','bun','ponytail']),lashes=True,earrings=r.random()<.6,dupatta=r.choice(WINTER_L),dupatta_trim='#E6B93A')
    else:
        c.update(hairstyle=r.choice(['short','fringe','quiff','curly']),shalwar=True)
        if r.random()<.5: c['mustache']=c['hair']
        if r.random()<.5: c['scarf']=r.choice(WINTER_L)
    return {k:v for k,v in c.items() if v is not None}
# ---------------------------------------------------------------- props (all parented)
def shawl_on(H,col='#6A5038',col2='#E6B93A',name='shawl'):
    """a woollen loi wrapped over both shoulders and down the back"""
    u=H['u']; e=empty((0,0,0),H['root']); e.name=name; m=M(col,.95,kind='fabric',sc=.5); t=M(col2,.9,kind='fabric')
    obox((0,.12*u,3.95*u),(1.12*u,.52*u,.18*u),m,.12*u,e); obox((0,.56*u,3.0*u),(1.08*u,.08*u,1.05*u),m,.06*u,e)
    for s in (-1,1): obox((s*1.12*u,.0,3.15*u),(.16*u,.5*u,.95*u),m,.07*u,e); obox((s*1.12*u,0,2.16*u),(.17*u,.51*u,.05*u),t,.02*u,e)
    obox((0,.64*u,1.98*u),(1.09*u,.09*u,.05*u),t,.02*u,e); return e
def towel_on(H,col='#F4F1EA',col2='#5E9BD6'):
    u=H['u']; e=empty((0,0,0),H['root']); m=M(col,.95,kind='fabric',sc=.3)
    obox((0,0,4.0*u),(1.05*u,.5*u,.12*u),m,.1*u,e)
    for s in (-1,1): obox((s*.55*u,-.52*u,3.35*u),(.26*u,.06*u,.7*u),m,.05*u,e); obox((s*.55*u,-.55*u,2.7*u),(.27*u,.065*u,.05*u),M(col2,.9),.02*u,e)
    return e
def shades_prop(H,name='shadesp'):
    u=H['u']; e=empty((0,0,0),H['head']); e.name=name; bk=M('#0E0E12',.15,spec=1.0)
    for s in (-1,1): obox((s*.3*u,-.64*u,.66*u),(.22*u,.04*u,.13*u),bk,.04*u,e)
    obox((0,-.64*u,.72*u),(.55*u,.03*u,.03*u),bk,0,e); return e
def ear_ice(H):
    """two blocks of ice on the ears of a frozen bike driver"""
    u=H['u']; e=empty((0,0,0),H['head']); m=M('#CFEFFF',.08,spec=1.0,alpha=.75,emit=.15)
    for s in (-1,1): obox((s*.82*u,0,.6*u),(.16*u,.24*u,.28*u),m,.05*u,e,rot=(0,0,R(s*8)))
    for k in range(4): obox(((-.3+k*.2)*u,-.66*u,.3*u),(.03*u,.02*u,.12*u),m,.01*u,e)
    return e
def halwa_bowl(e,s=1.0,empty=False):
    """gajar ka halwa in a glass bowl, nuts on top (empty=True: licked clean, a few orange smears)"""
    g=M('#E8F2F4',.05,spec=1.0,alpha=.45); ocyl((0,-.1*s,.08*s),.2*s,.16*s,g,e,rot=(0,0,0),seg=20,r2=.14*s)
    if empty:
        ocyl((0,-.1*s,.02*s),.13*s,.01*s,M('#E0612A',.6),e,rot=(0,0,0),seg=16)
        for k in range(3): obox(((-.08+k*.08)*s,-.1*s,.09*s),(.02*s,.01*s,.03*s),M('#E86A2E',.6),.005,e)
        return
    ocyl((0,-.1*s,.15*s),.18*s,.05*s,M('#E0612A',.6,kind='fabric',sc=2),e,rot=(0,0,0),seg=20); oico((0,-.1*s,.18*s),.16*s,M('#E86A2E',.65),e,sc=(1,1,.32),sub=2)
    r=random.Random(5)
    for k in range(9): a=k*2.4; rr=.03+.1*r.random(); oico((math.cos(a)*rr*s,-.1*s+math.sin(a)*rr*s,.22*s),.018*s,M(['#E8D8B0','#7AA84A','#C9A27A'][k%3],.5),e,sc=(1.4,.8,.6),sub=1)
def perfume(e,s=1.0):
    ocyl((0,-.08*s,.05*s),.05*s,.14*s,M('#E86AA8',.05,spec=1.0,alpha=.7),e,rot=(0,0,0),seg=12); ocyl((0,-.08*s,.15*s),.02*s,.05*s,M('#D9B24A',.3,metal=.8),e,rot=(0,0,0),seg=8)
def mug_lota(e,s=1.0):
    ocyl((0,-.08*s,.03*s),.07*s,.12*s,M('#C9CED8',.25,metal=.85),e,rot=(0,0,0),seg=14,r2=.06*s); ocyl((.08*s,-.08*s,.06*s),.012*s,.08*s,M('#C9CED8',.25,metal=.85),e,rot=(0,R(90),0),seg=6)
def bag(e,col='#2B58C9',s=1.0):
    obox((0,-.05*s,-.25*s),(.22*s,.08*s,.28*s),M(col,.6,kind='fabric'),.04*s,e); obox((0,-.05*s,.04*s),(.05*s,.02*s,.06*s),M('#16171C',.5),.01*s,e)
def briefcase(e,s=1.0):
    obox((0,-.05*s,-.28*s),(.3*s,.08*s,.22*s),M('#3A2418',.5,kind='fabric'),.03*s,e); obox((0,-.05*s,-.04*s),(.08*s,.03*s,.03*s),M('#C9A24A',.3,metal=.8),.01*s,e)
def paratha_stack(e,n=8,s=1.0):
    ocyl((0,-.12*s,0),.36*s,.03*s,M('#C9CED8',.25,metal=.85),e,rot=(0,0,0),seg=24)
    for k in range(n): ocyl((.01*math.sin(k*2.1)*s,-.12*s,(.03+k*.045)*s),.3*s,.04*s,M(['#D9A24A','#C98A3A'][k%2],.7,kind='fabric',sc=3),e,rot=(0,0,0),seg=20)
def phone_lw(H,s=1):
    def b(e): obox((0,-.06,-.02),(.11,.015,.2),M('#16171C',.2,spec=.9),.02,e)
    return in_hand(H,s,b)
