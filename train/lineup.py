"""wardrobe test: python3 lineup.py OUT.png  (characters defined in cast_t.LINEUP or below)"""
import sys, os, math, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, addon_utils
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles', default_set=True)
import lib; lib.init()
import world
from lib import *
from mathutils import Vector, Matrix
from rig import Char
from mh import A
import cast_h
out = sys.argv[1]; which = sys.argv[2].split(',') if len(sys.argv) > 2 else None
import importlib
ct = importlib.import_module('cast_t')
names = which or list(ct.CAST)[:8]
sp = .85
for i, n in enumerate(names):
    c = ct.make(n, T((i - (len(names) - 1) / 2) * sp, 0, 0), strands=False)
    c.apply(cast_h.stand(c, 0.0), cast_h.ex_neutral(0.0))
rbox((30, 30, .02), mat('fl', '#6E6E72', .8), T(0, 0, -.01), bevel=0)
rbox((30, .02, 8), mat('bk', '#5A5E66', .9), T(0, 2.5, 4), bevel=0)
w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.5, .55, .6, 1); bg.inputs['Strength'].default_value = .5
world.light('AREA', (-2.5, -4, 3.2), (0, 0, 1.1), 900, '#FFF1E0', 2.5, 'key')
world.light('AREA', (3.5, -3, 2.2), (0, 0, 1.0), 300, '#DCE6FF', 2.5, 'fill')
cam = world.make_camera(); W = len(names) * sp + .6
world.place_camera(cam, Vector((0, -W * 1.55 - 1.2, 1.25)), Vector((0, 0, .98)), lens=50)
sc = bpy.context.scene; sc.camera = cam; r = sc.render; r.engine = 'CYCLES'; r.resolution_x = 1800; r.resolution_y = 900; r.resolution_percentage = int(os.environ.get('PCT', 60))
sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; sc.view_settings.view_transform = 'AgX'
cam.data.sensor_fit = 'HORIZONTAL'
r.filepath = out; bpy.ops.render.render(write_still=True)
