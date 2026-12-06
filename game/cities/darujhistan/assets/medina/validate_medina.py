"""Round-trip every GLB and check assembly references and declared walk/ladder corridors.
Run with blender -b --python validate_medina.py. No third-party test dependency.
"""
import json
import math
from pathlib import Path
import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent
data = json.loads((OUT/'medina-catalog.json').read_text(encoding='utf-8'))
external = json.loads((OUT/data['externalCatalog']).read_text(encoding='utf-8'))['assets']
parts = {**external, **data['modules']}
assert len(data['houses']) == 6 and len(data['modules']) == 5


def transform(p, origin, q):
    x,y,z = p
    c,s = math.cos(q*math.pi/2),math.sin(q*math.pi/2)
    return [origin[0]+x*c-y*s,origin[1]+x*s+y*c,origin[2]+z]


def box_transform(b, origin, q):
    corners = [transform((x,y,z),origin,q) for x in (b['min'][0],b['max'][0])
               for y in (b['min'][1],b['max'][1]) for z in (b['min'][2],b['max'][2])]
    return dict(min=[min(p[i] for p in corners) for i in range(3)],
                max=[max(p[i] for p in corners) for i in range(3)])


def component_boxes(recipe):
    boxes = []
    for item in recipe:
        if item['asset'] not in parts:
            continue
        for key,bounds in parts[item['asset']].get('colliders',{}).items():
            boxes.append((item['id']+'/'+key,box_transform(bounds,item['position'],item['quarterTurnsZ'])))
    return boxes


def check_corridor(route, boxes, radius=None):
    radius = radius or route['clearWidth']/2
    height = route.get('clearHeight',1.75)
    checks = 0
    for a,b in zip(route['points'],route['points'][1:]):
        count = max(2,math.ceil(math.dist(a,b)/.05))
        for step in range(count+1):
            t = step/count
            p = [a[i]+t*(b[i]-a[i]) for i in range(3)]
            for name,box in boxes:
                lo,hi = box['min'],box['max']
                if hi[2] <= p[2]+.025 or lo[2] >= p[2]+height-.01:
                    continue
                dx = max(lo[0]-p[0],0,p[0]-hi[0])
                dy = max(lo[1]-p[1],0,p[1]-hi[1])
                assert dx*dx+dy*dy >= (radius-.01)**2, (name,p,box)
            checks += 1
    return checks


scene_boxes = []
for ident,house in data['houses'].items():
    ids = [p['id'] for p in house['recipe']]
    assert len(ids)==len(set(ids)), ident
    assert 4 <= house['floors'] <= 7
    assert abs(house['roofHeight']-house['floors']*2.8)<1e-6
    for item in house['recipe'][1:]:
        assert item['asset'] in parts,item
    boxes = list(house['colliders'].items())+component_boxes(house['recipe'])
    for name,b in boxes:
        assert all(math.isfinite(x) for x in b['min']+b['max']),name
        assert all(b['min'][i]<b['max'][i] for i in range(3)),name
    placement = data['example']['placements'][ident]
    scene_boxes.extend((ident+'/'+name,box_transform(b,placement['position'],placement['quarterTurnsZ'])) for name,b in boxes)
    for route in house['traversal'].values():
        if route['action']=='walk':
            check_corridor(route,boxes)
        if route['action']=='ladder':
            check_corridor(route,boxes,radius=.26)
            end = route['points'][-1]
            surface = house['walkable']['roof']
            x0,y0,x1,y1 = surface['bounds']
            assert x0+.26<=end[0]<=x1-.26 and y0+.26<=end[1]<=y1-.26
            assert abs(end[2]-surface['height'])<1e-5
scene_boxes.extend(component_boxes(data['example']['street']))
samples = check_corridor(data['example']['streetRoute'],scene_boxes)

results = []
for path in sorted((OUT/'models').glob('*.glb')):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    meshes = [o for o in bpy.context.scene.objects if o.type=='MESH']
    assert meshes,path.name
    points = []
    triangles = 0
    for obj in meshes:
        obj.data.calc_loop_triangles()
        triangles += len(obj.data.loop_triangles)
        assert obj.data.uv_layers,path.name
        for v in obj.data.vertices:
            point = obj.matrix_world @ v.co
            assert all(math.isfinite(c) for c in point),path.name
            points.append(point)
        for tri in obj.data.loop_triangles:
            a,b,c = (obj.data.vertices[i].co for i in tri.vertices)
            assert (b-a).cross(c-a).length>1e-10,(path.name,'degenerate triangle')
    lo = [min(v[i] for v in points) for i in range(3)]
    hi = [max(v[i] for v in points) for i in range(3)]
    if path.stem in data['houses']:
        house = data['houses'][path.stem]
        assert len(meshes) == len(house['recipe']), (path.name,len(meshes),len(house['recipe']))
        assert triangles == house['triangles'],(path.name,triangles,house['triangles'])
        assert hi[2]>=house['roofHeight'] and abs(lo[2])<.1
    results.append(dict(file=path.name,meshes=len(meshes),triangles=triangles,
                        bounds=dict(min=lo,max=hi)))
assert len(results)==17
report=dict(status='PASS',blender=bpy.app.version_string,glbCount=len(results),
            streetSamples=samples,checks=['GLB round-trip','finite vertices','nondegenerate triangles','UVs',
                'recipe mesh count','triangle totals','prototype scale','component references',
                'street corridor','arcade corridor','terrace ladder clearance and landing'],models=results,
            limits=['Static geometry checks; no game engine/controller playtest.',
                    'Collision data are simplified AABBs; arch clearance is conservative.'])
(OUT/'validation-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: 17 GLBs, 6 editable house recipes, 5 modules, street/arcade/terrace corridors.')
