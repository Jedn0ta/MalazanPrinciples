"""Python 3: validate_libraries.py [variants.json | ../../waterfront/waterfront.json]
Checks actual exported GLB data, not only generator declarations.
"""
import json
import math
import struct
import sys
from pathlib import Path

TYPES={5121:('B',1),5123:('H',2),5125:('I',4),5126:('f',4)}
WIDTH={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}

def load(path):
    raw=path.read_bytes()
    assert struct.unpack_from('<4sII',raw)==(b'glTF',2,len(raw)),path
    at=12;doc=None;binary=None
    while at<len(raw):
        length,kind=struct.unpack_from('<I4s',raw,at);at+=8
        data=raw[at:at+length];at+=length
        if kind==b'JSON': doc=json.loads(data)
        if kind==b'BIN\0': binary=data
    assert doc is not None and binary is not None and at==len(raw)
    assert not doc.get('images') and not doc.get('textures')
    assert len(doc['materials'])==1 and len(doc['scenes'])==1
    assert all('uri' not in b for b in doc['buffers'])
    return doc,binary

def read(doc,binary,index):
    a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']]
    code,size=TYPES[a['componentType']];n=WIDTH[a['type']]
    stride=v.get('byteStride',size*n);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
    assert a['count']>0 and offset%size==0
    assert offset+(a['count']-1)*stride+size*n <= v.get('byteOffset',0)+v['byteLength'] <=len(binary)
    return [struct.unpack_from('<'+code*n,binary,offset+i*stride) for i in range(a['count'])]

def validate(path):
    manifest=json.loads(path.read_text(encoding='utf-8'));root=path.parent
    files={};rows=[]
    for ident,asset in manifest['assets'].items():
        counts=[]
        assert len(asset['lods'])==2
        for lodnum,lod in enumerate(asset['lods']):
            if lod['file'] not in files: files[lod['file']]=load(root/lod['file'])
            doc,binary=files[lod['file']]
            nodes=[n for n in doc['nodes'] if n.get('name')==lod['node']]
            assert len(nodes)==1,(ident,'named node mismatch')
            node=nodes[0];mesh=doc['meshes'][node['mesh']]
            assert node['extras']['asset_id']==ident
            assert len(mesh['primitives'])==1
            p=mesh['primitives'][0];assert p.get('mode',4)==4
            pos=read(doc,binary,p['attributes']['POSITION'])
            normals=read(doc,binary,p['attributes']['NORMAL'])
            colors=read(doc,binary,p['attributes']['COLOR_0'])
            assert len(pos)==len(normals)==len(colors)
            assert all(math.isfinite(x) for v in pos+normals for x in v)
            assert all(abs(sum(x*x for x in n)-1)<1e-4 for n in normals),(ident,'invalid normals')
            ca=doc['accessors'][p['attributes']['COLOR_0']]
            assert ca['componentType']==5121 and ca['normalized']
            indices=[t[0] for t in read(doc,binary,p['indices'])]
            assert len(indices)%3==0 and min(indices)>=0 and max(indices)<len(pos)
            for i in range(0,len(indices),3):
                a,b,c=[pos[k] for k in indices[i:i+3]]
                u=[b[j]-a[j] for j in range(3)];v=[c[j]-a[j] for j in range(3)]
                cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
                assert sum(x*x for x in cross)>1e-18,(ident,'degenerate triangle',i//3)
            count=len(indices)//3;counts.append(count)
            assert count==lod['triangles'] and count<10000,(ident,count,lod['triangles'])
            lo,hi=lod['bounds']['min'],lod['bounds']['max']
            gl=[lo[0],lo[2],-hi[1]];gh=[hi[0],hi[2],-lo[1]]
            for j in range(3):
                assert abs(min(p[j] for p in pos)-gl[j])<1e-4
                assert abs(max(p[j] for p in pos)-gh[j])<1e-4
            t=lod['cataloguePosition'];expected=[t[0],t[2],-t[1]]
            assert all(abs(x-y)<1e-4 for x,y in zip(node.get('translation',[0,0,0]),expected))
        assert counts[1]<=counts[0],ident
        rows.append({'asset':ident,'lod0':counts[0],'lod1':counts[1],'PASS':True})
    for doc,binary in files.values(): assert len(doc['meshes'])==len(manifest['assets'])
    if 'quay_straight' in manifest['assets']:
        a=manifest['assets'];s=a['quay_straight']['sockets']
        assert s['right']==[s['left'][0]+2.4,s['left'][1],s['left'][2]]
        s=a['pier_straight']['sockets'];assert s['end']==[s['land'][0],s['land'][1]-3.6,s['land'][2]]
        assert a['pier_corner']['sockets']['right']==[1.2,-1.2,-.115]
        assert a['pier_broken']['walkable'] is False
        assert a['quay_stairs']['sockets']['land'][2]==0 and a['quay_slipway']['sockets']['land'][2]==0
    report={'status':'PASS','assets':len(rows),'lod_meshes':len(rows)*2,'library_files':len(files),
     'checks':['GLB buffer validity','named nodes','finite positions and unit normals','nondegenerate indexed triangles',
               'counts and bounds vs manifest','LOD budget','byte vertex colours','no textures','catalogue transforms','module sockets'],
     'results':rows}
    (root/'validation-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    validate(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('variants.json'))
