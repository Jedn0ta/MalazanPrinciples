"""Rebuild the existing foundation locally and apply the separate landmark layer.
The original foundation exports are regenerated, not modified on the remote branch.
"""
import sys,runpy,json,math
from pathlib import Path
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
CITY=ROOT.parent.parent
render='--render' in sys.argv
sys.argv=[x for x in sys.argv if x!='--render']
base=runpy.run_path(str(CITY/'city-foundation/build_city.py'))
scene=base['city'];bpy.context.window.scene=scene
plan=json.loads((ROOT/'placements.json').read_text(encoding='utf-8'))
manifest=json.loads((ROOT/'landmarks.json').read_text(encoding='utf-8'))
rows={r['id']:r for r in plan['placements']}
built=[r for r in rows.values() if r['modelState']=='prototype-built']
# Add accurate meshes from the exported library, tested through the same interchange path.
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'landmarks_lod0.glb'))
imported={o.get('asset_id'):o for o in set(bpy.data.objects)-before if o.type=='MESH'}
layer=bpy.data.collections.new('08 · Dominanty podle textu · NAVRH');scene.collection.children.link(layer)
removed=[]
def point_inside(p,poly):
    out=False
    for a,b in zip(poly,poly[1:]+poly[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]):out=not out
    return out
def bounds(o):
    pts=[o.matrix_world@Vector(p) for p in o.bound_box]
    return [min(p.x for p in pts),min(p.y for p in pts),max(p.x for p in pts),max(p.y for p in pts)]
def overlap(a,b):return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
bpy.context.view_layer.update()
# Remove old proxy landmarks and generated filler only inside the new reserved parcels.
for o in list(base['landmark_col'].objects):
    if o.get('point_source') in [r['sourceAnchor']['pointId'] for r in built]:removed.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
for r in built+[rows['goldsmith_round']]:
    poly=r['reservationPolygonXY'];bb=[min(p[0] for p in poly)-.35,min(p[1] for p in poly)-.35,max(p[0] for p in poly)+.35,max(p[1] for p in poly)+.35]
    for o in list(base['housing_col'].objects):
        if overlap(bounds(o),bb):removed.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
for r in built:
    o=imported[r['id']]
    for col in list(o.users_collection):col.objects.unlink(o)
    layer.objects.link(o)
    # glTF import uses quaternion mode; select Euler mode before setting the plan heading.
    o.rotation_mode='XYZ'
    o.name=r['id'];o.location=r['authoringPosition'];o.rotation_euler=(0,0,r['rotationZRadians']);o.scale=(r['scale'],)*3
    o['position_status']=r['positionStatus'];o['source_ids']=json.dumps(r['sourceEvidence'])
    o['map_anchor']=r['sourceAnchor']['pointId'];o['proposal_offset_xy']=r['proposalOffsetModelXY']
    o['decision_ids']='DARU-LANDMARKS-2026-12-06'
    # Flat adaptation plinth embeds the small plot in the existing proposed relief.
    poly=r['reservationPolygonXY']
    top=r['authoringPosition'][2]+manifest['assets'][r['id']]['lods'][0]['bounds']['min'][2]*r['scale']-.025
    g=base['Geometry']();g.solid(poly,top-.85,.85,'stone');g.build(r['id']+' | terrain plinth NAVRH',layer)
    for v in base['ground_mesh'].data.vertices:
        if point_inside((v.co.x,v.co.y),poly):v.co.z=min(v.co.z,top-.02)

# Book-informed circular shopping enclosure; exact shop count and radius are proposals.
cx,cy,cz=rows['hinter_tower']['authoringPosition'];shops=[]
roadsegments=[(base['position'](a),base['position'](b)) for l in base['lines'].values() if l['kind'] in ('primary','secondary') for a,b in zip(l['points'],l['points'][1:]) if a!=b]
for i in range(10):
    t=i*math.tau/10;px,py=cx+4.0*math.cos(t),cy+4.0*math.sin(t)
    if any(base['segment_distance']((px,py),a,b)<1.9 for a,b in roadsegments):continue
    if any(point_inside((px,py),r['reservationPolygonXY']) for r in built if r['id']!='hinter_tower'):continue
    ob=base['instance']('workshop',f'White Golds Round | shop {i+1:02}',(px,py,cz-.15),t+math.pi/2,.68,layer,False)
    ob['source_ids']='["ENV-GOTM-239"]';ob['shape_status']='NAVRH';ob['period']='GotM visual reference'
    aw=base['instance']('market_stall_blue' if i%2 else 'market_stall_ochre',f'White Golds Round | awning {i+1:02}',(cx+4.85*math.cos(t),cy+4.85*math.sin(t),cz-.15),t+math.pi/2,.65,layer,False)
    aw['source_ids']='["ENV-GOTM-239"]';shops.append(ob.name)
for r in rows.values():
    if r['modelState']=='prototype-built':continue
    pin=bpy.data.objects.new('REZERVACE | '+r['label'],None);pin.location=r['authoringPosition'];pin.empty_display_type='CUBE';pin.empty_display_size=1
    pin.show_name=True;pin['position_status']=r['positionStatus'];pin['asset_id']=r['id'];layer.objects.link(pin)
base['export'](scene,'unused.glb') if False else None
bpy.ops.export_scene.gltf(filepath=str(ROOT/'darujhistan-with-landmarks.glb'),export_format='GLB',export_extras=True,use_active_scene=True,export_cameras=False,export_lights=False)
# A closer city view shows the three installed buildings and the surrounding streets.
base['studio'](scene,(99,-59,73),(41,30,4),72,(1600,1250))
scene.cycles.use_denoising=True
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'darujhistan-with-landmarks.blend'),compress=True)
if render:
    scene.render.filepath=str(ROOT/'city-landmarks.jpg');bpy.ops.render.render(write_still=True)
report={'status':'PASS','installed':[r['id'] for r in built],'replacedOrClearedObjects':removed,'goldsmithShops':shops,
        'notes':['Only generated filler and matching old landmark proxies were removed.','Traced roads/walls/shore were preserved.','Flat foundation pads and shop arrangement are proposals.','Terrain and city tiers still require text-driven revision.']}
(ROOT/'integration-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('INTEGRATION_COMPLETE',len(removed),len(shops))
