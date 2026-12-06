"""Validate authored parcels and independently re-import both delivered GLBs.
Blender 4.0+: blender -b --python-exit-code 1 --python validate_city.py
"""
import collections, hashlib, json, math, sys
from pathlib import Path
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT));import plan_city as plan
p=plan.p;D=json.loads((ROOT/'city-layout.json').read_text(encoding='utf-8'))
P=json.loads((ROOT/'scene-placements.json').read_text(encoding='utf-8'))
report={'status':'PASS','errors':[]};errors=report['errors']
def check(ok,message):
    if not ok:errors.append(message)
def finite(items):return all(math.isfinite(x) for item in items for x in item)
check(D['coast']==plan.OLD['coast'],'Observed coastline changed')
check(D['mapFeatures']==plan.OLD['mapFeatures'],'Observed map geometry changed')
for s in D['sites']:
    old=next(x for x in plan.OLD['sites'] if x['id']==s['id'])
    check(s['position'][:2]==old['position'][:2],s['id']+' map position moved')
check(len(D['gates'])==24 and len(D['tradeRamps'])==5,'Wrong gate/ramp count')
index=p.Spatial();overlaps=[]
for b in D['buildings']+D['warehouses']+D.get('slums',[]):
    poly=b['footprint']
    check(finite(poly),b['id']+' has nonfinite coordinates')
    for other in index.query(p.bounds(poly)):
        if p.overlaps(poly,other['footprint']):overlaps.append([b['id'],other['id']])
    index.add(b,p.bounds(poly))
check(not overlaps,'Overlapping house/warehouse parcels: '+str(overlaps[:8]))
report['parcelsChecked']=len(index.items);report['parcelOverlaps']=len(overlaps)
angles={round(math.degrees(b['angle'])%180) for b in D['buildings']}
check(len(angles)>100,'Insufficient independent street orientations')
report['distinctRoundedHeadings']=len(angles)
frontages=collections.Counter();max_alignment_error=0
for b in D['buildings']:
    a,c=b['frontageSegment'];expected=math.atan2(c[1]-a[1],c[0]-a[0])
    error=math.degrees(math.asin(min(1,abs(math.sin(b['angle']-expected)))))
    max_alignment_error=max(max_alignment_error,error);frontages[b['frontageSource']]+=1
    check(error<.001,'Building does not follow its frontage '+b['id'])
    if b['frontageSource']=='map':
        road=next(r for r in D['roads'] if r['id']==b['frontageRoad'])
        check(road['source']=='map' and any(a==u and c==v for u,v in zip(road['points'],road['points'][1:])),
              'Invalid source frontage '+b['id'])
report.update(frontageSources=dict(frontages),maxFrontageAlignmentErrorDegrees=max_alignment_error,
              layoutRevision=D['layoutRevision'])

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'darujhistan-city.glb'))
obs={o.name:o for o in bpy.context.scene.objects}
actual={o.get('building_id'):o for o in obs.values() if o.get('building_id')}
check(len(actual)==len(D['buildings']),'Visual GLB building count mismatch')
for b in P['buildings']:
    ob=actual.get(b['id'])
    if ob is None:check(False,'Missing '+b['id']);continue
    check((ob.matrix_world.translation-Vector(b['position'])).length<.003,'Position mismatch '+b['id'])
    check(max(abs(ob.scale[i]-b['scale'][i]) for i in range(3))<.003,'Scale mismatch '+b['id'])
    basis=ob.matrix_world.to_3x3()
    check(abs(math.sin(math.atan2(basis[1][0],basis[0][0])-b['angle']))<.0001,'Rotation mismatch '+b['id'])
visualtri=0;meshcount=0;checked_meshes={}
for ob in obs.values():
    if ob.type!='MESH':continue
    meshcount+=1
    if ob.data.name not in checked_meshes:
        check(finite([v.co for v in ob.data.vertices]),'Nonfinite exported vertices '+ob.name)
        ob.data.calc_loop_triangles();checked_meshes[ob.data.name]=len(ob.data.loop_triangles)
    visualtri+=checked_meshes[ob.data.name]
    check(len(ob.data.vertices)>0,'Empty visual mesh '+ob.name)
check(not any(o.name.startswith('COL ') for o in obs.values()),'Collision meshes leaked into visual GLB')
check(sum(bool(o.get('gate_id')) for o in obs.values())==24,'Gate export mismatch')
for s in D['sites']:
    if s['id']=='borthen_park':continue
    check(s['id'] in obs,'Missing landmark '+s['id'])
check('MAP mole breakwater' in obs,'Missing mapped mole')
report.update(visualMeshObjects=meshcount,visualTrianglesInstanced=visualtri,visualBuildings=len(actual),gateAssemblies=24)
for b in D['buildings']+D['warehouses']:
    ob=obs.get(b['id'])
    check(ob is not None,'Missing authored building '+b['id'])
    if ob is None:continue
    check(ob.get('asset_id')==b['asset'],'Asset mismatch '+b['id'])
    check(ob.get('floors')==b['floors'],'Floor count mismatch '+b['id'])
    check(max(ob.scale)-min(ob.scale)<.0001,'Distorted facade scale '+b['id'])
    check((ROOT/b.get('assetSource','house-models/'+b['asset']+'.glb')).is_file(),'Missing close-up asset '+b['id'])
check(all(b['floors']==1 for b in D['warehouses']),'Harbour buildings must use single-storey variant')
check(sum(bool(o.get('slum_id')) for o in obs.values())==len(D.get('slums',[])),'Slum shack export mismatch')
report.update(harbourBuildings=len(D['warehouses']),slumShacks=len(D.get('slums',[])),
              ordinaryFloorHistogram=dict(collections.Counter(b['floors'] for b in D['buildings'])),uniformBuildingScale=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'darujhistan-collision.glb'))
deps=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update()
cols=[o for o in bpy.context.scene.objects if o.type=='MESH']
check(any(o.name.startswith('COL housing') for o in cols),'Missing house hull collisions')
check(any('harbour' in c.name.lower() or c.name.startswith('COL_quay') for c in cols),'Missing harbour collisions')
ground=next((o for o in cols if 'CITY terrain' in o.name),None)
check(ground is not None,'Missing ground collision')
# Terrain retains XY calibration; both raycasts must use world coordinates.
gb=BVHTree.FromPolygons([ground.matrix_world@v.co for v in ground.data.vertices],
                       [tuple(f.vertices) for f in ground.data.polygons])
roadobs=[o for o in cols if o.name.startswith('COL ROAD')]
verts=[];faces=[]
for o in roadobs:
    at=len(verts);verts.extend([o.matrix_world@v.co for v in o.data.vertices]);faces.extend([tuple(at+i for i in f.vertices) for f in o.data.polygons])
rb=BVHTree.FromPolygons(verts,faces)
samples=0;unsupported=[];shore_clipped=[];outside_cutout=[]
for road in D['roads']:
    for a,b in zip(road['points'],road['points'][1:]):
        n=max(1,math.ceil(math.dist(a,b)/12))
        for i in range(n):
            q=[a[k]+(b[k]-a[k])*(i+.5)/n for k in (0,1)]
            runtime=[v*D.get('worldXYScale',1) for v in q]
            gh=gb.ray_cast(Vector((*runtime,1000)),Vector((0,0,-1)),2000)[0]
            rh=rb.ray_cast(Vector((*runtime,1000)),Vector((0,0,-1)),2000)[0]
            samples+=1
            if rh is None and gh is None:
                (outside_cutout if D.get('playableOutline') and not p.inside(q,D['playableOutline']) else shore_clipped).append([road['id'],q])
            elif rh is None:unsupported.append([road['id'],'no road surface',q])
            elif gh is not None and rh.z<gh.z-.03:unsupported.append([road['id'],'road below terrain',q,gh.z-rh.z])
check(not unsupported,'Unsupported or buried road samples: '+str(unsupported[:6]))
report.update(collisionMeshObjects=len(cols),streetCentreSamples=samples,unsupportedStreetSamples=len(unsupported),
              shorelineClippedAxisSamples=shore_clipped,outsidePlayableCutoutAxisSamples=outside_cutout,supportedLandStreetSamples=samples-len(shore_clipped)-len(outside_cutout)-len(unsupported),
              scope='Geometry and transforms verified; not engine capsule simulation, interior navigation or a baked navmesh.')
report['files']={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in ('darujhistan-city.glb','darujhistan-collision.glb','darujhistan-city.blend','city-layout.json','scene-placements.json')}
if errors:report['status']='FAIL'
(ROOT/'validation-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
assert not errors,errors[:10]
