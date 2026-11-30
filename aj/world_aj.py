# ================================================================ AJ FUTURE FEST — PART 1: a fictional Roblox school (campus, corridor, the principal's office, a classroom)
WALLC=M('#EFE3C8',.9,kind='wall'); WALLC2=M('#E2D2B0',.9,kind='wall'); MAR=M('#8E2A3A',.6); MAR2=M('#6E1F2C',.6)
TILE=M('#D9D4CA',.55,kind='tile',h2='#C9C3B8',sc=1.2); TILE2=M('#E8E2D6',.5,kind='tile',h2='#B8B0A2',sc=.9)
GRASS=M('#5E9E46',.9,kind='grass'); PAVE=M('#C9C0AE',.85,kind='tile',h2='#BAB09C',sc=1.6); ROOF=M('#A9A296',.9,kind='concrete')
GLS=M('#4E6E8E',.08,spec=1.0); DOORW=M('#7A4A28',.55,kind='wood'); DESKW=M('#6A3E22',.45,kind='wood'); LEATH=M('#2A1E18',.45)
def sign_board(body,loc,w,h,bg,fg='#FFFFFF',n=(0,-1,0),size=None,e=.02,emit=0.0,parent=None,keep=True):
    """a flat board with a centred, keep-tagged text facing n"""
    rz=math.atan2(n[0],-n[1]); bd=empty(loc,parent,rot=(0,0,rz))
    obox((0,.04,0),(w/2,.04,h/2),M(bg,.45,emit=emit*.2),.02,bd)
    t_=text(body,(0,-.005,0),(0,-1,0),size or h*.62,M(fg,.4,emit=emit),e,bd)
    if keep: t_['keep']=1
    return bd
def lamp_post(x,y,h=3.6):
    B.cyl((x,y,h/2),.07,h,IRON,seg=8); B.box((x,y,h+.12),(.22,.22,.12),IRON,.02); B.box((x,y,h-.02),(.17,.17,.06),M('#FFF1C8',.3,emit=1.2),0)
def bench(x,y,rz=0):
    a=R(rz); c=math.cos(a); s=math.sin(a)
    def P(lx,ly): return (x+lx*c-ly*s,y+lx*s+ly*c)
    for ly,zz,hz in ((0,.46,.03),(.26,.78,.18)):
        px,py=P(0,ly); B.box((px,py,zz),(.9,.12 if ly==0 else .03,hz),WOODL,.02,rot=(0,0,a))
    for lx in (-.75,.75):
        px,py=P(lx,0); B.box((px,py,.22),(.04,.18,.22),IRON,.01,rot=(0,0,a))
def flowerbed(x0,x1,y0,y1,seed=1):
    r=random.Random(seed); B.box(((x0+x1)/2,(y0+y1)/2,.09),((x1-x0)/2,(y1-y0)/2,.09),M('#6B4A30',.95,kind='concrete'),.02)
    B.box(((x0+x1)/2,(y0+y1)/2,.2),((x1-x0)/2-.05,(y1-y0)/2-.05,.04),M('#4E3A28',.95),0)
    cols=['#E0409A','#F2C14E','#F06A22','#FFFFFF','#C8307E']
    for i in range(int((x1-x0)*(y1-y0)*3)):
        x=r.uniform(x0+.15,x1-.15); y=r.uniform(y0+.15,y1-.15); B.ico((x,y,.36),.13,LEAF if i%2 else LEAF2,sub=1); B.ico((x,y,.5),.06,M(cols[i%5],.6),sub=1)
def suitcase(col='#2E6FB8',parent=None,loc=(0,0,0)):
    e=empty(loc,parent); m=M(col,.4,spec=.5)
    obox((0,0,.34),(.22,.12,.3),m,.04,e); obox((0,0,.34),(.225,.125,.02),M(shade(col,.7),.5),.005,e)
    for sx in (-1,1): ocyl((sx*.15,.0,.03),.03,.03,DKG,e,rot=(R(90),0,R(90)),seg=8)
    hd=empty((0,0,0),e); e['hd']=hd.name
    for sx in (-.09,.09): obox((sx,0,.55),(.012,.012,.25),STEELG,0,hd)
    obox((0,0,.8),(.1,.016,.016),DKG,.005,hd); e['gh']=.8
    return e
def place_case(sc,hp,tilt=0.0,hdg=0.0,floor=0.0):
    """wheels on the floor, the telescopic handle pulled out just far enough for the grip to sit in the hand at hp"""
    rot=Euler((R(tilt),0,R(hdg)),'XYZ'); c=max(.3,math.cos(R(tilt))); g=max(.52,min(.9,(hp[2]-.012-floor)/c))
    bpy.data.objects[sc['hd']].location=(0,0,g-.8); sc.location=Vector(hp)-rot.to_matrix()@Vector((0,0,g+.012)); sc.rotation_euler=rot
# ---------------------------------------------------------------- the campus
def school_block(x0,x1,y0,y1,floors=2,face=-1,seed=1,sign=None,portico=False):
    """face: which way the windowed facade looks (-1: -y side at y0, +1: +y side at y1, 'w'/'e': x sides)"""
    H=4.2*floors; B.box(((x0+x1)/2,(y0+y1)/2,H/2),((x1-x0)/2,(y1-y0)/2,H/2),WALLC,0)
    B.box(((x0+x1)/2,(y0+y1)/2,H+.35),((x1-x0)/2+.12,(y1-y0)/2+.12,.35),WALLC2,.02)
    for f in range(floors): B.box(((x0+x1)/2,(y0+y1)/2,4.2*(f+1)-.1),((x1-x0)/2+.06,(y1-y0)/2+.06,.1),MAR,0)
    B.box(((x0+x1)/2,(y0+y1)/2,.35),((x1-x0)/2+.04,(y1-y0)/2+.04,.35),MAR2,0)
    if face in (-1,1):
        yy=y0 if face==-1 else y1; n=int((x1-x0)/3.2)
        for f in range(floors):
            for k in range(n):
                cx=x0+(x1-x0)*(k+.5)/n
                if portico and abs(cx-(x0+x1)/2)<3.4 and f==0: continue
                deco_window('y',yy-face*.125,face,cx-.85,cx+.85,4.2*f+1.3,4.2*f+3.1,cur='#DDE8F0',grill=False)
    else:
        xx=x1 if face=='e' else x0; sd=1 if face=='e' else -1; n=int((y1-y0)/3.2)
        for f in range(floors):
            for k in range(n):
                cy=y0+(y1-y0)*(k+.5)/n; deco_window('x',xx-sd*.125,sd,cy-.85,cy+.85,4.2*f+1.3,4.2*f+3.1,cur='#DDE8F0',grill=False)
    r=random.Random(seed)
    for k in range(2): water_tank(r.uniform(x0+1.5,x1-1.5),r.uniform(y0+1.5,y1-1.5),H+.7,'#E8E8E2' if k else '#1C1D21')
def campus(students=True,gate_open=True):
    B.box((0,0,-.03),(80,80,.03),GRASS,0)
    B.box((0,-1.5,.01),(11,13.5,.01),PAVE,0); B.box((0,-22,.01),(3.4,8.5,.01),PAVE,0)
    B.box((0,-30,.0),(60,4,.012),M('#3C3E42',.85,kind='asphalt'),0)
    # main block with the entrance portico and the college sign
    school_block(-16,16,10,20,2,-1,seed=2,portico=True)
    for x in (-2.8,2.8): B.box((x,8.6,2.2),(.3,.3,2.2),WALLC2,.03)
    B.box((0,8.9,4.5),(3.6,1.4,.18),WALLC2,.03); B.box((0,7.62,4.75),(3.55,.08,.52),MAR,.02)
    t_=text('AJ SCIENCE COLLEGE',(0,7.5,4.75),(0,-1,0),.56,M('#FFF6DA',.4,emit=.4),.03); t_['keep']=1
    B.box((0,9.92,1.5),(1.5,.06,1.5),GLS,0); B.box((0,9.9,3.05),(1.6,.08,.06),MAR2,0); B.box((0,9.9,1.5),(.03,.08,1.5),MAR2,0)
    for s_ in (0,1,2): B.box((0,8.2-s_*.5,.06+s_*.06),(3.4,.25,.06+s_*.06),PAVE,0)
    # side wings around the courtyard
    school_block(-26,-16,0,20,2,'e',seed=3); school_block(16,26,0,20,2,'w',seed=4)
    # front boundary wall + gate
    for (a,b) in ((-26,-3.2),(3.2,26)):
        B.box(((a+b)/2,-14,.9),((b-a)/2,.15,.9),WALLC,0); B.box(((a+b)/2,-14,1.84),((b-a)/2,.2,.06),MAR,0)
    for x in (-3.4,3.4): B.box((x,-14,1.4),(.35,.35,1.4),WALLC2,.02); B.box((x,-14,2.86),(.42,.42,.08),MAR,.02)
    for sd in (-1,1):
        gx=sd*3.05; ang=R(sd*80) if gate_open else 0
        e=empty((gx,-14,0),rot=(0,0,ang))
        for k in range(9): obox((-sd*(.15+k*.32),0,1.0),(.02,.02,.85),M('#2E6B4A',.4,metal=.5),0,e)
        for zz in (.25,1.0,1.8): obox((-sd*1.45,0,zz),(1.45,.03,.035),M('#2E6B4A',.4,metal=.5),0,e)
    # courtyard: flowerbeds, trees, benches, lamps
    flowerbed(-9,-5,0,2.2,1); flowerbed(5,9,0,2.2,2); flowerbed(-9,-5,-9,-7,3); flowerbed(5,9,-9,-7,4)
    for i,(x,y) in enumerate(((-12,-4),(12,-4),(-12,5),(12,5),(-12,-11),(12,-11),(-20,-20),(20,-20),(-30,4),(30,4))): tree(x,y,0,1.1+.1*(i%3),20+i)
    for x,y,rz in ((-7,-3.5,90),(7,-3.5,-90),(-7,4.5,90),(7,4.5,-90)): bench(x,y,rz)
    for x in (-4.2,4.2):
        for y in (-12,-4,4): lamp_post(x,y)
    # parked bikes
    for k in range(4):
        x=-18+k*.8; B.box((x,-11,.4),(.03,.6,.02),IRON,0); B.cyl((x,-11.5,.32),.3,.03,DKG,rot=(0,R(90),0),seg=16); B.cyl((x,-10.5,.32),.3,.03,DKG,rot=(0,R(90),0),seg=16)
    mini_house(-40,-28,-50,-36,'#E8D2B4',face=1,seed=5); mini_house(28,40,-50,-36,'#C9B8D8',face=1,seed=6)
    B.done('campus')
# ---------------------------------------------------------------- the corridor (classrooms one side, windows the other, the principal's door)
CX1=44.0; CY=2.6; CZ=4.0; ODX=30.0
def corridor(office_open=0.0):
    B.box((CX1/2,0,-.01),(CX1/2+.2,CY,.01),M('#D6D0C4',.5,kind='tile',h2='#A89F90',sc=1.3),0)
    B.box((CX1/2,0,CZ+.02),(CX1/2+.2,CY+.2,.02),M('#F4F1EA',.8),0)
    doors=[(6,'CLASS 9'),(14,'CLASS 10'),(22,'LAB'),(38,'LIBRARY')]
    holes=[(x-.75,x+.75,0,2.6) for x,_ in doors]+[(ODX-1.1,ODX+1.1,0,2.8)]
    wall_holes('y',CY+.1,.2,-.2,CX1+.2,0,CZ,holes,WALLC)
    B.box((CX1/2,CY-.005,.55),(CX1/2+.2,.012,.55),M('#B8865A',.6,kind='wood'),0)
    for x,lab in doors:
        B.box((x,CY+.7,1.3),(1.0,.5,1.3),M('#E6DCC8',.9),0)
        dl=empty((x-.75,CY+.02,0),rot=(0,0,R(-12 if x%4 else 0))); obox((.75,0,1.3),(.75,.035,1.3),DOORW,.015,dl); obox((1.3,-.05,1.25),(.03,.03,.07),STEELG,.01,dl)
        frame('y',CY+.1,-1,x-.75,x+.75,0,2.6,mat=M('#5A3420',.6),t=.2,sill=False)
        sign_board(lab,(x,CY-.03,2.95),1.2,.32,'#1F4E79',keep=False)
    # the principal's double door + name sign
    frame('y',CY+.1,-1,ODX-1.1,ODX+1.1,0,2.8,mat=M('#3A2416',.5),t=.2,sill=False)
    AW=M('#F2E8D2',.9,kind='wall'); B.box((ODX,CY+2.0,-.01),(1.5,1.8,.01),M('#C9BCA6',.4,kind='tile',h2='#B8AA92',sc=1.1),0); B.box((ODX,CY+2.0,3.0),(1.5,1.8,.02),M('#F4F1EA',.8),0)
    for sx in (-1,1): B.box((ODX+sx*1.5,CY+2.0,1.5),(.05,1.8,1.5),AW,0)
    B.box((ODX,CY+3.8,1.5),(1.5,.05,1.5),AW,0); B.box((ODX,CY+.6,2.9),(1.5,.4,.1),AW,0); B.box((ODX,CY+2.0,2.97),(.5,.5,.02),M('#FFFFFF',.3,emit=2.0),0)
    sign_board('APPROVED',(ODX,CY+3.72,1.9),1.8,.45,'#1E9E4A',size=.3,keep=False)
    DR=[]
    for sd in (-1,1):
        hx=ODX+sd*1.1; e=empty((hx,CY+.02,0)); obox((-sd*.55,0,1.4),(.55,.04,1.4),M('#4A2A18',.45,kind='wood'),.02,e); obox((-sd*.95,-.06,1.35),(.03,.03,.1),M('#C9A24A',.3,metal=.9),.01,e)
        obox((-sd*.55,-.045,2.05),(.35,.006,.35),M('#3A2214',.5),.01,e); DR.append((e,sd))
    sign_board('PRINCIPAL',(ODX,CY-.03,3.25),2.2,.42,'#6E1F2C',fg='#FFE9B0',keep=False); sign_board('DNK',(ODX+1.6,CY-.03,1.75),.5,.22,'#C9A24A',fg='#2A1E18',keep=False)
    # windows to the courtyard (real openings) + outside view
    wins=[(x-1.3,x+1.3,1.0,3.1) for x in range(4,44,6)]
    wall_holes('y',-CY-.1,.2,-.2,CX1+.2,0,CZ,wins,WALLC)
    for a0,a1,z0,z1 in wins: frame('y',-CY-.1,1,a0,a1,z0,z1,mat=WHT,t=.2)
    B.box((CX1/2,-CY+.005,.55),(CX1/2+.2,.012,.55),M('#B8865A',.6,kind='wood'),0)
    B.box((CX1/2,-9,-.02),(40,6,.02),GRASS,0); B.box((CX1/2,-17,4),(40,.3,4),WALLC,0)
    for k in range(9): tree(-2+k*6,-10,0,1.0+.12*(k%3),40+k)
    for x in (-.15,CX1+.15): B.box((x,0,CZ/2),(.15,CY+.2,CZ/2),WALLC,0)
    # ceiling lights, notice boards, water cooler, benches, plants, clock
    for x in range(3,44,5): B.box((x,0,CZ-.03),(.7,.25,.02),M('#FFFFFF',.3,emit=1.2),0)
    for x in (10,18,34):
        B.box((x,CY-.04,1.75),(1.0,.03,.6),M('#B88A55',.9,kind='fabric'),.01); B.box((x,CY-.035,1.75),(1.04,.02,.64),WOOD,.005)
        r=random.Random(x)
        for k in range(5): B.box((x-.7+k*.35,CY-.075,1.75+r.uniform(-.3,.3)),(.13,.004,.16),M(('#F4F1EA','#F2D64E','#9CE07A','#F2A6C4','#9CC3E6')[k],.7),0)
        sign_board('NOTICE BOARD',(x,CY-.06,2.48),1.6,.22,'#1F4E79',keep=False)
    B.box((36.2,CY-.3,.55),(.25,.25,.55),M('#E8ECEF',.3),.03); B.cyl((36.2,CY-.3,1.3),.2,.4,M('#7FB0D8',.1,alpha=.7),seg=14)
    for x in (12,26,40): bench(x,-CY+.45,180)
    for x in (2,25,43): pot_plant(x,CY-.45,1.0,x)
    B.cyl((CX1-.12,1.0,3.1),.32,.05,M('#F4F1EA',.5),rot=(0,R(90),0),seg=24); B.cyl((CX1-.1,1.0,3.1),.34,.03,MAR,rot=(0,R(90),0),seg=24)
    B.done('corridor')
    for e,sd in DR: e.rotation_euler[2]=R(sd*-95*office_open)
    return dict(doors=DR)
# ---------------------------------------------------------------- the principal's office: a visa department in disguise
OX=8.0; OY=15.0; OZ=5.0
def stanchion(a,b,col='#C8302A'):
    n_=max(1,int(math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.9)))
    for k_ in range(n_):
        stanchion1((a[0]+(b[0]-a[0])*k_/n_,a[1]+(b[1]-a[1])*k_/n_),(a[0]+(b[0]-a[0])*(k_+1)/n_,a[1]+(b[1]-a[1])*(k_+1)/n_),col)
def stanchion1(a,b,col):
    for p in (a,b): B.cyl((p[0],p[1],.5),.035,1.0,M('#C9A24A',.3,metal=.9),seg=10); B.cyl((p[0],p[1],.02),.16,.04,M('#C9A24A',.3,metal=.9),seg=14); B.ico((p[0],p[1],1.02),.05,M('#C9A24A',.3,metal=.9),sub=1)
    dx=b[0]-a[0]; dy=b[1]-a[1]; Ln=math.hypot(dx,dy)
    for k in range(8):
        f0=k/8; f1=(k+1)/8; zz=.92-.12*math.sin(pi*(f0+f1)/2)
        B.box((a[0]+dx*(f0+f1)/2,a[1]+dy*(f0+f1)/2,zz),(Ln/16+.01,.025,.025),M(col,.6),.01,rot=(0,0,math.atan2(dy,dx)))
def wait_chair(x,y,col):
    """armless waiting-room chair (seat top .525), back toward +y"""
    m=M(col,.35,spec=.4); B.box((x,y,.5),(.36,.3,.025),m,.02); B.box((x,y+.3,.85),(.36,.03,.32),m,.03,rot=(R(-8),0,0))
    for lx,ly in ((-.31,-.25),(.31,-.25),(-.31,.25),(.31,.25)): B.box((x+lx,y+ly,.24),(.03,.03,.24),m,.01)
QUEUE=[(-6.65,1.2,180),(-6.65,2.5,180),(-6.65,3.8,180),(-6.65,5.1,180),(-6.65,6.4,180),(-4.45,6.2,0),(-4.45,4.9,0),(-4.45,3.6,0),(-4.45,2.3,0),(-2.35,2.4,180),(-2.35,3.7,180),(-2.35,5.0,180),(-2.35,6.3,180),(-2.35,7.6,180)]
def office(stamp=True):
    x0,x1,y0,y1,z1=-OX,OX,0.0,OY,OZ
    B.box((0,OY/2,-.01),(OX,OY/2,.01),M('#C9BCA6',.4,kind='tile',h2='#B8AA92',sc=1.1),0)
    B.box((0,OY/2,z1+.02),(OX,OY/2,.02),M('#F4F1EA',.8),0)
    WL=M('#F2E8D2',.9,kind='wall')
    lining(x0,x1,y0,y1,0,z1,WL,dict(S=[(-7.0,-5.4,0,2.8)],E=[(5.5,8.5,1.2,3.6),(10.5,13.5,1.2,3.6)]))
    for (a0,a1) in ((5.5,8.5),(10.5,13.5)):
        B.box((OX+.6,(a0+a1)/2,2.4),(.05,(a1-a0)/2,1.2),M('#CFE6F2',.6,emit=1.2),0)
        for k in range(9): B.box((OX-.08,(a0+a1)/2,1.3+k*.26),(.02,(a1-a0)/2,.025),M('#E8E4DA',.5),0)
    for (wx,wy,ax) in ((0,y0+.02,'y'),(0,y1-.02,'y')): B.box((wx,wy,.5),(OX,.02,.5),M('#5A3420',.6,kind='wood'),0)
    for wx in (x0+.02,x1-.02): B.box((wx,OY/2,.5),(.02,OY/2,.5),M('#5A3420',.6,kind='wood'),0)
    B.box((-6.2,-3.9,1.4),(1.8,.2,1.4),M('#D6D0C4',.9),0); B.box((-6.2,-1.9,-.01),(1.8,1.9,.01),TILE,0); B.box((-6.2,-1.9,2.85),(1.8,1.9,.02),M('#F4F1EA',.8),0)
    for sx in (-1,1): B.box((-6.2+sx*1.8,-1.9,1.4),(.02,1.9,1.4),M('#D6D0C4',.9),0)
    # the two corners
    sign_board('APPROVED',(-4.6,y1-.06,3.6),5.2,1.3,'#1E9E4A',size=.82,emit=.25)
    sign_board('DENIED',(4.6,y1-.06,3.6),5.2,1.3,'#D32F2F',size=.82,emit=.25)
    for (sx,col) in ((-1,'#9CD4A8'),(1,'#F2A6A6')):
        B.box((sx*4.6,y1-.03,1.4),(2.7,.02,1.4),M(col,.8),0)
        for row in range(2):
            for k in range(3): wait_chair(sx*(3.4+k*1.6),12.75+row*1.35,'#2E8B4A' if sx<0 else '#C8302A')
    # DNK's enormous desk, chair, stamp, files, name plate
    for sx in (-1,1): B.box((sx*2.0,10.7,.62),(.6,.5,.62),DESKW,.03)
    B.box((0,10.7,1.3),(2.7,.56,.06),M('#4A2A16',.35,kind='wood'),.02); B.box((0,10.24,.75),(1.4,.04,.5),DESKW,.01)
    for sx in (-1,1):
        for k in range(3): B.box((sx*2.0,10.18,.25+k*.38),(.5,.012,.15),M('#5A3420',.5,kind='wood'),.005); B.box((sx*2.0,10.16,.3+k*.38),(.08,.02,.02),M('#C9A24A',.3,metal=.9),0)
    B.box((0,12.15,1.25),(.62,.1,.88),LEATH,.08); B.box((0,11.62,.58),(.58,.44,.08),LEATH,.06); B.cyl((0,11.62,.27),.06,.5,IRON,seg=8); B.box((0,11.62,.04),(.45,.45,.03),IRON,.01)
    for (fx_,fy_,n_) in ((-2.25,10.75,6),(-1.75,10.95,4),(2.25,10.8,5)):
        for k in range(n_): B.box((fx_,fy_,1.38+k*.05),(.24,.32,.022),M(('#E8D9B0','#F2F0EA','#C9D9E8')[k%3],.7),.004,rot=(0,0,R(4*((k%3)-1))))
    sign_board('DNK',(0,10.26,1.5),.7,.2,'#C9A24A',fg='#2A1E18',keep=False)

    sign_board('NOW SERVING: 1',(-6.2,.06,3.4),2.4,.36,'#1B1B22',fg='#FF5A3A',n=(0,1,0),emit=1.5,keep=False)
    # the queue's rope maze
    for (a,b) in (((-5.5,.8),(-5.5,6.2)),((-3.4,1.9),(-3.4,7.6)),((-1.3,.8),(-1.3,7.6))): stanchion(a,b)
    # clock, plants, ceiling lights, a second fan
    B.cyl((0,y1-.06,4.3),.36,.04,M('#2A2C30',.5),rot=(R(90),0,0),seg=24); B.cyl((0,y1-.09,4.3),.32,.03,M('#F4F1EA',.5),rot=(R(90),0,0),seg=24)
    B.box((0,y1-.11,4.42),(.018,.008,.13),DKG,0); B.box((.08,y1-.115,4.3),(.09,.008,.016),DKG,0,rot=(0,R(-30),0))
    for (px,py) in ((-7.4,9.5),(7.4,9.0),(-7.4,11.4),(7.4,11.4)): pot_plant(px,py,1.15,int(px*7+py))
    for (lx,ly) in ((-4,4),(4,4),(-4,10),(4,10),(0,7)): B.box((lx,ly,z1-.03),(.8,.3,.02),M('#FFFFFF',.3,emit=2.0),0)
    B.done('office')
    out={}
    if stamp:
        st=empty((.9,10.0,1.35)); obox((0,0,.055),(.17,.115,.05),M('#1B1B22',.4),.015,st); obox((0,0,.0),(.155,.1,.008),M('#C8302A',.5),.003,st)
        ocyl((0,0,.25),.042,.3,M('#8E2A3A',.4),st,rot=(0,0,0),seg=12); oico((0,0,.44),.08,M('#8E2A3A',.4),st,sub=2)
        out['stamp']=st
        pad=obox((1.5,9.9,1.37),(.2,.14,.02),M('#1B1B22',.6),.01); obox((1.5,9.9,1.392),(.17,.11,.004),M('#2E7D4A',.6),0)
    return out
def application(stamped=False,parent=None,loc=(0,0,0),rot=(0,0,0)):
    e=empty(loc,parent,rot=rot); obox((0,0,0),(.21,.29,.003),M('#F8F6F0',.7),0,e)
    for k in range(7): obox((-.03,.2-k*.06,.004),(.15-.03*(k%2),.008,.001),M('#9AA0A8',.6),0,e)
    t_=text('APPLICATION',(0,.25,.005),(0,0,1),.035,M('#1B1B22',.5),.0015,e); t_.rotation_euler=(0,0,0)
    st=empty((.02,-.12,.006),e,rot=(0,0,R(-14)))
    for k in range(16):
        a=2*pi*k/16; obox((.2*math.cos(a),.075*math.sin(a),0),(.022,.006,.001),M('#1E9E4A',.5),0,st,rot=(0,0,a+pi/2))
    t2=text('APPROVED',(0,0,.001),(0,0,1),.07,M('#1E9E4A',.5),.0015,st); t2.rotation_euler=(0,0,0); t2['keep']=1
    st.scale=(1,1,1) if stamped else (0,0,0)
    return e,st
# ---------------------------------------------------------------- the German class
def classroom():
    x0,x1,y0,y1,z1=0.0,9.0,0.0,8.0,3.6
    B.box((4.5,4,-.01),(4.5,4,.01),M('#C9BCA6',.5,kind='tile',h2='#B8AA92',sc=1.0),0); B.box((4.5,4,z1+.02),(4.5,4,.02),M('#F4F1EA',.8),0)
    lining(x0,x1,y0,y1,0,z1,M('#EAF0E2',.9,kind='wall'),dict(E=[(1.2,3.4,1.0,2.8),(4.6,6.8,1.0,2.8)]))
    for (a0,a1) in ((1.2,3.4),(4.6,6.8)): B.box((x1+.5,(a0+a1)/2,1.9),(.05,(a1-a0)/2,.9),M('#BFE0F2',.6,emit=1.4),0)
    B.box((4.5,y1-.04,1.9),(2.6,.02,.85),M('#FAFAF6',.25),.01); B.box((4.5,y1-.05,1.9),(2.66,.025,.9),M('#B8BCC2',.3,metal=.6),.01)
    t_=text('GUTEN TAG!',(4.5,y1-.07,2.48),(0,-1,0),.38,M('#1F4E9E',.5),.006); t_['keep']=1
    B.box((4.5,6.5,.43),(1.0,.45,.43),DESKW,.02); B.box((4.5,6.5,.89),(1.05,.5,.03),M('#4A2A16',.4,kind='wood'),.01)
    for r_ in range(3):
        for c_ in range(3):
            dx=1.8+c_*2.7; dy=1.5+r_*1.55
            B.box((dx,dy+.38,1.115),(.6,.28,.025),WOODL,.01)
            for sx in (-1,1):
                for sy in (-1,1): B.box((dx+sx*.55,dy+.38+sy*.23,.545),(.025,.025,.545),STEELG,0)
            if not (r_==2 and c_==1):
                B.box((dx,dy-.25,.535),(.28,.26,.025),M('#3A6EA8',.5),.01); B.box((dx,dy-.53,.88),(.28,.025,.3),M('#3A6EA8',.5),.01)
                for sx in (-1,1):
                    for sy in (-1,1): B.box((dx+sx*.24,dy-.25+sy*.22,.27),(.02,.02,.27),STEELG,0)
    B.box((.06,4,1.6),(.03,1.4,.9),M('#3E8E4A',.6),.01)
    for (lx,ly) in ((2.5,2.5),(6.5,2.5),(2.5,5.5),(6.5,5.5)): B.box((lx,ly,z1-.03),(.6,.25,.02),M('#FFFFFF',.3,emit=2.0),0)
    pot_plant(8.4,7.4,1.0,9)
    B.done('classroom')
    # the one empty chair (an object: pulled out)
    ch=empty((4.5,4.1,0),rot=(0,0,R(14)))
    obox((0,0,.535),(.28,.26,.025),M('#3A6EA8',.5),.01,ch); obox((0,-.28,.88),(.28,.025,.3),M('#3A6EA8',.5),.01,ch)
    for sx in (-1,1):
        for sy in (-1,1): obox((sx*.24,sy*.22,.27),(.02,.02,.27),STEELG,0,ch)
    return dict(chair=ch)
