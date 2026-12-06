"""Package only the dependency closure of the referenced city and verify extraction."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

S = Path(__file__).resolve().parent
CITY = S.parent
ROOT = CITY.parents[2]
read = lambda p: json.loads(p.read_text(encoding='utf-8'))
assembly = read(S / 'assembly.json')
selected = {(S / name).resolve() for name in assembly['sourceFiles']}
names = ['assembly.json', 'placements.csv', 'asset-usage.csv', 'ASSEMBLY.md', 'README.md',
         'build_assembly.py', 'validate_assembly.py', 'package_modular.py', 'stream-city.mjs', 'build-report.json',
         'assembly-build-report.json', 'assembly-validation-report.json',
         'test-stream-city.mjs', 'test-import-loader.mjs', 'runtime-test-report.json']
selected.update(S / n for n in names)
selected.update(CITY / 'city-complete' / n for n in ['city-overview.jpg', 'architecture-detail.jpg', 'orientation-comparison.png'])
assert all(p.is_file() and p.is_relative_to(CITY) for p in selected)
assert not any(p.name in ('darujhistan-city.glb', 'darujhistan-collision.glb') or p.suffix == '.blend' for p in selected)
release = CITY / 'releases'
release.mkdir(exist_ok=True)
package = release / 'Darujhistan_Modular_v3.zip'
manifest = {'format': 'malaz-modular-package', 'version': 1, 'layoutRevision': assembly['layoutRevision'],
            'entry': 'game/cities/darujhistan/city-streaming/world.json',
            'assembly': 'game/cities/darujhistan/city-streaming/assembly.json',
            'files': [{'path': p.relative_to(ROOT).as_posix(), 'bytes': p.stat().st_size,
                       'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(selected)]}
with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for p in sorted(selected):
        z.write(p, p.relative_to(ROOT).as_posix())
    z.writestr('package-manifest.json', json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    z.writestr('START_HERE.md', '# Darúdžhistán — modulární město\n\n'
               'Začněte návodem [ASSEMBLY.md](game/cities/darujhistan/city-streaming/ASSEMBLY.md).\n\n'
               'Hlavní soupis: `game/cities/darujhistan/city-streaming/assembly.json`.\n'
               'Vstup pro dodaný Three.js načítač: `game/cities/darujhistan/city-streaming/world.json`.\n\n'
               'Zachovejte celou adresářovou strukturu. Sestava nepotřebuje celoměstský GLB ani Blender soubor.\n'
               'Kontrola po rozbalení: `python game/cities/darujhistan/city-streaming/validate_assembly.py`.\n\n'
               'Rozsah je exteriér. Neobsahuje interiéry, NPC ani herní navmesh. Nejde o spustitelnou aplikaci editoru.\n')
extracted = ROOT / 'package-check'
with zipfile.ZipFile(package) as z:
    assert z.testzip() is None
    for info in z.infolist():
        target = (extracted / info.filename).resolve()
        assert target.is_relative_to(extracted.resolve())
    z.extractall(extracted)
for info in manifest['files']:
    data = (extracted / info['path']).read_bytes()
    assert len(data) == info['bytes'] and hashlib.sha256(data).hexdigest() == info['sha256']
spec = importlib.util.spec_from_file_location('portable_check', S / 'validate_assembly.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.validate(extracted / 'game/cities/darujhistan/city-streaming')
report.update(zipFiles=len(manifest['files']) + 2, zipBytes=package.stat().st_size,
              sha256=hashlib.sha256(package.read_bytes()).hexdigest(), completeCityFilesPresent=False)
(release / 'modular-package-report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2))
