"""Extract each named library mesh into an independent GLB with a zero local pivot.
Python 3: split_libraries.py [variants.json | ../../waterfront/waterfront.json]
Writes individual-models.zip next to the manifest. No Blender required.
"""
import copy
import json
import struct
import sys
import zipfile
from pathlib import Path
from validate_libraries import load,read

def extract(doc,binary,node):
    mesh=copy.deepcopy(doc['meshes'][node['mesh']]);primitive=mesh['primitives'][0]
    accessor_ids=list(dict.fromkeys(list(primitive['attributes'].values())+[primitive['indices']]))
    view_ids=list(dict.fromkeys(doc['accessors'][i]['bufferView'] for i in accessor_ids))
    accessors=[copy.deepcopy(doc['accessors'][i]) for i in accessor_ids]
    views=[];buf=bytearray()
    for i in view_ids:
        v=copy.deepcopy(doc['bufferViews'][i]);offset=v.get('byteOffset',0)
        while len(buf)%4: buf.append(0)
        data=binary[offset:offset+v['byteLength']];v['byteOffset']=len(buf);v['buffer']=0
        buf.extend(data);views.append(v)
    for a in accessors: a['bufferView']=view_ids.index(a['bufferView'])
    primitive['attributes']={k:accessor_ids.index(v) for k,v in primitive['attributes'].items()}
    primitive['indices']=accessor_ids.index(primitive['indices']);primitive['material']=0
    newnode={'name':node['name'],'mesh':0,'extras':copy.deepcopy(node.get('extras',{}))}
    newnode['extras']['position_status']='local_origin'
    out={'asset':{'version':'2.0','generator':'Malaz standalone mesh extraction'},'scene':0,
         'scenes':[{'nodes':[0]}],'nodes':[newnode],'meshes':[mesh],
         'materials':[copy.deepcopy(doc['materials'][0])],
         'accessors':accessors,'bufferViews':views,'buffers':[{'byteLength':len(buf)}]}
    # Verify copied accessors before serialization: no data or index conversion.
    for old,new in zip(accessor_ids,range(len(accessors))):
        assert read(doc,binary,old)==read(out,buf,new)
    while len(buf)%4: buf.append(0)
    js=json.dumps(out,separators=(',',':'),ensure_ascii=False).encode('utf-8');js+=b' '*((-len(js))%4)
    return struct.pack('<4sII',b'glTF',2,28+len(js)+len(buf))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(buf),b'BIN\0')+buf

def main(path):
    manifest=json.loads(path.read_text(encoding='utf-8'));cache={};count=0
    archive=path.parent/'individual-models.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for ident,asset in manifest['assets'].items():
            for lodnum,lod in enumerate(asset['lods']):
                if lod['file'] not in cache: cache[lod['file']]=load(path.parent/lod['file'])
                doc,binary=cache[lod['file']];node=next(n for n in doc['nodes'] if n.get('name')==lod['node'])
                content=extract(doc,binary,node)
                name='models/'+ident+('_lod1' if lodnum else '')+'.glb'
                info=zipfile.ZipInfo(name,date_time=(2026,12,6,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
                z.writestr(info,content,compresslevel=9);count+=1
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist())==count
    print(archive.name,count,'GLB files; all accessor data matched source; CRC PASS',archive.stat().st_size,'bytes')

if __name__=='__main__': main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('variants.json'))
