"""Check editable building profiles and their separate detail modules."""
import json
import struct
from pathlib import Path

root=Path(__file__).resolve().parent
kit=json.loads((root/"aged-facades.json").read_text())
assets=kit["assets"]
for ident, entry in assets.items():
    raw=(root/entry["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII",raw)==(b"glTF",2,len(raw)),ident
    length,kind=struct.unpack_from("<I4s",raw,12)
    assert kind==b"JSON",ident
    data=json.loads(raw[20:20+length])
    assert len(data["nodes"])==1 and len(data["meshes"])==1,ident
    assert "textures" not in data and "images" not in data,ident
    node=data["nodes"][0]
    assert node["extras"]["module_id"]==ident and "translation" not in node,ident
    metadata=json.loads(node["extras"]["street_detail"])
    if entry["category"]=="building":
        assert metadata["pivot"]=="ground_center"
        assert metadata["character"]==entry["character"] and entry["walkable"]
    if entry["category"]=="wall_bay":
        assert metadata["moduleSize"]==[2.4,2.8] and metadata["mounting"]=="replace_bay"

buildings={x["character"] for x in assets.values() if x["category"]=="building"}
assert buildings=={"courtyard","overhang","terrace","tower"}
for name in ("aged_terrace_house","aged_courtyard_house"):
    assert len({plane["height"] for key,plane in assets[name]["walkable"].items() if key!="courtyard"})==2
positions=kit["example"]["placements"]
assert {x["module"] for x in positions.values()}==assets.keys()
print(f"{len(assets)} texture-free editable modules, including four distinct facade silhouettes.")
