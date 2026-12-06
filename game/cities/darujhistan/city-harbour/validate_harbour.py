"""Validate actual re-imported scene, deck colliders, map anchors and routes."""
import collections
import hashlib
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'city-density'))
import plan_density as p
D = json.loads((ROOT.parent/'city-density/density-layout.json').read_text(encoding='utf-8'))
H = json.loads((ROOT/'harbour-placements.json').read_text(encoding='utf-8'))

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'darujhistan-city-harbour.glb'))
bpy.context.view_layer.update()
houses = {ob['building_id']: ob for ob in bpy.data.objects if ob.get('building_id')}
assets = {ob['harbour_id']: ob for ob in bpy.data.objects if ob.get('harbour_id')}
warehouses = {ob['harbour_warehouse_id']: ob for ob in bpy.data.objects if ob.get('harbour_warehouse_id')}
assert len(houses) == len(D['buildings']) == 3206
assert len(assets) == len(H['placements'])
assert len(warehouses) == len(H['warehouses'])

def compare(ob, position, angle, scale):
    assert (ob.location-Vector(position)).length < .002, ob.name
    assert (ob.scale-Vector(scale)).length < .002, ob.name
    v = ob.matrix_world.to_quaternion() @ Vector((1, 0, 0))
    assert (v-Vector((math.cos(angle), math.sin(angle), 0))).length < .0001, ob.name

for b in D['buildings']:
    compare(houses[b['id']], b['position'], b['angle'], (b['width'], b['depth'], b['heightScale']))
for a in H['placements']:
    compare(assets[a['id']], a['position'], a['angle'], a['scale'])
for a in H['warehouses']:
    compare(warehouses[a['id']], a['position'], a['angle'], a['scale'])
assert not any(ob.get('collision_id') for ob in bpy.data.objects), 'colliders visible in city export'

# Each original coast observation must survive unchanged in the refined coast.
assert H['coastline']['observed'] == D['coast']
refined = H['coastline']['refined']
for anchor in D['coast']:
    assert any(math.dist(anchor, q) < 1e-6 for q in refined), anchor
deviation = 0
for i, original in enumerate(H['coastline']['originalSegmentForRefined']):
    a, b = D['coast'][original:original+2]
    deviation = max(deviation, p.distance(refined[i], a, b), p.distance(refined[i+1], a, b))
assert deviation <= 3.80001, deviation

parcels = p.Spatial()
for b in D['buildings']:
    parcels.add(b, p.bounds(b['footprint']))
for a in H['warehouses']:
    poly = a['footprint']
    assert all(p.inside(q, p.URBAN) for q in poly), a['id']
    assert not any(p.overlaps(poly, b['footprint']) for b in parcels.query(p.bounds(poly))), a['id']
    for u, v, width, name in p.ROADS.query(p.bounds(poly, 12)):
        assert not p.inside(u, poly) and not p.inside(v, poly), (a['id'], name)
        assert min(p.segment_distance(u, v, q, r) for q, r in zip(poly, poly[1:]+poly[:1])) >= width+1-1e-5, (a['id'], name)
    parcels.add(a, p.bounds(poly))
for s in H['collisionSurfaces']:
    assert not any(p.overlaps(s['footprint'], b['footprint']) for b in parcels.query(p.bounds(s['footprint']))), s['id']

# Geometric normals, extents and actual mesh sharing, not just manifest values.
meshes = {ob.data for ob in assets.values()}
for data in meshes:
    assert all(math.isfinite(x) for v in data.vertices for x in v.co)
    assert all(abs(v.normal.length-1) < .001 for v in data.vertices)
assert len(meshes) == len(H['counts'])

before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'harbour-collision.glb'))
colliders = list(set(bpy.data.objects)-before)
assert len(colliders) == len(H['collisionSurfaces'])
assert all(ob.get('collision_id') for ob in colliders)
verts, faces = [], []
for ob in colliders:
    at = len(verts)
    verts.extend([ob.matrix_world @ v.co for v in ob.data.vertices])
    faces.extend([tuple(at+i for i in f.vertices) for f in ob.data.polygons])
bvh = BVHTree.FromPolygons(verts, faces)
nodes = {n['id']: Vector(n['position']) for n in H['navigation']['nodes']}
graph = collections.defaultdict(set)
samples = 0
unsupported = []
for e in H['navigation']['edges']:
    a, b = nodes[e['a']], nodes[e['b']]
    graph[e['a']].add(e['b'])
    graph[e['b']].add(e['a'])
    steps = max(1, math.ceil((b-a).length/.8))
    # Test the route centreline against the actual exported collider mesh.
    # Width remains a design allowance, not a swept capsule certification.
    for j in range(steps+1):
        q = a.lerp(b, j/steps)
        hit, normal, face, distance = bvh.ray_cast(q+Vector((0, 0, 1)), Vector((0, 0, -1)), 2)
        samples += 1
        # Float32 export rounds independent seam vertices differently. Resolve
        # edge hits within one millimetre, never hide larger geometric gaps.
        if hit is None:
            for dx, dy in ((.001, 0), (-.001, 0), (0, .001), (0, -.001)):
                candidate = bvh.ray_cast(q+Vector((dx, dy, 1)), Vector((0, 0, -1)), 2)[0]
                if candidate is not None and abs(candidate.z-q.z) < .002:
                    hit = candidate
                    break
        if hit is None or abs(hit.z-q.z) > .002:
            unsupported.append((e['a'], e['b'], j, list(q)))
assert not unsupported, unsupported[:10]
visited = set()
todo = [next(iter(nodes))]
while todo:
    key = todo.pop()
    if key in visited:
        continue
    visited.add(key)
    todo.extend(graph[key]-visited)
assert visited == set(nodes), (len(visited), len(nodes))
angles = {round(math.degrees(a['angle']) % 180, 1) for a in H['placements'] if a['asset'] == 'quay_straight'}
lengths = [x['modules']*3.6*1.6 for x in H['docks']]
report = dict(status='PASS', originalBuildingTransformsVerified=len(houses),
    shoreAlignedWarehousesVerified=len(warehouses), harbourInstancesVerified=len(assets),
    sharedHarbourMeshes=len(meshes), colliderObjects=len(colliders),
    quayDirectionsDegrees=len(angles), dockLengthRangeProposal=[min(lengths), max(lengths)],
    originalCoastAnchorsPreserved=len(D['coast']), maxCoastDeviationProposal=round(deviation, 4),
    connectedRouteNodes=len(nodes), connectedRouteEdges=len(H['navigation']['edges']),
    supportedCentrelineSamples=samples, completeCityNavmesh=False,
    float32SeamToleranceProposal=.001,
    limitations=['Harbour centreline and collider continuity verified; engine capsule movement and full city navigation are not certified.',
                 'Collider export covers quays and timber decks, not the city, stairs, boats or props.'],
    files={f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in
           [ROOT/'darujhistan-city-harbour.glb', ROOT/'harbour-collision.glb', ROOT/'harbour-placements.json']})
(ROOT/'validation-report.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
