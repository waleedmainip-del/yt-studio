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
import world, shots
t0 = time.time()
S = shots.SHOTS[SID]
cam = world.make_camera()


class Ctx: pass
ctx = Ctx(); ctx.cam = cam; ctx.chars = {}; ctx.S = S
shots.build_set(ctx, S)
world.compositor(S.fog, glow=S.glow, glow_thr=getattr(S, 'glow_thr', .8))
world.set_mist(*S.mist)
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
c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 24
c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.sample_clamp_direct = 0
c.use_light_tree = True; c.use_animated_seed = True
c.use_fast_gi = not os.environ.get('NOFASTGI'); c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1
try: sc.world.light_settings.distance = 3.0
except Exception: pass
tl = os.environ.get('TEXLIMIT') or getattr(S, 'texlimit', None)
if tl:
    r.use_simplify = True; c.texture_limit_render = str(tl)
if os.environ.get('NOSUB'):
    for o in bpy.data.objects:
        for md in list(o.modifiers):
            if md.type == 'SUBSURF': o.modifiers.remove(md)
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
    S.frame(ctx, t)
    if os.environ.get('DBG'):
        v = [float(x) for x in os.environ['DBG'].split(',')]
        world.place_camera(cam, v[:3], v[3:6], lens=v[6])
    sc.frame_set(f)
    r.filepath = os.path.join(OUT, 'f%05d.png' % f)
    if os.environ.get('DRY'): print('DRYFRAME', f, flush=True); continue
    t1 = time.time(); bpy.ops.render.render(write_still=True)
    print('FRAME %d %.1fs' % (f, time.time() - t1), flush=True)
print('DONE %.1fs' % (time.time() - t0))
