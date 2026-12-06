"""Export the city as asset definitions + placements. Python 3.10+, stdlib only.

No complete city GLB, Blender file, source book or network access is required.
The existing chunk files remain the streaming runtime's canonical placements.
"""
import collections
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')


def run():
    world = read(ROOT / 'world.json')
    catalog = read(ROOT / world['catalog'])
    instances = []
    for chunk in world['chunks']:
        data = read(ROOT / chunk['uri'])
        instances.extend(dict(i, chunkId=chunk['id']) for i in data['instances'])
    instances.sort(key=lambda i: i['id'])
    uses = collections.Counter(i['asset'] for i in instances)
    models = {
        key: {k: value[k] for k in ('pack', 'node', 'role', 'bounds', 'lods') if k in value}
        for key, value in sorted(catalog['assets'].items())
    }
    for key, value in models.items():
        value['instances'] = uses[key]
    source_files = ['world.json', world['catalog'], world['description']]
    source_files += [c['uri'] for c in world['chunks']]
    source_files += list(catalog['packs'])
    manifest = {
        'format': 'malaz-city-assembly', 'version': 1,
        'cityId': world['cityId'], 'layoutRevision': world['layoutRevision'],
        'status': 'game-adaptation-proposal',
        'coordinates': world['coordinates'],
        'transformConvention': 'All instance transforms are absolute world transforms. Quaternion XYZW; column-major matrices. Do not apply source map scale again.',
        'composition': 'A shared asset is identified by file and node. Instantiate once per placement; share its meshes and materials. Some assets are entire buildings, others are terrain partitions or props.',
        'hierarchy': 'parentId, when present, is a semantic relationship only; it does not change the absolute transform convention.',
        'streamingEntry': 'world.json', 'catalog': world['catalog'],
        'mapAndStreetDescription': world['description'],
        'bounds': world['bounds'], 'chunks': world['chunks'],
        'assets': models, 'instances': instances,
        'sourceFiles': {p: {'bytes': (ROOT / p).stat().st_size, 'sha256': digest(ROOT / p)} for p in sorted(set(source_files))},
        'limits': world['limitations'] + [
            'Source map sets alignments and landmark anchors; infill parcels, exact elevations and building designs are adaptation.',
            'The building GLBs are reusable building assets, not an editable hierarchy of individual facade modules.',
            'Assembly JSON is an interchange inventory. The supplied Three.js adapter opens world.json.',
        ],
    }
    write(ROOT / 'assembly.json', manifest)
    fields = ['id', 'kind', 'role', 'chunk', 'asset', 'pack', 'node', 'x', 'y_up', 'z',
              'qx', 'qy', 'qz', 'qw', 'sx', 'sy', 'sz', 'matrix_column_major', 'floors', 'district', 'block']
    with (ROOT / 'placements.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for item in instances:
            t, meta, asset = item['transform'], item.get('metadata', {}), models[item['asset']]
            row = dict(id=item['id'], kind=item['kind'], role=item['role'], chunk=item['chunkId'],
                       asset=item['asset'], pack=asset['pack'], node=asset['node'],
                       floors=meta.get('floors'), district=meta.get('district'), block=meta.get('block'))
            if 'matrix' in t:
                row['matrix_column_major'] = json.dumps(t['matrix'], separators=(',', ':'))
            else:
                row.update(zip(['x', 'y_up', 'z'], t.get('translation', [0, 0, 0])))
                row.update(zip(['qx', 'qy', 'qz', 'qw'], t.get('rotation', [0, 0, 0, 1])))
                row.update(zip(['sx', 'sy', 'sz'], t.get('scale', [1, 1, 1])))
            writer.writerow(row)
    with (ROOT / 'asset-usage.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['asset', 'instances', 'role', 'pack', 'node', 'detail_pack', 'detail_node'])
        for key, asset in models.items():
            detail = next((lod for lod in asset.get('lods', []) if lod['level'] == 0), {})
            writer.writerow([key, uses[key], asset['role'], asset['pack'], asset['node'], detail.get('pack', ''), detail.get('node', '')])
    count = collections.Counter((i['role'], i['kind']) for i in instances)
    buildings = [i for i in instances if i['role'] == 'visual' and i['kind'] in ('building', 'landmark')]
    report = {
        'status': 'BUILT', 'layoutRevision': world['layoutRevision'],
        'instances': len(instances), 'visualInstances': sum(i['role'] == 'visual' for i in instances),
        'collisionInstances': sum(i['role'] == 'collision' for i in instances),
        'buildingObjects': len(buildings), 'assetDefinitions': len(models),
        'modelFiles': len(catalog['packs']), 'reusedAssets': sum(v > 1 for v in uses.values()),
        'spatialChunks': sum(not c.get('alwaysLoaded', False) for c in world['chunks']),
        'categories': [{'role': role, 'kind': kind, 'count': n} for (role, kind), n in sorted(count.items())],
        'completeCityModelRequired': False,
    }
    write(ROOT / 'assembly-build-report.json', report)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    run()
