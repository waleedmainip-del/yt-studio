"""Lighting rigs (night / dawn), rain, lightning, compositor fog + glow, camera helpers."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Euler
import lib
from lib import *
import cabin
from rig import noise1, keys, smooth

FPS = 30


def light(kind, loc, aim, energy, color, size=.1, name='L', shadow=True):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = hexc(color)[:3]
    if kind == 'AREA': ld.size = size; ld.shape = 'DISK'
    elif kind == 'SUN': ld.angle = math.radians(size)
    else: ld.shadow_soft_size = size
    o = bpy.data.objects.new(name, ld); lib.COL.objects.link(o)
    if kind == 'AREA': o.visible_camera = False; o.visible_transmission = False
    if kind in ('POINT', 'SPOT'): o.visible_camera = False
    d = (Vector(loc) - Vector(aim)).normalized()
    M = frame_from(d).to_4x4(); M.translation = Vector(loc); o.matrix_world = M
    o['base'] = energy
    return o


class Lights:
    def __init__(s, mode='night'):
        s.mode = mode; s.L = {}
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; s.world = w
        s.bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
        if mode == 'night':
            s.bg.inputs['Color'].default_value = (.016, .022, .038, 1); s.bg.inputs['Strength'].default_value = 1.0
            s.L['moon'] = light('SUN', Vector((-.55, .6, .58)) * 50, (0, 0, 0), .9, '#8FA8E8', 1.2, 'moon')
            s.L['room_fill'] = light('AREA', (-.6, 2.6, cabin.Z0 + 2.5), (-.6, 2.6, 0), 26, '#6F86C0', 3.2, 'room_fill')
            s.L['hall_moon'] = light('AREA', ((cabin.HALL['x0'] + cabin.HALL['x1']) / 2, cabin.Y1 + 1.2, cabin.Z0 + 2.6), ((cabin.HALL['x0'] + cabin.HALL['x1']) / 2, 5.9, cabin.Z0), 160, '#8DA4E0', .5, 'hall_moon')
            s.L['lamp'] = light('POINT', cabin.OBJ['lamp_pos'], cabin.OBJ['lamp_pos'] + Vector((0, 0, -1)), 60, '#FFB36A', .05, 'lamp')
            s.L['lamp_fill'] = light('AREA', cabin.OBJ['lamp_pos'] + Vector((0, 0, 1.4)), cabin.OBJ['lamp_pos'], 30, '#FFB878', 1.2, 'lamp_bounce')
            s.L['ember'] = light('POINT', cabin.OBJ['ember_pos'], cabin.OBJ['ember_pos'] + Vector((0, -1, 0)), 9, '#FF6A22', .1, 'ember')
            s.L['screen'] = light('AREA', cabin.OBJ['laptop_screen_c'], cabin.OBJ['laptop_screen_c'] + Vector((0, -1, .3)), 2.2, '#C9D8FF', .3, 'screen')
            s.L['porch'] = light('POINT', cabin.OBJ['porch_light_pos'], cabin.OBJ['porch_light_pos'] + Vector((0, 0, -1)), 55, '#FFB063', .04, 'porch')
            s.L['sky_win'] = light('AREA', (cabin.X0 - 2.5, cabin.WIN_L['y'], 2.6), (cabin.X0, cabin.WIN_L['y'], 1.4), 40, '#7F96D8', 2.0, 'win_sky')
            s.L['bolt'] = light('AREA', (-14, -9, 18), (0, 2, 0), 0.0, '#CFE0FF', 9.0, 'lightning')
            s.L['bolt_in'] = light('AREA', (cabin.X0 - 3.0, cabin.WIN_L['y'] - 1, 3.4), (cabin.X0, cabin.WIN_L['y'], 1.2), 0.0, '#D8E6FF', 2.5, 'lightning_win')
            s.L['bolt_f'] = light('AREA', (cabin.WIN_F['x'], -4.0, 3.4), (cabin.WIN_F['x'], 0, 1.3), 0.0, '#D8E6FF', 3.0, 'lightning_front')
        else:  # dawn: cold, foggy, overcast
            s.bg.inputs['Color'].default_value = (.55, .62, .70, 1); s.bg.inputs['Strength'].default_value = 1.4
            s.L['sun'] = light('SUN', Vector((-.4, -.8, .25)) * 50, (0, 0, 0), 1.4, '#E9E2D6', 6.0, 'sun')
            s.L['door_spill'] = light('AREA', (cabin.DOOR['x'], -1.2, cabin.Z0 + 1.4), (cabin.DOOR['x'], 2.5, cabin.Z0), 220, '#C9D6E6', 2.2, 'door_spill')
            s.L['win_spill'] = light('AREA', (cabin.X0 - 1.0, cabin.WIN_L['y'], cabin.Z0 + 1.6), (0, 2.5, cabin.Z0), 160, '#C9D6E6', 1.6, 'win_spill')
            s.L['room_dawn'] = light('AREA', (0, 2.5, cabin.Z0 + 2.5), (0, 2.5, 0), 40, '#AFC0D8', 4.0, 'room_dawn')
        s.lightning = []

    def strike(s, t0, power=1.0):
        s.lightning.append((t0, power))

    def bolt_env(s, t):
        v = 0.0
        for t0, p in s.lightning:
            x = t - t0
            for dt, amp, dec in ((0, 1.0, .05), (.09, .55, .04), (.21, .85, .09), (.42, .25, .12)):
                y = x - dt
                if 0 <= y < .6: v = max(v, p * amp * math.exp(-y / dec))
        return v

    def update(s, t, porch_flicker=True, lamp=1.0, screen=1.0):
        if s.mode != 'night': return
        b = s.bolt_env(t)
        s.L['bolt'].data.energy = 3.5e5 * b
        s.L['bolt_in'].data.energy = 7e3 * b
        s.L['bolt_f'].data.energy = 9e3 * b
        s.bg.inputs['Strength'].default_value = 1.0 + 60 * b
        f = 1.0
        if porch_flicker:
            n = noise1(t, 3, 7.0); f = .88 + .12 * n
            if noise1(t, 9, 2.3) > .78: f *= .35 + .3 * abs(noise1(t, 5, 31))
        s.L['porch'].data.energy = s.L['porch']['base'] * f
        cabin.MATS['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0 * max(lamp, .0)
        s.L['lamp'].data.energy = s.L['lamp']['base'] * lamp
        s.L['lamp_fill'].data.energy = s.L['lamp_fill']['base'] * lamp
        s.L['room_fill'].data.energy = s.L['room_fill']['base'] * (.25 + .75 * lamp)
        s.L['screen'].data.energy = s.L['screen']['base'] * screen
        try:
            cabin.OBJ['laptop_mat'].node_tree.nodes['em'].inputs['Strength'].default_value = 1.4 * screen
        except Exception: pass
        # window rain runs down the glass
        for g in ('glass', 'glass_dry'):
            nt = cabin.MATS[g].node_tree
            if 'rainmap' in nt.nodes:
                nt.nodes['rainmap'].inputs['Location'].default_value = (0, 0, t * .35)


class Rain:
    """camera-facing streaks inside a box; positions are a pure function of time (deterministic across jobs)"""
    def __init__(s, lo, hi, n=2600, speed=8.5, length=.32, width=.003, wind=(.8, .4), seed=1, name='rain'):
        r = np.random.default_rng(seed)
        s.lo = np.array(lo, float); s.hi = np.array(hi, float); s.n = n
        s.p0 = s.lo + r.random((n, 3)) * (s.hi - s.lo)
        s.v = np.array([wind[0], wind[1], -speed]) * (.85 + .3 * r.random((n, 1)))
        s.L = length * (.7 + .6 * r.random(n)); s.w = width
        verts = np.zeros((n * 4, 3)); faces = [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)]
        me = bpy.data.meshes.new(name); me.from_pydata(verts.tolist(), [], faces)
        m = bpy.data.materials.new('rainmat'); nt = m.node_tree; N = nt.nodes; Lk = nt.links
        bs = next(x for x in N if x.type == 'BSDF_PRINCIPLED')
        bs.inputs['Base Color'].default_value = (.9, .93, 1, 1); bs.inputs['Roughness'].default_value = .15
        bs.inputs['Alpha'].default_value = .16; bs.inputs['Emission Color'].default_value = (.7, .75, .85, 1); bs.inputs['Emission Strength'].default_value = .008
        me.materials.append(m)
        s.obj = bpy.data.objects.new(name, me); lib.COL.objects.link(s.obj)
        s.obj.visible_shadow = False

    def update(s, t, cam_pos):
        ext = s.hi - s.lo
        p = s.lo + np.mod(s.p0 + s.v * t - s.lo, ext)
        d = s.v / np.linalg.norm(s.v, axis=1, keepdims=True)
        to_cam = np.asarray(cam_pos, float)[None, :] - p
        side = np.cross(d, to_cam); side /= np.maximum(np.linalg.norm(side, axis=1, keepdims=True), 1e-6)
        a = p; b = p - d * s.L[:, None]
        w = side * s.w / 2
        co = np.stack([a - w, a + w, b + w, b - w], 1).reshape(-1, 3)
        s.obj.data.vertices.foreach_set('co', co.astype(np.float32).ravel()); s.obj.data.update()


def compositor(fog_color=(.02, .025, .035), glow=.6, glow_thr=.8):
    sc = bpy.context.scene
    sc.view_layers[0].use_pass_mist = True
    ng = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = ng
    ng.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    rl = ng.nodes.new('CompositorNodeRLayers'); go = ng.nodes.new('NodeGroupOutput')
    mx = ng.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.name = 'fog'
    ids = {x.identifier: x for x in mx.inputs}
    ng.links.new(rl.outputs['Mist'], ids['Factor_Float']); ng.links.new(rl.outputs['Image'], ids['A_Color'])
    ids['B_Color'].default_value = tuple(fog_color) + (1,)
    out = next(o for o in mx.outputs if o.identifier == 'Result_Color')
    if glow > 0:
        gl = ng.nodes.new('CompositorNodeGlare')
        try: gl.inputs['Type'].default_value = 'Bloom'
        except Exception:
            try: gl.glare_type = 'BLOOM'
            except Exception: pass
        for k, v in (('Threshold', glow_thr), ('Strength', glow), ('Size', .6), ('Quality', 'Medium')):
            try: gl.inputs[k].default_value = v
            except Exception: pass
        ng.links.new(out, gl.inputs['Image']); out = gl.outputs[0]
    ng.links.new(out, go.inputs[0])
    return ng


def set_mist(start, depth, falloff='QUADRATIC'):
    ms = bpy.context.scene.world.mist_settings; ms.start = start; ms.depth = depth; ms.falloff = falloff


# ------------------------------------------------------------------ camera
def make_camera():
    cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); lib.COL.objects.link(cam)
    bpy.context.scene.camera = cam
    cd.sensor_width = 36; cd.sensor_fit = 'AUTO'; cd.clip_start = .02; cd.clip_end = 2000
    return cam


MIN_FSTOP = 5.6


def place_camera(cam, pos, target, lens=35, roll=0.0, focus=None, fstop=2.8, shake=0.0, t=0.0, seed=0):
    pos = Vector(pos); target = Vector(target)
    if shake:
        pos = pos + Vector((noise1(t, seed, .9), noise1(t, seed + 1, .8), noise1(t, seed + 2, .7))) * shake * .6
        target = target + Vector((noise1(t, seed + 3, 1.1), noise1(t, seed + 4, 1.0), noise1(t, seed + 5, .9))) * shake * 1.2
    d = (pos - target).normalized()
    M = frame_from(d, Vector((0, 0, 1))).to_4x4()
    if roll: M = M @ Matrix.Rotation(math.radians(roll), 4, 'Z')
    M.translation = pos; cam.matrix_world = M
    cam.data.type = 'PERSP'; cam.data.lens = lens
    cam.data.dof.use_dof = focus is not None
    fstop = max(fstop, MIN_FSTOP)
    if focus is not None: cam.data.dof.focus_distance = focus; cam.data.dof.aperture_fstop = fstop; cam.data.dof.aperture_blades = 7


def fisheye(cam, pos, target, fov=170, roll=0.0):
    place_camera(cam, pos, target, roll=roll)
    cam.data.type = 'PANO'
    try:
        cam.data.panorama_type = 'FISHEYE_EQUISOLID'; cam.data.fisheye_fov = math.radians(fov); cam.data.fisheye_lens = 10.5
    except Exception as e: print('fisheye', e)
    cam.data.dof.use_dof = False
