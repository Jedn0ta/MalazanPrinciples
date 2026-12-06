"""Render the actual revised city with framing for the cutout and architecture."""
import bpy,json,math,sys
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent));from clean_render_metadata import clean
sys.path.insert(0,str(ROOT));import refine_city
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'darujhistan-city.blend'))
scene=bpy.context.scene;D=json.loads((ROOT/'city-layout.json').read_text(encoding='utf-8'))
scene.render.engine='CYCLES';scene.cycles.samples=20;scene.cycles.use_denoising=True
scene.render.resolution_percentage=100;scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=93;scene.render.use_stamp=False
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
def shot(name,target,vector,width,res=(1600,1150)):
    data=bpy.data.cameras.new(name);data.type='ORTHO';data.clip_end=25000;data.ortho_scale=width
    ob=bpy.data.objects.new(name,data);scene.collection.objects.link(ob);ob.location=Vector(target)+Vector(vector).normalized()*8000
    ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler();scene.camera=ob
    scene.render.resolution_x,scene.render.resolution_y=res;scene.render.filepath=str(ROOT/(name+'.jpg'));bpy.ops.render.render(write_still=True);clean(ROOT/(name+'.jpg'))
    print('RENDERED',name,flush=True)
outline=D['playableOutline'];factor=D.get('worldXYScale',1);centre=[sum(p[k] for p in outline)/len(outline)*factor for k in (0,1)]
shot('city-overview',(*centre,55),(.55,1.4,.95),4300*factor,(1800,1450))
sample=min((b for b in D['buildings'] if b['asset'].startswith('medina_merchant_house')),key=lambda b:math.dist(b['position'][:2],[0,0]))
pos=bpy.data.objects[sample['id']].location
shot('city-district',pos+Vector((0,0,10)),(.5,-1,.8),190)
angle=sample['angle'];front=Vector((math.sin(angle),-math.cos(angle),.65))
# The close-up explicitly uses the original authored assets, corresponding to LOD0.
full_models,_=refine_city.import_medina_lods(scene,None,lod_ratio=1)
restore=[]
for ob in scene.objects:
    asset=ob.get('asset_id')
    if asset in full_models and (ob.location-pos).length<65:
        restore.append((ob,ob.data));ob.data=full_models[asset]
shot('architecture-detail',pos+Vector((0,0,7)),front,44,(1500,1250))
for ob,data in restore:ob.data=data
if '--all' in sys.argv:
    if D.get('slums'):
        shack=bpy.data.objects[D['slums'][len(D['slums'])//2]['id']];shot('market-and-slums',shack.location+Vector((0,0,2)),(.5,-1,.75),100,(1600,1250))
    shot('city-north',(*centre,40),(0,-.00001,1),4300*factor,(1800,1900))
    krul=bpy.data.objects['krul_temple'];shot('temple-district',krul.location,(.6,-1,.75),220)
    gate=bpy.data.objects[D['gates'][6]['id']];shot('tier-gate',gate.location,(-1,-.8,.65),160)
