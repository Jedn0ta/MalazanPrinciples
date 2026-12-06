"""Roundtrip the actual dense-city GLB and compare complete world matrices."""
import bpy,json,math
from pathlib import Path
from mathutils import Matrix,Vector
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'density-layout.json').read_text(encoding='utf-8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'darujhistan-density.glb'))
bpy.context.view_layer.update()
objects={o.get('building_id'):o for o in bpy.context.scene.objects if o.get('building_id')}
assert len(objects)==len(D['buildings'])
for b in D['buildings']:
    o=objects[b['id']]
    expected=Matrix.Translation(Vector(b['position'])) @ Matrix.Rotation(b['angle'],4,'Z') @ Matrix.Diagonal(Vector((b['width'],b['depth'],b['heightScale'],1)))
    assert max(abs(o.matrix_world[i][j]-expected[i][j]) for i in range(4) for j in range(4))<.002,b['id']
    assert o.type=='MESH' and o.data.vertices and all(math.isfinite(v) for row in o.matrix_world for v in row)
heroes=[o.get('asset_id') for o in bpy.context.scene.objects if o.get('asset_id')]
assert sorted(heroes)==['hinter_tower','krul_temple','phoenix_inn']
report={'status':'PASS','buildingInstancesImported':len(objects),'worldMatricesChecked':len(objects),'detailedLandmarksImported':heroes,'sharedBuildingMeshes':len({o.data.as_pointer() for o in objects.values()})}
(ROOT/'import-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('DENSITY_IMPORT_PASS',json.dumps(report))
