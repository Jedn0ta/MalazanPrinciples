"""Render a blue-hour preview from the delivered Blender scene.
Does not modify the daytime master file. Blender 4.0+.
"""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent));from clean_render_metadata import clean
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'darujhistan-city.blend'))
scene=bpy.context.scene
scene.camera=bpy.data.objects['Finished district']
layout=json.loads((ROOT/'city-layout.json').read_text(encoding='utf-8'))
sample=min((b for b in layout['buildings'] if b['asset'].startswith('medina_merchant_house')),key=lambda b:math.dist(b['position'][:2],[0,0]))
target=bpy.data.objects[sample['id']].location+Vector((0,0,9))
scene.camera.location=target+Vector((.5,-1,.8)).normalized()*8000
scene.camera.rotation_euler=(target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
scene.camera.data.ortho_scale=170
lamps=sorted([o for o in scene.objects if o.name.startswith('GAS ')],key=lambda o:(o.location-target).length)[:90]
for i,ob in enumerate(lamps):
    data=bpy.data.lights.new('Night gas '+str(i),'POINT');data.energy=320;data.color=(.025,.8,1);data.shadow_soft_size=.9
    light=bpy.data.objects.new(data.name,data);scene.collection.objects.link(light);light.location=ob.location+Vector((0,0,4.2))
scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.10,.19,.35,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.22
sun=bpy.data.lights.get('Sun');sun.energy=.19;sun.color=(.36,.55,1)
window=bpy.data.materials.get('Window recess')
if window:
    bs=window.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=(1,.45,.12,1);bs.inputs['Emission Strength'].default_value=.13
scene.use_nodes=True;nt=scene.node_tree;nt.nodes.clear()
render=nt.nodes.new('CompositorNodeRLayers');glare=nt.nodes.new('CompositorNodeGlare');glare.glare_type='FOG_GLOW';glare.quality='HIGH';glare.threshold=1.5
comp=nt.nodes.new('CompositorNodeComposite');nt.links.new(render.outputs['Image'],glare.inputs['Image']);nt.links.new(glare.outputs['Image'],comp.inputs['Image'])
scene.cycles.samples=48;scene.cycles.use_denoising=True
scene.render.resolution_x=1800;scene.render.resolution_y=1300;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=93;scene.render.use_stamp=False
scene.render.filepath=str(ROOT/'city-blue-hour.jpg');bpy.ops.render.render(write_still=True);clean(ROOT/'city-blue-hour.jpg')
print('BLUE_HOUR_RENDERED')
