"""Validate emitted parcels and actual GLB nodes. Python 3, no dependencies."""
import json,math,struct
from pathlib import Path
import plan_density as p
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'density-layout.json').read_text(encoding='utf-8'))
items=D['buildings'];seen=set();index=p.Spatial();errors=[];pairs=0
for b in items:
    ident=b['id'];assert ident not in seen;seen.add(ident)
    assert 2<=b['floors']<=6 and b['width']>7 and b['depth']>7
    poly=b['footprint']
    assert all(math.isfinite(x) for q in poly for x in q)
    expected=p.rect(b['position'],b['width'],b['depth'],b['angle'])
    assert max(abs(x-y) for a,c in zip(poly,expected) for x,y in zip(a,c))<.01,(ident,'footprint transform')
    assert all(p.inside(q,p.URBAN) for q in poly),(ident,'outside urban boundary')
    for a,c,w,name in p.ROADS.query(p.bounds(poly,8)):
        clearance=min(p.segment_distance(a,c,u,v) for u,v in zip(poly,poly[1:]+poly[:1]))
        assert not p.inside(a,poly) and not p.inside(c,poly) and clearance>=w-.01,(ident,name,'observed corridor intrusion')
    for other in index.query(p.bounds(poly)):
        pairs+=1
        assert not p.overlaps(poly,other['footprint']),(ident,other['id'],'overlap')
    index.add(b,p.bounds(poly))
    assert b['foundationDepth']<=8*b['heightScale'],(ident,'unsupported foundation')
assert len(items)==D['summary']['buildings']
assert sum(v['buildings'] for v in D['summary']['districts'].values())==len(items)
assert D['populationModel']['residentVisitorSplitFromBook'] is None
assert D['summary']['visitors']['count'] is None
assert D['summary']['distinctCanonicalAlleysModelled'] is None
assert D['coordinateSystem']['verifiedMapMetricCalibration'] is False
net=sum(b['footprintM2Proposal']*b['floors']*b['residentialFloorShareProposal']*.72 for b in items)
assert abs(net-D['summary']['netResidentialM2Proposal'])<len(D['districts'])
for per in (8,12,16,20):assert abs(round(net/per)-D['summary']['residentScenarios'][f'{per}m2_per_person'])<=1

raw=(ROOT/'darujhistan-density.glb').read_bytes()
magic,version,length=struct.unpack_from('<4sII',raw)
assert magic==b'glTF' and version==2 and length==len(raw)
jslen,kind=struct.unpack_from('<I4s',raw,12);assert kind==b'JSON'
doc=json.loads(raw[20:20+jslen])
binlen,binkind=struct.unpack_from('<I4s',raw,20+jslen);assert binkind==b'BIN\0' and 28+jslen+binlen==len(raw)
binary=raw[28+jslen:]
assert not doc.get('images') and not doc.get('textures')
nodes={n.get('extras',{}).get('building_id'):n for n in doc['nodes'] if n.get('extras',{}).get('building_id')}
assert len(nodes)==len(items) and set(nodes)==seen
for b in items:
    n=nodes[b['id']];assert 'mesh' in n
    xyz=b['position'];expected=[xyz[0],xyz[2],-xyz[1]]
    assert max(abs(a-c) for a,c in zip(n.get('translation',[0,0,0]),expected))<.001
    expected=[b['width'],b['heightScale'],b['depth']]
    assert max(abs(a-c) for a,c in zip(n.get('scale',[1,1,1]),expected))<.001
    q=n.get('rotation',[0,0,0,1]);target=[0,math.sin(b['angle']/2),0,math.cos(b['angle']/2)]
    assert min(max(abs(a-c) for a,c in zip(q,target)),max(abs(a+c) for a,c in zip(q,target)))<1e-5
    assert n['extras']['floors']==b['floors']
checked_accessors=set()
for mesh in doc['meshes']:
    for primitive in mesh['primitives']:
        for key in ('POSITION','NORMAL'):
            i=primitive['attributes'][key]
            if i in checked_accessors:continue
            checked_accessors.add(i);acc=doc['accessors'][i];view=doc['bufferViews'][acc['bufferView']]
            assert acc['type']=='VEC3' and acc['componentType']==5126
            start=view.get('byteOffset',0)+acc.get('byteOffset',0);stride=view.get('byteStride',12)
            assert start+(acc['count']-1)*stride+12<=len(binary)
            for j in range(acc['count']):
                value=struct.unpack_from('<fff',binary,start+j*stride)
                assert all(math.isfinite(v) for v in value)
                if key=='NORMAL':assert abs(sum(v*v for v in value)-1)<1e-3
report={'status':'PASS','buildingInstances':len(items),'nearbyFootprintPairsChecked':pairs,'gltfNodesWithBuildingId':len(nodes),
 'gltfUniqueMeshes':len(doc['meshes']),'gltfBytes':len(raw),'checks':['finite exported positions and unit normals','actual GLB building identities and transforms','no parcel overlap','all ordinary building parcels inside working urban boundary','observed road/wall/shore corridor clearance','foundation depth','capacity arithmetic','unknown visitor count and uncalibrated map scale remain explicit'],
 'limits':['Not a crowd or fire-escape simulation.','Proposed local passages still require connectivity and walkability review.','Exact tier gate counts and the 20,000 distinct alley requirement remain unresolved.']}
(ROOT/'validation-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
