"""Blender roundtrip validation of both libraries and the six standalone models."""
import bpy,json,zipfile,tempfile,math
from mathutils import Matrix, Vector
from pathlib import Path
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'landmarks.json').read_text(encoding='utf-8'))
results=[]
for lod in (0,1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(ROOT/f'landmarks_lod{lod}.glb'))
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    assert len(obs)==3
    for o in obs:
        entry=manifest['assets'][o['asset_id']]['lods'][lod]
        o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==entry['triangles']
        assert len(o.data.materials)==1 and o.data.color_attributes
        assert all(math.isfinite(x) for v in o.data.vertices for x in v.co)
        results.append({'node':o.name,'triangles':len(o.data.loop_triangles),'roundtrip':'PASS'})
with tempfile.TemporaryDirectory(prefix='malaz-landmarks-check-') as tmp:
    with zipfile.ZipFile(ROOT/'individual-models.zip') as archive:
        assert archive.testzip() is None
        for name in archive.namelist():
            path=Path(tmp)/Path(name).name;path.write_bytes(archive.read(name))
            bpy.ops.wm.read_factory_settings(use_empty=True)
            bpy.ops.import_scene.gltf(filepath=str(path))
            obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
            assert obs[0].location.length<1e-6
results.append({'standaloneModels':6,'originAndImport':'PASS'})
placements=json.loads((ROOT/'placements.json').read_text(encoding='utf-8'))
for r in placements['placements']:
    if r['modelState']=='prototype-built':assert not r['roadConflicts'],r['id']
    xyz=r['authoringPosition'];gltf=r['gltfPosition']
    assert max(abs(a-b) for a,b in zip(gltf,[xyz[0],xyz[2],-xyz[1]]))<1e-4
    assert r['heightStatus'].startswith('proposed')
evidence=json.loads((ROOT/'environment-reviewed.json').read_text(encoding='utf-8'))
ids={e['evidenceId'] for e in evidence['entries']}
assert all(s in ids for a in manifest['assets'].values() for s in a['sourceEvidence'])
# Check the actual combined export, including coordinate conversion and duplicates.
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'darujhistan-with-landmarks.glb'))
integrated=[]
for row in placements['placements']:
    if row['modelState']!='prototype-built':continue
    found=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.get('asset_id')==row['id']]
    assert len(found)==1,(row['id'],'missing or duplicate integrated mesh')
    ob=found[0];ob.data.calc_loop_triangles()
    assert len(ob.data.loop_triangles)==manifest['assets'][row['id']]['lods'][0]['triangles']
    assert max(abs(a-b) for a,b in zip(ob.location,row['authoringPosition']))<1e-4
    assert max(abs(s-row['scale']) for s in ob.scale)<1e-5
    expected=Matrix.Translation(Vector(row['authoringPosition'])) @ Matrix.Rotation(row['rotationZRadians'],4,'Z') @ Matrix.Scale(row['scale'],4)
    assert max(abs(ob.matrix_world[i][j]-expected[i][j]) for i in range(4) for j in range(4))<1e-4,(row['id'],ob.rotation_mode,list(ob.matrix_world.to_euler()),row['rotationZRadians'])
    old=[o for o in bpy.context.scene.objects if o.get('point_source')==row['sourceAnchor']['pointId']]
    assert not old,(row['id'],'old landmark proxy retained')
    integrated.append(row['id'])
phoenix=next(row for row in placements['placements'] if row['id']=='phoenix_inn')
assert abs(phoenix['rotationZRadians'])<1e-7,'attic west/east axis changed'
report={'status':'PASS','results':results,'placements':len(placements['placements']),
        'reviewedNotes':len(evidence['entries']),'sourceLinks':'PASS',
        'integratedMeshes':integrated,'integratedTransformsAndProxyRemoval':'PASS',
        'limits':['No gameplay collision/navmesh check.','Reserved later parcels have explicitly listed conflicts.','Source chronology and metric scale are not resolved.']}
(ROOT/'import-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('IMPORTS_PASS',len(results))
