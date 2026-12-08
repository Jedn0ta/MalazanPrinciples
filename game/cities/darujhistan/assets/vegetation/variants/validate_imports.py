"""Blender round-trip checks for both kits, including standalone ZIP models.
blender -b --python validate_imports.py
"""
import json
import math
import tempfile
import zipfile
from pathlib import Path
import bpy

HERE=Path(__file__).resolve().parent
reports=[]
for manifest_path in [HERE/'variants.json',HERE.parent.parent/'waterfront'/'waterfront.json']:
    root=manifest_path.parent
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'));assets=manifest['assets']
    rows=[]
    for lodnum in (0,1):
        path=root/next(iter(assets.values()))['lods'][lodnum]['file']
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=str(path))
        obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
        assert len(obs)==len(assets)
        byid={o.get('asset_id'):o for o in obs}
        assert set(byid)==set(assets)
        for ident,asset in assets.items():
            ob=byid[ident];ob.data.calc_loop_triangles()
            assert len(ob.data.loop_triangles)==asset['lods'][lodnum]['triangles'],ident
            assert len(ob.data.color_attributes)>0 and len(ob.data.materials)==1
            assert all(math.isfinite(x) for v in ob.data.vertices for x in v.co)
        rows.append({'file':path.name,'imported_meshes':len(obs),'status':'PASS'})
    # Import one extracted model per family to verify local pivots after extraction.
    seen=set()
    with zipfile.ZipFile(root/'individual-models.zip') as archive,tempfile.TemporaryDirectory(prefix='malaz-import-') as tmp:
        for ident,asset in assets.items():
            if asset['category'] in seen: continue
            seen.add(asset['category'])
            path=Path(tmp)/(ident+'.glb');path.write_bytes(archive.read('models/'+ident+'.glb'))
            bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(path))
            obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
            ob=obs[0];assert ob.location.length<1e-6
            ob.data.calc_loop_triangles();assert len(ob.data.loop_triangles)==asset['lods'][0]['triangles']
    report={'status':'PASS','application':'Blender '+bpy.app.version_string,'libraries':rows,'standalone_families_checked':sorted(seen)}
    (root/'import-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');reports.append(report)
print('IMPORT_VALIDATION_PASS',json.dumps(reports))
