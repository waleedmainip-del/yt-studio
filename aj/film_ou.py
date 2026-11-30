exec(open('/home/claude/ajff/base_ou.py').read())
for _f in ('chars_ou','cast_ou','look_ou','anim_ou','fx_ou','world_base_ou','world_ou','world2_ou','world3_ou','kit_bn','lib_bn','world_aj','shots_aj'): exec(open('/home/claude/ajff/%s.py'%_f).read())
FPS=int(os.environ.get('FPS','30')); MODE=args[3] if len(args)>3 else 'anim'
SN=int(SHOT); KEY,T0=SEQ[SN-1]; T1=SEQ[SN][1] if SN<len(SEQ) else END; DUR=T1-T0; G0=int(round(T0*FPS)); G1=int(round(T1*FPS))
make_cam(); spec=SHOTS[KEY](); sc=bpy.context.scene
def upd_all(t):
    TNOW[0]=t; spec['upd'](t); fx.upd(t)
def _vis_corners(cs):
    from bpy_extras.object_utils import world_to_camera_view
    pv=[world_to_camera_view(sc,sc.camera,c) for c in cs]; ins=[(-.002<=q.x<=1.002 and -.002<=q.y<=1.002 and q.z>0) for q in pv]
    return any(ins),all(ins)
_OCC={}
def _passthru():
    # things a sign may be seen through / that come and go: characters, anything that moves during the shot, see-through materials
    pt=set(); st=[H['root'] for H in PEOPLE]
    while st:
        x=st.pop(); pt.add(x.name); st+=list(x.children)
    snap=[]
    for tt in (0.0,DUR*.37,DUR*.71,DUR-1e-3):
        upd_all(tt); bpy.context.view_layer.update(); snap.append({o.name:[round(v,4) for r_ in o.matrix_world for v in r_] for o in bpy.data.objects if o.type in ('MESH','FONT','CURVE')})
    for nm in snap[0]:
        if any(sn.get(nm)!=snap[0][nm] for sn in snap[1:]): pt.add(nm)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.active_material is not None and (o.active_material.blend_method!='OPAQUE' or o.active_material.name.split('.')[0] in ('#1A1A1E','#FFD98A')): pt.add(o.name)      # see-through things and thin light-string wires/bulbs
    return pt
def _occluded(o,nw,dg,PT):
    from bpy_extras.object_utils import world_to_camera_view
    mw=o.matrix_world; bb=[Vector(c) for c in o.bound_box]; x0=min(c.x for c in bb); x1=max(c.x for c in bb); y0=min(c.y for c in bb); y1=max(c.y for c in bb); z1=max(c.z for c in bb)
    cam=sc.camera.matrix_world.translation; vis=0; occ=[]
    for fx_ in (.05,.5,.95):
        for fy_ in (.15,.5,.85):
            p=mw@Vector((x0+(x1-x0)*fx_,y0+(y1-y0)*fy_,z1))+nw*.03; q=world_to_camera_view(sc,sc.camera,p)
            if not (0<=q.x<=1 and 0<=q.y<=1 and q.z>0): continue
            org=cam.copy(); dv_=(p-org); dist=dv_.length-.02; dv_.normalize(); hit=None
            for _k in range(24):
                res,loc,nor,idx,ob,mat=sc.ray_cast(dg,org,dv_,distance=dist)
                if not res: break
                if ob.name in PT or ob.name==o.name: step=(loc-org).length+.01; org=org+dv_*step; dist-=step
                else: hit=ob.name; break
                if dist<=0: break
            if hit: occ.append(hit)
            else: vis+=1
    return vis,occ
_COCC={}
def _txt_scan():
    bad={}; PT=_passthru(); dg=bpy.context.evaluated_depsgraph_get()
    CHO=set(); st_=[H['root'] for H in PEOPLE]
    while st_:
        x_=st_.pop(); CHO.add(x_.name); st_+=list(x_.children)
    PT2=PT-CHO
    for k in range(17):
        t=min(DUR*k/16,DUR-1e-3); upd_all(t); bpy.context.view_layer.update(); dg.update()
        for o in bpy.data.objects:
            lg='logo' in o.keys()
            if (o.type!='FONT' and not lg) or o.hide_render: continue
            mw=o.matrix_world
            if abs(mw.to_3x3().determinant())<1e-9: continue
            cs=[mw@Vector(c) for c in o.bound_box]; cen=sum(cs,Vector())/8; nw=(mw.to_3x3()@(Vector((0,0,1)) if o.type=='FONT' else Vector((0,-1,0)))).normalized(); tc=sc.camera.matrix_world.translation-cen
            if nw.dot(tc)<=.03*tc.length: continue
            a_,l_=_vis_corners(cs)
            if a_ and not l_: bad.setdefault(o.name,[]).append(round(t,2))
            if a_ and o.type=='FONT':
                v_,oc_=_occluded(o,nw,dg,PT)
                if v_ and oc_: _OCC.setdefault(o.name,[]).append((round(t,2),v_,len(oc_),sorted(set(oc_))[:3]))
                if 'keep' in o.keys():
                    v2,oc2=_occluded(o,nw,dg,PT2)
                    if v2 and oc2 and any(n_ in CHO for n_ in oc2): _COCC.setdefault(o.name,[]).append(round(t,2))
    return bad
_BAD=_txt_scan()
for nm,ts_ in _BAD.items():
    o=bpy.data.objects[nm]
    if o.type=='FONT' and 'keep' not in o.keys(): o.hide_render=True; o.hide_viewport=True; print('TXTHIDE',KEY,repr(o.data.body),ts_[0],ts_[-1],len(ts_),flush=True)
    else: print('CUTWARN',KEY,(repr(o.data.body) if o.type=='FONT' else 'LOGO@%s'%(tuple(round(x,1) for x in o.matrix_world.translation),)),ts_[0],ts_[-1],len(ts_),flush=True)
for nm,ev_ in _OCC.items():
    o=bpy.data.objects[nm]
    if o.hide_render: continue
    if len(ev_)<4: print('OCCNOTE',KEY,repr(o.data.body),ev_[0][0],ev_[-1][0],len(ev_),ev_[0][3],flush=True)      # a passing moment during a camera move, not a cut-off sign
    elif 'keep' not in o.keys(): o.hide_render=True; o.hide_viewport=True; print('OCCHIDE',KEY,repr(o.data.body),ev_[0][0],ev_[-1][0],len(ev_),ev_[0][3],flush=True)
    else: print('OCCWARN',KEY,repr(o.data.body),ev_[0][0],ev_[-1][0],len(ev_),[e[1:3] for e in ev_][:4],ev_[0][3],flush=True)
for nm,ts_ in _COCC.items():
    if not bpy.data.objects[nm].hide_render and len(ts_)>=2: print('CHAROCC',KEY,repr(bpy.data.objects[nm].data.body),ts_[0],ts_[-1],len(ts_),flush=True)
if MODE=='txt': print('TXTDONE',SN,KEY,flush=True); sys.exit(0)
if MODE=='collide': pass
elif MODE=='still':
    for t in [(float(x[1:])*DUR if x[0]=='p' else float(x)) for x in args[4].split(',')]:
        if t<0: t=DUR+t
        upd_all(t); sc.render.filepath='/home/claude/ajff/stills/S%02d_%05.2f.png'%(SN,t); bpy.ops.render.render(write_still=True); print('STILL',SN,KEY,t,flush=True)
else:
    out='/home/claude/ajff/frames/S%02d'%SN; os.makedirs(out,exist_ok=True); t0w=time.time()
    def _h(scene,*a_):
        upd_all(scene.frame_current/FPS-T0); print('FRAME',scene.frame_current,round(time.time()-t0w,1),flush=True)
    bpy.app.handlers.frame_change_pre.append(_h)
    sc.frame_start=G0; sc.frame_end=G1-1
    if len(args)>5: sc.frame_start=int(args[4]); sc.frame_end=int(args[5])-1
    sc.render.use_overwrite=False; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=15
    sc.render.fps=FPS; sc.render.filepath=out+'/f#####'
    bpy.ops.render.render(animation=True); print('SHOT_DONE',SN,flush=True)
if MODE=='collide':
    import json as _j
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get()
    def desc(o):
        out=[]; st=[o]
        while st:
            x=st.pop(); out+= [c for c in x.children]; st+=list(x.children)
        return [c for c in out if c.type=='MESH']
    roots=[H['root'] for H in PEOPLE]; charobs=set()
    for r_ in roots:
        for c in desc(r_): charobs.add(c.name)
    def build(objs):
        V=[];P=[];own=[]; PC=[]; build.pc=PC
        for o in objs:
            ev=o.evaluated_get(dg); me=ev.to_mesh(); mw=o.matrix_world; b=len(V)
            V+= [mw@v.co for v in me.vertices]
            for p in me.polygons:
                P.append([b+i for i in p.vertices]); own.append(o.name); vs_=[V[b+i] for i in p.vertices]
                PC.append((sum(v.x for v in vs_)/len(vs_),sum(v.y for v in vs_)/len(vs_),min(v.z for v in vs_),max(v.z for v in vs_)))
            ev.to_mesh_clear()
        return (BVHTree.FromPolygons(V,P,epsilon=0.0) if P else None),own
    statics=[o for o in bpy.data.objects if o.type=='MESH' and o.name not in charobs and o.visible_get()]
    statics=[o for o in statics if not (o.dimensions.z<.04 and o.dimensions.x*o.dimensions.y>3)]
    rep=[]
    for t in [(float(x[1:])*DUR if x[0]=='p' else float(x)) for x in args[4].split(',')]:
        if t<0: t=DUR+t
        upd_all(t); bpy.context.view_layer.update(); dg.update()
        sb,sown=build(statics); spc=build.pc
        chs=[]
        for H in PEOPLE:
            if H['root'].scale.x==0: continue
            bv,ow_=build(desc(H['root'])); chs.append((H['nm'],bv,ow_,build.pc))
        for i,(n1,b1,o1,cpc) in enumerate(chs):
            if b1 is None: continue
            if sb:
                hits=b1.overlap(sb); objs=sorted(set(sown[j] for _,j in hits))
                if objs:
                    rts={}
                    for nm_ in objs:
                        o_=bpy.data.objects[nm_]; r_=o_
                        while r_.parent: r_=r_.parent
                        w_=r_.matrix_world.translation; rts.setdefault('%s@%.2f,%.2f,%.2f'%(r_.name.split('.')[0],w_.x,w_.y,w_.z),0); rts['%s@%.2f,%.2f,%.2f'%(r_.name.split('.')[0],w_.x,w_.y,w_.z)]+=1
                    hi_=sorted(set(j for _,j in hits if spc[j][3]>.3 and spc[j][3]-spc[j][2]<3.0))
                    d_=dict(t=t,a=n1,b='STATIC',n=len(hits),objs=objs[:6],roots=sorted(rts)[:10])
                    cj=sorted(set(x for x,_ in hits)); d_['chi']=dict(x=(round(min(cpc[j][0] for j in cj),2),round(max(cpc[j][0] for j in cj),2)),y=(round(min(cpc[j][1] for j in cj),2),round(max(cpc[j][1] for j in cj),2)),z=(round(min(cpc[j][2] for j in cj),2),round(max(cpc[j][3] for j in cj),2)))
                    if hi_: d_['hi']=dict(n=len(hi_),x=(round(min(spc[j][0] for j in hi_),2),round(max(spc[j][0] for j in hi_),2)),y=(round(min(spc[j][1] for j in hi_),2),round(max(spc[j][1] for j in hi_),2)),z=(round(min(spc[j][2] for j in hi_),2),round(max(spc[j][3] for j in hi_),2)),objs=sorted(set(sown[j] for j in hi_))[:5])
                    rep.append(d_)
            for n2,b2,o2,_c2 in chs[i+1:]:
                if b2 is None: continue
                h=b1.overlap(b2)
                if h: rep.append(dict(t=t,a=n1,b=n2,n=len(h),parts=sorted(set((o1[x],o2[y]) for x,y in h))[:8]))
    _j.dump(rep,open('/home/claude/ajff/stills/collide_S%02d.json'%SN,'w'),indent=0); print('COLLIDE',SN,len(rep),flush=True)
