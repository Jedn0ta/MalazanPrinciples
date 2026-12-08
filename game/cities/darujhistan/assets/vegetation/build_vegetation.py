"""Blender 4.0+: blender -b -t 6 --python build_vegetation.py -- --render

No individual leaves, opacity cards, textures or external dependencies.
Foliage consists of irregular low-poly masses; LODs are generated separately.
"""
import json
import math
import random
import sys
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
(ROOT / 'models').mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = 'Vegetation | courtyard'
scene.unit_settings.system = 'NONE'
MATERIALS = []

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    s = m.node_tree.nodes['Principled BSDF']
    s.inputs['Base Color'].default_value = (*color, 1)
    s.inputs['Roughness'].default_value = .94
    MATERIALS.append(m)
    return len(MATERIALS)-1

GREEN = [material('foliage_%02d'%i, c) for i,c in enumerate([
    (.065,.115,.045),(.10,.17,.055),(.15,.22,.07),(.19,.27,.09),
    (.245,.31,.12),(.29,.34,.15),(.18,.26,.13),(.23,.30,.17)])]
SILVER = [material('silver_%02d'%i,c) for i,c in enumerate([
    (.16,.22,.135),(.23,.29,.18),(.30,.35,.23),(.36,.40,.28)])]
WOOD = [material('wood_%02d'%i,c) for i,c in enumerate([
    (.17,.115,.069),(.23,.16,.10),(.29,.215,.14),(.34,.26,.17)])]
STONE = [material('stone_%02d'%i,c) for i,c in enumerate([
    (.39,.35,.27),(.48,.43,.33),(.55,.49,.38),(.61,.55,.44),(.46,.45,.36)])]
MOSS = material('moss',(.19,.22,.095))
EARTH = material('earth',(.22,.19,.14))
VERTEX_MATERIAL=bpy.data.materials.new('Vegetation | vertex palette')
VERTEX_MATERIAL.use_nodes=True
shader=VERTEX_MATERIAL.node_tree.nodes['Principled BSDF']
shader.inputs['Roughness'].default_value=.94
vertex_node=VERTEX_MATERIAL.node_tree.nodes.new('ShaderNodeVertexColor')
vertex_node.layer_name='Col'
VERTEX_MATERIAL.node_tree.links.new(vertex_node.outputs['Color'],shader.inputs['Base Color'])

class Mesh:
    def __init__(self, name, seed, lod=0):
        self.name,self.lod = name,lod
        self.rng = random.Random(seed)
        self.v,self.f,self.m = [],[],[]
        self.clumps=0

    def add(self, vertices, faces, mats):
        start=len(self.v)
        self.v.extend([tuple(v) for v in vertices])
        self.f.extend([tuple(start+i for i in f) for f in faces])
        self.m.extend(mats if isinstance(mats,list) else [mats]*len(faces))

    def tube(self, points, radii, sides=7):
        sides=max(4,sides-self.lod*2)
        points=list(map(Vector,points))
        vs=[]
        for j,(p,r) in enumerate(zip(points,radii)):
            tangent=(points[min(j+1,len(points)-1)]-points[max(0,j-1)]).normalized()
            u=tangent.cross(Vector((0,1,0))).normalized()
            if u.length<.01: u=tangent.cross(Vector((1,0,0))).normalized()
            v=tangent.cross(u).normalized()
            for k in range(sides):
                t=k*math.tau/sides
                ridge=1+.09*math.sin(k*2.7+j*.55)
                vs.append(p+(u*math.cos(t)+v*math.sin(t))*r*ridge)
        fs=[tuple(reversed(range(sides)))]
        fs += [(j*sides+k,j*sides+(k+1)%sides,(j+1)*sides+(k+1)%sides,(j+1)*sides+k)
               for j in range(len(points)-1) for k in range(sides)]
        fs.append(tuple((len(points)-1)*sides+k for k in range(sides)))
        self.add(vs,fs,[WOOD[(i%sides)%len(WOOD)] for i in range(len(fs))])

    def crown(self, center, size, palette=GREEN, rough=.22):
        # A continuous serrated mass, not a collection of modelled leaves.
        rng=random.Random(self.rng.randrange(1 << 30))
        n=9 if not self.lod else 6
        rings=4 if not self.lod else 3
        phase=rng.random()*math.tau
        c=Vector(center)
        vs=[c+Vector((0,0,-size[2]*.86))]
        for j in range(1,rings+1):
            phi=math.pi*j/(rings+1)
            for k in range(n):
                t=k*math.tau/n+phase+(j%2)*.21
                r=1+rng.uniform(-rough,rough)+.13*math.sin(t*3+phase)
                vs.append(c+Vector((math.sin(phi)*math.cos(t)*size[0]*r,
                                    math.sin(phi)*math.sin(t)*size[1]*r,
                                    -math.cos(phi)*size[2]*(1+rng.uniform(-.13,.13)))))
        vs.append(c+Vector((size[0]*.13,0,size[2]*.91)))
        fs=[(0,1+(k+1)%n,1+k) for k in range(n)]
        for j in range(rings-1):
            for k in range(n):
                a=1+j*n+k;b=1+j*n+(k+1)%n;d=1+(j+1)*n+k;e=1+(j+1)*n+(k+1)%n
                fs.extend([(a,b,e),(a,e,d)])
        fs.extend([(1+(rings-1)*n+k,1+(rings-1)*n+(k+1)%n,len(vs)-1) for k in range(n)])
        base=rng.randrange(1,len(palette)-1)
        mats=[]
        for face in fs:
            height=sum(vs[i].z-c.z for i in face)/len(face)/size[2]
            shade=max(0,min(len(palette)-1,base+int(height*1.6)+rng.choice([0,0,0,-1,1])))
            mats.append(palette[shade])
        self.add(vs,fs,mats)
        self.clumps+=1

    def stone(self, center, size, mat):
        # Bevelled chamfered cuboid, merged into one mesh; no bevel modifier.
        x,y,z=center;w,d,h=size;b=min(w,d,h)*.15
        ring=[(-w/2+b,-d/2), (w/2-b,-d/2),(w/2,-d/2+b),(w/2,d/2-b),
              (w/2-b,d/2),(-w/2+b,d/2),(-w/2,d/2-b),(-w/2,-d/2+b)]
        vs=[(x+a*s,y+c*s,z+zz) for zz,s in [(-h/2,.94),(-h/2+b,1),(h/2-b,1),(h/2,.94)] for a,c in ring]
        fs=[tuple(reversed(range(8))),tuple(range(24,32))]
        fs += [(j*8+k,j*8+(k+1)%8,(j+1)*8+(k+1)%8,(j+1)*8+k) for j in range(3) for k in range(8)]
        self.add(vs,fs,mat)

    def finish(self, collection):
        me=bpy.data.meshes.new(self.name)
        me.from_pydata(self.v,[],self.f);me.update()
        me.materials.append(VERTEX_MATERIAL)
        colors=me.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='CORNER')
        for poly,mi in zip(me.polygons,self.m):
            for loop_index in poly.loop_indices:
                colors.data[loop_index].color=MATERIALS[mi].diffuse_color
        ob=bpy.data.objects.new(self.name,me);collection.objects.link(ob)
        ob['source_status']='NAVRH';ob['foliage_method']='irregular_cluster_meshes_no_individual_leaves'
        ob['lod']=self.lod;ob['foliage_clusters']=self.clumps
        ob.asset_mark()
        me.calc_loop_triangles()
        return ob

def tree(name, seed, kind, lod):
    a=Mesh(name,seed,lod);r=a.rng
    if kind=='column':
        a.tube([(0,0,0),(.05,0,2.1),(-.07,.03,4.1),(0,0,5.8)],[.19,.13,.075,.015],9)
        for j in range(10):
            z=.85+j*.47;radius=.74*(1-(j/11)**2)+.07
            for k in range(3):
                t=k*math.tau/3+j*1.7
                p=(radius*.5*math.cos(t),radius*.5*math.sin(t),z)
                a.tube([(0,0,z-.3),p],[.035,.007],5)
                a.crown(p,(radius*.75,radius*.68,.63),GREEN[:5],.26)
        a.crown((.02,0,5.65),(.26,.26,.48),GREEN[:5])
        return a
    silver=kind=='crooked'
    h=4.2 if silver else 5.9
    lean=.64 if silver else .22
    trunk=[(0,0,0),(-.12,.05,h*.16),(lean,-.06,h*.35),(lean+.1,.12,h*.52),(lean-.02,.11,h*.73)]
    a.tube(trunk,[.33,.27,.22,.15,.05],11)
    for k in range(6):
        t=k*math.tau/6+.3
        a.tube([(math.cos(t)*.77,math.sin(t)*.65,.035),(.24*math.cos(t),.22*math.sin(t),.15),trunk[1]], [.025,.12,.17],7)
    for j in range(10 if silver else 13):
        t=j*2.399+r.uniform(-.2,.2)
        z=h*(.34+.035*j)
        p=Vector((lean*.8,0,z))
        reach=(1.9 if silver else 2.4)*(1-.035*j)*r.uniform(.82,1.14)
        tip=p+Vector((math.cos(t)*reach,math.sin(t)*reach,h*r.uniform(.13,.25)))
        elbow=p.lerp(tip,.48)+Vector((0,0,-.12))
        a.tube([p,elbow,tip],[.13*(1-j*.044),.065,.016],8)
        for k in range(3):
            angle=t+(k-1)*.86
            end=tip+Vector((math.cos(angle)*r.uniform(.32,.68),math.sin(angle)*r.uniform(.32,.68),r.uniform(.04,.44)))
            a.tube([elbow.lerp(tip,.72),end],[.034,.006],5)
            s=r.uniform(.48,.70) if silver else r.uniform(.63,.91)
            a.crown(end,(s*1.12,s,s*.49 if silver else s*.72),SILVER if silver else GREEN)
    # One bare broken bough gives the old tree an interrupted silhouette.
    a.tube([trunk[2],(-.6,-.38,h*.46),(-.82,-.48,h*.50)],[.12,.065,.039],7)
    return a

def bush(name, seed, kind, lod):
    a=Mesh(name,seed,lod);r=a.rng
    for j in range(11 if kind!='spreading' else 14):
        t=j*2.399+r.uniform(-.2,.2)
        radius=r.uniform(.3,.9)*(1.3 if kind=='spreading' else .85)
        z=r.uniform(.65,1.4) if kind=='tall' else r.uniform(.32,.75)
        tip=Vector((math.cos(t)*radius,math.sin(t)*radius,z))
        a.tube([(math.cos(t)*.07,math.sin(t)*.07,.03),tip*.56,tip],[.045,.025,.008],6)
        for k in range(2):
            p=tip+Vector((r.uniform(-.2,.2),r.uniform(-.2,.2),k*.2))
            a.crown(p,(r.uniform(.36,.5),r.uniform(.31,.44),r.uniform(.24,.38)),SILVER if kind=='spreading' else GREEN)
    return a

def ivy(a, dense=False, hanging=False):
    r=a.rng
    stems=6 if dense else 3
    for j in range(stems):
        x=-.94+j*(1.88/max(1,stems-1));height=r.uniform(2.2,2.68)
        points=[(x+.11*math.sin(i*.7+j),-.065-.025*math.cos(i),height*i/9) for i in range(10)]
        if hanging: points=[(p[0],p[1],2.8-p[2]*.7) for p in points]
        a.tube(points,[.023*(1-i*.085) for i in range(10)],5)
        for i in range(2,10):
            p=Vector(points[i]);side=(-1 if i%2 else 1)
            end=p+Vector((side*r.uniform(.16,.3),-.04,r.uniform(-.05,.13)))
            a.tube([p,end],[.009,.003],4)
            a.crown(end,(r.uniform(.23,.39),r.uniform(.09,.16),r.uniform(.23,.38)),GREEN[:7],.29)
    if dense or hanging:
        for j in range(9):
            x=-1.05+j*.26
            a.crown((x,.03,2.82+r.uniform(-.04,.05)),(.31,.25,.18),GREEN,.28)

def wall(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    if kind not in ('overlay','hanging'):
        for row in range(8):
            edges=[-1.2]+[x for x in [-1.2+(k+.5*(row%2))*.6 for k in range(1,5)] if -1.19<x<1.19]+[1.2]
            for left,right in zip(edges,edges[1:]):
                a.stone(((left+right)/2,.19,.165+row*.337),
                        (right-left-.025,.37+r.uniform(-.018,.018),.312+r.uniform(-.018,.018)),r.choice(STONE))
        for j in range(4):
            a.stone((-.9+j*.6,.19,2.77),(.584,.49,.16),STONE[3])
        for j in range(8):
            a.crown((r.uniform(-1.1,1.1),-.035,r.uniform(.06,.27)),(.16,.045,.07),[MOSS,MOSS,MOSS],.26)
    ivy(a,dense=kind in ('dense','overlay'),hanging=kind=='hanging')
    return a

catalog=bpy.data.scenes.new('Vegetation | asset catalogue')
lodscene=bpy.data.scenes.new('Vegetation | LOD1 catalogue')
assets={};objects={}
specs=[
 ('tree_broad_old', 'Starý rozložitý strom',tree,'broad',11),
 ('tree_crooked_silver','Pokroucený strom se světlou korunou',tree,'crooked',27),
 ('tree_column_dark','Štíhlý tmavý strom',tree,'column',49),
 ('bush_dense','Hustý dvorní keř',bush,'dense',65),
 ('bush_tall','Vyšší nepravidelný keř',bush,'tall',71),
 ('bush_spreading','Nízký rozložitý keř',bush,'spreading',87),
 ('wall_ivy_dense_240','Hustě porostlá kamenná zeď',wall,'dense',101),
 ('wall_ivy_patchy_240','Zeď s ostrůvky porostu',wall,'patchy',102),
 ('ivy_overlay_240','Samostatný porost na fasádu',wall,'overlay',101),
 ('ivy_hanging_240','Převis porostu přes hranu',wall,'hanging',104)]

for index,(ident,label,fn,kind,seed) in enumerate(specs):
    record={'name':label,'status':'NAVRH','seed':seed,'lods':[],'collision':[]}
    if fn==tree:
        record['collision']=[{'type':'capsule','from':[0,0,0],'to':[.2,0,2.3],'radius':.35}]
    elif fn==wall and kind in ('dense','patchy'):
        record['collision']=[{'type':'box','min':[-1.2,-.06,0],'max':[1.2,.45,2.85]}]
        record['sockets']={'left':[-1.2,.19,0],'right':[1.2,.19,0]}
    for lod in (0,1):
        suffix='' if not lod else '_lod1'
        target=catalog if not lod else lodscene
        bpy.context.window.scene=target
        a=fn(ident+suffix,seed,kind,lod)
        ob=a.finish(target.collection);ob['asset_id']=ident
        ob.asset_data.description=label+' | no individual leaves | prototype scale'
        bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
        path='models/'+ident+suffix+'.glb'
        bpy.ops.export_scene.gltf(filepath=str(ROOT/path),export_format='GLB',use_selection=True,use_active_scene=True,export_extras=True)
        bounds={'min':[min(v[i] for v in a.v) for i in range(3)],'max':[max(v[i] for v in a.v) for i in range(3)]}
        record['lods'].append({'mesh':path,'triangles':len(ob.data.loop_triangles),'vertices':len(a.v),'clusters':a.clumps,'bounds':bounds})
        if not lod: objects[ident]=ob
        catalogue_positions=[(-13.6,8,0),(-6.8,8,0),(0,8,0),(-13.6,0,0),(-6.8,0,0),
                             (0,0,0),(6.8,8,0),(13.6,8,0),(6.8,0,0),(13.6,0,0)]
        ob.location=catalogue_positions[index]
    assets[ident]=record

bpy.context.window.scene=scene
def place(ident,position,rotation=0,scale=1):
    ob=bpy.data.objects.new(ident+' instance',objects[ident].data)
    scene.collection.objects.link(ob);ob.location=position;ob.rotation_euler.z=rotation;ob.scale=(scale,)*3
    ob['module_id']=ident
    return ob

# Small courtyard assembled from the real exported modules.
for x in (-4.8,-2.4,0,2.4,4.8):
    place('wall_ivy_dense_240' if x in (-4.8,2.4) else 'wall_ivy_patchy_240',(x,2.8,0))
place('tree_broad_old',(-3.4,.4,0),.35)
place('tree_crooked_silver',(3.7,-.15,0),-.4)
place('tree_column_dark',(5,2,0),0,.92)
place('bush_dense',(-4.75,-1.7,0))
place('bush_tall',(1.3,1.8,0),.4)
place('bush_spreading',(3,-1.6,0),.7)
ground=Mesh('Courtyard stone paving',890)
ground.stone((0,.2,-.18),(13.2,8.5,.3),EARTH)
for j in range(13):
    for i in range(20):
        x=-6.1+i*.63+(j%2)*.25;y=-3.6+j*.61
        ground.stone((x,y,-.035),(.60,.58,.06),STONE[(i*3+j*7)%len(STONE)])
ground.finish(scene.collection)

def setup(s,position,aim,width,res):
    w=bpy.data.worlds.new(s.name+' sky');s.world=w;w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.49,.58,1)
    w.node_tree.nodes['Background'].inputs[1].default_value=.45
    light=bpy.data.lights.new('Soft sun','SUN');light.energy=2.3;light.angle=.16
    lo=bpy.data.objects.new('Soft sun',light);s.collection.objects.link(lo)
    lo.rotation_euler=Vector((.4,.6,-1.3)).to_track_quat('-Z','Y').to_euler()
    cam=bpy.data.cameras.new('Preview');cam.type='ORTHO';cam.ortho_scale=width
    co=bpy.data.objects.new('Preview',cam);s.collection.objects.link(co);co.location=position
    co.rotation_euler=(Vector(aim)-co.location).to_track_quat('-Z','Y').to_euler();s.camera=co
    s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=True
    s.render.resolution_x,s.render.resolution_y=res;s.render.resolution_percentage=100
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93
    s.view_settings.view_transform='AgX'
    return co

camera=setup(scene,(11,-19,12),(0,.2,2),16.7,(1600,1100))
setup(catalog,(0,-30,22),(0,3.8,1.7),36,(1800,1000))
setup(lodscene,(0,-30,22),(0,3.8,1.7),36,(1800,1000))
manifest={'schemaVersion':1,'status':'NAVRH','unit':'prototype_unit_not_map_calibrated',
          'up':'+Z','wallFace':'-Y','gltfPositionFromAuthoring':['x','z','-y'],
          'foliageMethod':'irregular cluster meshes; zero individual leaves; no textures',
          'lodPolicy':'LOD1 reduces tessellation, keeping branch and cluster centres; select by screen size in engine',
          'assets':assets}
(ROOT/'vegetation.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
bpy.context.window.scene=scene
bpy.context.preferences.filepaths.save_version=0
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            region=area.spaces.active.region_3d;region.view_distance=19
            region.view_location=Vector((0,.2,2));region.view_rotation=camera.rotation_euler.to_quaternion()
            region.view_perspective='ORTHO'
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'darujhistan-vegetation.blend'),compress=True)
if '--render' in sys.argv:
    for s,name in [(scene,'vegetation-courtyard.jpg'),(catalog,'vegetation-catalog.jpg')]:
        bpy.context.window.scene=s;s.render.filepath=str(ROOT/name);bpy.ops.render.render(write_still=True)
    bpy.context.window.scene=scene
    # Inspect the wall at close range, with all unrelated objects hidden.
    visible=[]
    for ob in scene.objects:
        if ob.type=='MESH' and ob.get('module_id') not in ('wall_ivy_dense_240','wall_ivy_patchy_240'):
            visible.append(ob);ob.hide_render=True
    camera.location=(5,-9,6);camera.rotation_euler=(Vector((2.4,2.8,1.4))-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.ortho_scale=6.8
    scene.render.filepath=str(ROOT/'ivy-wall-detail.jpg');bpy.ops.render.render(write_still=True)
print('VEGETATION_BUILD_COMPLETE',len(assets),'assets')
