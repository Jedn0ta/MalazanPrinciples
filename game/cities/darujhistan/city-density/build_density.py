"""Blender 4.0+: blender -b --python build_density.py -- --render
Build the density proposal from its explicit parcel plan. No source files are edited.
"""
import bpy,json,math,random,sys
from pathlib import Path
from mathutils import Vector,Quaternion
from mathutils.bvhtree import BVHTree
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
from clean_render_metadata import clean as clean_preview, clean_blend
sys.path.insert(0,str(ROOT))
import plan_density as plan
D=json.loads((ROOT/'density-layout.json').read_text(encoding='utf-8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name='Darujhistan | density proposal'
scene.unit_settings.system='METRIC'
scene['metric_status']='PROPOSED DESIGN SCALE; NOT A CALIBRATED BOOK MAP'
scene['book_population_reference']='300000 present in city; resident/visitor split unknown'
scene['ordinary_buildings']=len(D['buildings'])

def collection(name):
    c=bpy.data.collections.new(name);scene.collection.children.link(c);return c
terrain=collection('01 Terrain and four proposed tiers')
streets=collection('02 Observed map routes and proposed local lanes')
housing={k:collection('03 '+v['label']) for k,v in D['districts'].items()}
sites=collection('04 Landmarks and future site reservations')
green=collection('05 Courtyard and park vegetation')
M=[]
def material(name,color,roughness=.9):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Roughness'].default_value=roughness
    M.append(m);return len(M)-1
wallcolors=[(.65,.57,.44),(.76,.67,.53),(.60,.54,.43),(.79,.73,.60),(.64,.62,.54),(.67,.47,.29),(.56,.59,.56),(.73,.59,.44)]
WALL=[material('Lime and stone '+str(i),c) for i,c in enumerate(wallcolors)]
ROOF=[material('Roof stone',(.57,.53,.44)),material('Dusty roof',(.65,.58,.46)),material('Weathered tile',(.49,.29,.21)),material('Blue green patina',(.19,.34,.34))]
SHADOW=material('Window recess',(.10,.125,.12))
WOOD=material('Dark timber',(.22,.16,.10))
TRIM=material('Worn cornice',(.72,.67,.55))
GROUND=material('City ground',(.40,.37,.28))
PAVING=material('Worn paving',(.58,.55,.44))
ROAD=material('Principal paving',(.64,.60,.48))
FORT=material('Fortification stone',(.53,.49,.39))
WATER=material('Lake Azur',(.055,.25,.30),.38)
LEAF=material('Courtyard foliage',(.20,.29,.15))

class Geo:
    def __init__(self):self.v=[];self.f=[];self.m=[]
    def add(self,v,f,m):
        at=len(self.v);self.v.extend(v);self.f.extend(tuple(i+at for i in face) for face in f);self.m.extend([m]*len(f))
    def box(self,x,y,z,w,d,h,m):
        v=[(x+u*w/2,y+v*d/2,z+t*h) for t in (0,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        self.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def build(self,name,col):
        mesh=bpy.data.meshes.new(name);mesh.from_pydata(self.v,[],self.f);mesh.update()
        used=list(dict.fromkeys(self.m))
        for i in used:mesh.materials.append(M[i])
        lookup={v:i for i,v in enumerate(used)}
        for p,i in zip(mesh.polygons,self.m):p.material_index=lookup[i]
        ob=bpy.data.objects.new(name,mesh);col.objects.link(ob);return ob

def prototype(levels,roof,tone):
    a=Geo();h=3.8+(levels-1)*3.1;mat=WALL[tone]
    a.box(0,0,-8,1,1,h+8,mat)
    a.box(0,0,h,1.025,1.025,.18,TRIM)
    for floor in range(1,levels):
        z=3.8+(floor-1)*3.1
        if floor==1 or floor==levels-1:a.box(0,0,z,1.012,1.012,.12,TRIM)
    # Facade recess panels communicate storeys at city LOD; openings and interiors are future work.
    for side in range(4):
        angle=side*math.pi/2;c,s=math.cos(angle),math.sin(angle)
        def panel(x,z,w,h,m):
            v=[(xx*c+.503*s,xx*s-.503*c,zz) for xx,zz in [(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]]
            a.add(v,[(0,1,2,3)],m)
        for level in range(levels):
            z=.65 if level==0 else 4.45+(level-1)*3.1
            for x in (-.34,-.11,.12,.35):panel(x,z,.075 if level else .11,1.45 if level else 2.05,SHADOW)
        if side==0:panel(0,0,.105,2.65,WOOD)
    if roof in ('flat','pavilion'):
        a.box(0,0,h+.18,.94,.94,.10,ROOF[tone%2])
        for x in (-.485,.485):a.box(x,0,h+.18,.03,1,.65,mat)
        for y in (-.485,.485):a.box(0,y,h+.18,.94,.03,.65,mat)
        if roof=='pavilion':
            a.box(.16,.10,h+.3,.36,.38,2.5,mat);a.box(.16,.10,h+2.8,.40,.42,.18,ROOF[3])
        elif tone%3==0:a.box(.28,.28,h+.28,.08,.08,1.25,WOOD)
    elif roof=='gable':
        a.add([(-.52,-.52,h+.18),(.52,-.52,h+.18),(.52,.52,h+.18),(-.52,.52,h+.18),(-.52,0,h+3.1),(.52,0,h+3.1)],
          [(0,1,5,4),(4,5,2,3),(0,4,3),(1,2,5)],ROOF[2])
    else:
        vs=[]
        for x in (-.52,.52):
            for i in range(9):
                t=i*math.pi/8;vs.append((x,-.52*math.cos(t),h+.18+2.3*math.sin(t)))
        a.add(vs,[(i,i+1,i+10,i+9) for i in range(8)]+[tuple(reversed(range(9))),tuple(range(9,18))],ROOF[0])
    mesh=bpy.data.meshes.new(f'house_{levels}_{roof}_{tone}');mesh.from_pydata(a.v,[],a.f);mesh.update()
    used=list(dict.fromkeys(a.m));lookup={v:i for i,v in enumerate(used)}
    for i in used:mesh.materials.append(M[i])
    for p,m in zip(mesh.polygons,a.m):p.material_index=lookup[m]
    return mesh

prototypes={}
for b in D['buildings']:
    key=(b['floors'],b['roof'],b['tone'])
    if key not in prototypes:prototypes[key]=prototype(*key)
    ob=bpy.data.objects.new(b['id'],prototypes[key]);housing[b['district']].objects.link(ob)
    ob.location=b['position'];ob.rotation_euler.z=b['angle'];ob.scale=(b['width'],b['depth'],b['heightScale'])
    ob['building_id']=b['id'];ob['block_id']=b['block'];ob['floors']=b['floors'];ob['proposal']=True

# Ground follows the recorded coastline; it is not a rectangular plane across the bay.
g=Geo();coast=[[-30,360],*plan.SHORE,[1590,400]];columns=[]
for a,b in zip(coast,coast[1:]):
    n=max(1,math.ceil(math.dist(a,b)/7))
    columns.extend([[a[k]+(b[k]-a[k])*i/n for k in (0,1)] for i in range(n)])
columns.append(coast[-1]);rows=105
for p in columns:
    for j in range(rows):
        q=[p[0],p[1]+(1285-p[1])*j/(rows-1)];x,y=plan.position(q)
        g.v.append((x,y,plan.terrain_height((x,y))-.12))
for i in range(len(columns)-1):
    for j in range(rows-1):
        k=i*rows+j
        g.f.extend([(k,k+rows,k+rows+1),(k,k+rows+1,k+1)]);g.m.extend([GROUND,GROUND])
ground=g.build('Proposed four-tier terrain',terrain)
for face in ground.data.polygons:face.use_smooth=True
bpy.context.view_layer.update()
ground_bvh=BVHTree.FromObject(ground,bpy.context.evaluated_depsgraph_get())
def surface_height(p):
    hit=ground_bvh.ray_cast(Vector((p[0],p[1],1000)),Vector((0,0,-1)),2000)[0]
    return hit.z if hit is not None else plan.terrain_height(p)
parcel_index=plan.Spatial()
for building in D['buildings']:parcel_index.add(building['footprint'],plan.bounds(building['footprint']))
omitted_lane_pieces=0
a=Geo();a.box(0,0,-1.0,12000,12000,.5,WATER);a.build('Lake Azur water',terrain)
island=next(f for f in D['mapFeatures'] if f['kind']=='island')
a=Geo();poly=island['points'][:-1]
a.add([(x,y,1.0) for x,y in poly],[tuple(range(len(poly)))],GROUND);a.build('Tender Island',terrain)

def ribbon(path,width,mat,wall_height=0,col=streets,offset=.13,local_lane=False):
    global omitted_lane_pieces
    a=Geo()
    for p,q in zip(path,path[1:]):
        length=math.dist(p,q)
        if length<.01:continue
        n=max(1,math.ceil(length/12))
        for j in range(n):
            b=[p[k]+(q[k]-p[k])*j/n for k in (0,1)];e=[p[k]+(q[k]-p[k])*(j+1)/n for k in (0,1)]
            dx,dy=e[0]-b[0],e[1]-b[1];l=math.hypot(dx,dy);nx,ny=-dy/l*width/2,dx/l*width/2
            xy=[(b[0]-nx,b[1]-ny),(e[0]-nx,e[1]-ny),(e[0]+nx,e[1]+ny),(b[0]+nx,b[1]+ny)]
            if local_lane and (not all(plan.inside(p,plan.URBAN) for p in xy) or any(plan.overlaps(xy,parcel) for parcel in parcel_index.query(plan.bounds(xy)))):
                omitted_lane_pieces+=1;continue
            vs=[(x,y,surface_height((x,y))+offset) for x,y in xy]
            if wall_height:
                a.add(vs+[(x,y,z+wall_height) for x,y,z in vs],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)
            else:a.add(vs,[(0,1,2,3)],mat)
    return a

for feature in D['mapFeatures']:
    if feature['kind'] not in ('primary','secondary','wall','mole'):continue
    wall=feature['kind']=='wall'
    a=ribbon(feature['points'],feature['widthMProposal'],FORT if wall else ROAD,7.5 if wall else 0)
    ob=a.build('MAP '+feature['id'],streets);ob['source_id']=feature['sourceId'];ob['source_geometry']='observed generalized map line; width and elevation proposed'
for i,lane in enumerate(D['lanes']):
    a=ribbon(lane['points'],lane['width'],PAVING,offset=.16,local_lane=True)
    if a.v:a.build('Proposed passage '+str(i),streets)

# Retaining strips make the proposed tiers readable. Road corridors stay open.
retaining=0
bb=plan.bounds(D['urbanBoundary'])
for tier in range(3):
    y=bb[1]
    while y<bb[3]:
        p=[plan.tier_x(y,tier),y];q=[plan.tier_x(y+10,tier),y+10]
        roads=plan.ROADS.query(plan.bounds([p,q],22))
        clear=not any(plan.distance(p,a,b)<22 for a,b,w,name in roads if 'wall' not in name and 'shore' not in name)
        if plan.inside(p,plan.URBAN) and plan.inside(q,plan.URBAN) and plan.coast_distance(p)>150 and clear:
            a=ribbon([p,q],2.2,FORT,9.0,offset=-3.0);a.build(f'Proposed retaining tier {tier+1} {retaining}',streets);retaining+=1
        y+=10

# The three reviewed prototypes stay distinct from invented massing.
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(ROOT.parent/'assets/landmarks/landmarks_lod0.glb'))
imported={o.get('asset_id'):o for o in set(bpy.data.objects)-before if o.type=='MESH'}
for s in D['sites']:
    if s['id'] in imported:
        ob=imported[s['id']]
        for c in list(ob.users_collection):c.objects.unlink(ob)
        sites.objects.link(ob);ob.name=s['id'];ob.rotation_mode='XYZ'
        ob.location=s['position'];ob.rotation_euler=(0,0,s['angle']);ob.scale=(2,2,2)
        ob['source_ids']=json.dumps(s['sourceEvidence']);ob['shape_status']='reviewed prototype with proposed dimensions'
    else:
        ob=bpy.data.objects.new('Reserved '+s['label'],None);sites.objects.link(ob);ob.location=s['position'];ob.empty_display_type='CIRCLE';ob.empty_display_size=s['reservationRadiusMProposal'];ob.show_name=True
        ob['source_status']='reserved site; exact footprint not established'
        if s['id'] in ('majesty_hall','baruk_estate','simtal_estate','orr_estate'):
            a=Geo();a.box(0,0,0,36,26,12,WALL[3]);a.box(0,0,12,30,20,5,WALL[1]);a.box(0,0,17,31,21,.6,TRIM)
            proxy=a.build('PROXY '+s['id'],sites);proxy.location=s['position'];proxy['shape_status']='NAVRH proxy; not a finished landmark'

# Shared coarse tree meshes, kept out of the building count and demographic calculation.
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1)
temp=bpy.context.object;leafmesh=temp.data;leafmesh.materials.append(M[LEAF]);bpy.data.objects.remove(temp,do_unlink=True)
rng=random.Random(926)
treecount=0
for b in D['blocks']:
    if rng.random()>.34:continue
    x,y=b['centre'];z=plan.terrain_height((x,y))
    if not plan.inside((x,y),plan.URBAN):continue
    ob=bpy.data.objects.new('Courtyard crown '+str(treecount),leafmesh);green.objects.link(ob);ob.location=(x,y,z+5.0);ob.scale=(3.7,3.3,4.0);treecount+=1

scene.world=bpy.data.worlds.new('Overcast blue daylight');scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.25,.33,.40,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
light=bpy.data.lights.new('Sun','SUN');light.energy=2.8;light.angle=.12;light.color=(1,.93,.82)
ob=bpy.data.objects.new('Sun',light);scene.collection.objects.link(ob);ob.rotation_euler=Vector((.4,.7,-1.2)).to_track_quat('-Z','Y').to_euler()
scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=True
scene.render.resolution_percentage=100;scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=95
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.render.use_stamp=False

def camera(name,direction,resolution,width=None,target=None):
    data=bpy.data.cameras.new(name);data.type='ORTHO';data.clip_end=25000
    ob=bpy.data.objects.new(name,data);scene.collection.objects.link(ob)
    direction=Vector(direction).normalized()
    q=Quaternion((1,0,0,0)) if abs(direction.z-1)<1e-8 else (-direction).to_track_quat('-Z','Y')
    if target is None:
        pts=[Vector((x,y,plan.terrain_height((x,y)))) for x,y in D['urbanBoundary']+island['points']]
        local=[q.inverted()@p for p in pts]
        lo=[min(p[i] for p in local) for i in range(3)];hi=[max(p[i] for p in local) for i in range(3)]
        target=q@Vector([(a+b)/2 for a,b in zip(lo,hi)])
        width=max(hi[0]-lo[0],(hi[1]-lo[1])*resolution[0]/resolution[1])*1.10
    ob.location=Vector(target)+direction*9000;ob.rotation_euler=q.to_euler();data.ortho_scale=width
    return ob,resolution

overview=camera('City overview',(.36,-1,1.13),(2400,1600))
top=camera('North up plan',(0,0,1),(2000,1900))
dense=max((b for b in D['blocks'] if b['district']=='lakefront'),key=lambda b:b['count'])
x,y=dense['centre'];detail=camera('Courtyard district detail',(.65,-1,.95),(1700,1200),440,(x,y,plan.terrain_height((x,y))+12))
scene.camera=overview[0]
scene.render.resolution_x,scene.render.resolution_y=overview[1]
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'darujhistan-density.blend'),compress=False)
clean_blend(ROOT/'darujhistan-density.blend')
bpy.ops.export_scene.gltf(filepath=str(ROOT/'darujhistan-density.glb'),export_format='GLB',use_active_scene=True,export_extras=True,export_cameras=False,export_lights=False,export_texcoords=False,export_tangents=False)
report={'status':'BUILT','buildingInstances':len(D['buildings']),'sharedHouseMeshes':len(prototypes),'detailedLandmarks':list(imported),'retainingSegmentsProposal':retaining,'courtyardTrees':treecount,'omittedLocalLanePiecesAtBoundaryOrParcels':omitted_lane_pieces,'scene':scene.name,'geometryType':'shared exterior LOD meshes; interiors not modelled'}
(ROOT/'build-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
if '--render' in sys.argv:
    for (cam,res),name in [(overview,'city-density-overview.jpg'),(top,'city-density-north.jpg'),(detail,'city-density-detail.jpg')]:
        scene.camera=cam;scene.render.resolution_x,scene.render.resolution_y=res;scene.render.filepath=str(ROOT/name);bpy.ops.render.render(write_still=True);clean_preview(ROOT/name)
print('DENSITY_BUILD_COMPLETE',json.dumps(report))
