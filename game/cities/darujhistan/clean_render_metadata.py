"""Remove private JPEG comments/EXIF without recompressing rendered pixels."""
from pathlib import Path
import hashlib
import json
import struct
import gzip
import re
import math

def compact_glb(path):
    """Keep geometry bytes exact; compact redundant metadata and JSON floats."""
    path = Path(path)
    raw = path.read_bytes()
    size = struct.unpack_from('<I', raw, 12)[0]
    doc = json.loads(raw[20:20+size])
    binary_chunk = raw[20+size:]
    def compact(value):
        if isinstance(value, float):
            rounded = round(value, 6)
            return int(rounded) if rounded == int(rounded) else rounded
        if isinstance(value, dict):
            return {k: compact(v) for k, v in value.items()}
        if isinstance(value, list):
            return [compact(v) for v in value]
        return value
    output = compact(doc)
    # Accessor bounds must enclose unchanged binary positions after rounding.
    for before, after in zip(doc.get('accessors', []), output.get('accessors', [])):
        for key in ('min', 'max'):
            if key in before:
                func = math.floor if key == 'min' else math.ceil
                after[key] = [func(v*1e6)/1e6 if isinstance(v, float) else v for v in before[key]]
    for node in output.get('nodes', []):
        node.get('extras', {}).pop('source_library', None)  # Recorded once in harbour-placements.json.
        node.get('extras', {}).pop('proposal', None)  # Scene and manifest already identify the adaptation.
    encoded = json.dumps(output, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    encoded += b' '*((-len(encoded)) % 4)
    result = struct.pack('<4sII', b'glTF', 2, 20+len(encoded)+len(binary_chunk))
    result += struct.pack('<I4s', len(encoded), b'JSON')+encoded+binary_chunk
    assert result[20+len(encoded):] == binary_chunk
    path.write_bytes(result)
    return len(raw), len(result)

def clean_blend(path):
    """Normalize Blender's embedded self-filename in an uncompressed save.

    Padding preserves Blender's fixed-size filename field and every block offset.
    Gzip is a supported native .blend container and carries no local filename.
    """
    path = Path(path).resolve()
    raw = path.read_bytes()
    assert raw.startswith(b'BLENDER'), 'Save with compress=False before cleaning'
    replacement = ('//'+path.name).encode('utf-8')
    for spelling in (str(path), path.as_posix()):
        value = spelling.encode('utf-8')
        if value in raw:
            assert len(replacement) <= len(value)
            raw = raw.replace(value, replacement+b'\0'*(len(value)-len(replacement)))
    # Factory startup screens may retain the file browser's Documents folder.
    # This is UI metadata; there are no external file dependencies in these scenes.
    for match in list(re.finditer(rb'[A-Za-z]:[\\/]Users[\\/][^\x00\r\n]{1,2048}', raw)):
        value = match.group()
        assert value.replace(b'\\', b'/').rstrip(b'/').endswith(b'/Documents'), 'Unexpected external dependency'
        raw = raw.replace(value, b'//'+b'\0'*(len(value)-2))
    # These are generated self-contained scenes with no external assets.
    assert b'C:\\Users\\' not in raw and b'C:/Users/' not in raw, 'Unexpected private path remains'
    path.write_bytes(gzip.compress(raw, compresslevel=6, mtime=0))

def clean(path):
    path = Path(path)
    raw = path.read_bytes()
    assert raw[:2] == b'\xff\xd8', path
    output = bytearray(raw[:2])
    offset = 2
    while offset < len(raw):
        start = offset
        assert raw[offset] == 255, (path, offset)
        while raw[offset] == 255:
            offset += 1
        marker = raw[offset]
        offset += 1
        if marker == 0xDA:  # Start of scan: keep the compressed pixels byte-for-byte.
            output.extend(raw[start:])
            break
        if marker == 0xD9:
            output.extend(raw[start:offset])
            break
        length = struct.unpack_from('>H', raw, offset)[0]
        assert length >= 2 and offset+length <= len(raw)
        # JFIF and Adobe colour signalling are structural. Drop EXIF/XMP/IPTC
        # and COM, including Blender's absolute local .blend filename.
        private_metadata = marker == 0xFE or (0xE0 <= marker <= 0xEF and marker not in (0xE0, 0xEE))
        if not private_metadata:
            output.extend(raw[start:offset+length])
        offset += length
    assert output[-2:] == b'\xff\xd9'
    path.write_bytes(output)
    return len(raw)-len(output)

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    results = []
    for folder in ('city-density', 'city-harbour'):
        for path in sorted((root/folder).glob('*.jpg')):
            removed = clean(path)
            assert b'C:\\Users\\' not in path.read_bytes()
            results.append(dict(file=path.relative_to(root).as_posix(), removedBytes=removed,
                                sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    for folder in ('city-density', 'city-harbour'):
        for path in (root/folder).glob('*.glb'):
            raw = path.read_bytes()
            size = struct.unpack_from('<I', raw, 12)[0]
            doc = json.loads(raw[20:20+size])
            def strings(value):
                if isinstance(value, str):
                    yield value
                elif isinstance(value, dict):
                    for child in value.values():
                        yield from strings(child)
                elif isinstance(value, list):
                    for child in value:
                        yield from strings(child)
            assert not any(':\\' in value or ':/Users/' in value for value in strings(doc)), path
    print(json.dumps(results, indent=2))
