# ================================================================ OUII sample — textures, loaded fries, the branch (built from the client's photos)
TEX='/home/claude/bunty/tex/'; WM_AR=613/1332
_IM={}
def img_mat(path,emit=0.0,alpha=False,rough=.6,spec=.3):
    k=(path,emit,alpha,rough,spec)
    if k in _IM: return _IM[k]
    m=bpy.data.materials.new('img'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path,check_existing=True); t.extension='REPEAT'
    nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    if emit: nt.links.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    if alpha: nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']); m.blend_method='CLIP'; m.alpha_threshold=.5; m.shadow_method='CLIP'
    _IM[k]=m; return m
def img_plane(name,loc,w,h,n=(0,-1,0),emit=0.0,parent=None,alpha=False,rough=.6,tile=(1,1),rot=None,spec=.3):
    me=bpy.data.meshes.new('ip'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='uv')
    for i,c in enumerate(((0,0),(tile[0],0),(tile[0],tile[1]),(0,tile[1]))): uv.data[i].uv=c
    o=bpy.data.objects.new('ip',me); o.location=loc; o.rotation_euler=rot if rot is not None else (0,0,math.atan2(n[0],-n[1])); _col.objects.link(o)
    me.materials.append(img_mat(TEX+name if '/' not in name else name,emit,alpha,rough,spec))
    if parent: o.parent=parent
    return o
def frustum_uv(r0,r1,z0,z1,seg,mat,parent=None,loc=(0,0,0),smooth=True):
    """open cone wall; u=.25 faces -y (front), u=.75 faces +y"""
    vs=[(r0*math.cos(2*pi*i/seg-pi),r0*math.sin(2*pi*i/seg-pi),z0) for i in range(seg)]+[(r1*math.cos(2*pi*i/seg-pi),r1*math.sin(2*pi*i/seg-pi),z1) for i in range(seg)]
    fs=[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]
    me=bpy.data.meshes.new('fr'); me.from_pydata(vs,[],fs); uv=me.uv_layers.new(name='uv')
    for p in me.polygons:
        i=p.index
        for li,c in zip(p.loop_indices,((i/seg,0),((i+1)/seg,0),((i+1)/seg,1),(i/seg,1))): uv.data[li].uv=c
        p.use_smooth=smooth
    o=bpy.data.objects.new('fr',me); o.location=loc; _col.objects.link(o); me.materials.append(mat)
    if parent: o.parent=parent
    return o
def annulus(r0,r1,z,seg,mat,parent=None):
    vs=[(r0*math.cos(2*pi*i/seg),r0*math.sin(2*pi*i/seg),z) for i in range(seg)]+[(r1*math.cos(2*pi*i/seg),r1*math.sin(2*pi*i/seg),z) for i in range(seg)]
    fs=[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]
    me=bpy.data.meshes.new('an'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('an',me); _col.objects.link(o); me.materials.append(mat)
    if parent: o.parent=parent
    return o
def dup(e,parent=None,loc=None,rz=None,s=None):
    """linked copy of a prop built under an empty"""
    n=bpy.data.objects.new('d',None); _col.objects.link(n)
    for c in e.children:
        c2=c.copy(); _col.objects.link(c2); c2.parent=n
    if parent: n.parent=parent
    if loc is not None: n.location=loc
    if rz is not None: n.rotation_euler=(0,0,R(rz))
    if s is not None: n.scale=(s,s,s)
    return n
def adopt(objs,e):
    for o in objs: o.parent=e
    return e
ORANGE='#F06A22'; OBLUE='#1E76DE'; BOWLC='#E8A030'
# ---------------------------------------------------------------- the loaded fries (from the product photo: thick fries, crispy chicken, cheese drizzle, olive rings, mushroom slices, red crumbs)
BR_T=.27; BR_B=.208; BH_=.25
def fries_bowl(hero=False,seed=1,food=True,eaten=0.0):
    e=empty((0,0,0)); r=random.Random(seed); Bb=Batch()
    WHT=M('#F4F1EA',.55); FRY=M('#DB9C32',.55,kind='fabric',spec=.25,sc=.5); FRY2=M('#E6B146',.55,kind='fabric',spec=.25,sc=.5); FRYD=M('#C28226',.6,kind='fabric',spec=.2,sc=.5)
    CH=M('#C9873A',.8,kind='scales',sc=2.4,spec=.2); CH2=M('#B8722C',.8,kind='scales',sc=2.4,spec=.2); CHZ=M('#F5CF5C',.25,spec=.6)
    OLV=M('#1A181B',.22,spec=.8); OLH=M('#A8782A',.5); MSH=M('#BBA890',.6); MSHD=M('#8C735C',.65); RED=[M('#D9402A',.6),M('#E9642C',.6),M('#C4301E',.6)]
    seg=48 if hero else 28
    frustum_uv(BR_B,BR_T,0,BH_,seg,img_mat(TEX+'bowl.png',rough=.5,spec=.25),e)                       # printed outer wall
    frustum_uv(BR_B-.008,BR_T-.008,.02,BH_,seg,WHT,e)                                                 # white inside
    annulus(BR_T-.012,BR_T+.012,BH_+.003,seg,WHT,e); frustum_uv(BR_T+.012,BR_T+.012,BH_-.012,BH_+.003,seg,WHT,e)   # rolled rim
    Bb.cyl((0,0,.012),BR_B-.004,.024,WHT,seg=seg); Bb.cyl((0,0,-.002),BR_B,.004,M(shade(BOWLC,.85),.6),seg=seg)
    if not food:
        # an emptied bowl: a few crumbs + cheese smears on the bottom
        for i in range(9): a=r.uniform(0,6.28); d_=r.uniform(0,.15); Bb.ico((d_*math.cos(a),d_*math.sin(a),.03),r.uniform(.006,.012),r.choice(RED),sub=1)
        for i in range(3): a=r.uniform(0,6.28); Bb.cyl((.08*math.cos(a),.08*math.sin(a),.027),r.uniform(.03,.05),.004,CHZ,seg=10)
        return adopt(Bb.done('bowl'),e)
    # layout from the product photo: thick fries lying every way and poking over the rim, golden crispy chicken chunks among them,
    # pale cheese sauce zig-zagged across everything, olive rings + mushroom slices scattered on top, red crumbs over it all
    nC=6; CK=[]
    for i in range(nC):
        if i==0: CK.append((.01,-.01,0,.08))
        else: a=2*pi*(i-1)/(nC-1)+r.uniform(-.25,.25)+.5; d_=r.uniform(.125,.15); CK.append((d_*math.cos(a),d_*math.sin(a),0,r.uniform(.066,.078)))
    def heap(x,y):
        rr=math.hypot(x,y); return BH_-.03+.062*max(0,1-(rr/.27)**2)
    CK=[(x,y,heap(x,y)+rc*(.5 if i==0 else .32),rc) for i,(x,y,_,rc) in enumerate(CK)]
    def top(x,y):
        z=heap(x,y)+.012
        for cx,cy,cz,rc in CK:
            d2=(x-cx)**2+(y-cy)**2
            if d2<rc*rc: z=max(z,cz+math.sqrt(rc*rc-d2)*.84)
        return z
    Bb.ico((0,0,BH_-.07),.25,FRYD,sc=(1,1,.5),sub=2)                                                    # packed fries underneath
    nF=66 if hero else 40
    for i in range(nF):
        a=2*pi*i/nF+r.uniform(-.3,.3); ring=i%3
        d_=(.218,.16,.085)[ring]+r.uniform(-.025,.02); p_=R((r.uniform(8,30),r.uniform(-4,20),r.uniform(-10,12))[ring]); ln=r.uniform(.085,.125); th=r.uniform(.019,.023)
        yaw=a+(r.uniform(-.7,.7) if ring==0 else r.uniform(-1.6,1.6)); z=heap(d_*math.cos(a),d_*math.sin(a))+r.uniform(-.02,.012)+(.022,.008,0)[ring]
        Bb.box((d_*math.cos(a),d_*math.sin(a),z),(ln,th,th),r.choice((FRY,FRY,FRY2,FRYD)),.006,rot=(r.uniform(-.4,.4),-p_,yaw))
    for i,(cx,cy,cz,rc) in enumerate(CK):
        m=CH if i%2 else CH2; Bb.ico((cx,cy,cz),rc,m,sc=(1.12,.95,.78),sub=2,rot=(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)))
        for k in range(7): a=r.uniform(0,6.28); b=r.uniform(-.2,.9); Bb.ico((cx+rc*.8*math.cos(a)*math.cos(b),cy+rc*.8*math.sin(a)*math.cos(b),cz+rc*.6*math.sin(b)),rc*r.uniform(.3,.44),m,sub=1,rot=(r.uniform(0,3),0,r.uniform(0,3)))
    # cheese sauce: zig-zag ribbon across the whole top + drips
    N=110 if hero else 54; pts=[]; rad=.0155
    for k in range(N+1):
        s=k/N; x=-.2+.4*s; env=math.sqrt(max(0,1-(x/.21)**2)); y=.175*env*math.sin(2*pi*5.4*s+.6); pts.append((x,y,top(x,y)+rad*.5))
    for a_,b_ in zip(pts,pts[1:]):
        va=Vector(a_); vb=Vector(b_); d=vb-va; c=(va+vb)/2; Bb.cyl(tuple(c),rad,d.length,CHZ,rot=tuple(d.to_track_quat('Z','Y').to_euler()),seg=8); Bb.ico(a_,rad*1.04,CHZ,sub=1)
    for i in range(5 if hero else 3):
        a=r.uniform(0,6.28); x0=.09*math.cos(a); y0=.09*math.sin(a)
        for k in range(6): f=k/5; x=x0*(1+f*1.2); y=y0*(1+f*1.2); Bb.ico((x,y,top(x,y)+.002),rad*(1.35-.6*f),CHZ,sub=1)
    # olive rings, scattered
    nO=8 if hero else 6
    for i in range(nO):
        a=2*pi*i/nO+r.uniform(-.3,.3); d_=(.07,.165)[i%2]+r.uniform(-.02,.02); x=d_*math.cos(a); y=d_*math.sin(a); z=top(x,y)+.03; rot=(r.uniform(-.45,.45),r.uniform(-.45,.45),0)
        Bb.cyl((x,y,z),.043,.017,OLV,rot=rot,seg=16); Bb.cyl((x,y,z+.004),.019,.016,OLH,rot=rot,seg=10)
    # mushroom slices
    nM=5 if hero else 4
    for i in range(nM):
        a=2*pi*i/nM+r.uniform(.3,.9); d_=(.12,.05,.17)[i%3]+r.uniform(-.015,.015); x=d_*math.cos(a); y=d_*math.sin(a); z=top(x,y)+.027; yaw=r.uniform(0,6.28); tl=r.uniform(-.3,.3)
        Bb.box((x,y,z),(.062,.033,.009),MSH,.008,rot=(tl,0,yaw)); Bb.box((x+.045*math.cos(yaw+pi/2),y+.045*math.sin(yaw+pi/2),z-.002),(.022,.028,.009),MSH,.007,rot=(tl,0,yaw)); Bb.box((x,y,z+.007),(.062,.008,.004),MSHD,.002,rot=(tl,0,yaw))
    # red crumbs
    for i in range(170 if hero else 60):
        a=r.uniform(0,6.28); d_=.215*math.sqrt(r.random()); x=d_*math.cos(a); y=d_*math.sin(a); Bb.ico((x,y,top(x,y)+r.uniform(.014,.03)),r.uniform(.0065,.012),r.choice(RED),sub=1,rot=(r.uniform(0,3),r.uniform(0,3),0))
    return adopt(Bb.done('bowl'),e)
def one_fry(parent,loc=(0,0,0),rot=(0,0,0)):
    return obox(loc,(.02,.02,.09),M('#E9B24C',.55,kind='fabric',spec=.25,sc=.5),.006,parent,rot=rot)
# ---------------------------------------------------------------- furniture + vehicles
BLK=M('#1C1D21',.45,metal=.5)
def cafe_table(x,y,z=0.0,w=.62,d=.48,h=.8,top=None):
    """black metal 4-leg table (legs at the corners so seated legs pass under it)"""
    B.box((x,y,z+h-.02),(w,d,.02),top or BLK,.01)
    for sx in (-1,1):
        for sy in (-1,1): B.box((x+sx*(w-.035),y+sy*(d-.035),z+(h-.04)/2),(.022,.022,(h-.04)/2),BLK,.004)
    B.box((x,y,z+h-.07),(w-.03,d-.03,.015),BLK,.004)
def stool(x,y,z=0.0,h=.52,col=None):
    B.cyl((x,y,z+h-.02),.25,.04,col or BLK,seg=18)
    for a in range(4): aa=pi/4+a*pi/2; B.box((x+.19*math.cos(aa),y+.19*math.sin(aa),z+(h-.04)/2),(.018,.018,(h-.04)/2),BLK,.003)
    B.cyl((x,y,z+.16),.2,.012,BLK,seg=16)
def sedan(x,y,rz,col,plate='#F2F2EE'):
    """4-door sedan scaled to the avatars (about 5.0 long, 1.95 wide, 1.6 tall), nose toward +x at rz=90"""
    r=empty((x,y,0),rot=(0,0,R(rz-90))); BODY=M(col,.22,metal=.55,spec=.6); GL=M('#1E2A36',.06,spec=1.0); TIRE=M('#131417',.85); RIM=M('#C9CED6',.25,metal=.9); DK=M('#17181C',.5)
    obox((0,0,.62),(2.5,.97,.33),BODY,.14,r)                      # lower body
    obox((-.25,0,1.22),(1.38,.86,.3),BODY,.2,r)                   # cabin
    obox((-.25,0,1.24),(1.3,.875,.22),GL,.12,r)                   # glass band (side windows)
    obox((.98,0,1.2),(.2,.8,.24),GL,.1,r,rot=(0,R(-38),0)); obox((-1.5,0,1.2),(.2,.8,.24),GL,.1,r,rot=(0,R(40),0))   # windscreens
    for s in (-1,1):
        for px in (-.95,-.25,.45): obox((px,s*.88,1.24),(.035,.012,.22),BODY,.005,r)       # pillars
        obox((2.47,s*.62,.74),(.06,.24,.08),M('#FFF4D0',.25,emit=1.2),.02,r); obox((-2.47,s*.6,.78),(.06,.27,.08),M('#D8262A',.3,emit=.8),.02,r)
        obox((.1,s*.975,.9),(.9,.006,.012),DK,.002,r)                                       # door line
        for px in (.55,-.5): obox((px,s*.985,.98),(.08,.012,.02),M('#C9CED6',.3,metal=.8),.004,r)
        obox((.82,s*1.03,1.08),(.07,.06,.05),BODY,.02,r)                                    # mirrors
    obox((2.5,0,.5),(.04,.6,.1),DK,.02,r); obox((-2.52,0,.6),(.02,.26,.07),M(plate,.5),.005,r); obox((2.52,0,.5),(.02,.26,.07),M(plate,.5),.005,r)
    obox((0,0,.32),(2.45,.9,.06),DK,.03,r)
    W=[]
    for sx in (-1.55,1.55):
        for s in (-1,1):
            w=empty((sx,s*.86,.36),r); ocyl((0,0,0),.36,.24,TIRE,w,rot=(R(90),0,0),seg=20); ocyl((0,s*.125,0),.22,.02,RIM,w,rot=(R(90),0,0),seg=16)
            for k in range(5): obox((0,s*.137,0),(.03,.004,.2),M('#8E949C',.3,metal=.8),.002,w,rot=(0,R(k*36),0))
            W.append(w)
    r['wheels']=[w.name for w in W]; return r
def rick(x,y,rz=90,col='#2E8B6E'):
    """auto-rickshaw scaled to the avatars, nose toward +x at rz=90"""
    r=empty((x,y,0),rot=(0,0,R(rz-90))); s=1.75
    BODY=M(col,.35,metal=.2); TOP=M('#1E1A18',.8,kind='fabric'); CH=M('#C9CDD6',.3,metal=.8); TI=M('#111216',.8)
    obox((0,0,.7*s),(1.0*s,.62*s,.35*s),BODY,.1,r); obox((-.2*s,0,1.5*s),(.95*s,.66*s,.06*s),TOP,.06,r); obox((.75*s,0,1.0*s),(.2*s,.5*s,.3*s),BODY,.08,r)
    obox((.86*s,0,1.22*s),(.03*s,.45*s,.24*s),M('#9FC7D8',.08,spec=1.0,alpha=.5),.01,r)
    for q in (-1,1): obox((-.9*s,q*.6*s,1.08*s),(.03*s,.03*s,.4*s),CH,.006,r); obox((.55*s,q*.6*s,1.08*s),(.03*s,.03*s,.4*s),CH,.006,r); obox((-.3*s,q*.635*s,.75*s),(.7*s,.012,.08*s),M('#F2C12E',.5),.005,r)
    obox((-.4*s,0,.98*s),(.5*s,.55*s,.06*s),M('#9E3B4E',.8,kind='fabric'),.04,r); obox((-.86*s,0,1.2*s),(.08*s,.55*s,.3*s),M('#9E3B4E',.8,kind='fabric'),.04,r)
    for sx,sy in ((-.6,.6),(-.6,-.6),(1.0,0)): ocyl((sx*s,sy*s,.25*s),.25*s,.12*s,TI,r,rot=(R(90),0,0),seg=16)
    obox((1.06*s,0,.78*s),(.04,.12*s,.05*s),M('#FFF2C8',.3,emit=2),.01,r); return r
def mbike(x,y,rz=90,col='#B8232E'):
    r=empty((x,y,0),rot=(0,0,R(rz-90))); s=1.7; BODY=M(col,.35,metal=.3); TI=M('#111216',.8); CH=M('#C9CDD6',.3,metal=.8)
    for sx in (-.6,.6): ocyl((sx*s,0,.3*s),.3*s,.09*s,TI,r,rot=(R(90),0,0),seg=16); ocyl((sx*s,0,.3*s),.16*s,.1*s,CH,r,rot=(R(90),0,0),seg=12)
    obox((.05*s,0,.62*s),(.4*s,.13*s,.16*s),BODY,.06,r); obox((-.3*s,0,.84*s),(.36*s,.15*s,.05*s),M('#1E1A18',.6),.04,r); obox((.55*s,0,.95*s),(.03*s,.34*s,.025*s),CH,.01,r)
    obox((.52*s,0,.7*s),(.025*s,.025*s,.28*s),CH,.006,r,rot=(0,R(-20),0)); obox((.66*s,0,.82*s),(.05*s,.08*s,.07*s),M('#FFF2C8',.3,emit=1.5),.02,r); obox((-.2*s,0,.42*s),(.3*s,.1*s,.12*s),M('#3A3D44',.4,metal=.6),.03,r)
    return r
# ---------------------------------------------------------------- the branch
BWH=6.5; BDP=10.0; PL=.18; VY=2.6; ZF0=3.6; ZF1=5.3; ZC1=9.0; ZT=12.4; AWI=-.35; AWO=-2.7; AWZ=2.95; SX=6.85; SXO=9.2
def awz(dist): return ZF0-(ZF0-AWZ)*dist/(AWI-AWO)      # awning height at horizontal distance from the fascia
def round_sign(loc,r,n=(0,-1,0),th=.12,parent=None,emit=.25,logo=.62):
    """the round orange ouii sign: thick disc + printed face"""
    a=math.atan2(n[0],-n[1]); e=empty(loc,parent,rot=(0,0,a))
    ocyl((0,th/2,0),r,th,M(ORANGE,.45,emit=emit*.6),e,rot=(R(90),0,0),seg=40); ocyl((0,th/2,0),r*1.02,th*.5,M(shade(ORANGE,.8),.5),e,rot=(R(90),0,0),seg=40)
    w=2*r*logo; img_plane('ouii_w.png',(0,-.012,r*.02),w,w*WM_AR,(0,-1,0),emit=emit+.35,parent=e,alpha=True)
    return e
def branch(side_tables=True,lot_cars=True):
    r=random.Random(4)
    ASPH=M('#55565B',.9,kind='asphalt'); CONC=M('#B7B3AA',.85,kind='wall'); TILE=M('#C9C3B6',.6,kind='tile',h2='#BDB6A8',sc=3.2); WHITE=M('#F1EEE6',.7); CLAD=M('#35363B',.7,kind='wall'); LINE=M('#C9CCD2',.5)
    BLUE=M(OBLUE,.55,spec=.35); ORG=M(ORANGE,.5,spec=.3); CREAMW=M('#E7DDC7',.8,kind='wall'); GLASS=M('#22303A',.06,spec=1.0); GLASS2=M('#5E8F9A',.08,spec=1.0); FRAME=M('#191A1E',.4,metal=.4); WOOD=M('#7A4E2C',.6,kind='wood')
    RED=M('#CF6E62',.75,kind='fabric',spec=.15); WSTR=M('#EFE7D6',.75,kind='fabric',spec=.15)
    # ---- ground: lot, road, side street
    B.box((0,-6,-.05),(40,24,.05),ASPH,0); B.box((1.35,3.65,PL/2),(7.85+.0,6.35,PL/2),TILE,.01)          # plinth: x -6.5..9.2, y -2.7..10
    B.box((1.35,AWO-.06,PL/2),(7.9,.06,PL/2+.002),WHITE,.01); B.box((SXO+.06,3.65,PL/2),(.06,6.4,PL/2+.002),WHITE,.01)
    LW=M('#E8E6DE',.8)
    for i in range(-4,10): B.box((-10.2+i*2.9,-5.6,.004),(.06,2.5,.004),LW,0)
    B.box((1.0,-8.1,.004),(14.5,.06,.004),LW,0)
    for i in range(-9,10): B.box((i*4.2,-15.0,.004),(1.2,.07,.004),LW,0)                                   # road centre dashes
    B.box((0,-10.6,.06),(40,.12,.06),CONC,.02); B.box((0,-20.6,.09),(40,1.1,.09),M('#A9A59B',.85,kind='concrete',sc=1.2),.02)
    # ---- structure: columns, verandah back wall
    COLX=(-6.2,-2.95,.3,3.55,6.2)
    for cx in COLX: B.box((cx,.32,PL+(ZF0-PL)/2),(.3,.3,(ZF0-PL)/2),CONC if cx>0 else WHITE,.02); B.box((cx,.32,PL+.12),(.34,.34,.12),M('#8E8A82',.85),.02)
    B.box((0,VY+.1,(ZF0+PL)/2),(BWH,.1,(ZF0-PL)/2),M('#2A2B30',.6),0)                                       # back wall core
    B.box((0,(VY+BDP)/2+.1,ZF0/2),(BWH-.02,(BDP-VY)/2-.1,ZF0/2-.01),M('#2A2B30',.7),0)                          # shop volume
    B.box((0,VY/2+.3,ZF0-.06),(BWH,VY/2+.3,.06),M('#D8D4CA',.8),0)                                          # verandah ceiling
    # bay A: wooden lattice door (left)
    B.box((-4.55,VY-.02,PL+1.25),(.62,.05,1.25),WOOD,.02); B.box((-4.55,VY-.08,PL+1.25),(.5,.02,1.12),M('#2A1C12',.5),.01)
    for k in range(-3,4): B.box((-4.55+k*.14,VY-.11,PL+1.25),(.012,.012,1.1),WOOD,.002,rot=(0,R(32),0)); B.box((-4.55+k*.14,VY-.11,PL+1.25),(.012,.012,1.1),WOOD,.002,rot=(0,R(-32),0))
    B.box((-4.55,VY-.1,PL+2.56),(.7,.06,.07),WOOD,.02)
    # dark shopfront glazing: bays A(rest), B, C
    for x0,x1 in ((-5.9,-5.25),(-3.85,-3.2),(-2.65,0.0),(.6,3.25)):
        B.box(((x0+x1)/2,VY-.03,PL+1.45),((x1-x0)/2,.02,1.45),GLASS,.0)
        for xx in (x0,x1): B.box((xx,VY-.06,PL+1.45),(.04,.05,1.45),FRAME,.01)
        B.box(((x0+x1)/2,VY-.06,PL+2.9),((x1-x0)/2,.05,.05),FRAME,.01); B.box(((x0+x1)/2,VY-.06,PL+.06),((x1-x0)/2,.05,.06),FRAME,.01)
    for xx in (-1.33,1.48,2.36): B.box((xx,VY-.06,PL+1.45),(.03,.05,1.45),FRAME,.01)
    for xx in (1.42,1.54): B.box((xx,VY-.12,PL+1.3),(.015,.02,.3),M('#C9CED6',.3,metal=.9),.005)     # door pulls
    B.box((-1.33,VY+.4,PL+1.0),(1.1,.3,.5),M('#3A2A22',.6),.03); B.box((1.9,VY+.5,PL+1.1),(1.0,.3,.55),M('#4A3A30',.6),.03)   # counters seen through the glass
    # bay D + corner: the patterned wall and the big wall graphic (front), pattern continues along the side verandah
    img_plane('pattern.png',(4.42,VY-.015,PL+(ZF0-PL-.12)/2),1.6,ZF0-PL-.12,(0,-1,0),tile=(2.6,5.4),rough=.7)
    img_plane('panel.png',(5.86,VY-.02,PL+(ZF0-PL-.12)/2),1.25,ZF0-PL-.12,(0,-1,0),rough=.7)
    B.box((5.22,VY-.03,PL+(ZF0-PL)/2),(.02,.02,(ZF0-PL)/2),FRAME,.004)
    img_plane('pattern.png',(BWH+.012,(VY+BDP)/2,PL+(ZF0-PL-.12)/2),BDP-VY,ZF0-PL-.12,(1,0,0),tile=(11.6,5.4),rough=.7)
    img_plane('panel.png',(BWH+.02,VY+1.05,PL+(ZF0-PL-.12)/2),1.9,ZF0-PL-.12,(1,0,0),rough=.7)
    B.box((BWH-.02,1.6,PL+(ZF0-PL)/2),(.02,1.0+.0,(ZF0-PL)/2),M('#2A2B30',.6),0)                               # verandah right end wall (thin)
    img_plane('pattern.png',(BWH+.012,1.3,PL+(ZF0-PL-.12)/2),2.0,ZF0-PL-.12,(1,0,0),tile=(3.2,5.4),rough=.7)
    # round signs: left column, pattern wall, + small pink ice-cream sign; menu boards on the two right columns
    round_sign((-6.2,-.0,2.45),.36,emit=.2); round_sign((4.55,VY-.05,2.5),.4,emit=.2)
    e=empty((1.95,VY-.1,2.72)); ocyl((0,0,0),.24,.07,M('#E8547A',.5),e,rot=(R(90),0,0),seg=28); img_plane('pinksign.png',(0,-.04,0),.42,.42,(0,-1,0),parent=e,alpha=False)
    for cx,nm,w,h in ((.3,'menu1.png',.74,.92),(3.55,'menu2.png',.84,.9)):
        B.box((cx,-.0,2.35),(w/2+.03,.03,h/2+.03),M('#F4F1EA',.6),.01); img_plane(nm,(cx,-.035,2.35),w,h,(0,-1,0),rough=.5,emit=.08)
    # pink stand sign near the door
    for sx in (-.3,.3): B.box((-3.75+sx,1.2,PL+.55),(.02,.02,.55),M('#C9CED6',.4,metal=.7),.004)
    B.box((-3.75,1.2,PL+1.38),(.42,.03,.27),M('#E24660',.5),.01); img_plane('pomys_stand.png',(-3.75,1.165,PL+1.38),.8,.48,(0,-1,0),rough=.5)
    # ---- blue fascia band (front + side) with the Pomy's signs
    B.box(((SX-BWH)/2,(AWI+0)/2+.0,(ZF0+ZF1)/2),(BWH+(SX-BWH)/2,(0-AWI)/2+.02,(ZF1-ZF0)/2),BLUE,.02)
    B.box((BWH+(SX-BWH)/2,BDP/2,(ZF0+ZF1)/2),((SX-BWH)/2,BDP/2,(ZF1-ZF0)/2),BLUE,.02)
    B.box(((SX-BWH)/2,AWI-.02,ZF1-.03),(BWH+(SX-BWH)/2+.03,.04,.04),M(shade(OBLUE,.8),.5),.01); B.box((SX+.02,BDP/2,ZF1-.03),(.04,BDP/2+.2,.04),M(shade(OBLUE,.8),.5),.01)
    pw=2.75; ph=pw*1091/1189
    img_plane('pomys.png',(-1.2,AWI-.05,(ZF0+ZF1)/2+.3),pw,ph,(0,-1,0),alpha=True,rough=.45,emit=.1)
    img_plane('pomys.png',(SX+.05,4.6,(ZF0+ZF1)/2+.3),pw,ph,(1,0,0),alpha=True,rough=.45,emit=.1)
    # ---- striped awning (front + hip + side) with its valance
    def stripe_f(a,b,m):
        ya=AWI-max(0,a-SX); yb=AWI-max(0,b-SX); B.poly([(a,AWO,AWZ),(b,AWO,AWZ),(b,yb,awz(AWI-yb)),(a,ya,awz(AWI-ya))],m)
        B.box(((a+b)/2,AWO-.01,AWZ-.16),((b-a)/2,.012,.16),m,.0)
    def stripe_s(a,b,m):
        xa=SX+max(0,AWI-a); xb=SX+max(0,AWI-b); B.poly([(SXO,a,AWZ),(SXO,b,AWZ),(xb,b,awz(xb-SX)),(xa,a,awz(xa-SX))],m)
        B.box((SXO+.01,(a+b)/2,AWZ-.16),(.012,(b-a)/2,.16),m,.0)
    SW=.32; n=0; x=-BWH-.15
    while x<SXO-1e-6: b_=min(SXO,x+SW); stripe_f(x,b_,RED if n%2==0 else WSTR); x=b_; n+=1
    y=AWO; n=1
    while y<BDP+.1-1e-6: b_=min(BDP+.1,y+SW); stripe_s(y,b_,RED if n%2==0 else WSTR); y=b_; n+=1
    AF=M('#D8D4CC',.5,metal=.3)
    B.box(((SXO-BWH-.15)/2,AWO+.03,AWZ-.03),((SXO+BWH+.15)/2,.02,.02),AF,.004); B.box((SXO-.03,(BDP+AWO)/2,AWZ-.03),(.02,(BDP-AWO)/2,.02),AF,.004)
    for cx in (-6.4,-3.2,0,3.2,6.4): seg((cx,AWO+.03,AWZ-.03),(cx,AWI,ZF0-.05),.018,AF,sides=6)
    for cy in (.2,3.4,6.6,9.8): seg((SXO-.03,cy,AWZ-.03),(SX,cy,ZF0-.05),.018,AF,sides=6)
    seg((SXO-.03,AWO+.03,AWZ-.03),(SX,AWI,ZF0-.05),.02,AF,sides=6)
    # ---- first floor: dark cladding with pale lines, windows with posters, the orange frame, the big round sign
    B.box((0,BDP/2,(ZF1+ZC1)/2),(BWH,BDP/2,(ZC1-ZF1)/2),CLAD,.0)
    zz=ZF1+.36
    while zz<ZC1-.05:
        B.box((0,-.012,zz),(BWH,.012,.016),LINE,.0); B.box((BWH+.012,BDP/2,zz),(.012,BDP/2,.016),LINE,.0); zz+=.43
    def window(cx,z0,w,h,poster=None,face='f',panes=2,cy=0.0,dark=None):
        if face=='f':
            B.box((cx,-.03,z0+h/2),(w/2+.07,.04,h/2+.07),M('#C9CCD2',.4,metal=.3),.01); B.box((cx,-.06,z0+h/2),(w/2,.02,h/2),dark or GLASS,.0)
            if poster: img_plane(poster,(cx,-.085,z0+h/2),w-.04,h-.04,(0,-1,0),rough=.35,spec=.5)
            for k in range(1,panes): B.box((cx-w/2+k*w/panes,-.1,z0+h/2),(.025,.02,h/2),M('#C9CCD2',.4,metal=.3),.004)
        else:
            B.box((BWH+.03,cy,z0+h/2),(.04,w/2+.07,h/2+.07),M('#C9CCD2',.4,metal=.3),.01); B.box((BWH+.06,cy,z0+h/2),(.02,w/2,h/2),dark or GLASS,.0)
            if poster: img_plane(poster,(BWH+.085,cy,z0+h/2),w-.04,h-.04,(1,0,0),rough=.35,spec=.5)
            for k in range(1,panes): B.box((BWH+.1,cy-w/2+k*w/panes,z0+h/2),(.02,.025,h/2),M('#C9CCD2',.4,metal=.3),.004)
    window(-4.75,5.75,2.0,2.35,'poster_fries.png'); window(-1.55,5.95,2.5,2.35,None,dark=M('#1F2B45',.5,kind='fabric'))
    window(3.35,5.95,3.5,2.25,'poster_cake.png'); window(0,6.0,1.5,2.2,'poster_purple.png',face='s',cy=1.75); window(0,6.0,2.6,2.2,'poster_cookie.png',face='s',cy=6.2,panes=2)
    FO=.45                                                                                               # orange frame depth
    for z0,z1 in ((ZF1,ZF1+.5),(8.35,8.85)):
        B.box(((1.25+BWH+FO)/2,-FO/2,(z0+z1)/2),((BWH+FO-1.25)/2,FO/2,(z1-z0)/2),ORG,.03); B.box((BWH+FO/2,(3.3-FO)/2,(z0+z1)/2),(FO/2,(3.3+FO)/2,(z1-z0)/2),ORG,.03)
    B.box((1.25+.25,-FO/2,(ZF1+8.85)/2),(.25,FO/2,(8.85-ZF1)/2),ORG,.03); B.box((BWH+FO/2,3.3-.25,(ZF1+8.85)/2),(FO/2,.25,(8.85-ZF1)/2),ORG,.03)
    round_sign((4.0,-.66,8.52),.8,n=(-.16,-.987,0),th=.26,emit=.3,logo=.6); B.box((4.0,-.42,8.52),(.09,.14,.09),FRAME,.02)      # disc on the top band of the orange frame, as in the photo
    # ---- second floor, parapet, roof clutter
    B.box((0,BDP/2,(ZC1+ZT)/2),(BWH,BDP/2,(ZT-ZC1)/2),CREAMW,.0); B.box((0,BDP/2,ZC1+.08),(BWH+.06,BDP/2+.06,.08),M('#2A2B30',.6),.02); B.box((0,BDP/2,ZT+.12),(BWH+.1,BDP/2+.1,.12),M('#D8CFB8',.8),.03)
    for cx in (-4.3,-.9,3.3): B.box((cx,-.03,10.75),(1.45,.04,1.2),M('#C9CCD2',.4,metal=.3),.01); B.box((cx,-.06,10.75),(1.38,.02,1.13),GLASS2,.0); B.box((cx,-.09,10.75),(.03,.02,1.13),M('#C9CCD2',.4,metal=.3),.004)
    for cy in (2.2,6.6): B.box((BWH+.03,cy,10.75),(.04,1.45,1.2),M('#C9CCD2',.4,metal=.3),.01); B.box((BWH+.06,cy,10.75),(.02,1.38,1.13),GLASS2,.0)
    B.box((-3,6,ZT+.9),(.8,.8,.65),M('#2E5E8A',.6),.1); B.box((2.5,7,ZT+.5),(1.2,.7,.25),M('#B7B3AA',.8),.03)
    # ---- neighbours + far side of the road + side street (set dressing, no real brand names)
    NB=[('#EEE9DC',-12.6,6.0,11.0,'#2A7F8A','MOBILE ZONE'),('#D9C7A8',-23.0,4.4,9.2,'#8A2F2F','TAILORS'),('#CFD6DA',-31.5,4.1,12.5,'#2F5A8A','BOOKS')]
    for col,cx,hw,ht,sc_,nm in NB:
        B.box((cx,5.2,ht/2),(hw,5.0,ht/2),M(col,.85,kind='wall'),.0); B.box((cx,.12,3.9),(hw-.25,.1,.55),M(sc_,.5),.02); sign_plain(nm,(cx,-.02,3.9),.62,'#FFFFFF')
        B.box((cx,.15,1.6),(hw-.5,.06,1.5),M('#3A3D44',.5,metal=.3),.01)
        for k in range(int(hw*2/2.4)):
            for fz in range(5,int(ht)-1,3): B.box((cx-hw+1.4+k*2.4,.14,fz+1.2),(.75,.05,.9),GLASS2 if (k+fz)%3 else GLASS,.0)
    for cx,hw,ht,col in ((-30,7,13,'#D8CFC0'),(-14,6,17,'#C9D0D6'),(1,7,15,'#E2D6C2'),(17,6,19,'#CBD3D8'),(31,6,12,'#DDD2BE')):                     # behind
        B.box((cx,17+ht*.1,ht/2),(hw,4.5,ht/2),M(col,.85,kind='wall'),.0)
        for k in range(int(hw*2/2.3)):
            for fz in range(4,int(ht)-1,3): B.box((cx-hw+1.3+k*2.3,12.45+ht*.1,fz+1.0),(.7,.05,.8),GLASS2,.0)
    FAR=[('#E6DFD0',-27,6.5,9,'#B8402E','KARAHI HOUSE'),('#D2D9DD',-13,6.5,12,'#2E7A4A','PHARMACY'),('#E9E1CF',1,6.5,8,'#7A3FA0','FABRICS'),('#D8CDB8',15,6.5,13,'#C9772B','BAKERS'),('#CED6DA',29,6.5,10,'#2B58C9','ELECTRONICS')]
    for col,cx,hw,ht,sc_,nm in FAR:
        B.box((cx,-27,ht/2),(hw,5.0,ht/2),M(col,.85,kind='wall'),.0); B.box((cx,-21.9,3.7),(hw-.3,.1,.5),M(sc_,.5),.02); sign_plain(nm,(cx,-21.78,3.7),.56,'#FFFFFF',n=(0,1,0))
        B.box((cx,-21.92,1.5),(hw-.6,.06,1.4),M('#30333A',.5,metal=.3),.01)
        for k in range(int(hw*2/2.4)):
            for fz in range(5,int(ht)-1,3): B.box((cx-hw+1.4+k*2.4,-21.95,fz+1.2),(.75,.05,.9),GLASS2 if (k+fz)%2 else GLASS,.0)
    for cy,hd,ht,col in ((-2,5.5,11,'#DCD3C0'),(10.5,6,15,'#C8D0D5'),(-16,6,9,'#E6DCC8')):                                              # across the side street
        B.box((24,cy,ht/2),(5,hd,ht/2),M(col,.85,kind='wall'),.0)
        for k in range(int(hd*2/2.4)):
            for fz in range(2,int(ht)-1,3): B.box((18.95,cy-hd+1.3+k*2.4,fz+1.2),(.05,.75,.9),GLASS2 if (k+fz)%2 else GLASS,.0)
    for tx,ty,s_,pm in ((-9.5,-9.6,1.5,False),(-16,-9.7,1.7,False),(13.2,-9.6,1.4,False),(-22,-20.6,1.6,False),(-7,-20.6,1.9,False),(8,-20.6,1.6,False),(22,-20.6,1.8,False),(12.2,6,1.5,True),(12.4,13,1.4,True),(-18.5,-9.6,1.5,True)):
        tree(tx,ty,0,s_,int(tx*7+ty),palm=pm)
    # poles + the overhead wires that cross the facade in the photo
    PM=M('#6B6B6E',.6,metal=.3); WR=M('#17181B',.6)
    for px,py in ((-8.6,-3.2),(11.2,-3.4),(11.4,11.5)): B.cyl((px,py,4.6),.09,9.2,PM,seg=8); B.box((px,py,8.6),(.7,.05,.05),PM,.01)
    for k in range(4):
        a=(-8.6,-3.2,8.3-k*.33); b=(11.2,-3.4,8.4-k*.3); pts=[]
        for q in range(9): f=q/8; pts.append((L(a[0],b[0],f),L(a[1],b[1],f),L(a[2],b[2],f)-(1.0+.25*k)*4*f*(1-f)))
        for p0,p1 in zip(pts,pts[1:]): seg(p0,p1,.012,WR,sides=4)
    # ---- cafe furniture under the awnings
    cafe_table(4.75,1.25,PL); stool(4.75,2.03,PL)
    if side_tables:
        for tx,ty in ((8.0,1.4),(8.0,4.6),(8.0,7.8)): cafe_table(tx,ty,PL)
        for tx,ty,dx,dy in ((8.0,1.4,-.9,0),(8.0,1.4,.0,.75),(8.0,4.6,-.9,0),(8.0,4.6,0,.75),(8.0,4.6,0,-.75),(8.0,7.8,-.9,0),(8.0,7.8,0,-.75)): stool(tx+dx,ty+dy,PL)
    B.box((-5.6,1.0,PL+.35),(.3,.3,.35),M('#8A5A3C',.7),.04); B.ico((-5.6,1.0,PL+1.0),.42,LEAF,sc=(1,1,1.1),sub=1); B.box((2.2,-2.2,PL+.3),(.28,.28,.3),M('#8A5A3C',.7),.04); B.ico((2.2,-2.2,PL+.85),.36,LEAF2,sc=(1,1,1.1),sub=1)
    B.done('branch')
    # ---- parked cars like the photo (grey sedan in front, black one to the left)
    V={}
    if lot_cars: V['grey']=sedan(-9.7,-5.3,96,'#7D7B80'); V['black']=sedan(-15.6,-5.1,84,'#18191D'); V['white']=sedan(16.4,-5.6,90,'#E8E8E4')
    return V
def sign_plain(body,loc,size,col,n=(0,-1,0),e=0.012):
    text(body,loc,n,size,M(col,.5,emit=.15),e)
