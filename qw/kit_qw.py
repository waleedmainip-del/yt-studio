# kit for the Quetta film: generic helpers lifted from shots_lw.py
camset_p=[(0,0,0)]
def cam2(t,p0,p1,tg,lens,tg1=None,fs=8):
    q=ease(t/DUR); camset(LV(p0,p1,q),tg if tg1 is None else LV(tg,tg1,q),lens,fs)
def headw(H): return root_mat(H)@Vector((0,0,4.75*H['u']))
def c1(t,H,yaw=12,dist=2.8,lens=36,dz=0.0,tz=-.22,push=.08,ref=None,q=None,sx=0.0):
    h=headw(H); a=(H['root'].rotation_euler[2] if ref is None else R(ref))+R(yaw); f=Vector((math.sin(a),-math.cos(a),0)); d=dist*(1-push*(ease(t/DUR) if q is None else q)); h=h+Vector((-f.y,f.x,0))*sx
    camset(tuple(h+f*d+Vector((0,0,dz))),(h.x,h.y,h.z+tz),lens,8)
def c2(t,Ha,Hb,frm=(0,-1),lens=30,fit=1.0,dz=.1,tz=-.6,push=.07,sh=0.0,pad=1.5,cx=0.0):
    a=headw(Ha); b=headw(Hb); m=(a+b)/2; d=b-a; d.z=0; n=Vector((-d.y,d.x,0)).normalized(); m=m+d.normalized()*cx
    if n.x*frm[0]+n.y*frm[1]<0: n=-n
    dist=(d.length+pad)/(2*10.125/lens)*fit*(1-push*ease(t/DUR))
    camset(tuple(m+n*dist+d.normalized()*sh+Vector((0,0,dz))),(m.x,m.y,m.z+tz),lens,8)
def fc(H,m):
    F=dict(calm=dict(mouth='smile',brow=0,brow_r=0,eyes=1.0),flat=dict(mouth='flat',brow=.01,brow_r=0,eyes=.9),bored=dict(mouth='flat',brow=.02,brow_r=-3,eyes=.78),happy=dict(mouth='grin',brow=.04,brow_r=0,eyes=1.05),
           shock=dict(mouth='O',brow=.07,brow_r=-6,eyes=1.3),worry=dict(mouth='o',brow=.05,brow_r=-12,eyes=1.15),sad=dict(mouth='frown',brow=.03,brow_r=-12,eyes=1.0),firm=dict(mouth='flat',brow=-.02,brow_r=8,eyes=.95),
           smug=dict(mouth='smile',brow=.03,brow_r=6,eyes=.82),dead=dict(mouth='flat',brow=.01,brow_r=0,eyes=.8),wow=dict(mouth='o',brow=.06,brow_r=0,eyes=1.25),laugh=dict(mouth='grin',brow=.05,brow_r=-4,eyes=.6),
           shout=dict(mouth='shout',brow=.05,brow_r=6,eyes=1.15),scream=dict(mouth='shout',brow=.07,brow_r=-10,eyes=1.3),cold=dict(mouth='frown',brow=.05,brow_r=-14,eyes=1.05),sick=dict(mouth='frown',brow=.04,brow_r=-16,eyes=.7))
    face(H,**F[m])
def call(H,s=1,k=1.0,dz=-.5):
    u=H['u']; arm_to(H,s,H['head'].matrix_world@Vector((s*.85*u,-.25*u,dz*u)),k,base=(0,0,0))
def shiver(H,t,k=1.0,hug=True):
    """hugging himself and shaking (the Karachi 'cold')"""
    if hug:
        for s in (1,-1): H['arm'][s].rotation_euler=(R(-62*k),R(-s*46*k),0)
    H['root'].rotation_euler[1]=R(1.6*k*math.sin(t*44+H['seed'])); H['head'].rotation_euler[2]+=R(1.5*k*math.sin(t*39))
def home_of(H,x,y,rz): H['home']=(x,y,rz); return H
def sitx(H,t,x,y,rz,seat=.58,lean=0.0): H['home']=(x,y,rz); sitp(H,t,x,y,rz,seat=seat,lean=lean)
def lie_bed(H,x,y,z,rz,t,ph=0.0,sleep=True):
    """lying on the back, head toward +y for rz=0, on a surface at height z"""
    C=H['C']; d=.21*C.get('h',1.0)*(1+(C.get('wide',1.0)-1)*.45)
    for q in (1,-1): H['leg'][q].rotation_euler=(R(-3*q),0,0); H['leg'][q].location[2]=2.0*H['u']
    H['root'].location=(x,y,z+d+.006*math.sin(t*1.6+ph)); H['root'].rotation_euler=(R(-90),0,R(rz))
    H['arm'][1].rotation_euler=(0,R(-8),0); H['arm'][-1].rotation_euler=(0,R(8),0); H['head'].rotation_euler=(0,0,0)
    if sleep: blink(H,t,force=1); face(H,mouth='o' if math.sin(t*1.6+ph)>0 else 'flat')
def quilt(x,y,z,w,l,col,col2='#F4F1EA',th=.22,rz=0):
    e=empty((x,y,z),rot=(0,0,R(rz))); m=M(col,.95,kind='fabric',sc=.4)
    obox((0,0,th),(w,l,th),m,th*.8,e); obox((0,l-.06,th+.02),(w+.01,.08,th),M(col2,.9,kind='fabric'),th*.5,e); return e
def nose_red(H):
    u=H['u']; oico((0,-.66*u,.5*u),.1*u,M('#E04A3A',.5),H['head'],sc=(1,.6,.8),sub=2)
def tshirt_look(C,top,pants='#3A4A6A'):
    c=dict(C); [c.pop(k,None) for k in ('jacket','scarf','gloves','waistcoat','dupatta','dupatta_trim')]; c['top']=top; c['trim']=shade(top,.8); return c
def fwdv(H): a=H['root'].rotation_euler[2]; return Vector((math.sin(a),-math.cos(a),0))
def mouthw(H,fw=.8,dz=-.28): return headw(H)+fwdv(H)*(fw*H['u'])+Vector((0,0,dz*H['u']))
def cheeks(H,k=1.0):
    """horror-movie hands on the cheeks (blends from the current arm pose)"""
    m=root_mat(H); u=H['u']
    for s in (1,-1): arm_to(H,s,m@Vector((s*.82*u,-.55*u,4.55*u)),k,base=tuple(H['arm'][s].rotation_euler))
def at(H,t,m=None,look=None,amt=1.0):
    x,y,rz=H['mark']; standp(H,t,x,y,rz)
    if m: fc(H,m)
    if look is not None: look_at(H,look,amt,maxyaw=75,maxpitch=30)
def flashlight(loc=(0,-6,9),col=(.85,.9,1.0)):
    l=point(loc,0,col,r=6,shadow=False); return l
def flash(l,t,t0,e=9000,dur=.35):
    q=(t-t0)/dur; l.data.energy=e*(1-q)**2*(1 if q<.15 or q>.3 else .35) if 0<=q<1 else 0
def sip(H,cup,t,s=1,k=1.0,dz=0.0):
    """hold a cup at the mouth (k=1) or at the chest (k=0)"""
    u=H['u']; tg=mouthw(H,1.05,-.35+dz) if k>.5 else headw(H)+fwdv(H)*(1.1*u)+Vector((0,0,-1.6*u))
    lo=headw(H)+fwdv(H)*(1.1*u)+Vector((0,0,-1.55*u)); p=lo.lerp(mouthw(H,1.05,-.35+dz),k)
    arm_to(H,s,p,1.0,base=(0,0,0)); upright(cup,H,s)
def gloves_on(H,col='#2A2C30'):
    u=H['u']; G=[]
    for s in (1,-1):
        e=empty((s*.5*u,-.05*u,-1.88*u),H['arm'][s]); obox((0,0,0),(.28*u,.28*u,.34*u),M(col,.9,kind='fabric',sc=.6),.08*u,e); obox((0,0,.3*u),(.3*u,.3*u,.06*u),M(shade(col,1.4),.9,kind='fabric'),.03*u,e); G.append(e)
    return G
def frost_glasses(H):
    u=H['u']; fy=-.62*u-.004
    return [obox((s*.25*u,fy-.02,.66*u),(.168*u,.004,.168*u),M('#EEF4F8',.35,alpha=.9,emit=.3),.002,H['head']) for s in (-1,1)]
def popk(t,t0): return min(1.15,pop(t-t0)) if t>=t0 else 0.0
def paper_prop():
    e=empty((0,0,-9)); obox((0,0,0),(.36,.01,.26),M('#ECE8DC',.8),.005,e)
    obox((0,-.012,.19),(.3,.002,.035),M('#2A2A2A',.6),0,e)
    for k in range(5): obox((-.16,-.012,.1-k*.065),(.13,.002,.012),M('#5A5A5A',.6),0,e)
    obox((.17,-.012,.0),(.12,.002,.12),M('#8A8A8A',.6),0,e); return e
def read_paper(H,P,t,low=0.0):
    m=root_mat(H); u=H['u']; P.location=m@Vector((0,-1.6*u,(3.75-1.2*low)*u)); P.rotation_euler=(R(-10),0,H['root'].rotation_euler[2])
    for s in (1,-1): arm_to(H,s,m@Vector((s*.78*u,-1.5*u,(3.55-1.2*low)*u)),1.0,base=(0,0,0))
