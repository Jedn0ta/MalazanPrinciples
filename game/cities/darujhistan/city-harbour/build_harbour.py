"""Integrate the waterfront kit into the recovered density proposal.

Blender 4.0+: blender -b --python-exit-code 1 --python build_harbour.py -- --render
All placement, dimensions and harbour routes are NAVRH game adaptation.
The source map coastline and the 3,206 existing house transforms are retained.
"""
import collections
import hashlib
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
CITY = ROOT.parent
sys.path.insert(0, str(CITY))
from clean_render_metadata import clean as clean_preview, clean_blend, compact_glb
sys.path.insert(0, str(CITY / 'city-density'))
import plan_density as plan

D = json.loads((CITY / 'city-density/density-layout.json').read_text(encoding='utf-8'))
W = json.loads((CITY / 'assets/waterfront/waterfront.json').read_text(encoding='utf-8'))
bpy.ops.wm.open_mainfile(filepath=str(CITY / 'city-density/darujhistan-density.blend'))
scene = bpy.context.scene
scene.name = 'Darujhistan | city and working harbour'
scene['harbour_status'] = 'NAVRH; proposed arrangement along existing map coast'
scene['harbour_scale'] = 'Design metres only; book map calibration remains unverified'

def collection(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

quays = collection('06 Stone lakefront and landings')
docks = collection('07 Timber piers and boats')
props = collection('08 Harbour fittings')
warehouses = collection('09 Shore-aligned warehouses - proposed infill')
collision = collection('COLLISION harbour only - separate export')
collision.hide_render = True

before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(CITY / 'assets/waterfront/waterfront_lod1.glb'))
library = {}
for ob in set(bpy.data.objects) - before:
    if ob.type == 'MESH':
        key = ob.get('asset_id', ob.name).removesuffix('_LOD1')
        library[key] = ob.data
    bpy.data.objects.remove(ob, do_unlink=True)
assert set(W['assets']) == set(library), (set(W['assets']) - set(library))

placements = []
surfaces = []
nodes = []
edges = []
skipped = []
counts = collections.Counter()
parcel_index = plan.Spatial()
for b in D['buildings']:
    parcel_index.add(b, plan.bounds(b['footprint']))

WATER = -.5
QUAY = WATER + 1.05 * 1.25
DEPTH = 2.88

def transform(p, origin, angle, scale=(1, 1, 1)):
    c, s = math.cos(angle), math.sin(angle)
    x, y = p[0] * scale[0], p[1] * scale[1]
    return [origin[0] + x*c - y*s, origin[1] + x*s + y*c, origin[2] + p[2]*scale[2]]

def instance(asset, position, angle=0, scale=(1, 1, 1), col=props, **extra):
    counts[asset] += 1
    ident = 'HAR-' + asset + '-' + str(counts[asset]).zfill(4)
    ob = bpy.data.objects.new(ident, library[asset])
    col.objects.link(ob)
    ob.location = position
    ob.rotation_euler = (0, 0, angle)
    ob.scale = scale
    ob['harbour_id'] = ident
    ob['asset_id'] = asset
    ob['proposal'] = True
    ob['source_library'] = '../assets/waterfront/waterfront_lod1.glb'
    placements.append(dict(id=ident, asset=asset, position=list(position), angle=angle,
                           scale=list(scale), **extra))
    return ob

def mesh(name, verts, faces, col, material=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    ob = bpy.data.objects.new(name, data)
    col.objects.link(ob)
    if material:
        data.materials.append(material)
    return ob

stone = bpy.data.materials.get('Worn paving')

def surface(ident, corners, top=QUAY, bottom=None, visible=False):
    bottom = top - .24 if bottom is None else bottom
    signed_area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(corners, corners[1:]+corners[:1]))
    if signed_area < 0:
        corners = list(reversed(corners))
    vertices = [(x, y, z) for z in (bottom, top) for x, y in corners]
    ob = mesh('COL_' + ident, vertices,
              [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], collision)
    ob['collision_id'] = ident
    ob['collision_role'] = 'static_solid'
    ob['proposal'] = True
    surfaces.append(dict(id=ident, footprint=corners, top=top, bottom=bottom))
    if visible:
        mesh(ident, [(x, y, top+.006) for x, y in corners], [(0, 1, 2, 3)], quays, stone)

def node(ident, point):
    nodes.append(dict(id=ident, position=list(point)))
    return ident

def edge(a, b, width, role):
    edges.append(dict(a=a, b=b, clearWidthProposal=width, role=role))

def clear(poly):
    return not any(plan.overlaps(poly, b['footprint']) for b in parcel_index.query(plan.bounds(poly)))

# The coast is ordered with the lake on its left and the city on its right.
# +Y in each kit module faces land; -Y faces the lake.
source_coast = D['coast']
coast = [source_coast[0]]
coast_sources = []
rng = random.Random(6120641)
# The observed anchors remain exact. Shorter subsegments add authored masonry
# irregularity within a 4-design-unit corridor, below two source-map pixels.
# This detail is a game proposal, not extra information claimed from the map.
for original, (a, b) in enumerate(zip(source_coast, source_coast[1:])):
    length = math.dist(a, b)
    tangent = [(b[i]-a[i])/length for i in (0, 1)]
    land = [tangent[1], -tangent[0]]
    count = max(1, math.ceil(length/24)) if 10 <= original < 35 else 1
    offsets = [0] + [rng.uniform(-3.8, 3.8) for _ in range(count-1)] + [0]
    for j in range(1, count+1):
        coast.append([a[i]+(b[i]-a[i])*j/count+land[i]*offsets[j] for i in (0, 1)])
        coast_sources.append(original)

# Rebuild only the coastal terrain surface to match the refined waterline.
# The original source trace and all building transforms remain untouched.
ground = bpy.data.objects['Proposed four-tier terrain']
page_coast = [[-30, 360], *[plan.page_position(p) for p in coast], [1590, 400]]
columns = []
for a, b in zip(page_coast, page_coast[1:]):
    n = max(1, math.ceil(math.dist(a, b)/7))
    columns.extend([[a[k]+(b[k]-a[k])*i/n for k in (0, 1)] for i in range(n)])
columns.append(page_coast[-1])
verts, faces = [], []
rows = 105
for p in columns:
    for j in range(rows):
        q = [p[0], p[1]+(1285-p[1])*j/(rows-1)]
        x, y = plan.position(q)
        verts.append((x, y, plan.terrain_height((x, y))-.12))
for i in range(len(columns)-1):
    for j in range(rows-1):
        k = i*rows+j
        faces.extend([(k, k+rows, k+rows+1), (k, k+rows+1, k+1)])
ground_mesh = bpy.data.meshes.new('Terrain with map-anchored shoreline detail')
ground_mesh.from_pydata(verts, [], faces)
ground_mesh.update()
for mat in ground.data.materials:
    ground_mesh.materials.append(mat)
ground.data = ground_mesh
for f in ground.data.polygons:
    f.use_smooth = True

sections = {}
for section, original in enumerate(coast_sources):
    if not 10 <= original < 35:
        continue
    a, b = coast[section:section+2]
    length = math.dist(a, b)
    t = [(b[i]-a[i])/length for i in (0, 1)]
    land = [t[1], -t[0]]
    angle = math.atan2(-t[1], -t[0])
    poly = [a, b, [b[i]+land[i]*DEPTH for i in (0, 1)], [a[i]+land[i]*DEPTH for i in (0, 1)]]
    # Reject any sub-map detail that enters an existing parcel.
    assert clear(poly), ('quay intersects a house', section)
    parts = math.ceil(length/4.8)
    previous = None
    ids = []
    for j in range(parts):
        center = [a[i]+t[i]*length*(j+.5)/parts for i in (0, 1)] + [QUAY]
        instance('quay_straight', center, angle, (length/parts/2.4, 2.4, 1.25), quays, section=section)
    surface('quay-' + str(section), poly, bottom=-1.3125)
    # Subdivided centreline permits exact junctions to piers and shore stairs.
    for j in range(parts+1):
        p = [a[i]+t[i]*length*j/parts+land[i]*DEPTH/2 for i in (0, 1)] + [QUAY]
        ident = node(f'quay-{section}-{j}', p)
        ids.append(ident)
        if previous:
            edge(previous, ident, 1.7, 'quay')
        previous = ident
    sections[section] = dict(start=a, end=b, tangent=t, land=land, angle=angle, length=length,
                             nodes=ids, parts=parts, originalSection=original)
    # Mooring fittings stay on the water edge, outside the centre walking lane.
    if section % 3 == 1:
        distance_along = length*rng.uniform(.25, .75)
        p = [a[i]+t[i]*distance_along+land[i]*.32 for i in (0, 1)] + [QUAY]
        instance('waterfront_bollard', p, angle, (.8, .8, .8))
    # Fill inside corners in the quay walking strip, including its collision.
    if section-1 in sections:
        prior = sections[section-1]
        old = [a[i]+prior['land'][i]*DEPTH for i in (0, 1)]
        new = [a[i]+land[i]*DEPTH for i in (0, 1)]
        mid = [(old[i]+new[i])/2 for i in (0, 1)]
        surface('quay-joint-' + str(section), [a, old, mid, new], bottom=-1.3125, visible=True)
        edge(prior['nodes'][-1], ids[0], 1.7, 'quay-joint')

dock_records = []
for dock_id, original in enumerate((11, 13, 16, 18, 20, 23, 26, 28, 30, 33), 1):
    choices = [k for k, s in sections.items() if s['originalSection'] == original]
    section = choices[(dock_id*7) % len(choices)]
    s = sections[section]
    t, land, angle = s['tangent'], s['land'], s['angle']
    middle = s['parts']//2
    root = [s['start'][i]+t[i]*s['length']*middle/s['parts'] for i in (0, 1)]
    parts = [3, 6, 4, 8, 5, 4, 7, 3, 6, 5][dock_id-1]
    angle += math.radians([-16, 8, -11, 19, -7, 14, -20, 5, 12, -14][dock_id-1])
    t = [-math.cos(angle), -math.sin(angle)]
    land = [-math.sin(angle), math.cos(angle)]
    step = 3.6 * 1.6
    previous = s['nodes'][middle]
    rootnode = node(f'dock-{dock_id}-0', root + [QUAY])
    edge(previous, rootnode, 2.4, 'shore-connection')
    previous = rootnode
    dock_nodes = [rootnode]
    for j in range(parts):
        origin = [root[i]-land[i]*j*step for i in (0, 1)] + [QUAY+.115*1.25]
        ob = instance('pier_straight', origin, angle, (1.6, 1.6, 1.25), docks, dock=dock_id, segment=j)
        poly = [transform(p, origin, angle, (1.6, 1.6, 1.25))[:2]
                for p in [(-1.2, 0, 0), (1.2, 0, 0), (1.2, -3.6, 0), (-1.2, -3.6, 0)]]
        # Deck-only collider leaves the space between neighbouring piers open.
        surface('dock-' + str(dock_id) + '-' + str(j), poly)
        end = [root[i]-land[i]*(j+1)*step for i in (0, 1)] + [QUAY]
        ident = node(f'dock-{dock_id}-{j+1}', end)
        dock_nodes.append(ident)
        edge(previous, ident, 3.2, 'pier')
        previous = ident
        if j in (1, parts-1):
            for side in (-1, 1):
                p = [root[i]-land[i]*(j+.5)*step+t[i]*side*3.1 for i in (0, 1)]
                instance('rowboat_open', p + [WATER+.38*1.25], angle, (1.25, 1.25, 1.25), docks, dock=dock_id)
            rope = [root[i]-land[i]*(j+.2)*step+t[i]*1.3 for i in (0, 1)] + [QUAY]
            instance('waterfront_rope', rope, angle, (.7, .7, .7))
    dock_records.append(dict(id=dock_id, section=section, nodes=dock_nodes, modules=parts, deckHeight=QUAY))

# A few landings descend from the quay; they are visual only until engine stair setup.
for original in (12, 17, 22, 27, 32, 34):
    choices = [k for k, s in sections.items() if s['originalSection'] == original]
    section = choices[len(choices)//2]
    s = sections[section]
    p = [(s['start'][i]+s['end'][i])*.5 for i in (0, 1)] + [QUAY]
    instance('quay_stairs', p, s['angle'], (1.25, 1.25, 1.25), quays, section=section,
             collision='not included in walkable deck proxies; requires stepped engine collision')

# Infill follows the local shore tangent rather than the city prototype's grid.
# Existing routes, parcels and landmark reservations are hard exclusions.
infill = []
house_meshes = {o.data.name: o.data for o in scene.objects if o.get('building_id')}
for section, s in sections.items():
    if rng.random() < .28:
        continue
    width, depth = rng.uniform(12, 24), rng.uniform(9, 17)
    distance_inland = depth/2 + rng.uniform(7, 13)
    centre = [(s['start'][i]+s['end'][i])*.5+s['land'][i]*distance_inland for i in (0, 1)]
    angle = s['angle'] + rng.uniform(-.10, .10)
    poly = plan.rect(centre, width, depth, angle)
    if not all(plan.inside(p, plan.URBAN) for p in poly) or not clear(poly):
        continue
    if any(plan.inside(a, poly) or plan.inside(b, poly) or
           min(plan.segment_distance(a, b, u, v) for u, v in zip(poly, poly[1:]+poly[:1])) < w+1
           for a, b, w, name in plan.ROADS.query(plan.bounds(poly, 12))):
        continue
    if any(math.dist(centre, x['position'][:2]) < x['reservationRadiusMProposal']+math.hypot(width, depth)/2 for x in D['sites']):
        continue
    z = [plan.terrain_height(p) for p in poly]
    if max(z)-min(z) > 3:
        continue
    levels = rng.choice([2, 2, 3])
    candidates = [m for name, m in house_meshes.items() if name.startswith(f'house_{levels}_')]
    ob = bpy.data.objects.new('HAR-warehouse-' + str(len(infill)+1).zfill(3), rng.choice(candidates))
    warehouses.objects.link(ob)
    ob.location = (*centre, max(z)+.12)
    ob.rotation_euler.z = angle
    ob.scale = (width, depth, 1)
    ob['harbour_warehouse_id'] = ob.name
    ob['proposal'] = True
    ob['use'] = 'warehouse; no residential capacity assigned'
    row = dict(id=ob.name, position=list(ob.location), angle=angle, scale=list(ob.scale), footprint=poly,
               floors=levels, residentialCapacity=0)
    infill.append(row)
    parcel_index.add(row, plan.bounds(poly))

# Routes are scoped to this harbour and intentionally do not claim a city navmesh.
manifest = dict(schemaVersion=1, status='NAVRH', north='+Y', up='+Z',
    scale='proposed design metre; book-map scale unverified', waterLevel=WATER, quayTop=QUAY,
    sourceCoast='../city-density/density-layout.json#/coast', sourceCoastIndices=[10, 35],
    sourceLibrary='../assets/waterfront/waterfront_lod1.glb', originalBuildings=len(D['buildings']),
    counts=dict(counts), placements=placements, collisionSurfaces=surfaces, warehouses=infill,
    coastline=dict(observed=source_coast, refined=coast, originalSegmentForRefined=coast_sources,
                   maxAuthoredLateralOffset=3.8, originalAnchorsPreserved=True,
                   detailStatus='NAVRH masonry irregularity inside generalized map-trace corridor'),
    navigation=dict(status='connected harbour waypoint proposal; not engine navmesh', nodes=nodes, edges=edges),
    docks=dock_records, limits=[
      'Harbour layout and all new dimensions are game proposals, not reconstructed book facts.',
      'The city remains a massing model. Ordinary buildings, terrain and landmarks are not given engine colliders here.',
      'Harbour graph covers quay and intact timber decks only. It does not certify access to every city street.',
      'Landing stairs and small props need engine-specific collision. Boats have no animation or boarding behaviour.'
    ])
(ROOT/'harbour-placements.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

# Dedicated collider export, kept out of the visible scene export.
bpy.ops.object.select_all(action='DESELECT')
for ob in collision.objects:
    ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(ROOT/'harbour-collision.glb'), export_format='GLB', use_selection=True,
                         export_extras=True, export_materials='NONE', export_cameras=False, export_lights=False)
for ob in collision.objects:
    ob.select_set(False)
for ob in scene.objects:
    if ob.type == 'MESH' and ob.name not in collision.objects:
        ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(ROOT/'darujhistan-city-harbour.glb'), export_format='GLB', use_selection=True,
                         export_extras=True, export_cameras=False, export_lights=False, export_texcoords=False)
compact_glb(ROOT/'darujhistan-city-harbour.glb')
collision.hide_viewport = True

def camera(name, target, width, resolution):
    data = bpy.data.cameras.new(name)
    data.type = 'ORTHO'
    data.clip_end = 20000
    data.ortho_scale = width
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    ob.location = Vector(target) + Vector((-1, 1, .95)).normalized()*4000
    ob.rotation_euler = (Vector(target)-ob.location).to_track_quat('-Z', 'Y').to_euler()
    return ob, resolution

s = next(s for s in sections.values() if s['originalSection'] == 20)
target = [(s['start'][i]+s['end'][i])*.5 for i in (0, 1)] + [6]
detail = camera('Harbour close view', target, 205, (1800, 1250))
mid = camera('Lakefront district', (-480, -30, 15), 1000, (2000, 1400))
scene.camera = bpy.data.objects['City overview']
scene.render.resolution_x = 2400
scene.render.resolution_y = 1600
scene.cycles.samples = 32
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'darujhistan-city-harbour.blend'), compress=False)
clean_blend(ROOT/'darujhistan-city-harbour.blend')

if '--render' in sys.argv:
    for (cam, res), name in [((scene.camera, (2400,1600)), 'city-harbour-overview.jpg'),
                             (mid, 'lakefront-district.jpg'), (detail, 'harbour-detail.jpg')]:
        scene.camera = cam
        scene.render.resolution_x, scene.render.resolution_y = res
        scene.render.filepath = str(ROOT/name)
        bpy.ops.render.render(write_still=True)
        clean_preview(ROOT/name)
print('HARBOUR_BUILD_COMPLETE', json.dumps(dict(counts)), 'shore-aligned warehouses:', len(infill))
