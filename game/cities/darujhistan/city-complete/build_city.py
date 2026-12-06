"""Build the complete exterior city from city-layout.json with Blender 4.0+.
Run after plan_city.py. --render renders the actual scene, not concept art.
"""
import bpy, collections, hashlib, json, math, random, sys
from pathlib import Path
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree

def optimize_glb(path,flat_names=(),collision_only=False):
    """Standard glTF: share identical accessor bytes and weld identical vertices.

    Positions, triangle order, colours, nodes and materials are preserved exactly.
    Flat meshes omit redundant normals: glTF then uses the same face normals.
    Collision meshes omit all shading attributes. No decoder extension is needed.
    """
    import struct,hashlib,copy
    raw=Path(path).read_bytes();jlen=struct.unpack_from('<I',raw,12)[0]
    doc=json.loads(raw[20:20+jlen]);binary=raw[28+jlen:]
    assert not any(doc.get(k) for k in ('animations','skins'))
    views=doc['bufferViews'];accessors=doc['accessors']
    formats={5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
    sizes={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    cache={}
    def records(index):
        if index in cache:return cache[index]
        a=accessors[index];assert 'sparse' not in a
        v=views[a['bufferView']];size=struct.calcsize('<'+formats[a['componentType']]*sizes[a['type']])
        start=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',size)
        rows=[binary[start+i*stride:start+i*stride+size] for i in range(a['count'])]
        assert all(len(r)==size for r in rows)
        cache[index]=rows;return rows
    blob=bytearray();new_views=[];new_accessors=[];view_cache={};accessor_cache={}
    def add(rows,template,target):
        data=b''.join(rows);key=(data,target)
        if key not in view_cache:
            blob.extend(b'\0'*((-len(blob))%4));view_cache[key]=len(new_views)
            new_views.append(dict(buffer=0,byteOffset=len(blob),byteLength=len(data),target=target));blob.extend(data)
        a={k:copy.deepcopy(v) for k,v in template.items() if k not in ('bufferView','byteOffset','count','sparse','name')}
        a.update(bufferView=view_cache[key],count=len(rows))
        key=json.dumps(a,sort_keys=True,separators=(',',':'))
        if key not in accessor_cache:accessor_cache[key]=len(new_accessors);new_accessors.append(a)
        return accessor_cache[key]
    digest=hashlib.sha256();removed=0;flat_names=set(flat_names)
    for mesh in doc['meshes']:
        for primitive in mesh['primitives']:
            assert primitive.get('mode',4)==4
            old=primitive['attributes'];attrs=dict(old)
            if collision_only:
                attrs={k:v for k,v in attrs.items() if k=='POSITION'}
            elif mesh.get('name') in flat_names:
                attrs.pop('NORMAL',None);attrs.pop('TANGENT',None)
            removed+=len(old)-len(attrs)
            keys=sorted(attrs);source={k:records(attrs[k]) for k in keys}
            if 'indices' in primitive:
                ia=accessors[primitive['indices']];fmt='<'+formats[ia['componentType']]
                indices=[struct.unpack(fmt,r)[0] for r in records(primitive['indices'])]
            else:indices=list(range(len(source['POSITION'])))
            lookup={};unique={k:[] for k in keys};remap=[]
            before=hashlib.sha256()
            for index in indices:
                key=tuple(source[k][index] for k in keys)
                before.update(b''.join(key))
                if key not in lookup:
                    lookup[key]=len(lookup)
                    for k,row in zip(keys,key):unique[k].append(row)
                remap.append(lookup[key])
            after=hashlib.sha256()
            for index in remap:after.update(b''.join(unique[k][index] for k in keys))
            assert before.digest()==after.digest(),'vertex/triangle data changed'
            digest.update(after.digest())
            primitive['attributes']={k:add(unique[k],accessors[attrs[k]],34962) for k in keys}
            component=5121 if len(lookup)<256 else 5123 if len(lookup)<65536 else 5125
            primitive['indices']=add([struct.pack('<'+formats[component],i) for i in remap],
                                     dict(componentType=component,type='SCALAR',min=[min(remap)],max=[max(remap)]),34963)
    for img in doc.get('images',[]):
        old_view=views[img['bufferView']];payload=binary[old_view.get('byteOffset',0):old_view.get('byteOffset',0)+old_view['byteLength']]
        blob.extend(b'\0'*((-len(blob))%4));img['bufferView']=len(new_views);new_views.append(dict(buffer=0,byteOffset=len(blob),byteLength=len(payload)));blob.extend(payload)
    doc['bufferViews']=new_views;doc['accessors']=new_accessors;blob.extend(b'\0'*((-len(blob))%4));doc['buffers']=[dict(byteLength=len(blob))]
    encoded=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode();encoded+=b' '*((-len(encoded))%4)
    result=struct.pack('<4sII',b'glTF',2,28+len(encoded)+len(blob))+struct.pack('<I4s',len(encoded),b'JSON')+encoded+struct.pack('<I4s',len(blob),b'BIN\0')+blob
    Path(path).write_bytes(result)
    return dict(originalBytes=len(raw),optimizedBytes=len(result),preservedVertexTriangleSha256=digest.hexdigest(),
                removedShadingAttributes=removed,positionsQuantized=False,requiresCompressionDecoder=False)

ROOT=Path(__file__).resolve().parent;CITY=ROOT.parent
sys.path.insert(0,str(ROOT));import plan_city as plan
import refine_city
sys.path.insert(0,str(CITY));from clean_render_metadata import clean,clean_blend,compact_glb
p=plan.p;D=json.loads((ROOT/'city-layout.json').read_text(encoding='utf-8'))
H=plan.HAR
D=refine_city.adapt_layout(D,p)
height=plan.load_height(D);rng=random.Random(D['seed'])
bpy.ops.wm.open_mainfile(filepath=str(CITY/'city-harbour/darujhistan-city-harbour.blend'))
scene=bpy.context.scene
scene.name='Darujhistan | complete exterior v1'
scene['status']='HRA / ADAPTACE; exterior v1; dimensions and non-map detail proposed'
scene['ordinary_buildings']=len(D['buildings'])

def collection(name):
    c=bpy.data.collections.new(name);scene.collection.children.link(c);return c

housemesh={o.data.name:o.data for o in scene.objects if o.get('building_id')}
landmark_mesh={n:bpy.data.objects[n].data for n in ('krul_temple','phoenix_inn','hinter_tower')}
# Remove superseded block layout, placeholders, coarse crowns and old roads.
for ob in list(scene.objects):
    if ob.get('building_id') or ob.name.startswith(('MAP ','Proposed passage','Proposed retaining','PROXY ','Reserved ','Courtyard crown')) or ob.name in landmark_mesh:
        bpy.data.objects.remove(ob,do_unlink=True)
housing={k:collection('CITY housing '+k) for k in p.DISTRICTS}
roads_col=collection('CITY streets and entrance steps')
fort_col=collection('CITY walls and open gates')
sites_col=collection('CITY landmarks and parks')
details_col=collection('CITY roof life and street fittings')
trees_col=collection('CITY vegetation')
collision=collection('COLLISION city exterior');collision.hide_render=True
M=[]
def mat(name,color,rough=.85,emission=0):
    m=bpy.data.materials.get(name)
    if m is None:
        m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(*color,1);bs.inputs['Roughness'].default_value=rough
        if emission:bs.inputs['Emission Color'].default_value=(*color,1);bs.inputs['Emission Strength'].default_value=emission
    M.append(m);return len(M)-1
STONE=mat('Finish sandstone',(.48,.43,.33));LIME=mat('Finish pale plaster',(.72,.65,.51))
TRIM=mat('Finish carved limestone',(.77,.71,.58));DARK=mat('Finish recess',(.075,.09,.085))
WOOD=mat('Finish old wood',(.23,.145,.075));IRON=mat('Finish iron',(.07,.10,.10),.5)
BRONZE=mat('Finish oxidised copper',(.13,.31,.27),.55);TILE=mat('Finish terracotta',(.43,.23,.15))
PAVE=mat('Finish paving',(.36,.34,.29));SAND=mat('Finish sand paths',(.51,.44,.30))
GAS=mat('Finish blue green gas',(.015,.72,.69),.5,8)
CLOTH=[mat('Finish linen '+str(i),c) for i,c in enumerate([(.66,.62,.49),(.31,.38,.38),(.48,.25,.19),(.20,.29,.26)])]
WATER=mat('Finish fountain water',(.08,.26,.27),.25)

class Geo:
    def __init__(self):self.v=[];self.f=[];self.m=[]
    def add(self,v,f,m):
        n=len(self.v);self.v.extend(v);self.f.extend(tuple(n+i for i in q) for q in f);self.m.extend([m]*len(f))
    def box(self,x,y,z,w,d,h,m):
        self.add([(x+a*w/2,y+b*d/2,z+c*h) for c in (0,1) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],
                 [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def cylinder(self,x,y,z,r,h,m,n=12,r2=None):
        r2=r if r2 is None else r2
        self.add([(x+rad*math.cos(i*math.tau/n),y+rad*math.sin(i*math.tau/n),z+zz) for rad,zz in ((r,0),(r2,h)) for i in range(n)],
                 [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
    def beam(self,a,b,r,m,n=5):
        a,b=Vector(a),Vector(b);t=(b-a).normalized();u=t.cross(Vector((0,0,1)))
        if u.length<.01:u=t.cross(Vector((0,1,0)))
        u.normalize();v=t.cross(u)
        self.add([tuple(q+r*(math.cos(i*math.tau/n)*u+math.sin(i*math.tau/n)*v)) for q in (a,b) for i in range(n)],
                 [tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
    def mesh(self,name):
        data=bpy.data.meshes.new(name);data.from_pydata(self.v,[],self.f);data.update()
        used=list(dict.fromkeys(self.m));lookup={m:i for i,m in enumerate(used)}
        for m in used:data.materials.append(M[m])
        for f,m in zip(data.polygons,self.m):f.material_index=lookup[m]
        return data
    def build(self,name,col,position=(0,0,0),angle=0):
        ob=bpy.data.objects.new(name,self.mesh(name));col.objects.link(ob);ob.location=position;ob.rotation_euler.z=angle;return ob

def inst(name,data,col,pos,angle=0,scale=(1,1,1)):
    o=bpy.data.objects.new(name,data);col.objects.link(o);o.location=pos;o.rotation_euler.z=angle;o.scale=scale;return o

# Consistent terrain grading. Harbour geometry and all observed shoreline anchors survive.
ground=bpy.data.objects['Proposed four-tier terrain']
for v in ground.data.vertices:v.co.z=height(v.co)-.12
ground.data.update()
cut_sides=refine_city.cut_ground(ground,D['playableOutline'])
side_ob=bpy.data.objects.new('CITY irregular cut sides',cut_sides);scene.collection.objects.link(side_ob)
water=bpy.data.objects['Lake Azur water'];water_mesh=bpy.data.meshes.new('Lake water within irregular cutout')
water_mesh.from_pydata([(x,y,-.5) for x,y in D['playableOutline']],[],[tuple(range(len(D['playableOutline'])))]);water_mesh.update()
for material in water.data.materials:water_mesh.materials.append(material)
water.data=water_mesh
for face in ground.data.polygons:face.use_smooth=False
ground.name='CITY terrain with graded street approaches'
bpy.context.view_layer.update()
ground_bvh=BVHTree.FromObject(ground,bpy.context.evaluated_depsgraph_get())
ground.data.calc_loop_triangles()
ground_index=p.Spatial(60)
for tri in ground.data.loop_triangles:
    vs=[list(ground.data.vertices[i].co) for i in tri.vertices]
    if abs(p.cross(vs[0],vs[1],vs[2]))>1e-8:ground_index.add(vs,p.bounds(vs))
analytic_height=height
def height(q):
    hit=ground_bvh.ray_cast(Vector((q[0],q[1],1000)),Vector((0,0,-1)),2000)[0]
    return hit.z if hit is not None else analytic_height(q)-.12
for b in D['buildings']:
    b['position'][2]=max(height(q) for q in b['footprint'])+.08
    b['door'][2]=height(b['door'])+.08
for s in D['sites']:s['position'][2]=height(s['position'])+.1
for g in D['gates']:g['position'][2]=height(g['position'])+.08
roadindex=p.Spatial()
for r in D['roads']:
    for a,b in zip(r['points'],r['points'][1:]):roadindex.add((a,b,r['width'],r['id']),p.bounds([a,b],r['width']/2+10))
parcels=p.Spatial()
for b in D['buildings']+H['warehouses']:parcels.add(b,p.bounds(b['footprint']))
def parcel_clear(poly):return not any(p.overlaps(poly,b['footprint']) for b in parcels.query(p.bounds(poly)))

def ribbon(path,width,geo,material=PAVE,offset=.09):
    for a,b in zip(path,path[1:]):
        length=math.dist(a,b)
        if length<.01:continue
        nx,ny=-(b[1]-a[1])/length*width/2,(b[0]-a[0])/length*width/2
        n=max(1,math.ceil(length/40))
        for j in range(n):
            s=[a[k]+(b[k]-a[k])*j/n for k in (0,1)];e=[a[k]+(b[k]-a[k])*(j+1)/n for k in (0,1)]
            xy=[(s[0]-nx,s[1]-ny),(e[0]-nx,e[1]-ny),(e[0]+nx,e[1]+ny),(s[0]+nx,s[1]+ny)]
            # Clip paving to the actual terrain triangles. Corner-only raycasts
            # can bridge across a ridge and bury the centre of a wide road.
            for tri in ground_index.query(p.bounds(xy)):
                poly=[q[:2] for q in tri]
                for u,v in zip(xy,xy[1:]+xy[:1]):
                    cnx,cny=v[1]-u[1],u[0]-v[0]
                    poly=plan.clip(poly,cnx,cny,cnx*u[0]+cny*u[1])
                    if len(poly)<3:break
                if len(poly)<3 or p.area(poly)<1e-7:continue
                ta,tb,tc=tri;den=p.cross(ta,tb,tc)
                vs=[]
                for q in poly:
                    u=p.cross(q,tb,tc)/den;v=p.cross(ta,q,tc)/den;w=1-u-v
                    vs.append((q[0],q[1],ta[2]*u+tb[2]*v+tc[2]*w+offset))
                if p.cross(vs[0],vs[1],vs[2])<0:vs.reverse()
                geo.add(vs,[tuple(range(len(vs)))],material)

roadgeo=collections.defaultdict(Geo)
for road_number,r in enumerate(D['roads']):
    key='observed' if r['source']=='map' else 'local'
    # Each roughly 400-unit area is its own render/collision chunk.
    c=r['points'][0];key+=f'-{math.floor(c[0]/400)}-{math.floor(c[1]/400)}'
    ribbon(r['points'],r['width'],roadgeo[key],offset=.09+road_number*.00004)
for key,g in roadgeo.items():g.build('ROAD '+key,roads_col)

medina_meshes,architecture_report=refine_city.import_medina_lods(scene,details_col)
# The harbour passage explicitly describes broad single-storey buildings (GOTM 405).
for warehouse in H['warehouses']:
    # Harbour v1 stores footprint corners and transform scale, not width/depth.
    # Derive the available parcel from its actual oriented edges.
    footprint=warehouse['footprint']
    reserved_width=math.dist(footprint[0],footprint[1])
    reserved_depth=math.dist(footprint[1],footprint[2])
    scale=min(1.05,reserved_width*D['worldXYScale']/10.4,reserved_depth*D['worldXYScale']/5.6)
    warehouse.update(floors=1,width=9.6*scale/D['worldXYScale'],depth=4.8*scale/D['worldXYScale'])
    warehouse.update(asset='medina_storehouse_low1',modelScale=scale,roofHeight=2.8*scale)
    warehouse['footprint']=p.rect(warehouse['position'],warehouse['width'],warehouse['depth'],warehouse['angle'])
    warehouse['position'][2]=max(height(q) for q in warehouse['footprint'])+.08
    ob=bpy.data.objects.get(warehouse['id'])
    if ob is not None:
        ob.data=medina_meshes['medina_storehouse_low1'];ob.location=warehouse['position'];ob.scale=(scale/D['worldXYScale'],scale/D['worldXYScale'],scale)
        ob['asset_id']='medina_storehouse_low1';ob['floors']=1;ob['source_evidence']='GOTM PDF 405; broad one-storey harbour buildings'
D['warehouses']=H['warehouses']
roofmeshes={};facademeshes={};stepgeo=Geo();foundationgeo=Geo();collgeo=collections.defaultdict(Geo)
for b in D['buildings']:
    data=medina_meshes[b['asset']];scale=b['modelScale']
    ob=inst(b['id'],data,housing[b['district']],b['position'],b['angle'],(scale/D['worldXYScale'],scale/D['worldXYScale'],scale))
    ob['building_id']=b['id'];ob['floors']=b['floors'];ob['block_id']=b['block'];ob['asset_id']=b['asset'];ob['lod']='city-medium'
    ob['source_asset']=b['assetSource']
    bottom=min(height(q) for q in b['footprint'])-.35;top=b['position'][2]-.01
    foundationgeo.add([(x,y,z) for z in (bottom,top) for x,y in b['footprint']],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
    # Door threshold and a complete flight of risers to the lane, no floating door.
    a,z=b['access'],b['position'][2];n=max(1,math.ceil(max(0,z-b['door'][2])/.22))
    theta=b['angle'];tx,ty=math.cos(theta),math.sin(theta);nx,ny=-ty,tx
    lane,door=a;distance=math.dist(lane,door)
    for j in range(n):
        t=(j+.5)/n;x=lane[0]+(door[0]-lane[0])*t;y=lane[1]+(door[1]-lane[1])*t
        top=b['door'][2]+(z-b['door'][2])*(j+1)/n
        corners=p.rect([x,y],2.2,distance/n+.02,theta)
        bottom=min(height((x,y))-.3,top-.12)
        stepgeo.add([(u,v,w) for w in (bottom,top) for u,v in corners],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
    # Authored solid building shell collider; windows/doors are visual closed facades.
    cg=collgeo[(math.floor(b['position'][0]/400),math.floor(b['position'][1]/400))]
    bot=min(height(q) for q in b['footprint'])-.5;top=z+b['roofHeight']+.8
    cg.add([(x,y,w) for w in (bot,top) for x,y in b['footprint']],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
    if False: # Roof details are already part of the authored medina assets.
        variant=b['tone']%4
        if variant not in roofmeshes:
            g=Geo()
            for x in (-3.5,3.5):g.cylinder(x,0,0,.045,2.1,WOOD,5)
            g.beam((-3.5,0,2.1),(3.5,0,2.1),.018,WOOD,4)
            for i in range(4):
                x=-2.7+i*1.6
                g.add([(x,0,1.9),(x+1,0,1.9),(x+.95,.2,.6),(x+.1,.12,.65)],[(0,1,2,3)],CLOTH[(i+variant)%4])
            g.box(3,3,0,1.4,1.4,.7,STONE);roofmeshes[variant]=g.mesh('Roof laundry '+str(variant))
        inst('ROOF '+b['id'],roofmeshes[variant],details_col,(b['position'][0],b['position'][1],z+(3.8+(b['floors']-1)*3.1)*b['heightScale']+.3),theta)
stepgeo.build('ACCESS all house entrance flights',roads_col)
foundationgeo.build('ACCESS stone building foundations',roads_col)
for b in H['warehouses']:
    cg=collgeo[(math.floor(b['position'][0]/400),math.floor(b['position'][1]/400))]
    bot=min(height(q) for q in b['footprint'])-.5;top=b['position'][2]+b['roofHeight']+.8
    cg.add([(x,y,z) for z in (bot,top) for x,y in b['footprint']],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
for key,g in collgeo.items():g.build('COL housing '+str(key),collision)
print('HOUSES',len(D['buildings']),flush=True)

# Rounded towers, parapets, crenels and open stone archways.
def gate_mesh(kind,width):
    g=Geo()
    for y in (-width/2-2,width/2+2):
        g.box(0,y,-.6,7,4,10,STONE);g.box(0,y,9.4,7.6,4.6,.6,TRIM)
        for x in (-2.8,0,2.8):g.box(x,y,10,1.1,4.6,1,STONE)
        for x in (-3.55,3.55):g.box(x,y,4.3,.07,1,2,DARK)
    # Arch rises across local Y, through-passage follows local X.
    n=12;r=width/2;spring=4.4
    for j in range(n):
        a=j*math.pi/n;b=(j+1)*math.pi/n
        yz=[(r*math.cos(a),spring+r*math.sin(a)),(r*math.cos(b),spring+r*math.sin(b)),
            ((r+1)*math.cos(b),spring+(r+1)*math.sin(b)),((r+1)*math.cos(a),spring+(r+1)*math.sin(a))]
        g.add([(x,y,z) for x in (-2,2) for y,z in yz],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],TRIM)
    for side in (-1,1):
        # Open leaves rest along the sides; portcullis is visibly raised.
        g.box(0,side*(width/2-.15),0,3.5,.20,4.2,WOOD if kind=='wood' else IRON)
    if kind=='iron':
        for j in range(9):g.box(.15,-width/2+.35+j*(width-.7)/8,7.1,.12,.12,2.2,IRON)
    return g.mesh('Gate '+kind+' '+str(width))
gatecache={}
for g in D['gates']:
    kind='wood' if g['tier']==2 else 'iron';key=(kind,g['width'])
    if key not in gatecache:gatecache[key]=gate_mesh(*key)
    ob=inst(g['id'],gatecache[key],fort_col,g['position'],g['angle']);ob['gate_id']=g['id'];ob['state']='open; visual gate assembly'

wallgeo=Geo();towergeo=Geo();outergates=[]
def wall_segment(a,b,width,h,crenels=True):
    length=math.dist(a,b);n=max(1,math.ceil(length/6))
    for i in range(n):
        c=[a[k]+(b[k]-a[k])*(i+.5)/n for k in (0,1)]
        if any(p.distance(c,x,y)<w/2+5 for x,y,w,name in roadindex.query(p.bounds([c],16))):continue
        if not parcel_clear(p.rect(c,length/n+.1,width,math.atan2(b[1]-a[1],b[0]-a[0]))):continue
        theta=math.atan2(b[1]-a[1],b[0]-a[0]);foot=p.rect(c,length/n+.2,width,theta);z=min(height(q) for q in foot)-.5
        wallgeo.add([(x,y,w) for w in (z,z+h) for x,y in foot],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
        if crenels:
            for t in (.15,.65):
                q=[a[k]+(b[k]-a[k])*(i+t)/n for k in (0,1)];f=p.rect(q,1.1,width+.1,theta)
                wallgeo.add([(x,y,w) for w in (z+h,z+h+1.15) for x,y in f],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
for f in D['mapFeatures']:
    if f['kind']!='wall':continue
    for a,b in zip(f['points'],f['points'][1:]):wall_segment(a,b,3.6,9)
    for c in f['points'][1:-1]:
        if any(p.distance(c,a,b)<w/2+9 for a,b,w,n in roadindex.query(p.bounds([c],18))):continue
        towergeo.cylinder(c[0],c[1],height(c)-1,5.2,13,STONE,12)
        towergeo.cylinder(c[0],c[1],height(c)+12,5.7,.7,TRIM,12)
for t in (1,2):
    bb=p.bounds(p.URBAN)
    for y in range(math.ceil(bb[1]),math.floor(bb[3]),6):
        a=[p.tier_x(y,t),y];b=[p.tier_x(y+6,t),y+6]
        if p.inside(a,p.URBAN) and p.inside(b,p.URBAN) and p.coast_distance(a)>75:
            wall_segment(a,b,2.7,7.5)
wallgeo.build('FORT articulated walls and parapets',fort_col);towergeo.build('FORT perimeter towers',fort_col)
# The observed mole lies in the lake; its height is independent of land grading.
g=Geo()
for f in D['mapFeatures']:
    if f['kind']!='mole':continue
    for a,b in zip(f['points'],f['points'][1:]):
        c=[(a[k]+b[k])/2 for k in (0,1)];theta=math.atan2(b[1]-a[1],b[0]-a[0]);foot=p.rect(c,math.dist(a,b)+1,8,theta)
        g.add([(x,y,z) for z in (-2,1.6) for x,y in foot],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],STONE)
g.build('MAP mole breakwater',fort_col)
print('FORTIFICATIONS',len(D['gates']),flush=True)

# Distinct completed exteriors replace every reserved landmark proxy.
def facade(g,w,d,h,floors=3):
    g.box(0,0,-1,w,d,h+1,LIME);g.box(0,0,h,w+.8,d+.8,.4,TRIM)
    for z in range(4,int(h),4):
        g.box(0,0,z,w+.2,d+.2,.18,TRIM)
        for x in range(-int(w/2)+3,int(w/2)-1,4):
            for y in (-d/2-.025,d/2+.025):g.box(x,y,z+.7,1.3,.08,2,DARK)
        for y in range(-int(d/2)+3,int(d/2)-1,4):
            for x in (-w/2-.025,w/2+.025):g.box(x,y,z+.7,.08,1.3,2,DARK)
    for x in (-w/2,w/2):g.box(x,0,h+.4,.55,d,1,STONE)
    for y in (-d/2,d/2):g.box(0,y,h+.4,w,.55,1,STONE)
    g.box(0,-d/2-.06,0,3,.12,4,WOOD)

landmarks=[]
for s in D['sites']:
    ident=s['id'];pos=s['position'];angle=s.get('angle',0)
    if ident in landmark_mesh:
        inst(ident,landmark_mesh[ident],sites_col,pos,angle,(2,2,2));landmarks.append(ident);continue
    if ident=='borthen_park':continue
    g=Geo()
    if ident=='majesty_hall':
        facade(g,52,32,19)
        g.box(0,3,19.5,32,23,5,LIME);g.box(0,3,24.5,33,24,.7,TRIM)
        for x in range(-24,25,6):
            g.cylinder(x,-22,0,.75,12,TRIM,10);g.box(x,-22,11.8,2,2,.6,TRIM)
        g.box(0,-22,12.4,52,6,1.5,STONE)
        g.add([(-27,-25,14),(27,-25,14),(0,-25,23),(-27,-19,14),(27,-19,14),(0,-19,23)],[(0,1,2),(5,4,3),(0,3,4,1),(0,2,5,3),(1,4,5,2)],TRIM)
        for i in range(7):g.box(0,-29+i*.9,-.7+i*.1,54-i*.5,1.05,.8,STONE)
    elif ident=='despot_barbican':
        for x in (-7.5,7.5):g.box(x,0,-2,7,11,13,STONE)
        g.box(0,0,10,22,12,3,STONE)
        for x in (-9,-5,5,9):g.box(x,-5.55,3,.16,.08,3,DARK)
    elif ident=='quips_bar':
        facade(g,19,12,7,2)
        g.add([(-10,-6,7),(10,-6,7),(10,7,9),(-10,7,9)],[(0,1,2,3)],WOOD)
        g.box(-5,-6.8,2,4,1.6,.2,WOOD);g.box(5,-6.8,2,4,1.6,.2,WOOD)
        for x in (-7,0,7):g.box(x,-8,0,.18,.18,3.5,WOOD)
        g.add([(-10,-6.2,4),(10,-6.2,4),(10,-9,3.5),(-10,-9,3.5)],[(0,1,2,3)],CLOTH[2])
    else:
        facade(g,29,20,12 if ident=='orr_estate' else 16)
        if ident=='baruk_estate':
            g.cylinder(11,5,16,5.4,6,STONE,12);g.cylinder(11,5,22,6,4,BRONZE,16,0)
        elif ident=='simtal_estate':
            for x in (-17,17):g.box(x,4,0,6,22,10,LIME);g.box(x,4,10,6.6,22.6,.6,TRIM)
            for x in range(-12,13,4):g.cylinder(x,-15,0,.45,8,TRIM,8)
            g.box(0,-15,8,28,5,.5,TRIM)
        else:g.box(11,5,12,8,8,5,LIME);g.cylinder(11,5,17,6,4,TILE,4,0)
        # Garden enclosure has a real opening on its front side.
        for x in (-24,24):g.box(x,0,-.3,1,48,3.4,STONE)
        g.box(0,24,-.3,48,1,3.4,STONE)
        for x in (-14,14):g.box(x,-24,-.3,20,1,3.4,STONE)
        g.cylinder(-11,13,0,4,.5,STONE,16);g.cylinder(-11,13,.5,3.6,.1,WATER,16);g.cylinder(-11,13,.5,.5,2.3,TRIM,8)
    ob=g.build(ident,sites_col,pos,angle);ob['landmark_id']=ident;ob['geometry_status']='proposed exterior informed by cited records; not an exact reconstruction';landmarks.append(ident)
print('LANDMARKS',landmarks,flush=True)

# Actual tree asset library, with trunks and irregular crowns.
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(CITY/'assets/vegetation/variants/vegetation_variants_lod1.glb'))
treelib={}
for ob in set(bpy.data.objects)-before:
    if ob.type=='MESH' and ob.name.startswith('tree_'):treelib[ob.name]=ob.data
    bpy.data.objects.remove(ob,do_unlink=True)
# Preserve the traced island edge and give the interior a low, irregular crown.
island=next(f for f in D['mapFeatures'] if f['kind']=='island')['points'][:-1]
ic=[sum(q[k] for q in island)/len(island) for k in (0,1)]
io=bpy.data.objects.get('Tender Island')
if io:bpy.data.objects.remove(io,do_unlink=True)
g=Geo();g.add([(x,y,.85) for x,y in island]+[(ic[0],ic[1],5.5)],[(i,(i+1)%len(island),len(island)) for i in range(len(island))],SAND)
g.build('Tender Island traced shoreline',sites_col)
ib=p.bounds(island)
for i in range(90):
    q=[rng.uniform(ib[0],ib[2]),rng.uniform(ib[1],ib[3])]
    if not p.inside(q,island):continue
    z=.85
    for a,b in zip(island,island[1:]+island[:1]):
        if p.inside(q,[a,b,ic]):
            denom=p.cross(a,b,ic)
            z=.85+4.65*p.cross(a,b,q)/denom;break
    sc=rng.uniform(1.4,2.2);inst(f'ISLAND tree {i:03d}',rng.choice(list(treelib.values())),trees_col,(*q,z),rng.random()*math.tau,(sc,sc,sc))
treecount=0
def tree(q,scale=1.5):
    global treecount
    if not p.inside(q,p.URBAN):return
    if any(p.inside(q,b['footprint']) for b in parcels.query(p.bounds([q],3))):return
    if any(p.distance(q,a,b)<w/2+1.8 for a,b,w,n in roadindex.query(p.bounds([q],12))):return
    data=rng.choice(list(treelib.values()));treecount+=1
    inst(f'TREE {treecount:04d}',data,trees_col,(*q,height(q)),rng.random()*math.tau,(scale,scale,scale))
for cell in D['blocks']:
    if not cell['buildingIds']:continue
    c=cell['centre']
    for j in range(rng.randint(1,4)):tree([c[0]+rng.uniform(-13,13),c[1]+rng.uniform(-13,13)],rng.uniform(1.3,2.1))
parkpaths=Geo();parkprops=Geo()
for s in D['sites']:
    if s['id'] not in ('borthen_park','majesty_hall','baruk_estate','simtal_estate','orr_estate','hinter_tower'):continue
    c=s['position'][:2];radius=s['reservationRadiusMProposal']-7
    if s['id'] in ('borthen_park','majesty_hall'):
        path=[[c[0]+radius*math.cos(i*math.tau/48),c[1]+radius*math.sin(i*math.tau/48)] for i in range(49)]
        ribbon(path,3,parkpaths,SAND)
        if s['id']=='borthen_park':
            for a in range(4):ribbon([c,path[a*12]],3,parkpaths,SAND)
            parkprops.cylinder(c[0],c[1],height(c),6,.7,TRIM,24)
            parkprops.cylinder(c[0],c[1],height(c)+.7,5.4,.08,WATER,24)
            parkprops.cylinder(c[0],c[1],height(c)+.7,.8,3,TRIM,12)
    for i in range(35 if radius>50 else 9):
        t=rng.random()*math.tau;r=rng.uniform(radius*.72,radius)
        tree([c[0]+r*math.cos(t),c[1]+r*math.sin(t)],rng.uniform(1.6,2.4))
parkpaths.build('PARK sand paths',sites_col);parkprops.build('PARK fountain',sites_col)

# Street lamps have copper supply pipes, iron cages and blue-green gas.
g=Geo();g.cylinder(0,0,0,.10,4.5,IRON,7);g.cylinder(.15,0,0,.045,4.3,BRONZE,6)
g.beam((0,0,4.5),(.6,0,4.5),.07,IRON);g.cylinder(.6,0,4,.32,.6,GAS,8)
for a in range(4):
    t=a*math.pi/2;g.beam((.6+.34*math.cos(t),.34*math.sin(t),3.9),(.6+.34*math.cos(t),.34*math.sin(t),4.8),.025,IRON)
g.cylinder(.6,0,4.65,.43,.3,IRON,8,0);lampmesh=g.mesh('Blue gas lamp and copper feed')
lamps=[]
for r in D['roads']:
    if r['source']!='map' and not r['id'].startswith(('GATE','TRADE')):continue
    for a,b in zip(r['points'],r['points'][1:]):
        length=math.dist(a,b);n=int(length/34)
        for i in range(n):
            t=(i+.5)/max(1,n);nx,ny=-(b[1]-a[1])/length,(b[0]-a[0])/length
            q=[a[0]+(b[0]-a[0])*t+nx*(r['width']/2+.45),a[1]+(b[1]-a[1])*t+ny*(r['width']/2+.45)]
            if not p.inside(q,p.URBAN) or not parcel_clear(p.rect(q,.8,.8,0)):continue
            pos=q+[height(q)];inst(f'GAS {len(lamps):04d}',lampmesh,details_col,pos,math.atan2(ny,nx));lamps.append(pos)

# Market furniture belongs inside courts, away from public street clearance.
g=Geo()
for x in (-2,2):
    for y in (-1.3,1.3):g.box(x,y,0,.13,.13,2.7,WOOD)
g.box(0,0,.7,3.8,2,.18,WOOD)
g.add([(-2.2,-1.6,2.8),(2.2,-1.6,2.8),(2.2,1.6,2.6),(-2.2,1.6,2.6)],[(0,1,2,3)],CLOTH[2])
for x in (-1,0,1):g.box(x,0,.9,.7,.7,.45,WOOD)
stallmesh=refine_city.import_single_asset(CITY/'assets/builder-kit/models/stall_market_canopy.glb');stallmesh.name='Authored medina market canopy';stalls=0
for cell in D['blocks']:
    if len(cell['buildingIds'])<4 or rng.random()>.25:continue
    for i in range(3):
        q=[cell['centre'][0]+(i-1)*6,cell['centre'][1]+5]
        if parcel_clear(p.rect(q,5,4,0)):
            ob=inst(f'MARKET {stalls:03d}',stallmesh,details_col,(*q,height(q)),rng.uniform(-.3,.3),(1/D['worldXYScale'],1/D['worldXYScale'],1));ob['asset_id']='stall_market_canopy';ob['market_role']='courtyard stall';stalls+=1

# Quip's squatter shacks use driftwood and salvaged hull planks (GOTM 372–373).
# Place proposed clusters in available courts near the bar and Gadrobi; never on
# a street centreline. These do not assert exact undocumented individual plots.
shackmeshes=[]
for variant in range(3):
    sg=Geo();w=6.2+variant*.45;depth=5.1;h=2.8+variant*.16
    sg.box(0,0,-.12,w,depth,.16,WOOD)
    for i in range(17):
        x=-w/2+(i+.5)*w/17
        for side in (-1,1):
            if side==-1 and abs(x)<.7:continue
            sg.box(x,side*depth/2,0,w/17-.035,.13,h+(i%3)*.035,WOOD if i%4 else STONE)
    for side in (-1,1):
        for i in range(13):sg.box(side*w/2,-depth/2+(i+.5)*depth/13,0,.13,depth/13-.03,h,WOOD)
    for i in range(13):
        x=-w/2+(i+.5)*w/13
        sg.add([(x-w/26,-depth/2-.25,h+.10),(x+w/26,-depth/2-.25,h+.10),(x+w/26,depth/2+.25,h+.65),(x-w/26,depth/2+.25,h+.65)],[(0,1,2,3)],WOOD if i%4 else CLOTH[variant])
    sg.box(0,-depth/2+.10,0,1.3,.12,2.1,DARK)
    sg.box(w/2-.6,-depth/2-.15,1.4,.7,.14,.55,DARK)
    sg.beam((-w/2,-depth/2-.15,.3),(w/2,-depth/2-.15,2.4),.09,WOOD)
    shackmeshes.append(sg.mesh('Salvaged plank shack '+str(variant)))
slums=[];slum_index=p.Spatial();quip=next(s for s in D['sites'] if s['id']=='quips_bar')['position']
chosen=sorted(D['blocks'],key=lambda c:math.dist(c['centre'],quip[:2]))[:6]
chosen+=rng.sample([c for c in D['blocks'] if p.district(c['centre'])=='gadrobi' and c not in chosen],min(16,sum(p.district(c['centre'])=='gadrobi' for c in D['blocks'])))
for court in chosen:
    zone='quip-wall' if math.dist(court['centre'],quip[:2])<260 else 'gadrobi-courts'
    for j in range(12):
        q=[court['centre'][0]+rng.uniform(-23,23),court['centre'][1]+rng.uniform(-23,23)];angle=rng.uniform(-.6,.6)
        footprint=p.rect(q,8.2,6.6,angle)
        if not all(p.inside(pt,p.URBAN) for pt in footprint) or not parcel_clear(footprint):continue
        if any(p.overlaps(footprint,poly) for poly in slum_index.query(p.bounds(footprint))):continue
        if any(p.distance(q,a,b)<w/2+6 for a,b,w,n in roadindex.query(p.bounds(footprint,8))):continue
        if any(math.dist(q,s['position'][:2])<s['reservationRadiusMProposal']+4 for s in D['sites']):continue
        slum_index.add(footprint,p.bounds(footprint));variant=len(slums)%3;z=max(height(pt) for pt in footprint)
        ident=f'SLUM-{len(slums)+1:04d}';ob=inst(ident,shackmeshes[variant],housing['gadrobi'],(*q,z),angle)
        ob['slum_id']=ident;ob['slum_area']=zone;ob['source_evidence']='GOTM PDF 372-373; TTH PDF 156 (general Gadrobi slums)';ob['floors']=1
        slums.append(dict(id=ident,zone=zone,position=q+[z],angle=angle,floors=1,footprint=footprint,sourceEvidence=['ENV-GOTM-373','ENV-TTH-156'],placementStatus='proposed court position'))
        cg=collgeo[('slum',len(slums))];cg.add([(x,y,zz) for zz in (z-.2,z+2.9) for x,y in footprint],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],WOOD);cg.build('COL '+ident,collision)
D['slums']=slums

# Full static collision export: terrain, steps, road tops, house boxes, open gate
# geometry, named landmarks and harbour decks. Water and tiny decoration excluded.
collision_sources=[ground]+list(roads_col.objects)+list(fort_col.objects)+list(sites_col.objects)
for ob in collision_sources:
    if ob.type!='MESH':continue
    co=inst('COL '+ob.name,ob.data,collision,ob.location,ob.rotation_euler.z,ob.scale)
    co['collision_role']='static_triangle_mesh'
# Recalibrate the proposal's horizontal map scale to authored house dimensions.
# Preserve the observed source XY in city-layout.json; runtime coordinates use
# the explicit worldXYScale. House prototypes finish with UNIFORM scale.
for ob in scene.objects:
    if ob.type!='MESH':continue
    ob.location.x*=D['worldXYScale'];ob.location.y*=D['worldXYScale']
    ob.scale.x*=D['worldXYScale'];ob.scale.y*=D['worldXYScale']
    if ob.name.startswith(('TREE ','ISLAND tree')):ob.scale.z*=D['worldXYScale']
bpy.context.view_layer.update()
# Harbor colliders already present in the input scene.
harcol=bpy.data.collections.get('COLLISION harbour only - separate export')
if harcol:harcol.hide_viewport=False
collision.hide_viewport=False
bpy.ops.object.select_all(action='DESELECT')
for ob in collision.objects:ob.select_set(True)
if harcol:
    for ob in harcol.objects:ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(ROOT/'darujhistan-collision.glb'),export_format='GLB',use_selection=True,export_materials='NONE',export_extras=True,export_cameras=False,export_lights=False)
collision_pack=optimize_glb(ROOT/'darujhistan-collision.glb',collision_only=True)
collision.hide_viewport=True
if harcol:harcol.hide_viewport=True
bpy.ops.object.select_all(action='DESELECT')
visible=[o for o in scene.objects if o.type=='MESH' and not any(c.name.startswith('COLLISION') for c in o.users_collection)]
for ob in visible:ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(ROOT/'darujhistan-city.glb'),export_format='GLB',use_selection=True,export_extras=True,export_cameras=False,export_lights=False,export_texcoords=True)
compact_glb(ROOT/'darujhistan-city.glb')
flat_names={ob.data.name for ob in visible if not any(poly.use_smooth for poly in ob.data.polygons) and not ob.data.has_custom_normals}
visual_pack=optimize_glb(ROOT/'darujhistan-city.glb',flat_names=flat_names)
print('EXPORTED',len(visible),'meshes',flush=True)

def camera(name,target,vector,width,res):
    data=bpy.data.cameras.new(name);data.type='ORTHO';data.clip_end=25000;data.ortho_scale=width
    ob=bpy.data.objects.new(name,data);scene.collection.objects.link(ob)
    ob.location=Vector(target)+Vector(vector).normalized()*8000
    ob.rotation_euler=Quaternion((1,0,0,0)).to_euler() if vector==(0,0,1) else (Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
    return ob,res
overview=(bpy.data.objects['City overview'],(2400,1600))
top=(bpy.data.objects['North up plan'],(2200,2100))
cell=min((c for c in D['blocks'] if len(c['buildingIds'])>10),key=lambda c:math.dist(c['centre'],[0,0]))
c=cell['centre'];district=camera('Finished district',(*c,height(c)+10),(.45,-1,.85),310,(1800,1300))
krul=next(s for s in D['sites'] if s['id']=='krul_temple')
landview=camera('Temple district',krul['position'],(.6,-1,.75),220,(1800,1300))
gate=D['gates'][6];gateview=camera('Tier gate and approaches',gate['position'],(-1,-.8,.65),160,(1800,1300))
scene.render.engine='CYCLES';scene.cycles.samples=24;scene.cycles.use_denoising=True
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=93;scene.render.resolution_percentage=100;scene.render.use_stamp=False
scene.camera=overview[0];scene.render.resolution_x,scene.render.resolution_y=overview[1]
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'darujhistan-city.blend'),compress=False);clean_blend(ROOT/'darujhistan-city.blend')
report=dict(status='BUILT',ordinaryBuildings=len(D['buildings']),harbourWarehouses=len(H['warehouses']),landmarkExteriors=landmarks,
            transferOptimization=dict(visual=visual_pack,collision=collision_pack),architecture=architecture_report,refinement=D['refinement'],
            totalBuildingObjects=len(D['buildings'])+len(H['warehouses'])+len(landmarks)+len(slums),slumShacks=len(slums),ordinaryFloorHistogram=dict(collections.Counter(b['floors'] for b in D['buildings'])),woodenGates=12,ironGates=12,tradeRamps=5,
            courtyardAndParkTrees=treecount,islandTrees=sum(o.name.startswith('ISLAND tree') for o in trees_col.objects),gasLamps=len(lamps),marketStalls=stalls,roofLaundryInstances=sum(o.name.startswith('ROOF ') for o in details_col.objects),
            visibleMeshObjects=len(visible),uniqueVisibleMeshes=len(set(o.data for o in visible)),
            limitations=D['limits']+['Static triangle colliders supplied; engine capsule traversal and engine navmesh baking remain integration work.',
              'Tier walls preserve additional mapped street openings. The 24 gate assemblies are not proof of the complete book topology.'])
(ROOT/'build-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(ROOT/'city-layout.json').write_text(json.dumps(D,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
(ROOT/'scene-placements.json').write_text(json.dumps(dict(buildings=[dict(id=b['id'],position=[b['position'][0]*D['worldXYScale'],b['position'][1]*D['worldXYScale'],b['position'][2]],angle=b['angle'],scale=[b['modelScale']]*3,door=[b['door'][0]*D['worldXYScale'],b['door'][1]*D['worldXYScale'],b['door'][2]]) for b in D['buildings']],sites=D['sites'],gates=D['gates'],siteAndGateCoordinates='source map XY / Blender Z-up; worldXYScale applies to XY',worldXYScale=D['worldXYScale'],heightSource='raycast against the exported terrain mesh'),separators=(',',':'))+'\n',encoding='utf-8')
if '--render' in sys.argv:
    for (cam,res),name in [(overview,'city-overview.jpg'),(top,'city-north.jpg'),(district,'city-district.jpg'),(landview,'temple-district.jpg'),(gateview,'tier-gate.jpg')]:
        scene.camera=cam;scene.render.resolution_x,scene.render.resolution_y=res;scene.render.filepath=str(ROOT/name)
        bpy.ops.render.render(write_still=True);clean(ROOT/name);print('RENDERED',name,flush=True)
print('CITY_EXTERIOR_BUILD_COMPLETE',json.dumps(report),flush=True)
