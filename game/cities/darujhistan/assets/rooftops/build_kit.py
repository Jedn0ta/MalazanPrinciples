"""Blender 4.3: blender -b -t 6 --python build_kit.py -- --render"""
import argparse
import json
import math
import random
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

OUT = Path(__file__).resolve().parent
MODELS = OUT / "models"
MODELS.mkdir(exist_ok=True)
OPTIONS = argparse.ArgumentParser()
OPTIONS.add_argument("--render", action="store_true")
ARGS = OPTIONS.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1

PALETTE = {
    "ashlar": ((.53, .47, .36), "stone", 1.24),
    "sandstone": ((.65, .49, .31), "stone", 1.24),
    "ochre": ((.65, .46, .28), "plaster", 2.6),
    "cream": ((.73, .67, .51), "plaster", 2.6),
    "sage": ((.48, .55, .46), "plaster", 2.6),
    "rose": ((.65, .46, .41), "plaster", 2.6),
    "trim": ((.66, .57, .41), "grain", 1.5),
    "basalt": ((.31, .35, .35), "stone", 1.2),
    "slab": ((.46, .45, .38), "stone", 1.86),
    "tile": ((.50, .29, .21), "stone", .9),
    "copper": ((.28, .50, .43), "grain", 1.4),
    "wood": ((.36, .24, .16), "wood", .94),
    "bluewood": ((.22, .39, .40), "wood", .94),
    "iron": ((.27, .32, .32), "grain", 1.0),
    "recess": ((.16, .15, .12), "grain", 1.0),
    "glass": ((.84, .57, .27), "grain", 1.0),
    "gas": ((.20, .84, .81), "grain", 1.0),
    "hemp": ((.67, .53, .32), "wood", .48),
    "brick": ((.53, .35, .28), "stone", 1.14),
    "earth": ((.35, .29, .19), "grain", 1.35),
    "foliage": ((.29, .42, .24), "grain", .8),
}


def make_material(name, color, pattern, scale):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*[v ** 2.2 for v in color], 1)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    shader = nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value = .83
    size = 256
    y, x = np.indices((size, size), dtype=np.float32) / size
    rng = np.random.default_rng(sum(map(ord, name)))
    grit = rng.normal(0, .027, x.shape)
    wave = .046 * np.sin(2 * np.pi * (3*x + y)) + .031 * np.cos(2 * np.pi * (2*y - x))
    cloud = .041 * np.sin(2*np.pi*(x*2 + np.sin(y*2*np.pi)*.32))
    shade = 1 + grit + wave + cloud
    if pattern == "stone":
        courses = y * 4
        across = x * 2 + np.floor(courses) % 2 * .5
        col = np.floor(across).astype(int) % 2
        row = np.floor(courses).astype(int)
        shade += rng.uniform(-.12, .12, (4, 2))[row, col]
        horizontal = courses % 1
        vertical = across % 1
        mortar = (horizontal < .041) | (vertical < .026)
        bevel = ((horizontal < .087) | (vertical < .055)) & ~mortar
        shade[mortar] *= .64
        shade[bevel] *= 1.12
        shade[(horizontal > .91) | (vertical > .95)] *= .9
    elif pattern == "wood":
        shade += .07 * np.sin(2*np.pi*(x*25 + np.sin(2*np.pi*y)*.68))
        shade[(x*5 % 1) < .042] *= .58
    elif pattern == "plaster":
        shade += .12 * np.sin(2*np.pi*(x+y)) * np.sin(2*np.pi*3*y)
        shade[np.sin(2*np.pi*7*x) * np.cos(2*np.pi*5*y) > .84] *= .89
    rgba = np.ones((size, size, 4), dtype=np.float32)
    for channel, component in enumerate(color):
        rgba[:, :, channel] = np.clip(shade * component, .015, 1)
    tex = bpy.data.images.new(name + "_color", width=size, height=size)
    tex.pixels.foreach_set(rgba.ravel())
    tex.pack()
    image = nodes.new("ShaderNodeTexImage")
    image.image = tex
    mat.node_tree.links.new(image.outputs["Color"], shader.inputs["Base Color"])
    if name in {"gas", "glass"}:
        mat.node_tree.links.new(image.outputs["Color"], shader.inputs["Emission Color"])
        shader.inputs["Emission Strength"].default_value = 2.7 if name == "gas" else .45
    if name in {"copper", "iron"}:
        shader.inputs["Metallic"].default_value = .45
    return mat


MATS = {name: make_material(name, *values) for name, values in PALETTE.items()}


class Asset:
    def __init__(self, ident, origin=(0, 0, 0)):
        self.ident = ident
        self.origin = origin
        self.vertices = []
        self.faces = []
        self.materials = []
        self.colliders = {}
        self.surfaces = {}
        self.traversal = {}

    def mesh(self, vertices, faces, mat):
        start = len(self.vertices)
        self.vertices.extend(vertices)
        self.faces.extend(tuple(start + i for i in face) for face in faces)
        self.materials.extend([mat] * len(faces))

    def prism(self, lower, upper, mat):
        n = len(lower)
        faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
        faces += [(i, (i+1) % n, (i+1) % n + n, i+n) for i in range(n)]
        self.mesh(lower + upper, faces, mat)

    def box(self, x, y, z, w, d, h, mat, collider=None):
        self.prism([(x-w/2, y-d/2, z), (x+w/2, y-d/2, z),
                    (x+w/2, y+d/2, z), (x-w/2, y+d/2, z)],
                   [(x-w/2, y-d/2, z+h), (x+w/2, y-d/2, z+h),
                    (x+w/2, y+d/2, z+h), (x-w/2, y+d/2, z+h)], mat)
        if collider:
            self.colliders[collider] = {"min": [x-w/2, y-d/2, z], "max": [x+w/2, y+d/2, z+h]}

    def beam(self, a, b, radius, mat, sides=8, end_radius=None):
        a, b = Vector(a), Vector(b)
        axis = (b-a).normalized()
        u = axis.cross(Vector((0, 0, 1)))
        if u.length < .01:
            u = axis.cross(Vector((0, 1, 0)))
        u.normalize()
        v = axis.cross(u)
        ring = [u*math.cos(2*math.pi*i/sides) + v*math.sin(2*math.pi*i/sides) for i in range(sides)]
        self.prism([tuple(a + corner*radius) for corner in ring],
                   [tuple(b + corner*(end_radius or radius)) for corner in ring], mat)

    def finish(self):
        mesh = bpy.data.meshes.new(self.ident)
        mesh.from_pydata(self.vertices, [], self.faces)
        mesh.update()
        uv = mesh.uv_layers.new(name="Architecture")
        names = list(dict.fromkeys(self.materials))
        for name in names:
            mesh.materials.append(MATS[name])
        for polygon, name in zip(mesh.polygons, self.materials):
            polygon.material_index = names.index(name)
            axis = max(range(3), key=lambda i: abs(polygon.normal[i]))
            scale = PALETTE[name][2]
            for i in polygon.loop_indices:
                pos = mesh.vertices[mesh.loops[i].vertex_index].co
                u, v = ((pos.y, pos.z), (pos.x, pos.z), (pos.x, pos.y))[axis]
                uv.data[i].uv = (u / scale, v / scale)
        obj = bpy.data.objects.new(self.ident, mesh)
        scene.collection.objects.link(obj)
        obj.location = self.origin
        mesh.calc_loop_triangles()
        self.triangles = len(mesh.loop_triangles)
        return obj

    def surface(self, ident, x, y, z, w, d):
        self.surfaces[ident] = {"height": z, "bounds": [x-w/2, y-d/2, x+w/2, y+d/2]}

    def route(self, ident, action, points, **extra):
        self.traversal[ident] = {"action": action, "points": points, **extra}


def arch(asset, x, y, spring, inner, outer, depth=.15):
    for i in range(11):
        a = math.pi*i/11 + .019
        b = math.pi*(i+1)/11 - .019
        profile = [(x+math.cos(a)*inner, spring+math.sin(a)*inner),
                   (x+math.cos(b)*inner, spring+math.sin(b)*inner),
                   (x+math.cos(b)*outer, spring+math.sin(b)*outer),
                   (x+math.cos(a)*outer, spring+math.sin(a)*outer)]
        asset.prism([(x2,y-depth/2,z2) for x2,z2 in profile],
                    [(x2,y+depth/2,z2) for x2,z2 in profile], "trim" if i != 5 else "ashlar")


def doorway(asset, x, y, w=1.28, windows=False, sign=False, wood="wood"):
    spring = 1.92
    asset.box(x, y, .03, w, .12, spring-.03, "glass" if windows else wood)
    for side in (-1, 1):
        asset.box(x+side*(w/2+.11), y-.09, 0, .20, .32, spring, "trim")
        asset.box(x+side*(w/2+.11), y-.13, .08, .28, .34, .27, "ashlar")
    arch(asset, x, y-.09, spring, w/2, w/2+.22, .30)
    for row in (.26, 1.53):
        asset.box(x, y-.085, row, w-.06, .075, .082, "wood" if windows else "iron")
    asset.box(x + w*.29, y-.15, 1.02, .095, .08, .095, "iron")
    if sign:
        asset.beam((x+w*.85,y,2.77),(x+w*.85,y-.74,2.77),.047,"iron")
        for j in (-.13, .13):
            asset.beam((x+w*.85,y-.45+j,2.77),(x+w*.85,y-.45+j,2.54),.018,"iron")
        asset.box(x+w*.85, y-.45, 2.16, .088, .49, .39, "bluewood")
        asset.box(x+w*.85, y-.45, 2.17, .095, .48, .06, "trim")


def window(asset, x, y, z, w, h, wood, shutters=True):
    asset.box(x, y, z, w+.16, .14, h+.085, "recess")
    asset.box(x, y-.076, z+.07, w*.87, .04, h-.15, "glass")
    asset.box(x, y-.095, z-.04, w+.39, .34, .15, "trim")
    for j in (-1, 1):
        asset.box(x+j*w/2, y-.08, z+.05, .075, .12, h-.05, "trim")
        if shutters:
            asset.box(x+j*(w*.72), y-.135, z+.13, w*.29, .076, h-.16, wood)
            for k in (.24, .68):
                asset.box(x+j*(w*.72), y-.18, z+k*h, w*.27, .042, .046, "iron")
    asset.box(x, y-.096, z+.06, .058, .08, h-.06, "wood")
    asset.box(x, y-.097, z+h*.57, w, .083, .052, "wood")
    arch(asset, x, y-.032, z+h, w/2, w/2+.115)


def lamp(asset, x, y, z):
    asset.beam((x,y,z+.10),(x,y-.32,z+.02),.034,"iron")
    asset.beam((x,y-.32,z-.35),(x,y-.32,z),.106,"gas",6)
    asset.beam((x,y-.32,z),(x,y-.32,z+.13),.139,"copper",6,.023)
    asset.beam((x,y-.32,z-.42),(x,y-.32,z-.34),.074,"copper",6,.135)
    for corner in range(4):
        angle = math.pi*corner/2
        p = (x+.1*math.cos(angle), y-.32+.1*math.sin(angle))
        asset.beam((*p,z-.36),(*p,z+.015),.013,"iron",5)


def ladder(asset, x, y, top):
    for j in (-.32, .32):
        asset.beam((x+j,y,0.12),(x+j,y,top+1.05),.06,"wood",6)
        for z in np.arange(.58, top-.35, 1.56):
            asset.beam((x+j,y,z),(x+j,y+.42,z),.049,"iron",6)
    for z in np.arange(.26, top+.04, .29):
        asset.beam((x-.365,y,float(z)),(x+.365,y,float(z)),.042,"wood",7)
    asset.route("ladder", "ladder", [[x,y-.16,.05],[x,y-.16,top],[x,y+.92,top]],
                facing=[0,1,0], clearWidth=.62)


def parapet(asset, ident, axis, fixed, lo, hi, z, gaps, material="ashlar"):
    spans = []
    left = lo
    for start, end in sorted(gaps):
        if left < start:
            spans.append((left, start))
        left = end
    if left < hi:
        spans.append((left, hi))
    for i, (start, end) in enumerate(spans):
        length = end-start
        mid = (start+end)/2
        x,y,w,d = (mid,fixed,length,.23) if axis == "x" else (fixed,mid,.23,length)
        asset.box(x,y,z,w,d,.38,material,f"{ident}_{i}")
        asset.box(x,y,z+.38,w+(.08 if axis == "y" else 0),d+(.08 if axis == "x" else 0),.075,"trim")
        count = round(length/.38)
        for j in range(count):
            if (j % 4) == 1:
                along = start + length*(j+.5)/count
                pos = (along, fixed) if axis == "x" else (fixed, along)
                asset.box(*pos,z+.455,.26,.26,.13,"trim")


def terrace(asset, ident, x, y, w, d, z, gaps, material):
    asset.box(x,y,z-.19,w+.11,d+.11,.19,"slab",ident+"_deck")
    asset.surface(ident,x,y,z,w,d)
    segments = [("south","x",y-d/2,x-w/2,x+w/2),("north","x",y+d/2,x-w/2,x+w/2),
                ("west","y",x-w/2,y-d/2,y+d/2),("east","y",x+w/2,y-d/2,y+d/2)]
    for name, axis, fixed, lo, hi in segments:
        if gaps.get(name) == "open":
            continue
        parapet(asset,ident+"_"+name,axis,fixed,lo,hi,z,gaps.get(name,[]),material)


def cap(asset, x, y, z, size, kind):
    w, d = size, size*.89
    asset.box(x,y,z,w,d,.92,"brick",f"chimney_{len(asset.colliders)}")
    asset.box(x,y,z+.15,w+.07,d+.07,.11,"trim")
    asset.box(x,y,z+.83,w+.19,d+.19,.12,kind)
    for j in (-.25, .25):
        asset.beam((x+w*j,y,z+.91),(x+w*j,y,z+1.11),w*.15,"iron",8)
        asset.beam((x+w*j,y,z+1.1),(x+w*j,y,z+1.16),w*.18,"copper",8)


def canopy(asset, x, y, z, w, depth):
    for i in range(8):
        a = x-w/2+i*w/8
        b = a+w/8+.013
        low = [(a,y-depth,z-.40),(b,y-depth,z-.40),(b,y,z),(a,y,z)]
        asset.prism(low,[(x2,y2,z2+.058) for x2,y2,z2 in low],"tile" if i%4 else "brick")
        asset.box((a+b)/2,y-depth,z-.54,w/8+.012,.071,.18,"tile" if i%4 else "brick")
    for j in (-1, 1):
        asset.beam((x+j*w*.42,y,z-.78),(x+j*w*.42,y-depth,z-.4),.065,"wood",6)


def plant(asset, x, y, z, rng):
    asset.beam((x,y,z),(x,y,z+.39),.17,"tile",10,.26)
    asset.beam((x,y,z+.37),(x,y,z+.46),.29,"tile",10)
    asset.beam((x,y,z+.458),(x,y,z+.471),.241,"earth",10)
    for i in range(12):
        angle = rng.random()*math.tau
        radius = rng.uniform(.14,.37)
        px, py = x+math.cos(angle)*radius, y+math.sin(angle)*radius
        asset.beam((x,y,z+.44),(px,py,z+rng.uniform(.68,1.04)),.075,"foliage",5,.016)


def rustication(asset, x, y, h, material):
    for i, z in enumerate(np.arange(.48,h-.17,.42)):
        asset.box(x+(.045 if i%2 else -.045),y,float(z),.38 if i%2 else .6,.22,.21,material)


SPECS = [
    dict(id="daru_narrow_house", name="Úzký měšťanský dům", width=5.6, depth=6.6, height=10.2, floors=4, xy=(-7,0), wall="cream", base="ashlar", wood="bluewood", style="house"),
    dict(id="daru_shop_house", name="Obchodní dům s markýzou", width=8.0, depth=7.0, height=11.15, floors=4, xy=(.9,0), wall="ochre", base="sandstone", wood="bluewood", style="shop"),
    dict(id="daru_courtyard_house", name="Městský dům s průjezdným dvorem", width=11.6, depth=9.2, height=13.55, floors=5, xy=(11.65,0), wall="rose", base="ashlar", wood="wood", style="court"),
    dict(id="daru_corner_house", name="Vysoký nárožní dům", width=6.4, depth=7.0, height=13.05, floors=6, xy=(21.35,0), wall="sage", base="basalt", wood="bluewood", style="corner"),
    dict(id="daru_workshop", name="Dílna se střešní terasou", width=6.8, depth=5.4, height=9.7, floors=4, xy=(-7.4,8.6), wall="brick", base="basalt", wood="wood", style="workshop"),
    dict(id="daru_inn", name="Zájezdní hostinec", width=8.9, depth=8.2, height=11.5, floors=4, xy=(.9,9.4), wall="cream", base="sandstone", wood="wood", style="inn"),
    dict(id="daru_row_house", name="Patrový činžovní dům", width=7.9, depth=6.3, height=13.32, floors=5, xy=(11.65,10.4), wall="ochre", base="ashlar", wood="bluewood", style="row"),
]

def shell(asset, ident, x, y, w, d, z, h, spec, base_height=2.55):
    base_height = min(base_height, h-.16)
    asset.box(x,y,z,w,d,base_height,spec["base"],ident+"_base")
    asset.box(x,y,z+base_height,w,d,h-base_height-.13,spec["wall"],ident+"_body")
    asset.box(x,y,z,w+.14,d+.14,.3,"basalt")
    asset.box(x,y,z+base_height-.12,w+.19,d+.19,.16,"trim")
    asset.box(x,y,z+h-.33,w+.22,d+.22,.15,"trim")
    asset.box(x,y,z+h-.19,w+.31,d+.31,.13,"ashlar")


def balcony(asset, x, y, z, w):
    asset.box(x,y-.47,z-.2,w,.92,.19,"trim","balcony")
    asset.box(x,y-.88,z+.68,w,.07,.07,"iron")
    for pos in np.linspace(x-w/2+.065,x+w/2-.065,9):
        asset.box(float(pos),y-.88,z,.04,.05,.74,"iron")
    for j in (-1,1):
        asset.beam((x+j*w*.34,y,z-.72),(x+j*w*.34,y-.72,z-.21),.074,"trim",6)


def climb_face(asset, ident, x, y, bottom, top, finish_x, finish_y, **metadata):
    for i, z in enumerate(np.arange(bottom+.3,top-.05,.38)):
        shift = (-.19,.17,-.03,.22)[i%4]
        asset.box(x+shift,y-.088,float(z),.23,.27,.12,"trim")
    asset.route(ident,"wall_climb",[[x,y-.45,bottom],[x,y-.45,top],[finish_x,finish_y,top]],
                facing=[0,1,0], clearWidth=.62, **metadata)


def standard_building(asset, spec):
    w,d,h = (spec[k] for k in ("width","depth","height"))
    wood, style = spec["wood"], spec["style"]
    front = -d/2
    lane = -w/2+.83
    shell(asset,"main",0,0,w,d,0,h,spec)
    gaps = {"south": [(-.68,.68)], "north": [(-.68,.68)],
            "west": [(-.67,.67)], "east": [(-.67,.67)]}
    rear_ladder = style in {"shop","inn","row","workshop"}
    gaps["north" if rear_ladder else "south"].append((lane-.44,lane+.44))
    terrace(asset,"roof",0,0,w,d,h,gaps,spec["base"])
    start = len(asset.vertices)
    ladder(asset,lane,front-.36,h)
    if rear_ladder:
        asset.vertices[start:] = [(2*lane-x,-y,z) for x,y,z in asset.vertices[start:]]
        route = asset.traversal["ladder"]
        route["points"] = [[2*lane-x,-y,z] for x,y,z in route["points"]]
        route["facing"] = [0,-1,0]
    door = .34 if style in {"house","corner"} else .45
    doorway(asset,door,front,1.50 if style in {"workshop","inn"} else 1.18,
            sign=style in {"shop","inn","workshop"},wood=wood)
    lamp(asset,min(w/2-.45,door+1.29),front,2.44)
    wide = style in {"shop","inn","row","workshop"}
    if wide:
        window(asset,w/2-1.42,front,.55,1.12,1.06,wood,False)
        if style in {"shop","inn","workshop"}:
            canopy(asset,w/2-1.36,front,2.36,2.23,.85 if style=="workshop" else 1.04)
    else:
        window(asset,w/2-.95,front,.88,.57,.97,wood,False)
    levels = spec["floors"] - (1 if style == "corner" else 0)
    for i in range(1,levels):
        z = 2.88+(i-1)*((h-3.15)/(levels-1))
        xs = np.linspace(lane+1.13,w/2-.86,3 if wide else 2)
        for x in xs:
            window(asset,float(x),front,z, .82 if wide else .67,1.10,wood)
        for x in (-w*.29,w*.27):
            # Rear opening faces outward. Rotate the front assembly about this opening.
            start = len(asset.vertices)
            window(asset,x,d/2,z,.63,.94,wood,i%2==1)
            asset.vertices[start:] = [(2*x-a,d-b,c) for a,b,c in asset.vertices[start:]]
        for x in (-w/2,w/2):
            start = len(asset.vertices)
            window(asset,0,0,z,.66,1.0,wood)
            s = 1 if x > 0 else -1
            asset.vertices[start:] = [(x-s*b,s*a+d*.21,c) for a,b,c in asset.vertices[start:]]
    rustication(asset,w/2-.23,front,h,spec["base"])
    for x in (-w/2+.28,w/2-.28):
        asset.box(x,front-.022,h-.84,.23,.26,.45,"trim")
    ledge_height = 2.75
    ledge_center, ledge_width = .48,w-2.37
    if style in {"house","shop","row"}:
        asset.box(ledge_center,front-.25,ledge_height-.14,ledge_width,.54,.14,"trim","ledge")
        asset.surface("front_ledge",ledge_center,front-.25,ledge_height,ledge_width,.54)
        asset.route("front_ledge","ledge",[[ledge_center-ledge_width/2+.26,front-.46,ledge_height],
                    [ledge_center+ledge_width/2-.26,front-.46,ledge_height]],
                    facing=[0,1,0], clearWidth=.43)
        climb_face(asset,"facade_climb",ledge_center+ledge_width/2-.43,front,0,ledge_height,
                   ledge_center+ledge_width/2-.43,front-.39)
    if style in {"inn","row"}:
        bx = .36
        balcony(asset,bx,front,5.08,2.14)
        window(asset,bx,front,5.08,1.12,1.34,wood,False)
    if style == "workshop":
        cap(asset,w/2-1,-d/2+.92,h,1.02,"copper")
        asset.box(w/2-1,-d/2+.92,h+1.13,.37,.38,.82,"iron")
    else:
        cap(asset,w/2-.86,d/2-.97,h,.68,"copper" if style in {"corner","inn"} else "trim")
    if style in {"inn","workshop"}:
        sx,sy = w*.23,d*.19
        canopy(asset,sx,sy,h+2.18,2.16,1.34)
        for dx in (-.91,.91):
            asset.beam((sx+dx,sy,h),(sx+dx,sy,h+2.18),.068,"wood",6)
            asset.beam((sx+dx,sy-1.28,h),(sx+dx,sy-1.28,h+1.80),.068,"wood",6)
    if style in {"house","inn","row"}:
        plant(asset,-w/2+.62,d/2-.72,h,random.Random(style))
    if style == "corner":
        tower_x,tower_y = 1.16,.22
        tw,td,extra = 2.9,3.8,2.45
        shell(asset,"attic",tower_x,tower_y,tw,td,h,extra,spec,.56)
        tower_front = tower_y-td/2
        terrace(asset,"attic_roof",tower_x,tower_y,tw,td,h+extra,
                {"south":[(tower_x-.47,tower_x+.47)]},"basalt")
        climb_face(asset,"attic_climb",tower_x,tower_front,h,h+extra,tower_x,tower_front+.56,
                   connects=["roof","attic_roof"])
        cap(asset,tower_x+.75,tower_y+1,h+extra,.57,"copper")


def courtyard(asset, spec):
    w,d,h = (spec[k] for k in ("width","depth","height"))
    left,right = h-2.12,h-1.35
    front = -d/2
    arms = [("west", -4.43, left), ("east", 4.43, right)]
    for name,x,top in arms:
        shell(asset,name,x,-1.15,2.74,6.9,0,top,spec)
        outer, inner = ("west","east") if name == "west" else ("east","west")
        terrace(asset,name,x,-1.15,2.74,6.9,top,
                {outer:[(-.67,.67)],inner:[(-3.92,-2.62),(-1.35,-.43)] if name=="east" else [(-3.92,-2.62)],
                 "north": "open","south":[(x-.46,x+.46)] if name=="west" else []},spec["base"])
        if name == "west":
            ladder(asset,x,front-.36,top)
        else:
            start = len(asset.vertices)
            ladder(asset,0,-.36,top)
            asset.vertices[start:] = [(3.06+y,-.89-x,z) for x,y,z in asset.vertices[start:]]
            route = asset.traversal["ladder"]
            route["points"] = [[3.06+y,-.89-x,z] for x,y,z in route["points"]]
            route["facing"] = [1,0,0]
        for z in (2.92,5.30,7.58):
            window(asset,x+(.73 if x<0 else -.73),front,z,.58,.94,spec["wood"],False)
        rustication(asset,x+(-1.12 if x<0 else 1.12),front,top,"ashlar")
        asset.traversal[name+"_ladder"] = asset.traversal.pop("ladder")
    for x in (-2.32,2.32):
        shell(asset,"gate_"+str(x),x,-3.3,1.48,2.60,0,left,spec)
        for z in (3.62,6.12,8.59):
            window(asset,x,front,z,.62,1.04,"wood",False)
    shell(asset,"gate_bridge",0,-3.3,3.16,2.60,3.49,left-3.49,spec,.35)
    terrace(asset,"gate_roof",0,-3.3,6.12,2.6,left,
            {"east":"open","west":"open"},"ashlar")
    asset.route("gate_roof_walk","walk",[[-3.4,-3.3,left],[-2.8,-3.3,left]],
                connects=["west","gate_roof"],clearWidth=1.28)
    asset.route("gate_roof_mantle","mantle",[[2.76,-3.3,left],[3.32,-3.3,right]],
                connects=["gate_roof","east"],facing=[1,0,0],clearWidth=1.28)
    # Solid masonry above the arch follows the same curve as the dressed trim.
    for i in range(14):
        a,b = (math.pi*j/14 for j in (i,i+1))
        xa,xb = 1.58*math.cos(a),1.58*math.cos(b)
        za,zb = 1.91+1.58*math.sin(a),1.91+1.58*math.sin(b)
        for face_y in (front,-2.0):
            profile = [(xa,za),(xb,zb),(xb,3.51),(xa,3.51)]
            asset.prism([(xx,face_y-.035,zz) for xx,zz in profile],
                        [(xx,face_y+.18,zz) for xx,zz in profile],"ashlar")
    for yy in (front,-2.02):
        arch(asset,0,yy-.04,1.91,1.54,1.76,.22)
    lamp(asset,2.42,front,2.48)
    lamp(asset,-2.42,front,2.48)
    shell(asset,"rear",0,3.45,w,2.3,0,h,spec)
    terrace(asset,"high_roof",0,3.45,w,2.3,h,
            {"north":[(-.68,.68)],"south":[(-4.9,-3.96),(3.96,4.90)]},"ashlar")
    for x in (-4.43,4.43):
        bottom = left if x<0 else right
        climb_face(asset,"rear_climb_"+str(x),x,2.3,bottom,h,x,2.93,
                   connects=["west" if x<0 else "east","high_roof"])
    doorway(asset,0,2.3,1.45,wood="wood")
    for x in (-2.65,-1.2,1.2,2.65):
        for z in (3.07,5.54,8.04,10.48):
            window(asset,x,2.3,z,.72,1.04,"wood")
    for x in (-3.82,-1.72,1.72,3.82):
        for z in (3.14,5.6,8.08,10.54):
            start = len(asset.vertices)
            window(asset,x,d/2,z,.7,.98,"wood")
            asset.vertices[start:] = [(2*x-a,d-b,c) for a,b,c in asset.vertices[start:]]
    cap(asset,w/2-.92,3.8,h,.74,"copper")
    plant(asset,-2.51,.85,0,random.Random(1))
    plant(asset,2.51,.85,0,random.Random(2))
    plant(asset,2.36,3.57,h,random.Random(3))
    asset.surface("courtyard",0,.15,0,5.98,4.25)
    asset.route("gate_passage","walk",[[0,-5,0],[0,-1.5,0],[0,1.65,0]],clearWidth=2.75,clearHeight=3.12)


def export(asset, *, write_glb=True, model_dir=MODELS):
    obj = asset.finish()
    obj["asset_id"] = asset.ident
    obj["source_status"] = "NÁVRH"
    obj["revision"] = "1.0"
    if not write_glb:
        return obj
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    obj.location = (0,0,0)
    bpy.ops.export_scene.gltf(filepath=str(model_dir/(asset.ident+".glb")), use_selection=True,
                              export_format="GLB",export_extras=True,
                              export_image_format="JPEG",export_image_quality=83)
    obj.location = asset.origin
    return obj



if __name__ == "__main__":
    buildings = {}
    for spec in SPECS:
        asset = Asset(spec["id"], (*spec["xy"],0))
        if spec["style"] == "court":
            courtyard(asset,spec)
        else:
            standard_building(asset,spec)
        export(asset)
        buildings[asset.ident] = asset


    def rope(ident, a, b):
        # The origin sits at the center of the span and at the lower roof height.
        ox,oy,oz = (a[0]+b[0])/2,a[1],min(a[2],b[2])
        asset = Asset(ident,(ox,oy,oz))
        anchors = [[x-ox,y-oy,z-oz] for x,y,z in (a,b)]
        for x,y,z in anchors:
            asset.box(x,y+.22,z,.23,.26,.12,"iron")
            asset.beam((x,y+.22,z+.1),(x,y+.22,z+1.94),.085,"wood",8)
            asset.beam((x,y+.22,z+1.88),(x,y,z+1.88),.035,"iron",8)
            asset.beam((x,y+.74,z+.025),(x,y+.22,z+1),.065,"wood",6)
        points = []
        for i in range(19):
            t = i/18
            x,y,z = [p+(q-p)*t for p,q in zip(*anchors)]
            points.append([x,y,z+1.88-.32*4*t*(1-t)])
        for p,q in zip(points,points[1:]):
            asset.beam(p,q,.038,"hemp",8)
        asset.route("rope","hand_over_hand",points, entry=anchors, handHeight=1.88)
        export(asset)
        return asset


    ropes = [
        rope("daru_rope_house_shop",(-4.84,0,10.2),(-2.39,0,11.15)),
        rope("daru_rope_court_corner",(16.81,0,12.2),(18.79,0,13.05)),
    ]

    ASSET_INFO = {
        item["id"]: {"asset_id":item["id"], "name":item["name"], "layer":"buildings_proposed",
                     "position_status":"unassigned_book_parcel", "shape_status":"proposed",
                     "height_status":"proposed", "period":"open", "revision":"1.0",
                     "source_ids":["GotM-PDF-p179","DESIGN.md","MODEL_BRIEF.md"],
                     "decision_ids":["GAME-003","GAME-010","GAME-011"],
                     "floors":item["floors"], "width":item["width"],"depth":item["depth"],
                     "height":15.5 if item["style"]=="corner" else item["height"]}
        for item in SPECS
    }
    for asset in ropes:
        ASSET_INFO[asset.ident] = {"asset_id":asset.ident,"layer":"gameplay",
                                 "position_status":"proposed", "shape_status":"proposed",
                                 "height_status":"proposed","period":"open","revision":"1.0",
                                 "source_ids":["MODEL_BRIEF.md"],"decision_ids":["GAME-010","GAME-011"]}

    connections = [
        dict(action="hand_over_hand", origin="daru_narrow_house/roof", target="daru_shop_house/roof",
             asset=ropes[0].ident, route="rope"),
        dict(action="jump", origin="daru_shop_house/roof", target="daru_courtyard_house/west",
             points=[[4.64,0,11.15],[6.12,0,11.43]]),
        dict(action="hand_over_hand", origin="daru_courtyard_house/east", target="daru_corner_house/roof",
             asset=ropes[1].ident, route="rope"),
        dict(action="jump", origin="daru_narrow_house/roof", target="daru_workshop/roof",
             points=[[-7.27,3.04,10.2],[-7.27,6.18,9.7]]),
        dict(action="jump", origin="daru_shop_house/roof", target="daru_inn/roof",
             points=[[.9,3.24,11.15],[.9,5.57,11.5]]),
        dict(action="jump", origin="daru_courtyard_house/high_roof", target="daru_row_house/roof",
             points=[[11.65,4.35,13.55],[11.65,7.53,13.32]]),
    ]

    manifest = {
        "schema": 1, "status": "NÁVRH", "unit": "prototype_metre", "up": "+Z",
        "sampleController": {"radius": .26, "height": 1.75, "jumpSpan": 3.25,
                             "jumpRise": .55, "jumpDrop": .62, "mantleRise": .8},
        "gltfPositionFromAuthoring": ["x","z","-y"], "origin": "ground_center",
        "assets": {
            asset.ident: dict(ASSET_INFO[asset.ident], mesh="models/"+asset.ident+".glb",
                             triangles=asset.triangles, colliders=asset.colliders,
                             walkable=asset.surfaces, traversal=asset.traversal)
            for asset in [*buildings.values(),*ropes]
        },
        "sampleBlock": {
            "placements": {asset.ident: list(asset.origin) for asset in [*buildings.values(),*ropes]},
            "connections": connections
        }
    }
    (OUT/"traversal.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")


    def assemble_site():
        site = Asset("presentation_paving")
        rng = random.Random(12)
        site.box(7.5,4.7,-.44,42,23,.32,"basalt")
        for row in range(32):
            y = -6.42 + row*.696
            for col in range(54):
                x = -13.1 + col*.77 + (.383 if row%2 else 0)
                material = rng.choices(["slab","ashlar","basalt","sandstone"],[.56,.25,.15,.04])[0]
                site.box(x,y,-.132,.749,.678,.1+rng.uniform(-.015,.009),material)
        for x,y in ((-10,-5.7),(-1.3,-5.7),(7.7,-5.7),(18.6,-5.7),(-10,4.65)):
            site.beam((x,y,-.02),(x,y,2.52),.068,"iron",8)
            site.beam((x,y,-.02),(x,y,.39),.156,"basalt",8)
            lamp(site,x,y,2.54)
            data = bpy.data.lights.new("gas_lantern","POINT")
            data.color = (.13,.92,.79)
            data.energy = 32
            data.shadow_soft_size = .32
            obj = bpy.data.objects.new("gas_lantern",data)
            scene.collection.objects.link(obj)
            obj.location = (x,y-.45,2.45)
        export(site,write_glb=False)


    def area(name, location, look, power, color, size):
        data = bpy.data.lights.new(name,"AREA")
        data.energy = power
        data.color = color
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(name,data)
        scene.collection.objects.link(obj)
        obj.location = location
        obj.rotation_euler = (Vector(look)-obj.location).to_track_quat("-Z","Y").to_euler()


    assemble_site()
    world = bpy.data.worlds.new("Darujhistan_Clear_Sky")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (.20,.26,.36,1)
    world.node_tree.nodes["Background"].inputs[1].default_value = .37
    sun_data = bpy.data.lights.new("Low sun","SUN")
    sun_data.energy = 1.65
    sun_data.angle = .14
    sun_data.color = (1,.86,.70)
    sun = bpy.data.objects.new("Low sun",sun_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (Vector((1,1,-1.7))).to_track_quat("-Z","Y").to_euler()
    area("Sky fill",(7,-1,22),(7,6,0),1650,(.58,.78,1),20)
    area("Gas bounce",(-8,-8,4),(1,0,5),430,(.26,1,.83),7)
    camera = bpy.data.objects.new("Isometric overview",bpy.data.cameras.new("Isometric overview"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 44
    camera.location = (32,-49,36)
    camera.rotation_euler = (Vector((6.95,3.95,6.0))-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.render.engine = "CYCLES"
    scene.render.resolution_x = 1430
    scene.render.resolution_y = 960
    scene.render.resolution_percentage = 100
    scene.cycles.samples = 28
    scene.cycles.use_denoising = False
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 91
    scene.render.filepath = str(OUT/"rooftops-overview.jpg")
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"darujhistan-rooftops.blend"),compress=True)
    if ARGS.render:
        bpy.ops.render.render(write_still=True)
        camera.data.ortho_scale = 18.5
        camera.location = (-12,-15,21)
        camera.rotation_euler = (Vector((.4,-.55,8.0))-camera.location).to_track_quat("-Z","Y").to_euler()
        scene.render.resolution_x = 1260
        scene.render.resolution_y = 900
        scene.render.filepath = str(OUT/"rooftops-detail.jpg")
        bpy.ops.render.render(write_still=True)
