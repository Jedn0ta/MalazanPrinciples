"""Validate the portable asset assembly without any complete city authoring file."""
import argparse
import collections
import csv
import hashlib
import json
import math
import struct
from pathlib import Path


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def validate(root):
    root = root.resolve()
    city_root = root.parent
    def local(uri):
        assert isinstance(uri, str) and uri and '\\' not in uri and ':' not in uri, ('Invalid URI', uri)
        path = (root / uri).resolve()
        assert path.is_relative_to(city_root) and path.is_file(), ('Missing or escaping reference', uri)
        return path
    assembly = read(root / 'assembly.json')
    assert assembly['format'] == 'malaz-city-assembly' and assembly['version'] == 1
    world = read(local(assembly['streamingEntry']))
    catalog = read(local(assembly['catalog']))
    assert assembly['cityId'] == world['cityId']
    assert assembly['layoutRevision'] == world['layoutRevision']
    assert assembly['coordinates'] == world['coordinates']
    assert assembly['chunks'] == world['chunks']
    assert assembly['bounds'] == world['bounds']
    required = {assembly['streamingEntry'], assembly['catalog'], assembly['mapAndStreetDescription']}
    required.update(c['uri'] for c in world['chunks'])
    required.update(catalog['packs'])
    assert required == set(assembly['sourceFiles']), 'Incomplete dependency inventory'
    for uri, info in assembly['sourceFiles'].items():
        data = local(uri).read_bytes()
        assert len(data) == info['bytes'] and hashlib.sha256(data).hexdigest() == info['sha256'], ('Changed dependency', uri)
        assert local(uri).name not in {'darujhistan-city.glb', 'darujhistan-city.blend', 'darujhistan-collision.glb'}
    packs = {}
    for uri, info in catalog['packs'].items():
        data = local(uri).read_bytes()
        assert hashlib.sha256(data).hexdigest() == info['sha256'], ('Pack checksum', uri)
        assert struct.unpack_from('<4sII', data) == (b'glTF', 2, len(data)), ('GLB header', uri)
        size, kind = struct.unpack_from('<I4s', data, 12)
        assert kind == b'JSON'
        doc = json.loads(data[20:20+size])
        assert all('uri' not in b for b in doc.get('buffers', [])), ('External buffer', uri)
        assert all('uri' not in image for image in doc.get('images', [])), ('External texture', uri)
        packs[uri] = doc
    assert set(assembly['assets']) == set(catalog['assets'])
    for key, asset in assembly['assets'].items():
        expected = catalog['assets'][key]
        for field in ('pack', 'node', 'bounds', 'role', 'lods'):
            assert asset.get(field) == expected.get(field), (key, field)
        for model in [asset] + asset.get('lods', []):
            assert model['pack'] in packs, ('Unlisted pack', model['pack'])
            doc = packs[model['pack']]
            if model['node'] == '$scene':
                assert doc['scenes'][doc.get('scene', 0)]['nodes']
            else:
                matches = [n for n in doc['nodes'] if n.get('extras', {}).get('assetId') == model['node']]
                assert len(matches) == 1, ('Missing/ambiguous node', key)
    canonical = {}
    for chunk in world['chunks']:
        data = read(local(chunk['uri']))
        assert chunk['id'] == data['id']
        for instance in data['instances']:
            assert instance['id'] not in canonical, ('Duplicate ID', instance['id'])
            canonical[instance['id']] = dict(instance, chunkId=chunk['id'])
    assert len(assembly['instances']) == len(canonical)
    seen, uses = set(), collections.Counter()
    for item in assembly['instances']:
        ident = item['id']
        assert ident not in seen and item == canonical[ident], ('Placement mismatch', ident)
        seen.add(ident)
        assert item['asset'] in assembly['assets']
        assert item['role'] == assembly['assets'][item['asset']]['role']
        if item.get('parentId'):
            assert item['parentId'] in canonical
        t = item['transform']
        assert not ('matrix' in t and len(t) != 1)
        for field, values in t.items():
            assert field in {'matrix', 'translation', 'rotation', 'scale'}
            assert len(values) == {'matrix': 16, 'translation': 3, 'rotation': 4, 'scale': 3}[field]
            assert all(math.isfinite(x) for x in values)
        if 'rotation' in t:
            assert abs(sum(v*v for v in t['rotation']) - 1) < .001, ident
        if 'scale' in t:
            assert all(v > 0 for v in t['scale']), ident
        uses[item['asset']] += 1
    for ident, asset in assembly['assets'].items():
        assert uses[ident] == asset['instances'] == catalog['assets'][ident]['instances']
    with (root / 'placements.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(canonical) and len({r['id'] for r in rows}) == len(canonical)
    for row in rows:
        record = canonical[row['id']]
        assert row['asset'] == record['asset'] and row['chunk'] == record['chunkId']
        t = record['transform']
        if 'matrix' in t:
            assert json.loads(row['matrix_column_major']) == t['matrix']
        else:
            for keys, values in [(['x', 'y_up', 'z'], t.get('translation', [0, 0, 0])),
                                 (['qx', 'qy', 'qz', 'qw'], t.get('rotation', [0, 0, 0, 1])),
                                 (['sx', 'sy', 'sz'], t.get('scale', [1, 1, 1]))]:
                assert [float(row[k]) for k in keys] == values
    with (root / 'asset-usage.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(uses) and {r['asset'] for r in rows} == set(uses)
    for row in rows:
        assert int(row['instances']) == uses[row['asset']]
    return {'status': 'PASS', 'instances': len(canonical), 'assetDefinitions': len(uses),
            'modelFiles': len(packs), 'checkedFiles': len(required),
            'checks': ['All model dependencies and SHA-256 hashes', 'Embedded GLB buffers and textures',
                       'Unique asset nodes, LOD references and instance IDs', 'Exact transforms and metadata match canonical chunks',
                       'CSV placement values and model reuse counts', 'No monolithic city model dependency']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    report = validate(args.root)
    (args.root / 'assembly-validation-report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))
