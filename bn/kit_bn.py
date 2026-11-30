# ================================================================ kit: shared helpers for the neighbour's-son film
ROOT='/home/claude/bunty'
_SJ=json.load(open(ROOT+'/audio/seq.json')); SEQ=[(k,t) for k,t in _SJ['seq']]; END=_SJ['end']; SHOTS={}
WJ=json.load(open(ROOT+'/audio/words.json'))
def TK(key): return [t for k,t in SEQ if k==key][0]
def dur(key):
    i=[k for k,_ in SEQ].index(key); return (SEQ[i+1][1] if i+1<len(SEQ) else END)-SEQ[i][1]
def wt(word,key,nth=0,end=False):
    """time (seconds into shot `key`) when the narrator says WORD (nth occurrence inside that shot)"""
    c=[w_ for w_ in WJ if w_['key']==key and w_['w']==word.upper()]
    return (c[nth]['t1'] if end else c[nth]['t0'])-TK(key)
def cl(x): return max(0.0,min(1.0,x))
def L(a,b,q): return a+(b-a)*q
def sm(t,a,b): return ease(cl((t-a)/max(1e-6,b-a)))
def headpos(H):
    bpy.context.view_layer.update(); return H['head'].matrix_world.translation.copy()
def cf(H,d=2.2,lat=.35,dz=0.0,lens=30,fs=3.5,tgt_dz=-.05):
    hp_=headpos(H); a=H['root'].rotation_euler[2]; fwd=Vector((math.sin(a),-math.cos(a),0)); rt=Vector((math.cos(a),math.sin(a),0))
    pos=hp_+fwd*d+rt*lat+Vector((0,0,dz)); tg=hp_+Vector((0,0,tgt_dz)); camset(tuple(pos),tuple(tg),lens,fs,focus=tuple(hp_))
def put_at(H,t,x,y,rz,z=.0):
    H['root'].location=(x,y,z+.008); H['z0']=z; stand(H,t); H['root'].location[2]=z+.008; H['root'].rotation_euler[2]=R(rz); blink(H,t)
SH=SEAT_H; TBL=TBL_H
def seat(H,t,x,y,rz,sh=SH,z=0.0,legs=90):
    blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,sh+z,legs)
def reach_up(H,topz,sh=SH):
    """arm angle (deg from hanging) that puts the hand of a seated avatar on something whose top is at topz"""
    u=H['u']; c=(sh+2.4*u-topz-.09)/(1.8*u); return math.degrees(math.acos(max(-.6,min(.8,c))))
def spot(loc,tg,e,size=70,blend=.5,col=(1,1,1),r=.5,shadow=True):
    bpy.ops.object.light_add(type='SPOT',location=loc); p=bpy.context.object; p.data.energy=e; p.data.color=col; p.data.spot_size=R(size); p.data.spot_blend=blend; p.data.shadow_soft_size=r; p.data.use_shadow=shadow
    p.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return p
def rest_up(H,topz=None,sh=SH):
    """arm angle for a hand lying ON a table top (the hand block's lowest corner just above topz)"""
    return reach_up(H,(TBL if topz is None else topz)+.135,sh)
def chin_up(H):
    """arm angle that brings the hand up to just under the chin (so the mouth stays visible while eating)"""
    u=H['u']; return math.degrees(math.acos((-.25*u+.05)/(1.8*u)))
PEOPLE=[]
_person0=person
def person(loc,rz,C,mouth='smile',name=None):
    H=_person0(loc,rz,C,mouth,name); H['nm']=name or 'p%d'%len(PEOPLE); PEOPLE.append(H); return H
def GEST(H,s,up=50,out=15): H['arm'][s].rotation_euler=(R(-up),0,R(out*s))
def side(H,s,a=85): H['arm'][s].rotation_euler=(0,R(-a*s),0)
def reset(H):
    H['arm'][1].rotation_euler=(0,0,0); H['arm'][-1].rotation_euler=(0,0,0); H['head'].rotation_euler=(0,0,0); H['root'].rotation_euler[0]=0; H['root'].rotation_euler[1]=0; H['root'].scale=(1,1,1)
def gsit(H,t,x,y,rz,z=0.0):
    reset(H); blink(H,t); H['root'].location=(x,y,z+.008); H['root'].rotation_euler=(0,0,R(rz)); H['z0']=z; sit(H,1,.015+z,88)
def lie(H,t,x,y,rz,z=0.0):
    """flat on the back, head toward the direction the avatar's back faced"""
    reset(H); blink(H,t); legs0(H); u=H['u']; H['z0']=z; H['root'].location=(x,y,z+.5*u+.012); H['root'].rotation_euler=(R(-90),0,R(rz))
def hold(H,bw,up=72,inw=11,grip=.25):
    """hold a bowl in both hands in front of the chest (bowl parented to the body, hands on its sides)"""
    u=H['u']; GEST(H,1,up,-inw); GEST(H,-1,up,-inw); a=R(up); f=R(inw)
    y=-(.5*u*math.sin(f)+1.8*u*math.sin(a)*math.cos(f)); z=3.9*u-1.8*u*math.cos(a)-grip
    if bw.parent is not H['root']: bw.parent=H['root']
    bw.location=(0,y,z); bw.rotation_euler=(0,0,0); bw.scale=(1,1,1)
def munch(H,t,ph=0.0,s=1,per=1.2,lo=60,hi=94,fry=None,inw=45):
    """hand goes from the food (lo) up to the chin (hi) and back; the arm is yawed inward so the hand travels on the body's centre line"""
    q=((t+ph)%per)/per
    if q<.3: k=ease(q/.3)
    elif q<.48: k=1
    elif q<.72: k=1-ease((q-.48)/.24)
    else: k=0
MOODS['lhr']=dict(sun=(50,-36),e=3.1,col=(1,.94,.84),top='#5C9BE2',bot='#E3ECF2',sky=.9,mist='#E6DECE',cloud='#FFFFFF',cov=.56)
MOODS['lhr_gold']=dict(sun=(70,-52),e=2.7,col=(1,.74,.48),top='#5E84CC',bot='#FFC08A',sky=.8,mist='#F2C9A2',cloud='#F4B0A0',cov=.47,cstr=.8)
def set_day(mood='lhr',expo=0.0,shadow=110):
    S,w,rp,bg=setup_render(mood,res=PCT,samples=SAMPLES,shadow_dist=shadow,cascades=4); bpy.context.scene.view_settings.exposure=float(os.environ.get('EXPO',str(expo))); return S,w,rp,bg
def nametag(lab,col='#F06A22',size=.2):
    e=empty((0,0,0)); w=size*.62*len(lab)+.2; obox((0,.03,0),(w/2,.012,size*.78),M(col,.5,emit=.9),.03,e); _t=text(lab,(0,0,-.005),(0,-1,0),size,M("#FFFFFF",.4,emit=2.4),.008,e); _t["keep"]=1; e.scale=(0,0,0); return e
def tag_face(e,pos,k=1.0,yaw_to=None):
    e.location=pos; e.scale=(k,k,k)
    if yaw_to is not None: e.rotation_euler=(0,0,math.atan2(yaw_to[0]-pos[0],-(yaw_to[1]-pos[1])))
MOODS['lhr']=dict(sun=(50,-36),e=3.1,col=(1,.94,.84),top='#5C9BE2',bot='#E3ECF2',sky=.9,mist='#E6DECE',cloud='#FFFFFF',cov=.56)
