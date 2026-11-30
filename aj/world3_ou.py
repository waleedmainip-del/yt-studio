# ================================================================ OUII full film — the NEW branch (modelled on the client's 3D render), food street, lounge, extras
AMBER='#F2A21E'; AMBD='#D98A14'
def _rib_nodes(m,col,per,axis=None):
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.5; b.inputs['Specular IOR Level'].default_value=.3
    tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['UV' if axis is None else 'Object'],sep.inputs[0])
    mul=nt.nodes.new('ShaderNodeMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=2*pi/per; nt.links.new(sep.outputs['X' if axis is None else axis],mul.inputs[0])
    sn=nt.nodes.new('ShaderNodeMath'); sn.operation='SINE'; nt.links.new(mul.outputs[0],sn.inputs[0])
    ma=nt.nodes.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.5; ma.inputs[2].default_value=.5; nt.links.new(sn.outputs[0],ma.inputs[0])
    rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=hexc(shade(col,.84)); rp.color_ramp.elements[1].color=hexc(shade(col,1.06)); nt.links.new(ma.outputs[0],rp.inputs['Fac']); nt.links.new(rp.outputs['Color'],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.03; nt.links.new(ma.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
_RB={}
def ribbed(col=AMBER,per=.17,axis=None):
    k=(col,per,axis)
    if k not in _RB:
        m=bpy.data.materials.new('rib'); m.use_nodes=True; _rib_nodes(m,col,per,axis); _RB[k]=m
    return _RB[k]
def rr_path(FX,FD,RC,Y0=0.0,n=12):
    """footprint outline, counter-clockwise from the back-left corner: down the left side, rounded front-left, front, rounded front-right, up the right side"""
    pts=[(-FX,FD)]
    for k in range(n+1): a=pi+(pi/2)*k/n; pts.append((-FX+RC+RC*math.cos(a),Y0+RC+RC*math.sin(a)))
    for k in range(n+1): a=1.5*pi+(pi/2)*k/n; pts.append((FX-RC+RC*math.cos(a),Y0+RC+RC*math.sin(a)))
    pts.append((FX,FD)); return pts
def band(path,z0,z1,mat,name='band'):
    """vertical wall along a 2D path (outward normals for a counter-clockwise path); UV = (metres along the path, height)"""
    vs=[]; fs=[]; U=[0.0]
    for i in range(1,len(path)): U.append(U[-1]+math.hypot(path[i][0]-path[i-1][0],path[i][1]-path[i-1][1]))
    for (x,y) in path: vs.append((x,y,z0)); vs.append((x,y,z1))
    for i in range(len(path)-1): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); uv=me.uv_layers.new(name='uv')
    for p in me.polygons:
        i=p.index
        for li,c in zip(p.loop_indices,((U[i],z0),(U[i+1],z0),(U[i+1],z1),(U[i],z1))): uv.data[li].uv=c
        p.use_smooth=True
    me.use_auto_smooth=True; me.auto_smooth_angle=R(30)
    o=bpy.data.objects.new(name,me); _col.objects.link(o); me.materials.append(mat); return o
def banana(x,y,z,s=1.0,seed=1,n=7):
    """broad-leaf tropical plant (bird-of-paradise look) for the planters"""
    r=random.Random(seed); ST=M('#4E8A3A',.6); p0=Vector((x,y,z+.5*s))
    B.cyl((x,y,z+.25*s),.07*s,.5*s,ST,seg=8)
    for i in range(n):
        a=2*pi*i/n+r.uniform(-.3,.3); tilt=R(r.uniform(14,46)); ln=r.uniform(.8,1.15)*s
        d=Vector((math.cos(a)*math.sin(tilt),math.sin(a)*math.sin(tilt),math.cos(tilt))); c=p0+d*ln*.62
        B.box(tuple(c),(.012,.2*s,ln*.4),LEAF if i%2 else LEAF2,.0,rot=(0,tilt,a)); B.box(tuple(p0+d*ln*.2),(.02*s,.02*s,ln*.22),ST,.0,rot=(0,tilt,a))
def glassmat(lo='#141D26',hi='#56748A',z0=.4,z1=3.3,emit=.4):
    m=bpy.data.materials.new('glassg'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.06; b.inputs['Specular IOR Level'].default_value=1.0
    tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sep.inputs[0])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=z0; mr.inputs['From Max'].default_value=z1; nt.links.new(sep.outputs['Z'],mr.inputs['Value'])
    rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=hexc(lo); rp.color_ramp.elements[1].color=hexc(hi); nt.links.new(mr.outputs['Result'],rp.inputs['Fac'])
    nt.links.new(rp.outputs['Color'],b.inputs['Base Color']); nt.links.new(rp.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def logo_tag(o):
    for c in ([o]+list(o.children)):
        if c.type=='MESH' and c.name.startswith('ip'): c['logo']=1
    return o
BZB=3.45; BZT=6.75; BFX=7.8; BFD=21.6; BRC=1.9; BWX=7.0; BWY=.8; BWD=20.8; PLX0=-9.2; PLX1=9.6; PLY=-3.4
SIDEWM=[6.2]
MOODS['ouii']=dict(sun=(56,-38),e=3.0,col=(1,.91,.78),top='#5E9BE4',bot='#FFE0CC',sky=.9,mist='#F1DACB',cloud='#FFF4EA',cov=.55)
MOODS['ouii_gold']=dict(sun=(70,-52),e=2.7,col=(1,.74,.48),top='#6C86C8',bot='#FFC09A',sky=.8,mist='#F2C9A8',cloud='#F6B4A4',cov=.47,cstr=.8)
def branch2(tables=True,cars=True,arch=True):
    r=random.Random(4)
    ASPH=M('#55565B',.9,kind='asphalt'); CONC=M('#B7B3AA',.85,kind='wall'); TILE=M('#D5D0C6',.6,kind='tile',h2='#C9C3B8',sc=2.2); WHITE=M('#F5F2EB',.7); TRIM=M('#EDEAE2',.6)
    GLASS=glassmat(); GLASS2=M('#5E8F9A',.08,spec=1.0); FRAME=M('#17181C',.4,metal=.4); TERR=M('#A3A3AA',.6,kind='asphalt'); LW=M('#E8E6DE',.8)
    RIBX=ribbed(AMBER,.17,'X'); RIBY=ribbed(AMBER,.17,'Y'); RIBU=ribbed(AMBER,.17); LED=M('#FFE9B8',.3,emit=5.0); LAMP=M('#FFD9A0',.3,emit=3.0)
    # ---- ground: lot, road, far sidewalk; tiled plinth in front + along the side
    B.box((0,5,-.05),(75,65,.05),ASPH,0)
    B.box(((PLX0+PLX1)/2,(PLY+BWY+.1)/2,PL/2),((PLX1-PLX0)/2,(BWY+.1-PLY)/2,PL/2),TILE,.01)
    B.box(((BWX+PLX1)/2,(BWY+BWD+.4)/2,PL/2),((PLX1-BWX)/2,(BWD+.4-BWY)/2,PL/2),TILE,.01)
    B.box(((PLX0+PLX1)/2,PLY-.05,PL/2),((PLX1-PLX0)/2+.05,.05,PL/2+.002),TRIM,.01); B.box((PLX1+.05,(PLY+BWD+.4)/2,PL/2),(.05,(BWD+.4-PLY)/2,PL/2+.002),TRIM,.01)
    B.box((0,PLY-.3,.045),(1.9,.2,.045),TRIM,.01); B.box((0,PLY-.505,.05),(1.9,.01,.012),LED,0); B.box((0,PLY-.105,PL-.03),(1.9,.01,.012),LED,0)     # entrance tread with glow lines
    for i in range(-6,9): B.box((-12.0+i*2.9,-6.7,.004),(.06,1.9,.004),LW,0)
    B.box((-2.0,-8.65,.004),(18.5,.06,.004),LW,0)
    for i in range(7): B.box((12.9,1.1+i*3.7,.004),(2.4,.06,.004),LW,0,rot=(0,0,R(-20)))
    for i in range(-12,13): B.box((i*4.2,-15.0,.004),(1.2,.07,.004),LW,0)
    B.box((0,-10.6,.06),(75,.12,.06),CONC,.02); B.box((0,-20.6,.09),(75,1.1,.09),M('#A9A59B',.85,kind='concrete',sc=1.2),.02)
    # ---- the building: white body, dark glazing, ribbed amber pillars
    B.box((0,(BWY+BWD)/2,BZB/2+.05),(BWX,(BWD-BWY)/2,BZB/2+.05),WHITE,.0)
    B.box((0,BWY-.02,PL+.19),(BWX,.03,.19),M('#C9C6BE',.8),.0); B.box((BWX+.02,(BWY+BWD)/2,PL+.19),(.03,(BWD-BWY)/2,.19),M('#C9C6BE',.8),.0)
    Z0=PL+.38; Z1=PL+2.95; ZM=(Z0+Z1)/2; ZH=(Z1-Z0)/2
    def win_f(x0,x1,n):
        B.box(((x0+x1)/2,BWY-.03,ZM),((x1-x0)/2,.025,ZH),GLASS,0)
        for k in range(n+1): B.box((L(x0,x1,k/n),BWY-.07,ZM),(.035,.04,ZH),FRAME,.008)
        for zz in (Z0,Z1): B.box(((x0+x1)/2,BWY-.07,zz),((x1-x0)/2+.035,.04,.04),FRAME,.008)
        for k in range(n): B.ico((L(x0,x1,(k+.5)/n),BWY-.06,Z1-.5),.075,LAMP,sub=1)
    def win_s(y0,y1,n):
        B.box((BWX+.03,(y0+y1)/2,ZM),(.025,(y1-y0)/2,ZH),GLASS,0)
        for k in range(n+1): B.box((BWX+.07,L(y0,y1,k/n),ZM),(.04,.035,ZH),FRAME,.008)
        for zz in (Z0,Z1): B.box((BWX+.07,(y0+y1)/2,zz),(.04,(y1-y0)/2+.035,.04),FRAME,.008)
        for k in range(n): B.ico((BWX+.06,L(y0,y1,(k+.5)/n),Z1-.5),.075,LAMP,sub=1)
    win_f(-6.3,-2.4,3); win_f(2.4,6.3,3)
    B.box((0,BWY-.03,PL+1.4),(1.5,.025,1.4),glassmat('#1A2630','#6A8A9E'),0)                                   # glass double door
    for xx in (-1.5,0,1.5): B.box((xx,BWY-.07,PL+1.4),(.04,.04,1.4),FRAME,.008)
    B.box((0,BWY-.07,PL+2.8),(1.54,.04,.05),FRAME,.008)
    for xx in (-.15,.15): B.box((xx,BWY-.13,PL+1.25),(.018,.025,.32),M('#C9CED6',.3,metal=.9),.006)
    for cx,hw in ((-6.68,.34),(-2.0,.3),(2.0,.3),(6.68,.34)): B.box((cx,BWY-.2,PL+(BZB-PL)/2),(hw,.3,(BZB-PL)/2),RIBX,.02)
    for cy in (1.2,5.9,10.9,15.9,20.4): B.box((BWX+.2,cy,PL+(BZB-PL)/2),(.3,.32,(BZB-PL)/2),RIBY,.02)
    win_s(1.75,5.4,3); win_s(6.4,10.4,3); win_s(11.4,15.4,3)
    B.box((BWX+.03,18.3,PL+1.15),(.03,.55,1.15),M(AMBD,.5),.01); B.box((BWX+.03,16.9,PL+2.2),(.03,.35,.3),GLASS,0)
    # ---- the big ribbed amber fascia with rounded corners, light strips top + bottom, the wordmark on the front and on the side
    path=rr_path(BFX,BFD,BRC)
    band(path,BZB,BZT,RIBU,'fascia'); B.box((0,BFD,(BZB+BZT)/2),(BFX,.05,(BZT-BZB)/2),M(AMBD,.6),0)
    B.poly([(x,y,BZT) for x,y in path],M('#3A3B40',.8)); B.poly([(x,y,BZB) for x,y in reversed(path)],M('#F3EFE6',.7))
    for (za,zb) in ((BZT-.14,BZT-.06),(BZB+.06,BZB+.14)): band(rr_path(BFX+.025,BFD,BRC+.025,Y0=-.025),za,zb,LED,'led')
    w=5.0; h=w*733/1452; zc=(BZB+BZT)/2+.02
    logo_tag(img_plane('ouii_wo.png',(0,-.06,zc),w,h,(0,-1,0),emit=.3,alpha=True,rough=.45)); logo_tag(img_plane('ouii_wo.png',(BFX+.06,SIDEWM[0],zc),w,h,(1,0,0),emit=.3,alpha=True,rough=.45))
    for lx in (-4.4,0,4.4): area((lx,.3,BZB-.12),55,(2.2,.5),(1,.9,.74),shadow=False)
    # ---- entrance planters with broad-leaf plants, low terrazzo wall + red pot (as in the render)
    for sx in (-1,1):
        B.box((sx*2.8,-2.5,PL+.3),(.5,.6,.3),TERR,.03); B.box((sx*2.8,-2.5,PL+.585),(.44,.54,.02),M('#4A3A2C',.9),.0); banana(sx*2.8,-2.5,PL+.58,1.15,seed=3+sx)
    B.box((-8.4,-.4,PL+.45),(.7,.16,.45),TERR,.03); B.cyl((-8.0,-2.5,PL+.28),.3,.56,M('#B8382E',.6),seg=14,r2=.36); banana(-8.0,-2.5,PL+.5,.85,seed=9,n=6)
    B.box((8.75,-2.55,PL+.3),(.5,.5,.3),TERR,.03); banana(8.75,-2.55,PL+.58,1.0,seed=12)
    if arch:
        BC=[M('#F06A22',.35,spec=.6),M('#FFFFFF',.35,spec=.6),M('#F2C12E',.35,spec=.6),M('#F2A21E',.35,spec=.6)]
        for k in range(25):
            a=pi*k/24; B.ico((2.05*math.cos(a),-3.0+.12*math.sin(k*2.4),PL+.3+3.05*math.sin(a)),.27+.03*math.sin(k*1.7),BC[k%4],sub=2)
    if tables:
        cafe_table(4.6,-1.75,PL); stool(4.6,-.93,PL); stool(5.55,-1.75,PL); cafe_table(-4.6,-1.75,PL); stool(-4.6,-.93,PL); stool(-5.55,-1.75,PL)
    # ---- roadside totem with the round sign
    B.cyl((-11.4,-9.3,2.2),.09,4.4,M('#D8D4CC',.5,metal=.3),seg=10); logo_tag(round_sign((-11.4,-9.42,4.3),.8,th=.2,emit=.3))
    # ---- far side of the road (set dressing, invented shop names), skyline, trees
    FAR=[('#E6DFD0',-41,6.5,11,'#3F6FA8','TAILORS'),('#E6DFD0',-27,6.5,9,'#B8402E','KARAHI HOUSE'),('#D2D9DD',-13,6.5,12,'#2E7A4A','PHARMACY'),('#E9E1CF',1,6.5,8,'#7A3FA0','FABRICS'),('#D8CDB8',15,6.5,13,'#C9772B','BAKERS'),('#CED6DA',29,6.5,10,'#2B58C9','ELECTRONICS'),('#E2D6C2',43,6.5,12,'#2E7D8A','BOOKS')]
    for col,cx,hw,ht,sc_,nm in FAR:
        B.box((cx,-27,ht/2),(hw,5.0,ht/2),M(col,.85,kind='wall'),.0); B.box((cx,-21.9,3.7),(hw-.3,.1,.5),M(sc_,.5),.02); sign_plain(nm,(cx,-21.78,3.7),.56,'#FFFFFF',n=(0,1,0))
        B.box((cx,-21.92,1.5),(hw-.6,.06,1.4),M('#30333A',.5,metal=.3),.01)
        for k in range(int(hw*2/2.4)):
            for fz in range(5,int(ht)-1,3): B.box((cx-hw+1.4+k*2.4,-21.95,fz+1.2),(.75,.05,.9),GLASS2 if (k+fz)%2 else GLASS,.0)
    SKY=['#D9D2C4','#C9D0D6','#E2D6C2','#CBD3D8','#DDD2BE','#BFC8D0']
    for i in range(34):
        x=-100+i*6.1+r.uniform(-2,2); y=r.uniform(50,100); hx=r.uniform(3,6); ht=r.uniform(12,40)
        B.box((x,y,ht/2),(hx,hx,ht/2),M(SKY[i%6],.85,kind='wall'),0)
        for fz in range(4,int(ht)-1,4): B.box((x,y-hx-.05,fz),(hx*.8,.05,.5),GLASS2,0)
    for cx,cy,hw,hd,ht,col in ((-27,9,7,9,8,'#E6DFD0'),(-30,29,9,7,12,'#CFD6DA'),(31,10,8,10,10,'#DCD3C0'),(30,34,9,8,14,'#C8D0D5'),(2,40,12,7,10,'#E2D6C2')):
        B.box((cx,cy,ht/2),(hw,hd,ht/2),M(col,.85,kind='wall'),.0)
        for k in range(int(hw*2/2.6)):
            for fz in range(2,int(ht)-1,3): B.box((cx-hw+1.4+k*2.6,cy-hd-.05,fz+1.0),(.8,.05,.8),GLASS2 if (k+fz)%2 else GLASS,.0)
    for tx,ty,s_,pm in ((-13.5,2,1.5,True),(-13.8,9,1.6,True),(-13.4,16,1.5,True),(-15.5,-9.6,1.7,False),(-23,-9.7,1.6,False),(17.8,-9.6,1.5,False),(25,-9.7,1.7,False),(19.5,3,1.5,True),(19.8,11,1.6,True),(19.4,19,1.5,True),
                     (-22,-20.6,1.6,False),(-7,-20.6,1.9,False),(8,-20.6,1.6,False),(22,-20.6,1.8,False),(-6,27,1.8,False),(5,28,1.6,False),(14,27,1.9,False),(-16,26,1.7,False)):
        tree(tx,ty,0,s_,int(tx*7+ty),palm=pm)
    B.done('branch2')
    V={}
    if cars: V['black']=sedan(12.4,2.9,250,'#16171B'); V['silver']=sedan(12.8,6.6,250,'#B4B7BD'); V['grey']=sedan(13.2,10.3,250,'#8E9197'); V['white']=sedan(-14.2,-6.6,90,'#E8E8E4')
    return V
# ================================================================ FOOD STREET (old-Lahore food street: shops, awnings, wooden balconies, light strings, the mosque at the far end)
STW=4.6
FOODS=['LASSI','NIHARI','HALWA PURI','KULFI','FALOODA','CHAI','JALEBI','SAMOSA','KARAHI','NAAN','FRUIT CHAAT','DAHI BHALLAY']
COPPER=M('#B8703A',.35,metal=.8); NAANM=M('#D9B27A',.8); NAAN2=M('#CFA468',.8); CURRY=M('#A8541E',.6); GOLDF=M('#D9A14A',.7)
SIGNT={}
def catenary(a,b,sag,n,r_,mat,bulb=None):
    pts=[(L(a[0],b[0],k/n),L(a[1],b[1],k/n),L(a[2],b[2],k/n)-sag*4*(k/n)*(1-k/n)) for k in range(n+1)]
    for p0,p1 in zip(pts,pts[1:]): seg(p0,p1,r_,mat,sides=4)
    if bulb:
        for k in range(1,n): B.ico((pts[k][0],pts[k][1],pts[k][2]-.08),.07,bulb,sub=1)
def hang_sign(body,loc,n,size=.3,col='#B8302A',keep=True):
    """board hanging on two chains; its text must stay readable"""
    w=.62*size*len(body)+.3; a=math.atan2(n[0],-n[1]); c=math.cos(a); s_=math.sin(a)
    B.box(loc,(w/2,.03,size*.85),M(col,.6),.02,rot=(0,0,a))
    for e in (-1,1): B.box((loc[0]+e*(w/2-.1)*c,loc[1]+e*(w/2-.1)*s_,loc[2]+size*.85+.25),(.01,.01,.25),M('#2A2A2E',.5,metal=.5),0)
    t=text(body,(loc[0]+n[0]*.045,loc[1]+n[1]*.045,loc[2]),n,size,M('#FFF6E0',.5,emit=.35),.012); SIGNT[body]=t
    return t
def naan_stack(x,y,z,n=5,r_=.17):
    for i in range(n): B.cyl((x+.012*(i%2),y,z+.008+i*.016),r_,.014,NAANM if i%2 else NAAN2,seg=12)
def thali(x,y,z,col=None,r_=.2):
    B.cyl((x,y,z+.008),r_,.016,STEEL,seg=18)
    if col: B.cyl((x,y,z+.02),r_*.84,.012,M(col,.7),seg=16)
def karahi(x,y,z,col='#A8541E'):
    B.cyl((x,y,z+.05),.2,.1,M('#2A2A2E',.4,metal=.6),seg=16,r2=.26); B.cyl((x,y,z+.1),.235,.012,M(col,.6),seg=16)
    for i in range(5): a=i*1.3; B.ico((x+.11*math.cos(a),y+.11*math.sin(a),z+.115),.04,M(shade(col,.75),.7),sub=1)
def cart(x,y,face=-1,col='#2E7D8A',roof='#E0A21E',sign=None,w=.8,l=1.1):
    """vendor hand-cart, long side along y; face = x direction of the customer side (the sign hangs there)"""
    WD=M('#7A4E2C',.6,kind='wood'); B.box((x,y,.75),(w,l,.12),M(col,.6),.02); B.box((x,y,.9),(w+.04,l+.04,.03),WD,.01)
    for sx in (-1,1):
        for sy in (-1,1): B.box((x+sx*(w-.06),y+sy*(l-.06),1.7),(.03,.03,.8),WD,.005)
        B.cyl((x+sx*(w+.03),y,.42),.42,.07,M('#3A2A1E',.6),rot=(0,R(90),0),seg=16); B.cyl((x+sx*(w+.05),y,.42),.1,.08,M('#C9CDD6',.3,metal=.8),rot=(0,R(90),0),seg=8)
    B.box((x,y,2.53),(w+.2,l+.2,.04),M(roof,.8,kind='fabric'),.01); B.box((x+face*(w+.2),y,2.34),(.015,l+.2,.19),M(shade(roof,.72),.8,kind='fabric'),0)
    if sign:
        SIGNT[sign]=text(sign,(x+face*(w+.225),y,2.34),(face,0,0),.25,M('#FFFFFF',.5,emit=.35),.008)
def gourd(x,y,z,s=1.0):
    B.ico((x,y,z),.085*s,M('#9DBF5A',.6),sc=(1,1,.82),sub=2); B.cyl((x,y,z+.075*s),.014,.03,M('#5E7A30',.7),seg=6)
def street(night=False):
    r=random.Random(11)
    OC=['#C9A27A','#D9C9A8','#B0603C','#E2D2B4','#C86A4A','#D8B890','#9E5A3C','#E6D8BC','#B8734A']; AW=['#B8302A','#2E7D8A','#E0A21E','#3E6FA8','#2E8B57','#7A3FA0']
    PAVE=M('#8F7562',.85,kind='concrete',sc=.6); WIN=M('#FFCF7A',.4,emit=2.4) if night else M('#2A211C',.5); WINB=M('#3A2C22',.5); WOOD=M('#6A4226',.6,kind='wood'); WD2=M('#3E2A1C',.6,kind='wood')
    BULB=M('#FFD98A',.4,emit=(7.0 if night else .3)); WIRE=M('#1A1A1E',.6); SIGNS=[]
    B.box((0,40,-.08),(80,90,.05),M('#7A6454',.9),0); B.box((0,34,-.03),(STW,48,.03),PAVE,0)
    ZONES=[(5.3,8.8,-1),(11.7,14.3,1),(18.1,22.0,-1),(25.1,27.9,1),(31.7,34.3,-1)]
    k=0
    for side in (-1,1):
        y=-13.0
        while y<72:
            wd=r.uniform(5.2,7.2); ht=r.choice((7.4,8.6,9.8,11.0)); col=OC[(k*2+(0 if side<0 else 3))%len(OC)]; xf=side*STW; cy=y+wd/2; hw=wd/2-.05
            B.box((side*(STW+3.0),cy,ht/2),(3.0,hw,ht/2),M(col,.85,kind='wall'),0)
            B.box((xf-side*.01,cy,1.4),(.03,hw-.45,1.4),M('#241C18',.7),0)
            for e in (-1,1): B.box((xf-side*.05,cy+e*(hw-.25),1.5),(.07,.2,1.5),M(shade(col,.8),.85,kind='wall'),.01)
            ac=AW[k%len(AW)]
            B.box((xf-side*.8,cy,3.0),(.85,hw-.2,.03),M(ac,.8,kind='fabric'),0,rot=(0,R(side*13),0)); B.box((xf-side*1.62,cy,2.72),(.015,hw-.2,.13),M(shade(ac,.85),.8,kind='fabric'),0)
            nm=FOODS[k%len(FOODS)]
            for yc,sd,snm in ((7.0,-1,'SIRI PAYE'),(19.5,-1,'BBQ TIKKA')):
                if sd==side and cy-hw<=yc<cy+hw: nm=snm
            bw=min(hw-.3,.2*len(nm)+.45)
            sz=4.3 if nm=='BBQ TIKKA' else 3.95      # (the grill is shot from close by: its board sits clear above the awning)
            B.box((xf-side*.07,cy,sz),(.05,bw,.4),M(shade(ac,.72),.6),.01); SIGNS.append((nm,(xf-side*.14,cy,sz),-side))
            if not any(z0<cy+hw and cy-hw<z1 and sd==side for z0,z1,sd in ZONES):                       # ordinary shop: a counter with jars, pots and trays
                B.box((side*3.95,cy,.5),(.3,hw-.8,.5),M(shade(ac,.6),.7,kind='wood'),.02); B.box((side*3.95,cy,1.02),(.34,hw-.76,.025),M('#E8E2D2',.5),.01)
                for q in range(int((hw-.9)*2/.55)):
                    gy=cy-hw+1.05+q*.55; gk=(q+k)%4
                    if gk==0: B.cyl((side*3.95,gy,1.2),.15,.32,M(r.choice(['#C2591E','#E0A21E','#8E2A3A','#3E6FA8']),.3,spec=.7),seg=12); B.cyl((side*3.95,gy,1.37),.16,.03,STEEL,seg=12)
                    elif gk==1: B.cyl((side*3.95,gy,1.1),.2,.12,STEEL,seg=14,r2=.24); B.cyl((side*3.95,gy,1.165),.22,.012,M(r.choice(['#C9953A','#F4F1EA','#A8541E']),.6),seg=14)
                    elif gk==2: naan_stack(side*3.95,gy,1.045,6)
                    else:
                        for j in range(4): B.ico((side*3.95+.07*(j%2)-.035,gy+.07*(j//2)-.035,1.1),.06,M(r.choice(['#E07A2E','#F2C12E','#C9302C']),.6),sub=1)
            z=5.7
            while z+1.5<ht:
                nwin=2 if wd<6.2 else 3
                for j in range(nwin):
                    wy=cy+(j-(nwin-1)/2)*1.9
                    B.box((xf-side*.03,wy,z),(.04,.5,.75),WIN if (j+k+int(z))%3 else WINB,0); B.box((xf-side*.06,wy,z+.8),(.06,.58,.06),WOOD,.01); B.box((xf-side*.06,wy,z-.8),(.09,.6,.05),WOOD,.01)
                    for e in (-1,1): B.box((xf-side*.07,wy+e*.52,z),(.03,.06,.75),WD2,.005)
                if r.random()<.55:
                    B.box((xf-side*.38,cy,z-.95),(.38,hw*.7,.06),WOOD,.02); B.box((xf-side*.72,cy,z-.62),(.03,hw*.7,.03),WD2,.01); B.box((xf-side*.72,cy,z-.32),(.04,hw*.7,.04),WOOD,.01)
                    for q in range(int(hw*1.4/.45)+1): B.box((xf-side*.72,cy-hw*.7+q*.45,z-.62),(.03,.03,.3),WOOD,.005)
                z+=2.5
            B.box((side*(STW+3.0),cy,ht+.12),(3.06,hw+.03,.12),M(shade(col,.85),.85),.02)
            if r.random()<.5: B.cyl((side*(STW+2.2+r.uniform(0,1.5)),cy+r.uniform(-1,1),ht+.8),.5,1.1,M(r.choice(['#2E5E8A','#1E1E22','#D8D4CA']),.6),seg=10)
            y+=wd; k+=1
    for i in range(2,13): yy=-8+i*6.3; catenary((-STW,yy,6.7+(i%2)*.5),(STW,yy+r.uniform(-1.5,1.5),6.3),.9,12,.01,WIRE,BULB)
    KC=['#C9302C','#2E8B6E','#F2C12E','#2B58C9','#E07A2E','#D98AA8']
    for i in range(8):
        kx=r.uniform(-22,22); ky=r.uniform(25,80); kz=r.uniform(15,26); B.box((kx,ky,kz),(.8,.02,.8),M(KC[i%6],.5,emit=.2),.0,rot=(0,R(45),r.uniform(-.4,.4))); B.box((kx,ky,kz-1.2),(.04,.02,.55),M('#F4F1EA',.5),.0)
    for px,py in ((-3.9,-3.2),(3.9,-5.5),(-3.95,10.8),(3.9,8.2),(3.95,17.0),(-3.9,24.5),(3.9,30.5),(-3.9,29.0)):
        B.cyl((px,py,.3),.3,.6,M('#B4694A',.8),seg=12,r2=.36); B.ico((px,py,1.0),.5,LEAF,sc=(1,1,1.2),sub=1); B.ico((px+.18,py-.1,1.4),.36,LEAF2,sub=1)
    mosque(0,118,z0=0,s=.9)
    st_table(); st_paye(night); st_chanay(); st_bbq(night); st_teenday(); st_mithai()
    B.done('street')
    for nm,loc,sd in SIGNS: SIGNT[nm]=text(nm,loc,(sd,0,0),.46,M('#FFF6E0',.5,emit=.15),.012)
    mbike(-3.3,-4.6,100,'#B8232E'); rick(2.6,44,270,'#2E8B6E')
    return dict(bulb=BULB)
def st_table():
    """long street table on the right (x 1.5..2.4, y -.45..5.05) with a bench behind it: three eaters sit at y = .4 / 2.3 / 4.2 facing the street"""
    T=TBL_H; wtable(1.95,2.3,.46,2.75); B.box((2.79,2.3,SEAT_H-.03),(.21,2.72,.03),WOODM,.015)
    for sy in (-2.4,0,2.4):
        for sx in (-.15,.15): B.box((2.79+sx,2.3+sy,(SEAT_H-.06)/2),(.03,.03,(SEAT_H-.06)/2),WOODD,.005)
    GING=M('#B8302A',.85,kind='gingham',h2='#F4F1EA',sc=14); B.box((1.95,2.3,T+.003),(.47,2.77,.003),GING,0); SKT=M('#8E2A24',.85,kind='fabric'); B.box((1.482,2.3,T-.29),(.006,2.77,.3),SKT,0); B.box((1.476,2.3,T-.55),(.004,2.77,.03),M('#F1E7D2',.85,kind='fabric'),0)
    for e in (-1,1): B.box((1.95,2.3+e*2.757,T-.29),(.47,.006,.3),SKT,0)
    thali(2.11,2.3,T,'#C9953A',.22); naan_stack(1.72,2.86,T,10); karahi(1.74,1.72,T); B.cyl((2.2,1.62,T+.11),.06,.22,M('#F4F1EA',.4),seg=12); B.cyl((2.2,2.95,T+.11),.06,.22,M('#F4F1EA',.4),seg=12)
    thali(2.11,.4,T,None,.21)
    for j in range(5): a=j*1.257; B.ico((2.11+.1*math.cos(a),.4+.1*math.sin(a),T+.06),.062,GOLDF,sc=(1,.8,.85),sub=1)
    B.cyl((1.72,.05,T+.04),.09,.08,STEEL,seg=12); B.cyl((1.72,.05,T+.075),.08,.012,M('#5E8A2E',.6),seg=12); B.cyl((2.2,.95,T+.11),.06,.22,M('#F4F1EA',.4),seg=12)
    thali(2.11,4.2,T,'#C9953A',.21); naan_stack(1.72,4.55,T,5); B.cyl((1.72,3.8,T+.04),.1,.08,STEEL,seg=12); B.cyl((1.72,3.8,T+.075),.09,.012,M('#C2591E',.6),seg=12)
def st_paye(night=False):
    """paye shop on the left: tiled counter, the big copper deg on its fire, hanging sign; a customer table in front"""
    TL=M('#2E6F8A',.4,kind='tile',h2='#F1EEE6',sc=5)
    B.box((-3.4,7.0,.5),(.5,1.5,.5),TL,.02); B.box((-3.4,7.0,1.02),(.56,1.56,.03),M('#E8E2D2',.5),.01)
    B.box((-3.4,6.05,1.12),(.44,.44,.08),M('#3A3A3E',.6),.02); B.box((-3.4,6.05,1.13),(.3,.3,.076),M('#FF7A2A',.4,emit=3.0),.0)
    B.cyl((-3.4,6.05,1.62),.46,.84,COPPER,seg=20,r2=.36); B.cyl((-3.4,6.05,2.04),.38,.03,COPPER,seg=20); B.cyl((-3.4,6.05,2.05),.33,.02,M('#8E4A1E',.5),seg=18)
    naan_stack(-3.35,7.15,1.05,8)
    for i in range(3): B.cyl((-3.4,7.75+i*.3,1.09),.11,.08,STEEL,seg=12,r2=.13)
    wtable(-1.58,7.18,.42,.42); stool(-2.3,7.6,0,h=SEAT_H,col=WOODM); CL=M('#2E6F8A',.85,kind='gingham',h2='#F4F1EA',sc=12)
    B.box((-1.58,7.18,TBL_H+.003),(.43,.43,.003),CL,0); B.box((-1.153,7.18,TBL_H-.29),(.006,.43,.3),CL,0); B.box((-1.58,6.753,TBL_H-.29),(.43,.006,.3),CL,0)
    B.cyl((-1.72,7.26,TBL_H+.04),.13,.08,STEEL,seg=14,r2=.16); B.cyl((-1.72,7.26,TBL_H+.078),.145,.012,M('#8E4A1E',.5),seg=14); naan_stack(-1.36,7.0,TBL_H,3,.15)
def st_chanay():
    cart(3.08,13.0,-1,'#2E7D8A','#E0A21E','CHANAY')
    B.cyl((3.3,12.55,1.2),.36,.54,STEEL,seg=18); B.cyl((3.3,12.55,1.475),.33,.02,M('#C9953A',.6),seg=18)
    for i in range(7): a=i*.9; B.ico((3.3+.2*math.cos(a),12.55+.2*math.sin(a),1.49),.03,M(('#5E8A2E','#F4F1EA','#C9302C')[i%3],.6),sub=1)
    naan_stack(3.25,13.5,.93,9); plate_stack(2.85,13.85,.93,6,seed=4,r_=.15)
def st_bbq(night=False):
    r=random.Random(21); GX,GY=-3.0,19.5
    for sx in (-.25,.25):
        for sy in (-.9,.9): B.box((GX+sx,GY+sy,.45),(.03,.03,.45),BLK,.004)
    B.box((GX,GY,.95),(.34,1.05,.1),M('#2A2A2E',.5,metal=.5),.02); COAL=M('#FF5A1E',.5,emit=(6.0 if night else 2.2)); B.box((GX,GY,1.03),(.28,.98,.03),M('#1E1A18',.9),0)
    for i in range(30): B.ico((GX+r.uniform(-.22,.22),GY+r.uniform(-.9,.9),1.07),.05,COAL if i%3 else M('#3A2A22',.9),sub=1)
    for i in range(8):
        yy=GY-.8+i*.23; B.cyl((GX+.05,yy,1.17),.008,.95,STEEL,rot=(0,R(90),0),seg=6)
        for j in range(4): B.box((GX-.2+j*.15,yy,1.17),(.055,.05,.045),M(('#8E3A1E','#A8521E','#7A2E18')[(i+j)%3],.7),.015)
    B.box((-3.6,21.2,.5),(.35,.45,.5),WOODM,.02); thali(-3.6,21.2,1.0,'#8E3A1E',.22); B.cyl((-3.6,20.9,1.07),.07,.14,M('#C9302C',.4),seg=10)
    wtable(-1.25,21.0,.42,.42); stool(-1.75,21.55,0,h=SEAT_H,col=WOODM); CL=M('#1F5A4A',.85,kind='fabric'); B.box((-1.25,21.0,TBL_H+.003),(.43,.43,.003),CL,0); B.box((-.823,21.0,TBL_H-.29),(.006,.43,.3),CL,0); B.box((-1.25,20.573,TBL_H-.29),(.43,.006,.3),CL,0); thali(-1.3,21.05,TBL_H,'#8E3A1E',.2); naan_stack(-1.0,20.8,TBL_H,3,.15)
def st_teenday():
    r=random.Random(31); cart(3.08,26.5,-1,'#6F7A52','#9A9A86','TEENDAY')
    B.cyl((3.3,26.5,1.0),.55,.16,M('#B8905A',.8,kind='fabric'),seg=16,r2=.62)
    for lay,(n,rad) in enumerate(((9,.42),(6,.28),(3,.14),(1,0))):
        for i in range(n): a=2*pi*i/max(1,n)+lay*.4; gourd(3.3+rad*math.cos(a),26.5+rad*math.sin(a),1.12+lay*.13)
    B.cyl((3.3,27.25,1.0),.2,.14,STEEL,seg=14,r2=.24); B.cyl((3.3,27.25,1.075),.22,.012,M('#B8862E',.5),seg=14)
    for i in range(4): a=i*1.6; gourd(3.3+.1*math.cos(a),27.25+.1*math.sin(a),1.11,.75)
def st_mithai():
    cart(-3.08,33.0,1,'#F2C9D2','#B8456A','MITHAI'); z=.93
    B.box((-3.3,32.45,z+.03),(.5,.3,.03),STEEL,.01); B.box((-3.3,32.45,z+.055),(.46,.26,.01),M('#9A4A1E',.3,spec=.8),0)
    for i in range(12): B.ico((-3.6+.2*(i%4),32.3+.15*(i//4),z+.1),.07,M('#5A2A14',.35,spec=.7),sub=2)
    B.box((-3.3,33.1,z+.03),(.5,.3,.03),STEEL,.01)
    for i in range(10): B.cyl((-3.6+.2*(i%4)+.05*(i//4),32.95+.15*(i//4),z+.075+.02*(i%2)),.085,.03,M('#F28A1E',.4,spec=.6),seg=10)
    B.box((-3.3,33.75,z+.03),(.5,.28,.03),STEEL,.01)
    for i in range(12): B.box((-3.62+.21*(i%4),33.62+.14*(i//4),z+.09),(.085,.055,.04),M(('#F4F1EA','#F2A6B8','#9DBF5A')[i%3],.6),.01)
# ================================================================ DRAWING ROOM (guests) — sage walls, cream sofas, tea table
LSEAT={'son':(-1.8,2.3,0),'dad':(0,2.3,0),'mom':(1.8,2.3,0),'gaun':(-3.75,-.15,90),'gunc':(-3.75,1.65,90)}
def sofa(x,y,rz,hw,col,cu):
    a=R(rz); c=math.cos(a); s=math.sin(a)
    def P(lx,ly): return (x+lx*c-ly*s,y+lx*s+ly*c)
    px,py=P(0,-.1); B.box((px,py,.17),(hw,.42,.17),col,.04,rot=(0,0,a)); B.box((px,py,.43),(hw-.03,.4,.09),col,.06,rot=(0,0,a))
    px,py=P(0,.47); B.box((px,py,.72),(hw,.14,.6),col,.08,rot=(0,0,a))
    for e in (-1,1): px,py=P(e*(hw+.13),-.05); B.box((px,py,.42),(.14,.5,.42),col,.07,rot=(0,0,a))
    for e in (-1,1): px,py=P(e*(hw-.42),.3); B.box((px,py,.82),(.3,.07,.26),cu,.07,rot=(R(-12),0,a))
def lounge():
    FL=M('#9A7A58',.45,kind='wood',sc=.5); WALL=M('#AFC3AE',.9,kind='wall'); WHT=M('#F2EEE6',.8); SOFA=M('#E9DFC8',.85,kind='fabric'); CUSH=M('#D9A82E',.85,kind='fabric'); CUSH2=M('#2E6F8A',.85,kind='fabric'); FR=M('#3A2A1E',.5,kind='wood')
    B.box((0,0,-.05),(5.7,6.6,.05),FL,0); B.box((0,0,3.55),(5.7,6.6,.05),WHT,0)
    B.box((-1.45,3.7,1.75),(4.25,.1,1.75),WALL,0); B.box((5.1,3.7,1.75),(.6,.1,1.75),WALL,0); B.box((3.65,3.7,3.15),(.85,.1,.35),WALL,0)      # back wall with the door gap x 2.8..4.5
    for (cx,hx) in ((-1.45,4.25),(5.1,.6)): B.box((cx,3.59,.09),(hx,.015,.09),WHT,.0)
    for xx in (2.77,4.53): B.box((xx,3.66,1.4),(.05,.14,1.4),WHT,.01)
    B.box((3.65,3.66,2.83),(.93,.14,.05),WHT,.01)
    B.box((-5.6,0,1.75),(.1,6.6,1.75),WALL,0); B.box((5.6,0,1.75),(.1,6.6,1.75),WALL,0); B.box((0,-6.5,1.75),(5.7,.1,1.75),WALL,0)
    B.box((3.65,5.2,-.04),(1.6,1.5,.05),M('#C9B48A',.5,kind='tile',h2='#BDA87E',sc=2),0); B.box((3.65,6.6,1.75),(1.7,.1,1.75),M('#E6D8BC',.9,kind='wall'),0)       # hallway beyond the door
    for xx in (2.1,5.2): B.box((xx,5.2,1.75),(.1,1.5,1.75),M('#E6D8BC',.9,kind='wall'),0)
    B.box((3.65,6.48,1.9),(.4,.03,.55),FR,.01); B.box((3.65,6.45,1.9),(.33,.01,.48),M('#7A9AB0',.6),0)
    B.box((0,.6,.006),(3.3,2.3,.006),M('#1F4E5A',.9,kind='fabric'),.0); B.box((0,.6,.009),(3.05,2.05,.006),M('#E9DFC8',.9,kind='fabric'),.0); B.box((0,.6,.012),(2.85,1.85,.006),M('#2E6F8A',.9,kind='fabric'),.0)
    sofa(0,2.3,0,1.75,SOFA,CUSH)
    for sx in (-.95,.95): B.cyl((sx,-1.45,.26),.34,.52,M('#B8905A',.8,kind='fabric'),seg=16,r2=.28); B.cyl((sx,-1.45,.535),.33,.04,CUSH2,seg=16)
    wtable(0,.75,1.55,.42,h=.62,col=WOODD); B.box((0,.75,.626),(.9,.3,.004),M('#F1E7D2',.8,kind='fabric'),0)
    # back wall: three frames over the sofa, sconces, console with lamp + vase; left wall: window with curtains; corner plant
    for fx_,fw,fh,c1,c2 in ((-1.55,.45,.56,'#2E5E6A','#E8C25A'),(0,.66,.46,'#B5542E','#F1E7D2'),(1.55,.45,.56,'#3E5A3A','#E2C28A')):
        B.box((fx_,3.57,2.35),(fw+.06,.03,fh+.06),FR,.01); B.box((fx_,3.54,2.35),(fw,.01,fh),M('#F4EFE2',.8),.0); B.box((fx_,3.53,2.35),(fw*.72,.01,fh*.72),M(c1,.7),.0); B.cyl((fx_,3.52,2.35),min(fw,fh)*.36,.012,M(c2,.6),rot=(R(90),0,0),seg=20)
    for sx in (-2.9,2.35): B.cyl((sx,3.5,2.3),.11,.3,M('#F2D9A0',.5,emit=1.8),seg=10,r2=.07)
    B.box((-4.6,3.2,.45),(.7,.3,.45),WOODM,.03); B.cyl((-4.6,3.2,1.45),.2,.4,M('#F2D9A0',.5,emit=1.6),seg=14,r2=.12); B.cyl((-4.6,3.2,1.1),.04,.3,M('#C9A24A',.3,metal=.8),seg=8)
    B.box((-5.5,-1.6,1.9),(.03,1.3,1.0),M('#BFE0F2',.2,emit=1.5),.0)
    for s_ in (-1,1): B.box((-5.42,-1.6+s_*1.5,1.8),(.05,.34,1.35),M('#D9A82E',.85,kind='fabric'),.03)
    B.box((-5.42,-1.6,3.12),(.06,1.95,.06),FR,.01)
    for px,py,s_ in ((4.9,3.0,1.1),(4.9,-2.6,1.0)): B.cyl((px,py,.3),.3,.6,M('#B4694A',.8),seg=12,r2=.36); B.ico((px,py,1.05),.5*s_,LEAF,sc=(1,1,1.3),sub=1); B.ico((px+.15,py-.1,1.5),.36*s_,LEAF2,sub=1)
    B.box((5.2,.4,.55),(.3,.8,.55),WOODM,.03); B.cyl((5.2,.2,1.25),.1,.3,M('#3E6FA8',.4),seg=12,r2=.06); B.box((5.2,.8,1.2),(.2,.03,.1),FR,.01)
    B.done('lounge')
    # tea things on the table: static tray + teapot; every eatable is its own object so it can vanish when the family pounces
    T=.63; FOOD=[]
    tr=empty((0,0,0)); obox((-.95,.75,T+.012),(.42,.26,.012),STEEL,.008,tr); ocyl((-1.1,.78,T+.12),.11,.18,M('#F4F1EA',.35),tr,rot=(0,0,0),seg=14); ocyl((-1.1,.78,T+.225),.05,.04,M('#C9A24A',.3,metal=.8),tr,rot=(0,0,0),seg=10); obox((-.95,.78,T+.14),(.07,.015,.015),M('#F4F1EA',.35),.006,tr)
    for i,(cx,cy) in enumerate(((-.78,.62),(-.78,.9))): ocyl((cx,cy,T+.06),.055,.075,M('#F4F1EA',.35),tr,rot=(0,0,0),seg=12); ocyl((cx,cy,T+.092),.045,.01,M('#8E5A2E',.5),tr,rot=(0,0,0),seg=10)
    for (px,py,rr_) in ((-.15,.72,.24),(.5,.62,.2),(1.05,.85,.22)): ocyl((px,py,T+.01),rr_,.016,M('#F4F1EA',.4),tr,rot=(0,0,0),seg=18)
    for j in range(7): a=j*.9; d_=.13 if j<6 else 0; FOOD.append(oico((-.15+d_*math.cos(a),.72+d_*math.sin(a),T+.075+(.07 if j==6 else 0)),.075,GOLDF,None,sc=(1,.75,.85),sub=1,smooth=False))
    for j in range(8): a=j*.785; FOOD.append(ocyl((.5+.11*math.cos(a),.62+.11*math.sin(a),T+.035),.05,.02,M('#C9953A',.7),None,rot=(0,0,0),seg=10))
    for j in range(5): a=j*1.257; FOOD.append(obox((1.05+.1*math.cos(a),.85+.1*math.sin(a),T+.07),(.06,.045,.05),M(('#F2A6B8','#F4F1EA','#7A4A2A')[j%3],.6),.012,None,rot=(0,0,a)))
    # the door (hinge at x 4.25): starts open into the hallway
    DR=[]
    for sgn,hx in ((1,2.8),(-1,4.5)):
        d=empty((hx,3.68,0)); obox((sgn*.425,0,1.375),(.425,.03,1.375),M('#7A4E2C',.55,kind='wood'),.015,d); obox((sgn*.76,-.05,1.3),(.03,.03,.06),M('#C9A24A',.3,metal=.9),.01,d); DR.append((d,sgn))
    return dict(food=FOOD,door=DR)
# ================================================================ small pieces: wall calendar, x-ray panel, festival dressing
def calwall():
    WALL=M('#CDB98F',.9,kind='wall'); FR=M('#3A2A1E',.5,kind='wood'); ORG=M('#F06A22',.5)
    B.box((0,.12,1.9),(3.4,.1,2.6),WALL,0); B.box((0,.0,.5),(3.4,.03,.5),M('#C9B48A',.85,kind='wall'),.01); B.box((0,-.02,1.02),(3.4,.04,.03),FR,.01)
    B.box((0,-.02,1.95),(.56,.03,.78),FR,.015)                                                     # backing board
    for sx in (-.3,.3): B.cyl((sx,-.07,2.68),.035,.03,M('#C9CDD6',.3,metal=.9),rot=(R(90),0,0),seg=10)
    B.box((0,-.055,1.93),(.48,.004,.72),M('#FBF8F0',.7),.0); B.box((0,-.062,2.52),(.48,.004,.12),ORG,.0)
    for i in range(14):
        rr=random.Random(i); B.cyl((rr.uniform(-.42,.42),-.064,rr.uniform(1.25,2.35)),rr.uniform(.012,.022),.004,M(rr.choice(['#F2C12E','#E0282A','#F06A22','#2E8B6E']),.5),rot=(R(90),0,0),seg=8)
    B.box((-2.1,.0,2.3),(.42,.03,.52),FR,.01); B.box((-2.1,-.03,2.3),(.36,.01,.46),M('#F4EFE2',.8),.0); B.box((-2.1,-.04,2.3),(.26,.01,.34),M('#2E6F8A',.7),.0)
    B.box((2.1,.0,1.5),(.5,.16,.03),FR,.01); B.cyl((2.0,-.02,1.68),.1,.3,M('#B4694A',.8),seg=10,r2=.13); B.ico((2.0,-.02,2.0),.26,LEAF,sc=(1,1,1.2),sub=1); B.box((2.35,-.02,1.62),(.07,.05,.09),M('#8E2A3A',.6),.01)
    B.done('calwall')
    for body,z,sz,col,e in (('NATIONAL HOLIDAY',2.52,.078,'#FFFFFF',.25),('LOADED',1.66,.15,'#E8501A',0),('FRIES DAY',1.44,.15,'#E8501A',0)):
        t=text(body,(0,-.07,z),(0,-1,0),sz,M(col,.5,emit=e),.004); t['keep']=1
    ocyl((0,-.064,2.08),.27,.012,M('#F06A22',.5),None,rot=(R(90),0,0),seg=36); logo_tag(img_plane('ouii_w.png',(0,-.074,2.085),.4,.4*WM_AR,(0,-1,0),alpha=True,rough=.5))
    # the ordinary page on top, torn off in the shot
    pg=empty((0,-.075,2.62)); obox((0,0,-.68),(.48,.004,.68),M('#EDEAE2',.75),.0,pg); obox((0,-.006,-.1),(.48,.003,.1),M('#8A8F98',.6),.0,pg)
    for body,z,sz,col in (('MONDAY',-.1,.1,'#FFFFFF'),('12',-.62,.5,'#3A3D44'),('WORK DAY',-1.12,.09,'#8A8F98')):
        t=text(body,(0,-.012,z),(0,-1,0),sz,M(col,.6),.003,pg); t['keep']=1
    return dict(page=pg)
def xray(H):
    """see-through panel on the torso: two stomach tanks (FOOD / DESSERT). returns dict(panel, f1, f2, lab2, bits)"""
    u=H['u']; pe=empty((0,-.5*u-.05,3.0*u),H['root']); NAVY=M('#0E1A2E',.4,emit=.25); CY=M('#6FE0FF',.3,emit=3.0); PINK=M('#F29AA8',.5); DK=M('#4A1A2A',.6)
    W_,H_=.42,.4
    obox((0,0,0),(W_,.014,H_),NAVY,.03,pe)
    for (cx,cz,hx,hz) in ((0,H_,W_,.012),(0,-H_,W_,.012),(-W_,0,.012,H_),(W_,0,.012,H_)): obox((cx,-.012,cz),(hx,.008,hz),CY,.004,pe)
    F=[]
    for j,(x,nm,col) in enumerate(((-.2,'FOOD','#C2591E'),(.2,'DESSERT','#F6E7C8'))):
        obox((x,-.02,-.06),(.155,.006,.265),PINK,.05,pe); obox((x,-.028,-.06),(.125,.006,.235),DK,.035,pe)
        fe=empty((x,-.036,-.29),pe); obox((0,0,.225),(.118,.005,.225),M(col,.6,emit=.35),.02,fe); F.append(fe)
        text(nm,(x,-.03,.3),(0,-1,0),.072 if j else .085,M('#FFFFFF',.4,emit=2.0),.003,pe)
    bits=[]
    for i in range(6):
        b=oico((.2,-.05,0),.035,M(('#5A2A14','#F28A1E','#F2A6B8')[i%3],.5,emit=.3),pe,sub=1); b.scale=(0,0,0); bits.append(b)
    full=text('FULL',(-.2,-.045,-.06),(0,-1,0),.085,M('#FFFFFF',.4,emit=2.5),.003,pe)
    return dict(pe=pe,f1=F[0],f2=F[1],bits=bits,full=full)
def confetti(x0,x1,y0,y1,ztop,n,seed=5,cols=('#F06A22','#FFFFFF','#E0282A','#F2C12E','#F2A21E'),size=.07,t0=None):
    r=random.Random(seed); MS=[M(c,.5,emit=.3) for c in cols]
    for i in range(n):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1); ph=r.uniform(0,1); sw=r.uniform(.15,.4); fr_=r.uniform(1.5,3.0); P=ztop/r.uniform(1.3,2.1)
        o=obox((0,0,0),(size,size*.65,.004),MS[i%len(MS)],0)
        def fn(o,t,x=x,y=y,ph=ph,sw=sw,fr_=fr_,P=P):
            if t0 is not None and (t<t0 or ztop*(1-(((t/P)+ph)%1.0))>ztop*(1-ph)+.01 and t<t0+P*(1-ph)): o.scale=(0,0,0); return
            o.scale=(1,1,1); q=((t/P)+ph)%1.0; o.location=(x+sw*math.sin(t*fr_+ph*9),y+sw*.6*math.cos(t*fr_*.8+ph*5),ztop*(1-q)); o.rotation_euler=(t*fr_*2.3+ph*6,t*fr_*1.7,t*.7+ph*6)
        fx.add(o,fn)
def fiesta_dress():
    """festival in front of the branch: bunting from the fascia to poles, banner over the entrance path, pedestal for the giant bowl"""
    POLE=M('#D8D4CC',.5,metal=.3); FL=[M('#F06A22',.6),M('#FFFFFF',.6),M('#E0282A',.6),M('#F2C12E',.6)]; WIRE=M('#F4F1EA',.6)
    for i,px in enumerate((-9.5,-4.8,4.8,9.5)):
        B.cyl((px,-11.2,2.6),.07,5.2,POLE,seg=8); a=(px*.72,-.05,BZT-.25); b=(px,-11.2,5.1); n=16
        for k in range(n):
            f0=k/n; f1=(k+1)/n; p0=Vector((L(a[0],b[0],f0),L(a[1],b[1],f0),L(a[2],b[2],f0)-1.0*4*f0*(1-f0))); p1=Vector((L(a[0],b[0],f1),L(a[1],b[1],f1),L(a[2],b[2],f1)-1.0*4*f1*(1-f1)))
            seg(tuple(p0),tuple(p1),.012,WIRE,sides=4); m=(p0+p1)/2; B.poly([tuple(p0),tuple(p1),(m.x,m.y,m.z-.42)],FL[(k+i)%4])
    for sx in (-3.3,3.3): B.cyl((sx,-3.75,1.9),.06,3.8,POLE,seg=8)
    B.box((0,-3.75,3.2),(3.3,.02,.42),M('#F06A22',.6,emit=.12),.0); B.box((0,-3.76,3.6),(3.3,.025,.03),M('#FFFFFF',.6),.0); B.box((0,-3.76,2.8),(3.3,.025,.03),M('#FFFFFF',.6),.0)
    B.cyl((0,-7.2,.45),1.0,.9,M('#F5F2EB',.6),seg=28); B.cyl((0,-7.2,.93),1.08,.06,M('#F06A22',.5),seg=28); B.cyl((0,-7.2,.06),1.1,.12,M('#F06A22',.5),seg=28)
    B.done('fiesta')
    t=text('LOADED FRIES DAY',(0,-3.78,3.2),(0,-1,0),.5,M('#FFFFFF',.5,emit=.5),.01); t['keep']=1

def balloons(n,x0,x1,y0,y1,z0,z1,seed=3,speed=1.1):
    """free balloons drifting up in the sky (kept above the roof line, so they never touch anything)"""
    r=random.Random(seed); BC=[M('#F06A22',.35,spec=.6),M('#FFFFFF',.35,spec=.6),M('#F2C12E',.35,spec=.6),M('#E0282A',.35,spec=.6)]
    for i in range(n):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1); zz=r.uniform(z0,z1); ph=r.uniform(0,6.28); sp=speed*r.uniform(.7,1.3)
        e=empty((x,y,zz)); oico((0,0,0),.3,BC[i%4],e,sc=(1,1,1.15),sub=2); obox((0,0,-.75),(.006,.006,.42),M('#F4F1EA',.6),0,e)
        def fn(o,t,x=x,y=y,zz=zz,ph=ph,sp=sp): o.location=(x+.25*math.sin(t*1.3+ph),y,zz+sp*t)
        fx.add(e,fn)

# ---------------------------------------------------------------- the brand's menu items as blocky food on plates (for the "eat, eat and eat" pop-ups)
def wrap_sleeve(r,x0,x1,seg,mat,parent):
    """open paper tube along x (UV: u around it with the seam underneath, v along it from x0 to x1)"""
    vs=[]; uvs=[]
    for j,x in enumerate((x0,x1)):
        for i in range(seg+1):
            th=2*pi*i/seg-pi/2; vs.append((x,r*math.cos(th),r*math.sin(th))); uvs.append((i/seg,j))
    n=seg+1; fs=[(i,i+1,n+i+1,n+i) for i in range(seg)]
    me=bpy.data.meshes.new('wsl'); me.from_pydata(vs,[],fs); uv=me.uv_layers.new(name='uv')
    for p in me.polygons:
        for li,vi in zip(p.loop_indices,p.vertices): uv.data[li].uv=uvs[vi]
        p.use_smooth=True
    o=bpy.data.objects.new('wsl',me); _col.objects.link(o); me.materials.append(mat); o.parent=parent; return o
def food_plate(kind,seed=1):
    """a white plate (rim radius .29, orange rim line) with one menu item on it: 'wrap' | 'burger' | 'fries' (fries cup + tenders + dip)"""
    e=empty((0,0,0)); r=random.Random(seed)
    WH=M('#EEEBE4',.3,spec=.6); RIM=M('#F06A22',.45,spec=.4); LET=M('#72B83E',.6); LET2=M('#5FA234',.6); CHK=M('#C9772B',.8,kind='scales',sc=2.4,spec=.2); CHK2=M('#B8662A',.8,kind='scales',sc=2.4,spec=.2)
    FRY=M('#F0BE3C',.5,spec=.3); FRY2=M('#E3A92E',.5,spec=.3)
    ocyl((0,0,.01),.2,.02,WH,e,rot=(0,0,0),seg=36); frustum_uv(.2,.29,.02,.056,36,WH,e); annulus(.268,.292,.0565,36,RIM,e); frustum_uv(.2,.292,.0,.056,36,M('#DEDAD0',.35,spec=.5),e)
    f=empty((0,0,.021),e); f.scale=(1.32,1.32,1.32); Z=0.0
    if kind=='wrap':
        TORT=M('#ECD9AC',.7); TORTD=M('#D9BE86',.75); PAP=M('#E2457C',.55,kind='gingham',h2='#FBF7F2',sc=13)
        f.scale=(1.02,1.02,1.02); w=empty((.012,.008,Z+.1),f,rot=(0,0,R(215)))                                             # lies across the plate, open end toward the viewer's lower right (as in the photo)
        ocyl((.02,0,0),.095,.34,TORT,w,rot=(0,R(90),0),seg=18); ocyl((.192,0,0),.083,.012,TORTD,w,rot=(0,R(90),0),seg=18)      # the tortilla roll + the darker filling face
        wrap_sleeve(.101,-.175,.025,40,img_mat(TEX+'wrap_ouii.png',rough=.55,spec=.3),w); ocyl((-.19,0,0),.101,.035,M('#D02C28',.55),w,rot=(0,R(-90),0),seg=18,r2=.055)       # the Ouii paper sleeve (white "ouii" print as on the real wrapper), twisted shut at the end
        for i in range(8):                                                                      # lettuce frill around the open end
            a=2*pi*i/8; obox((.2,.072*math.cos(a),.072*math.sin(a)),(.04,.036,.008),LET if i%2 else LET2,.004,w,rot=(a+pi/2,0,R(r.uniform(-14,14))))
        for (dy,dz,c) in ((-.03,.022,CHK),(.032,-.016,CHK2),(.0,-.05,CHK)): obox((.215,dy,dz),(.055,.034,.03),c,.016,w,rot=(r.uniform(0,1),0,r.uniform(-.3,.3)))      # crispy tenders poking out
        for (dy,dz) in ((.04,.04),(-.045,-.02),(.008,.058),(-.012,.004)): obox((.245,dy,dz),(.05,.011,.011),FRY if dy>0 else FRY2,.003,w,rot=(0,r.uniform(-.2,.2),r.uniform(-.25,.25)))      # a few fries
    elif kind=='karahi':
        IRON=M('#4A4B52',.3,metal=.55,spec=.6); CUR=M('#C8441C',.28,spec=.7)
        CHC=[M('#B4561E',.55),M('#A2461A',.55),M('#C2642A',.55)]; GRN=M('#3E8E2E',.45,spec=.5); GIN=M('#EBCB7E',.6); COR=M('#4FA83A',.6)
        ocyl((0,0,Z+.04),.11,.07,IRON,f,rot=(0,0,0),seg=28,r2=.165)                               # the karahi, wide at the top
        annulus(.15,.178,Z+.0765,28,IRON,f); frustum_uv(.178,.178,Z+.07,Z+.0765,28,IRON,f)        # rolled rim
        ocyl((0,0,Z+.076),.152,.006,CUR,f,rot=(0,0,0),seg=28)                                     # the masala gravy
        for sy in (-1,1):                                                                           # two loop handles
            hx=empty((0,sy*.198,Z+.07),f); annulus(.02,.032,0,16,IRON,hx); frustum_uv(.032,.032,-.009,0,16,IRON,hx); frustum_uv(.02,.02,-.009,0,16,IRON,hx)
        for i in range(8):                                                                          # chicken pieces in the gravy
            a=2*pi*i/8+r.uniform(-.25,.25); d_=r.uniform(.035,.105) if i else 0
            oico((d_*math.cos(a),d_*math.sin(a),Z+.083),r.uniform(.03,.037),CHC[i%3],f,sc=(1.15,1,.75),sub=1,smooth=False,rot=(0,0,r.uniform(0,3)))
        for (x,y,a) in ((.05,.065,30),(-.075,-.01,-60),(.005,-.095,80)): obox((x,y,Z+.1),(.055,.011,.011),GRN,.008,f,rot=(0,R(r.uniform(-8,8)),R(a)))      # green chillies
        for i in range(10): a=r.uniform(0,2*pi); d_=r.uniform(0,.12); obox((d_*math.cos(a),d_*math.sin(a),Z+.095+r.uniform(0,.012)),(.022,.004,.004),GIN,0,f,rot=(0,R(r.uniform(-10,10)),r.uniform(0,3)))      # ginger strips
        for i in range(12): a=r.uniform(0,2*pi); d_=r.uniform(0,.13); obox((d_*math.cos(a),d_*math.sin(a),Z+.094+r.uniform(0,.014)),(.011,.011,.002),COR,0,f,rot=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,3)))      # coriander
    elif kind=='biryani':
        RICE=M('#F4ECD8',.65); RY=M('#F2C12E',.55); RO=M('#E8741E',.55); RW=M('#FFFBF0',.55); MEAT=M('#B4561E',.55,kind='scales',sc=2.4,spec=.25); BONE=M('#F1E4C8',.5)
        ONI=M('#8A4A1E',.6); MINT=M('#3E9E3A',.55); ALO=M('#E2B04A',.5); EGW=M('#FBF8F2',.4,spec=.5); EGY=M('#F2B21E',.45)
        oico((0,0,Z-.005),.16,RICE,f,sc=(1,1,.55),sub=3)                                           # the rice mound
        hgt=lambda d_: .088*math.sqrt(max(0,1-(d_/.16)**2))-.005
        for i in range(110):                                                                        # saffron and white grains on top
            a=r.uniform(0,2*pi); d_=.155*math.sqrt(r.uniform(0,1)); obox((d_*math.cos(a),d_*math.sin(a),Z+hgt(d_)+.003),(.013,.005,.005),(RY,RO,RW,RY,RO)[i%5],0,f,rot=(0,r.uniform(-.4,.4),r.uniform(0,3)))
        lg=empty((.015,-.02,Z+.085),f,rot=(R(6),R(-14),R(35)))                                     # chicken leg piece on top
        oico((0,0,0),.055,MEAT,lg,sc=(1.45,1,.85),sub=2); ocyl((.095,0,0),.012,.06,BONE,lg,rot=(0,R(90),0),seg=10); oico((.13,0,0),.02,BONE,lg,sc=(1,1.2,1),sub=1)
        oico((-.085,.075,Z+.045),.04,ALO,f,sc=(1,1,.8),sub=1,smooth=False)                          # aloo
        ocyl((.06,.09,Z+.05),.034,.03,EGW,f,rot=(R(20),0,0),seg=14); ocyl((.06,.084,Z+.066),.018,.006,EGY,f,rot=(R(20),0,0),seg=12)      # half a boiled egg
        for i in range(9): a=r.uniform(0,2*pi); d_=r.uniform(0,.12); obox((d_*math.cos(a),d_*math.sin(a),Z+hgt(d_)+.004),(.016,.005,.004),ONI,0,f,rot=(0,0,r.uniform(0,3)))      # fried onions
        for i in range(6): a=r.uniform(0,2*pi); d_=r.uniform(.03,.11); obox((d_*math.cos(a),d_*math.sin(a),Z+hgt(d_)+.005),(.014,.009,.002),MINT,0,f,rot=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,3)))      # mint
    elif kind=='burger':
        BUN=M('#D8963C',.5,spec=.3); BUNL=M('#EBC480',.6); TOM=M('#D43B2A',.45,spec=.4); CHZ=M('#F8B41E',.35,spec=.5); SES=M('#FBF3DC',.5)
        ocyl((0,0,Z+.028),.135,.056,BUN,f,rot=(0,0,0),seg=24); ocyl((0,0,Z+.058),.13,.006,BUNL,f,rot=(0,0,0),seg=24)
        for i in range(9): a=2*pi*i/9; obox((.125*math.cos(a),.125*math.sin(a),Z+.068),(.045,.04,.006),LET if i%2 else LET2,.004,f,rot=(R(r.uniform(-10,10)),R(r.uniform(-12,4)),a))      # lettuce frill
        ocyl((0,0,Z+.092),.142,.05,CHK,f,rot=(0,0,0),seg=11)                                    # crispy chicken fillet (a little wider than the bun)
        for i in range(6): a=2*pi*i/6+.4; oico((.13*math.cos(a),.13*math.sin(a),Z+.092),.03,CHK2,f,sub=1,smooth=False)
        obox((0,0,Z+.121),(.125,.125,.005),CHZ,.003,f,rot=(0,0,R(38))); ocyl((.02,.01,Z+.133),.112,.014,TOM,f,rot=(0,0,0),seg=18)
        oico((0,0,Z+.142),.135,BUN,f,sc=(1,1,.62),sub=3)                                        # the top bun
        for i in range(9): a=2*pi*i/9+.2; d_=.035+.05*(i%2); oico((d_*math.cos(a),d_*math.sin(a),Z+.142+.0835*math.sqrt(max(0,1-(d_/.135)**2))),.011,SES,f,sc=(1.3,.8,.5),sub=1,rot=(0,0,a))
    else:
        ORG=M('#F06A22',.5,spec=.3); SAU=M('#E9B43C',.3,spec=.6); WH2=M('#F7F5F0',.35,spec=.5)
        cx,cy=-.07,.035
        ocyl((cx,cy,Z+.08),.058,.16,ORG,f,rot=(0,0,0),seg=20,r2=.078); ocyl((cx,cy,Z+.08),.069,.042,WH2,f,rot=(0,0,0),seg=20,r2=.074)      # the orange cup with its white band
        for i in range(17):
            a=r.uniform(0,2*pi); d_=r.uniform(0,.05); ln=r.uniform(.07,.11); tx=r.uniform(-.3,.3)+.35*math.cos(a)*d_/.05; ty=r.uniform(-.3,.3)+.35*math.sin(a)*d_/.05
            obox((cx+d_*math.cos(a),cy+d_*math.sin(a),Z+.14+ln*.45),(.0095,.0095,ln/2),FRY if i%3 else FRY2,.003,f,rot=(-ty,tx,r.uniform(0,3)))
        for k,(x,y,a) in enumerate(((.085,.055,25),(.095,-.045,-40),(.02,-.118,75))): obox((x,y,Z+.03+.012*(k==1)),(.07,.034,.027),CHK if k%2==0 else CHK2,.02,f,rot=(R(r.uniform(-6,6)),R(r.uniform(-8,8)),R(a)))      # tenders
        ocyl((-.085,-.1,Z+.022),.036,.044,WH2,f,rot=(0,0,0),seg=14,r2=.042); ocyl((-.085,-.1,Z+.043),.036,.006,SAU,f,rot=(0,0,0),seg=14)       # dip
    return e
