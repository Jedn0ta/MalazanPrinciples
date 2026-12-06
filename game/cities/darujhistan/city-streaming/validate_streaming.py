"""Independently verify every emitted triangle, attribute, material and reference.
Run with Python 3.10+ after export_streaming.py. No Blender/engine dependency.
"""
import collections, hashlib, json, math
from export_streaming import ROOT, SOURCE, GLB, world_bounds, merge_bounds

def read(path):return json.loads(path.read_text(encoding='utf-8'))
def canonical_material(source,index):
    def image_data(index):
        image=source.doc['images'][index];v=source.doc['bufferViews'][image['bufferView']]
        raw=source.binary[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
        return {'sha256':hashlib.sha256(raw).hexdigest(),'mimeType':image.get('mimeType')}
    def texture(index):
        t=dict(source.doc['textures'][index]);t['source']=image_data(t['source'])
        if 'sampler' in t:t['sampler']=source.doc['samplers'][t['sampler']]
        return t
    def visit(value,parent=''):
        if isinstance(value,dict):return {k:texture(v) if k=='index' and parent.lower().endswith('texture') else visit(v,k) for k,v in value.items()}
        if isinstance(value,list):return [visit(v,parent) for v in value]
        return value
    return visit(source.doc['materials'][index])
def run():
    world=read(ROOT/'world.json');catalog=read(ROOT/'catalog.json');assets=catalog['assets']
    source={r:GLB(SOURCE/f'darujhistan-{n}.glb') for r,n in [('visual','city'),('collision','collision')]}
    packs={p:GLB(ROOT/p) for p in catalog['packs']}
    coverage={};triangles=0
    for path,info in catalog['packs'].items():
        raw=(ROOT/path).read_bytes();assert len(raw)==info['bytes'] and hashlib.sha256(raw).hexdigest()==info['sha256']
    for aid,asset in assets.items():
        src=source[asset['source']['role']];mi=asset['source']['mesh'];pack=packs[asset['pack']]
        nodes=[n for n in pack.doc['nodes'] if n['name']==asset['node']];assert len(nodes)==1
        mesh=pack.doc['meshes'][nodes[0]['mesh']];original=src.doc['meshes'][mi]
        assert len(mesh['primitives'])==len(asset['source']['primitives'])
        for out,provenance in zip(mesh['primitives'],asset['source']['primitives']):
            pi=provenance['primitive'];old=original['primitives'][pi];oi=src.indices(old);ni=pack.indices(out)
            keys=sorted(old['attributes']);assert keys==sorted(out['attributes'])
            a={k:src.rows(old['attributes'][k]) for k in keys};b={k:pack.rows(out['attributes'][k]) for k in keys}
            ids=[i for start,end in provenance['triangleRanges'] for i in range(start,end)]
            assert len(ni)==len(ids)*3
            flag=coverage.setdefault((asset['source']['role'],mi,pi),bytearray(len(oi)//3))
            for dest,origin in enumerate(ids):
                assert 0<=origin<len(flag) and not flag[origin],(aid,'duplicated triangle');flag[origin]=1
                for corner in range(3):
                    for k in keys:assert a[k][oi[origin*3+corner]]==b[k][ni[dest*3+corner]],(aid,k,'changed vertex')
            for k in keys:
                sa=src.doc['accessors'][old['attributes'][k]];da=pack.doc['accessors'][out['attributes'][k]]
                assert all(sa.get(field)==da.get(field) for field in ('type','componentType','normalized'))
            assert canonical_material(src,old['material']) == canonical_material(pack,out['material']) if 'material' in old else 'material' not in out
            triangles+=len(ids)
        assert asset['bounds']==pack.mesh_bounds(nodes[0]['mesh'])
    for role,src in source.items():
        used={n['mesh'] for n in src.doc['nodes']}
        for mi in used:
            for pi,p in enumerate(src.doc['meshes'][mi]['primitives']):assert all(coverage[role,mi,pi]),(role,mi,'missing triangle')
    ids=set();groups=collections.defaultdict(list);uses=collections.Counter();chunk_ids=set();building_ids=set()
    for info in world['chunks']:
        assert info['id'] not in chunk_ids;chunk_ids.add(info['id']);c=read(ROOT/info['uri'])
        assert c['id']==info['id'] and len(c['instances'])==info['instances']
        assert info['bounds']==c['bounds']==merge_bounds(o['bounds'] for o in c['instances'])
        for o in c['instances']:
            assert o['id'] not in ids,o['id'];ids.add(o['id']);a=assets[o['asset']];uses[o['asset']]+=1
            assert o['role']==a['role'];assert o['bounds']==world_bounds(a['bounds'],o['transform'])
            assert all(math.isfinite(v) for p in o['bounds'] for v in p)
            groups[o['role'],o['sourceNode']].append(o)
            if o['sourceExtras'].get('building_id'):
                building_ids.add(o['id']);assert all(k in o['metadata'] for k in ('door','district','block','floors','roof','footprintXZ'))
        assert c['assets']==sorted({o['asset'] for o in c['instances']})
        assert info['packs']==c['packs']==sorted({assets[a]['pack'] for a in c['assets']})
    for role,src in source.items():
        for n in src.doc['nodes']:
            records=groups.pop((role,n['name']));expected={k:n[k] for k in ('matrix','translation','rotation','scale') if k in n}
            for o in records:
                assert o['transform']==expected and o['sourceExtras']==n.get('extras',{})
                assert assets[o['asset']]['source']['mesh']==n['mesh']
            original=sum(len(src.indices(p))//3 for p in src.doc['meshes'][n['mesh']]['primitives'])
            actual=sum(sum(end-start for start,end in p['triangleRanges']) for o in records for p in assets[o['asset']]['source']['primitives'])
            assert actual==original,(role,n['name'],actual,original)
    layout=read(SOURCE/'city-layout.json')
    assert not groups and len(building_ids)==len(layout['buildings'])
    assert world['layoutRevision']==layout['layoutRevision']
    for a,count in uses.items():assert assets[a]['instances']==count
    chunks=[read(ROOT/c['uri']) for c in world['chunks']]
    assert all(o.get('parentId') in ids for c in chunks for o in c['instances'] if 'parentId' in o)
    report={'status':'PASS','errors':[],'sourceVisualObjects':len(source['visual'].doc['nodes']),
            'sourceCollisionObjects':len(source['collision'].doc['nodes']),'verifiedInstanceRecords':len(ids),
            'verifiedAssets':len(assets),'verifiedUniqueTriangles':triangles,'ordinaryBuildingRecords':len(building_ids),
            'checks':['Every source triangle occurs exactly once in asset partitions; every source node is represented.',
                      'All vertex attribute bytes, triangle winding, materials, TRS and extras match source GLBs.',
                      'Every reference resolves; instance IDs are unique; chunk AABBs contain all assigned geometry.',
                      'Building metadata and facade/roof parent IDs resolve.'],
            'files':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(list(catalog['packs'])+[c['uri'] for c in world['chunks']]+['world.json','catalog.json','world-description.json','build-report.json'])}}
    (ROOT/'validation-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='files'},indent=2))

if __name__=='__main__':run()
