"""Validate actual exported GLB geometry and manifest. Run with Python 3."""
import json
import math
import struct
from pathlib import Path

ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'vegetation.json').read_text(encoding='utf-8'))
COMPONENTS={5121:('B',1),5123:('H',2),5125:('I',4),5126:('f',4)}
WIDTH={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}

def load_glb(path):
    raw=path.read_bytes()
    magic,version,size=struct.unpack_from('<4sII',raw)
    assert magic==b'glTF' and version==2 and size==len(raw),path
    at=12;doc=None;binary=None
    while at<len(raw):
        length,kind=struct.unpack_from('<I4s',raw,at);at+=8
        data=raw[at:at+length];at+=length
        if kind==b'JSON': doc=json.loads(data)
        if kind==b'BIN\0': binary=data
    assert doc is not None and binary is not None
    return doc,binary

def accessor(doc,binary,index):
    a=doc['accessors'][index];view=doc['bufferViews'][a['bufferView']]
    code,size=COMPONENTS[a['componentType']];n=WIDTH[a['type']]
    stride=view.get('byteStride',size*n)
    offset=view.get('byteOffset',0)+a.get('byteOffset',0)
    assert a['count']>0
    assert offset+(a['count']-1)*stride+size*n <= view.get('byteOffset',0)+view['byteLength'] <= len(binary)
    return [struct.unpack_from('<'+code*n,binary,offset+i*stride) for i in range(a['count'])]

rows=[]
assert len(manifest['assets'])==10
for ident,item in manifest['assets'].items():
    counts=[]
    for lod in item['lods']:
        doc,binary=load_glb(ROOT/lod['mesh'])
        assert len(doc['meshes'])==1 and len(doc['scenes'])==1
        assert len(doc['meshes'][0]['primitives'])==1 and len(doc['materials'])==1
        assert not doc.get('images') and not doc.get('textures'), 'Unexpected external/leaf texture'
        assert all('uri' not in b for b in doc['buffers'])
        triangles=0;points=[]
        for mesh in doc['meshes']:
            for primitive in mesh['primitives']:
                assert 'COLOR_0' in primitive['attributes']
                assert primitive.get('mode',4)==4
                pos=accessor(doc,binary,primitive['attributes']['POSITION']);points+=pos
                assert all(math.isfinite(x) for p in pos for x in p)
                indices=[x[0] for x in accessor(doc,binary,primitive['indices'])]
                assert len(indices)%3==0 and max(indices)<len(pos) and min(indices)>=0
                for i in range(0,len(indices),3):
                    a,b,c=[pos[k] for k in indices[i:i+3]]
                    u=[b[j]-a[j] for j in range(3)];v=[c[j]-a[j] for j in range(3)]
                    cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
                    assert sum(x*x for x in cross)>1e-18,(ident,'degenerate triangle')
                triangles+=len(indices)//3
        assert triangles==lod['triangles'],(ident,triangles,lod['triangles'])
        # glTF uses X,Z,-Y relative to authoring; exported positions at local origin.
        lo=lod['bounds']['min'];hi=lod['bounds']['max']
        expected_lo=[lo[0],lo[2],-hi[1]];expected_hi=[hi[0],hi[2],-lo[1]]
        for j in range(3):
            assert abs(min(p[j] for p in points)-expected_lo[j])<1e-4
            assert abs(max(p[j] for p in points)-expected_hi[j])<1e-4
        counts.append(triangles)
    assert counts[1]<counts[0]
    assert counts[0]<8500,(ident,'triangle budget')
    assert item['lods'][0]['clusters']==item['lods'][1]['clusters']
    rows.append({'asset':ident,'lod0_triangles':counts[0],'lod1_triangles':counts[1],'result':'PASS'})
report={'status':'PASS','assets':len(rows),'glb_files':len(rows)*2,
        'checks':['GLB headers and buffers','finite vertex positions','index bounds','nondegenerate triangles',
                  'manifest triangle counts','local origin and axis conversion','zero textures','LOD triangle reduction','triangle budget'],
        'results':rows}
(ROOT/'validation-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
