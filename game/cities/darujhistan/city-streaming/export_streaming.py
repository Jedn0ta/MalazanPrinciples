"""Build a static, engine-neutral, referenced city. Python 3.10+, no packages.

Source GLBs are authoring inputs only. Runtime starts at world.json, never at
the complete GLB. Geometry bytes, triangle winding, materials and TRS survive.
Large static meshes are partitioned by triangle centroid; actual AABBs (not
nominal cells) control loading, so boundary triangles cannot disappear.
"""
import collections, copy, hashlib, itertools, json, math, re, struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'city-complete'
CELL = 512
FORMATS = {5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
COMPONENTS = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}

def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

def identifier(name):
    return re.sub('[^a-z0-9_-]+','-',name.lower()).strip('-')+'-'+hashlib.sha256(name.encode()).hexdigest()[:8]

def bounds(points):
    points=list(points)
    return [[min(p[k] for p in points) for k in range(3)], [max(p[k] for p in points) for k in range(3)]]

def merge_bounds(boxes):
    return bounds(p for box in boxes for p in box)

def matrix(node):
    if 'matrix' in node:return node['matrix']
    x,y,z,w=node.get('rotation',[0,0,0,1]);sx,sy,sz=node.get('scale',[1,1,1]);t=node.get('translation',[0,0,0])
    return [(1-2*(y*y+z*z))*sx,2*(x*y+z*w)*sx,2*(x*z-y*w)*sx,0,
            2*(x*y-z*w)*sy,(1-2*(x*x+z*z))*sy,2*(y*z+x*w)*sy,0,
            2*(x*z+y*w)*sz,2*(y*z-x*w)*sz,(1-2*(x*x+y*y))*sz,0,*t,1]

def transform(p,m):return [sum(m[c*4+r]*p[c] for c in range(3))+m[12+r] for r in range(3)]
def world_bounds(box,node):return bounds(transform(p,matrix(node)) for p in itertools.product(*zip(*box)))
def cell_for(p):return (math.floor(p[0]/CELL),math.floor(p[2]/CELL))
def cell_id(cell):return f'cell_{cell[0]}_{cell[1]}'
def yup(p):return [p[0],p[2],-p[1]]

class GLB:
    def __init__(self,path):
        raw=Path(path).read_bytes();magic,version,total=struct.unpack_from('<4sII',raw)
        assert (magic,version,total)==(b'glTF',2,len(raw))
        length=struct.unpack_from('<I',raw,12)[0]
        self.doc=json.loads(raw[20:20+length]);self.binary=raw[28+length:];self.cache={}
        assert not any(self.doc.get(k) for k in ('animations','skins'))
    def rows(self,index):
        if index in self.cache:return self.cache[index]
        a=self.doc['accessors'][index];v=self.doc['bufferViews'][a['bufferView']]
        assert 'sparse' not in a
        size=struct.calcsize('<'+FORMATS[a['componentType']]*COMPONENTS[a['type']])
        offset=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',size)
        rows=[self.binary[offset+i*stride:offset+i*stride+size] for i in range(a['count'])]
        assert all(len(r)==size for r in rows)
        self.cache[index]=rows;return rows
    def indices(self,p):
        if 'indices' not in p:return list(range(len(self.rows(p['attributes']['POSITION']))))
        a=self.doc['accessors'][p['indices']]
        return [struct.unpack('<'+FORMATS[a['componentType']],r)[0] for r in self.rows(p['indices'])]
    def positions(self,p):return [struct.unpack('<3f',r) for r in self.rows(p['attributes']['POSITION'])]
    def mesh_bounds(self,index):
        return bounds(q for p in self.doc['meshes'][index]['primitives'] for q in self.positions(p))

def ranges(indices):
    out=[]
    for i in indices:
        if out and out[-1][1]==i:out[-1][1]=i+1
        else:out.append([i,i+1])
    return out

class Pack:
    def __init__(self):
        self.doc={'asset':{'version':'2.0','generator':'Malaz referenced city v1'},'scene':0,
                  'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'materials':[],'bufferViews':[],'accessors':[]}
        self.binary=bytearray();self.views={};self.accessors={};self.materials={};self.images={};self.textures={};self.samplers={}
    def texture(self,source,index):
        key=(id(source),index)
        if key in self.textures:return self.textures[key]
        texture=copy.deepcopy(source.doc['textures'][index]);image=copy.deepcopy(source.doc['images'][texture['source']])
        view=source.doc['bufferViews'][image['bufferView']];payload=source.binary[view.get('byteOffset',0):view.get('byteOffset',0)+view['byteLength']]
        imagekey=(payload,image.get('mimeType'))
        if imagekey not in self.images:
            self.binary.extend(b'\0'*(-len(self.binary)%4));image['bufferView']=len(self.doc['bufferViews'])
            self.doc['bufferViews'].append(dict(buffer=0,byteOffset=len(self.binary),byteLength=len(payload)));self.binary.extend(payload)
            self.images[imagekey]=len(self.doc.setdefault('images',[]));self.doc['images'].append(image)
        texture['source']=self.images[imagekey]
        if 'sampler' in texture:
            sampler=source.doc['samplers'][texture['sampler']];skey=json.dumps(sampler,sort_keys=True)
            if skey not in self.samplers:self.samplers[skey]=len(self.doc.setdefault('samplers',[]));self.doc['samplers'].append(sampler)
            texture['sampler']=self.samplers[skey]
        self.textures[key]=len(self.doc.setdefault('textures',[]));self.doc['textures'].append(texture)
        return self.textures[key]
    def material(self,source,index):
        original=source.doc['materials'][index];key=(id(source),index)
        if key not in self.materials:
            def remap(value,parent=''):
                if isinstance(value,dict):return {k:self.texture(source,v) if k=='index' and parent.lower().endswith('texture') else remap(v,k) for k,v in value.items()}
                if isinstance(value,list):return [remap(v,parent) for v in value]
                return value
            self.materials[key]=len(self.doc['materials']);self.doc['materials'].append(remap(original))
        return self.materials[key]
    def accessor(self,rows,template,target):
        data=b''.join(rows);key=(data,target)
        if key not in self.views:
            self.binary.extend(b'\0'*(-len(self.binary)%4));self.views[key]=len(self.doc['bufferViews'])
            self.doc['bufferViews'].append(dict(buffer=0,byteOffset=len(self.binary),byteLength=len(data),target=target));self.binary.extend(data)
        a={k:copy.deepcopy(v) for k,v in template.items() if k not in ('bufferView','byteOffset','count','min','max','name')}
        a.update(bufferView=self.views[key],count=len(rows))
        if a['type']=='VEC3' and a['componentType']==5126:
            box=bounds(struct.unpack('<3f',r) for r in rows);a.update(min=box[0],max=box[1])
        key=json.dumps(a,sort_keys=True)
        if key not in self.accessors:self.accessors[key]=len(self.doc['accessors']);self.doc['accessors'].append(a)
        return self.accessors[key]
    def add(self,asset_id,source,mesh_index,selections):
        primitives=[];asset_points=[];provenance=[]
        for pi,triangles in sorted(selections.items()):
            p=source.doc['meshes'][mesh_index]['primitives'][pi];assert p.get('mode',4)==4
            oldindices=source.indices(p);keys=sorted(p['attributes']);rows={k:source.rows(p['attributes'][k]) for k in keys}
            unique={k:[] for k in keys};lookup={};indices=[]
            for ti in triangles:
                for vi in oldindices[ti*3:ti*3+3]:
                    key=tuple(rows[k][vi] for k in keys)
                    if key not in lookup:
                        lookup[key]=len(lookup)
                        for k,r in zip(keys,key):unique[k].append(r)
                    indices.append(lookup[key])
            out={'attributes':{k:self.accessor(unique[k],source.doc['accessors'][p['attributes'][k]],34962) for k in keys}}
            ct=5121 if len(lookup)<256 else 5123 if len(lookup)<65536 else 5125
            out['indices']=self.accessor([struct.pack('<'+FORMATS[ct],i) for i in indices],dict(componentType=ct,type='SCALAR'),34963)
            if 'material' in p:
                out['material']=self.material(source,p['material'])
            for k in ('extras','extensions'):
                if k in p:out[k]=copy.deepcopy(p[k])
            primitives.append(out);asset_points.extend(struct.unpack('<3f',r) for r in unique['POSITION'])
            provenance.append({'primitive':pi,'triangleRanges':ranges(triangles)})
        mi=len(self.doc['meshes']);ni=len(self.doc['nodes'])
        self.doc['meshes'].append({'name':asset_id,'primitives':primitives})
        self.doc['nodes'].append({'name':asset_id,'mesh':mi,'extras':{'assetId':asset_id}});self.doc['scenes'][0]['nodes'].append(ni)
        for k in ('extensionsUsed','extensionsRequired'):
            if k in source.doc:self.doc[k]=sorted(set(self.doc.get(k,[])+source.doc[k]))
        return bounds(asset_points),provenance
    def save(self,path):
        self.binary.extend(b'\0'*(-len(self.binary)%4));self.doc['buffers']=[{'byteLength':len(self.binary)}]
        data=json.dumps(self.doc,separators=(',',':'),ensure_ascii=False).encode();data+=b' '*(-len(data)%4)
        raw=struct.pack('<4sII',b'glTF',2,28+len(data)+len(self.binary))+struct.pack('<I4s',len(data),b'JSON')+data+struct.pack('<I4s',len(self.binary),b'BIN\0')+self.binary
        path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw)
        return {'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

def classify(name,extras):
    n=name.lower()
    if extras.get('building_id') or extras.get('harbour_warehouse_id') or extras.get('slum_id'):return 'building'
    if extras.get('landmark_id') or n in {'krul_temple','phoenix_inn','hinter_tower'}:return 'landmark'
    if extras.get('gate_id'):return 'gate'
    for prefix,kind in [('facade','facade'),('roof ','roof-detail'),('tree ','vegetation'),('island tree','vegetation'),('gas ','lighting'),('market ','market'),('road ','street'),('access ','entrance-steps'),('fort ','fortification'),('park ','park')]:
        if n.startswith(prefix):return kind
    if 'terrain' in n or 'island traced' in n or 'cut sides' in n:return 'terrain'
    if n=='lake azur water':return 'water'
    return 'harbour'

def run():
    layout=json.loads((SOURCE/'city-layout.json').read_text(encoding='utf-8'))
    placements=json.loads((SOURCE/'scene-placements.json').read_text(encoding='utf-8'))
    buildings={x['id']:copy.deepcopy(x) for x in layout['buildings']};map_scale=layout.get('worldXYScale',1)
    secondary={x['id']:x for x in layout.get('warehouses',[])+layout.get('slums',[])}
    for x in placements['buildings']:buildings[x['id']].update(x)
    sites={x['id']:x for x in placements['sites']};gates={x['id']:x for x in placements['gates']}
    sources={role:GLB(SOURCE/name) for role,name in [('visual','darujhistan-city.glb'),('collision','darujhistan-collision.glb')]}
    packs={};assets={};chunks={};source_counts={};entity_ids=set();mesh_assets={};asset_uses=collections.Counter()
    def chunk(key):
        cid=cell_id(key) if isinstance(key,tuple) else key
        if cid not in chunks:chunks[cid]={'id':cid,'instances':[]}
        return chunks[cid]
    def register(role,mesh_index,selections,pack_name,asset_id):
        pack=packs.setdefault(pack_name,Pack());box,provenance=pack.add(asset_id,sources[role],mesh_index,selections)
        assets[asset_id]={'pack':pack_name,'node':asset_id,'bounds':box,'role':role,
                         'source':{'role':role,'mesh':mesh_index,'name':sources[role].doc['meshes'][mesh_index]['name'],'primitives':provenance},
                         'lods':[],'interior':None}
        return asset_id
    for role,source in sources.items():
        count=collections.Counter(n['mesh'] for n in source.doc['nodes']);source_counts[role]=len(source.doc['nodes'])
        for node in source.doc['nodes']:
            mi=node['mesh'];mesh=source.doc['meshes'][mi];name=node['name'];extras=node.get('extras',{})
            kind=classify(name.removeprefix('COL '),extras);box=source.mesh_bounds(mi);wb=world_bounds(box,node)
            eid=next((str(extras[k]) for k in ('building_id','harbour_warehouse_id','slum_id','gate_id','landmark_id','harbour_id') if k in extras),name if name in sites else identifier(name))
            if role=='collision':eid='collision:'+eid
            assert eid not in entity_ids,eid;entity_ids.add(eid)
            metadata={'status':'game-adaptation-proposal','interior':None,'gameplay':None}
            if eid in buildings:
                b=buildings[eid];metadata.update({k:b[k] for k in ('district','block','type','floors','roof','width','depth')})
                metadata.update(door=yup(b['door']),footprintXZ=[[x*map_scale,-y*map_scale] for x,y in b['footprint']],accessXZ=[[p[0]*map_scale,-p[1]*map_scale] for p in b['access']])
                metadata.update(width=b['width']*map_scale,depth=b['depth']*map_scale)
                if 'asset' in b:metadata.update(architecture=b['architecture'],authoredAsset=b['asset'],authoredAssetUri=b['assetSource'],uniformModelScale=b['modelScale'],roofHeight=b['roofHeight'])
            if eid in buildings:
                b=buildings[eid];metadata.update(frontageSource=b['frontageSource'],frontageRoad=b.get('frontageRoad'),
                    frontageSegmentXZ=[[x*map_scale,-y*map_scale] for x,y in b['frontageSegment']])
            if eid in sites:metadata.update(label=sites[eid]['label'],sourceAnchor=sites[eid].get('sourceAnchor'),sourceEvidence=sites[eid].get('sourceEvidence',[]))
            if eid in secondary:
                b=secondary[eid];metadata.update(floors=b['floors'],footprintXZ=[[x*map_scale,-y*map_scale] for x,y in b['footprint']],
                    type='harbour_warehouse' if eid.startswith('HAR-') else 'salvaged_plank_shack',
                    sourceEvidence=b.get('sourceEvidence',[]),placementStatus='proposed')
            if eid in gates:metadata.update(gateDesign=gates[eid],gateDesignCoordinates='Blender Z-up / map XY; transform uses glTF Y-up',state='open')
            parent=next((name.split(prefix,1)[1] for prefix in ('FACADE ','ROOF ') if name.startswith(prefix) and name.split(prefix,1)[1] in buildings),None)
            if kind=='water':owner='global'
            else:owner=cell_for([(wb[0][k]+wb[1][k])/2 for k in range(3)])
            shared=count[mi]>1 or mesh['name'].startswith(('house_','Facade','Roof ','Gate ')) or kind in ('landmark','water')
            split=not shared and max(wb[1][k]-wb[0][k] for k in (0,2))>CELL*.65
            groups=collections.defaultdict(lambda:collections.defaultdict(list))
            for pi,p in enumerate(mesh['primitives']):
                ix=source.indices(p);points=source.positions(p);mat=matrix(node)
                for ti in range(len(ix)//3):
                    if split:
                        tri=[transform(points[j],mat) for j in ix[ti*3:ti*3+3]]
                        key=cell_for([sum(q[k] for q in tri)/3 for k in range(3)])
                    else:key=owner
                    groups[key][pi].append(ti)
            for key,selection in groups.items():
                cid=cell_id(key) if isinstance(key,tuple) else key
                if shared:
                    if mesh['name'].startswith('Medina LOD1 '):category=identifier(mesh['name'])
                    elif mesh['name'].startswith('house_'):category='houses-'+mesh['name'].split('_')[1]
                    elif kind=='landmark':category='landmark-'+identifier(mesh['name'])
                    elif kind in ('building','facade','roof-detail'):category='building-details'
                    else:category=kind
                    pack_name='models/'+role+'-'+category+'.glb'
                    aid=role+':'+identifier(mesh['name'])
                    if (role,mi) not in mesh_assets:mesh_assets[role,mi]=register(role,mi,selection,pack_name,aid)
                    aid=mesh_assets[role,mi]
                else:
                    pack_name='geometry/'+cid+'.glb';aid=role+':'+identifier(name)+(':'+cid if split else '')
                    register(role,mi,selection,pack_name,aid)
                instance={'id':eid+(':'+cid if split else ''),'asset':aid,'kind':kind,'role':role,'name':name,
                          'transform':{k:copy.deepcopy(node[k]) for k in ('matrix','translation','rotation','scale') if k in node},
                          'bounds':world_bounds(assets[aid]['bounds'],node),'sourceNode':name,'sourceExtras':extras,
                          'metadata':metadata,'locked':kind in ('terrain','water','street','entrance-steps','fortification') or role=='collision'}
                if split:instance['sourceGroup']=eid
                if parent:instance['parentId']=parent
                chunk(key)['instances'].append(instance);asset_uses[aid]+=1
    pack_index={name:pack.save(ROOT/name) for name,pack in sorted(packs.items())}
    for aid,asset in assets.items():
        name=asset['source']['name']
        if name.startswith('Medina LOD1 '):
            model=name.removeprefix('Medina LOD1 ')
            architecture=json.loads((SOURCE/'architecture-catalog.json').read_text(encoding='utf-8'))
            uri=architecture[model]['source'];raw=(ROOT/uri).read_bytes()
            asset['lods']=[{'level':0,'pack':uri,'node':'$scene','description':'Original authored medina asset; full editable model, more triangles'}]
            asset['modelQuality']='city';asset['authoredModel']=model
            pack_index[uri]={'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'externalAuthoredAsset':True}
    chunk_index=[]
    for cid,c in sorted(chunks.items()):
        c['bounds']=merge_bounds(o['bounds'] for o in c['instances']);c['assets']=sorted({o['asset'] for o in c['instances']})
        c['packs']=sorted({assets[a]['pack'] for a in c['assets']})
        uri='chunks/'+cid+'.json';dump(ROOT/uri,c)
        chunk_index.append({'id':cid,'uri':uri,'bounds':c['bounds'],'alwaysLoaded':cid=='global',
                            'instances':len(c['instances']),'packs':c['packs'],'jsonBytes':(ROOT/uri).stat().st_size})
    for aid,a in assets.items():a['instances']=asset_uses[aid]
    dump(ROOT/'catalog.json',{'format':'malaz-asset-catalog','version':1,'assets':assets,'packs':pack_index})
    world={'format':'malaz-streamed-city','version':1,'cityId':'darujhistan','status':'game-adaptation-proposal',
           'layoutRevision':layout['layoutRevision'],
           'coordinates':{'up':'+Y','north':'-Z','handedness':'right','unit':'design unit; metric calibration unconfirmed','sourceMapXYScale':map_scale,'sourceToRuntime':'Source map/Blender [x,y,z] -> [x*sourceMapXYScale,z,-y*sourceMapXYScale]. Runtime instance transforms are already converted.'},
           'catalog':'catalog.json','description':'world-description.json','cellSize':CELL,
           'selection':'Intersect actual chunk bounds, never only cell coordinates; expand for preload/hysteresis.',
           'bounds':merge_bounds(c['bounds'] for c in chunk_index if not c['alwaysLoaded']),
           'chunks':chunk_index,'defaultFocus':yup([sites['krul_temple']['position'][0]*map_scale,sites['krul_temple']['position'][1]*map_scale,sites['krul_temple']['position'][2]]),
           'authoringSource':'../city-complete/darujhistan-city.blend','runtimeRequiresAuthoringSource':False,
           'limitations':['Exterior geometry only; no authored interior levels or engine navmesh.',
                          'Medina buildings have city geometry and original authored LOD0 references. Other assets have no generated distance LODs.',
                          'Collision is static aggregate geometry. Moving a building requires rebuilding or replacing its physics collider.',
                          'AABB overlap loads boundary geometry without clipping or changing source triangles.']}
    dump(ROOT/'world.json',world)
    dump(ROOT/'world-description.json',{'format':'malaz-city-description','version':1,'status':'game-adaptation-proposal',
         'sourceCoordinates':layout['coordinates'],'runtimeCoordinates':world['coordinates'],
         'sourceReferences':{'map':'../MAPS.md','environment':'../assets/landmarks/environment-reviewed.json'},
         'mapFeatures':layout['mapFeatures'],'coast':layout['coast'],'roads':layout['roads'],'blocks':layout['blocks'],
         'sites':placements['sites'],'gates':placements['gates'],'tradeRamps':layout['tradeRamps'],
         'warehouses':layout.get('warehouses',[]),'slums':layout.get('slums',[]),'playableOutline':layout['playableOutline'],
         'coordinateNote':'Design features in this document retain source map XY / Blender Z-up. Instance records and metadata door use runtime glTF Y-up; footprintXZ and accessXZ explicitly use runtime XZ.',
         'notAssigned':['individual residents','ownership','quests','interior layouts','canonical street names'],
         'limits':layout['limits']})
    report={'status':'BUILT','sourceObjects':source_counts,'instanceRecords':sum(c['instances'] for c in chunk_index),
            'assets':len(assets),'sharedAssets':sum(v>1 for v in asset_uses.values()),'packs':len(pack_index),
            'spatialChunks':len(chunks)-1,'globalChunks':1,'geometryBytes':sum(v['bytes'] for v in pack_index.values()),
            'largestPackBytes':max(v['bytes'] for v in pack_index.values()),'rootIndexBytes':(ROOT/'world.json').stat().st_size,
            'sourceFiles':{n:hashlib.sha256((SOURCE/n).read_bytes()).hexdigest() for n in ('darujhistan-city.glb','darujhistan-collision.glb','city-layout.json','scene-placements.json')}}
    dump(ROOT/'build-report.json',report);print(json.dumps(report,indent=2))

if __name__=='__main__':run()
