"""Render frames of one shot.  usage: python3 render.py SHOT F0 F1 PCT SPP OUTDIR [STILLS=comma list of frames]"""
import sys, os, time, math, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, addon_utils
a = sys.argv[1:]
SID = a[0]; F0 = int(a[1]); F1 = int(a[2]); PCT = int(a[3]); SPP = int(a[4]); OUT = a[5]
ONLY = [int(x) for x in a[6].split(',')] if len(a) > 6 and a[6] else None
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable('cycles', default_set=True)
import lib; lib.init()
import cabin, world, shots
t0 = time.time()
S = shots.SHOTS[SID]
import pbr
if getattr(S, 'set', 'cabin') == 'forest':
    import forest_set; forest_set.build(); L = forest_set.Lights()
elif getattr(S, 'set', 'cabin') == 'town':
    import town; town.build()
    if getattr(S, 'mara', False): import mara_house; mara_house.build()
    L = town.Lights(S.env)
else:
    cabin.build(dawn=(S.env == 'dawn'), door_open=S.door); pbr.swap_all(night_wet=(S.env == 'night'))
    L = world.Lights(S.env)
world.compositor(S.fog, glow=S.glow)
world.set_mist(*S.mist)
cam = world.make_camera()


class Ctx: pass
ctx = Ctx(); ctx.L = L; ctx.cam = cam; ctx.chars = {}; ctx.rain = None; ctx.lamp_level = 1.0
if hasattr(S, 'setup'): S.setup(ctx)
print('BUILD %.1fs objects %d' % (time.time() - t0, len(bpy.data.objects)), flush=True)
sc = bpy.context.scene; r = sc.render
r.engine = 'CYCLES'; r.resolution_x = 1080; r.resolution_y = 1920; r.resolution_percentage = PCT
r.use_persistent_data = True; r.film_transparent = False; r.filter_size = 1.2
c = sc.cycles
c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .025; c.adaptive_min_samples = 0
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
try: c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
except Exception: pass
c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 6; c.transparent_max_bounces = 24
c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.sample_clamp_direct = 0
c.use_light_tree = True; c.use_animated_seed = True
c.use_fast_gi = not os.environ.get('NOFASTGI'); c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1
try: sc.world.light_settings.distance = 3.0
except Exception: pass
if os.environ.get('NOSSS'):
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED': n.inputs['Subsurface Weight'].default_value = 0.0
if os.environ.get('BURLEY'):
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED': n.subsurface_method = 'BURLEY'
if os.environ.get('TB'): c.transparent_max_bounces = int(os.environ['TB'])
if os.environ.get('NOSUB'):
    for o in bpy.data.objects:
        for md in list(o.modifiers):
            if md.type == 'SUBSURF': o.modifiers.remove(md)
if os.environ.get('NODN'): c.use_denoising = False
if os.environ.get('FASTGI'):
    c.use_fast_gi = True; c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = int(os.environ.get('FASTGI'))
    try: sc.world.light_settings.distance = 3.0
    except Exception: pass
if os.environ.get('AT'): c.adaptive_threshold = float(os.environ['AT'])
if os.environ.get('DB'): c.diffuse_bounces = int(os.environ['DB'])
vs = sc.view_settings; vs.view_transform = 'AgX'
for lk in ('AgX - Medium High Contrast', 'Medium High Contrast'):
    try: vs.look = lk; break
    except Exception: pass
vs.exposure = S.exposure
r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'
os.makedirs(OUT, exist_ok=True)
frames = ONLY if ONLY else list(range(F0, F1))
for f in frames:
    t = f / shots.FPS
    ctx.lamp_level = 1.0
    S.frame(ctx, t)
    L.update(S.ltime(t), lamp=ctx.lamp_level, screen=ctx.lamp_level)
    if os.environ.get('DBG'):
        v = [float(x) for x in os.environ['DBG'].split(',')]
        world.place_camera(cam, v[:3], v[3:6], lens=v[6])
    sc.frame_set(f)
    r.filepath = os.path.join(OUT, 'f%05d.png' % f)
    t1 = time.time(); bpy.ops.render.render(write_still=True)
    print('FRAME %d %.1fs' % (f, time.time() - t1), flush=True)
print('DONE %.1fs' % (time.time() - t0))
