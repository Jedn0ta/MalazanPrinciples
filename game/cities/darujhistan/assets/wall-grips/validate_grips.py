"""Check the portable mesh pivots, passage and prototype route connectivity."""
import json
import math
import struct
from pathlib import Path

root = Path(__file__).resolve().parent
kit = json.loads((root / "grips.json").read_text())
assets = kit["assets"]
example = kit["example"]


def world(pose, point):
    angle = pose["quarterTurnsZ"]*math.pi/2
    x,y,z = point
    a,b,c = pose["position"]
    return a+x*math.cos(angle)-y*math.sin(angle), b+x*math.sin(angle)+y*math.cos(angle), c+z


for name, entry in assets.items():
    raw = (root / entry["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII", raw) == (b"glTF", 2, len(raw)), name
    length, kind = struct.unpack_from("<I4s", raw, 12)
    assert kind == b"JSON", name
    gltf = json.loads(raw[20:20+length])
    assert len(gltf["nodes"]) == 1 and len(gltf["meshes"]) == 1, name
    node = gltf["nodes"][0]
    assert node["extras"]["module_id"] == name and not node.get("translation"), name
    assert "textures" not in gltf and "images" not in gltf, name
    assert json.loads(node["extras"]["wall_grips"]) == entry["gripEdges"], name
    for rail in entry["gripEdges"]:
        assert len(rail["outwardPerSegment"]) == len(rail["hands"])-1, name
        assert all(math.isclose(math.hypot(*n),1,abs_tol=1e-5) for n in rail["outwardPerSegment"]), name
    for collider in entry["colliders"]:
        assert all(a<b for a,b in zip(collider["min"],collider["max"])), name

pose = example["placements"]
rails = [[world(pose[ident],p) for p in assets[pose[ident]["module"]]["gripEdges"][0]["hands"]]
         for ident in example["route"]]
for a,b in zip(rails,rails[1:]):
    p,q = a[-1],b[0]
    assert math.dist(p[:2],q[:2]) <= kit["prototype"]["maxHandTransferHorizontal"], (p,q)
    assert q[2]-p[2] <= kit["prototype"]["maxHandTransferVertical"], (p,q)
    assert q[2] >= p[2], (p,q)
last = pose[example["route"][-1]]
roof = assets[last["module"]]["gripEdges"][0]["exitStand"]
assert math.dist(world(last,roof),example["roofExit"]) < 1e-6

door = assets["balcony_door_bay"]
for bounds in door["colliders"]:
    assert bounds["min"][0] >= .599 or bounds["max"][0] <= -.599 or bounds["min"][2] >= 2.239
assert len([a for a in assets.values() if a["mounting"]=="window_socket"]) == 4
balconies = [a for a in assets.values() if a["mounting"]=="door_bay"]
assert len(balconies)==4
assert max(a["walkable"]["bounds"][2]-a["walkable"]["bounds"][0] for a in balconies)>4.5
assert all(a["doorAnchor"] == door["sockets"]["balcony"] and a["walkable"]["height"] == 0
           and a["walkable"]["bounds"][3] == 0 for a in balconies)
print(f"{len(assets)} GLB files, {len(rails)} connected grips, {len(balconies)} balconies with a shared entrance.")
