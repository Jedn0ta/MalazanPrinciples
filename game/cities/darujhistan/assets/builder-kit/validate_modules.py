"""Verify module GLBs, attachment sockets and the alley-to-courtyard route."""
import json
import math
import struct
from pathlib import Path

root = Path(__file__).resolve().parent
kit = json.loads((root / "builder-catalog.json").read_text())
assets = kit["assets"]
example = kit["examples"]["facade_and_street"]
placements = example["placements"]


def world(instance, point):
    angle = instance["quarterTurnsZ"] * math.pi / 2
    x,y,z = point
    a,b,c = instance["position"]
    return a+x*math.cos(angle)-y*math.sin(angle), b+x*math.sin(angle)+y*math.cos(angle), c+z


for ident, entry in assets.items():
    raw = (root / entry["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII", raw) == (b"glTF", 2, len(raw)), ident
    length, kind = struct.unpack_from("<I4s", raw, 12)
    assert kind == b"JSON", ident
    gltf = json.loads(raw[20:20+length])
    assert gltf["nodes"][0]["extras"]["asset_id"] == ident, ident
    assert "translation" not in gltf["nodes"][0], ident
    assert all("bufferView" in image for image in gltf["images"]), ident
    gltf_triangles = sum(gltf["accessors"][p["indices"]]["count"] // 3
                         for p in gltf["meshes"][0]["primitives"])
    assert gltf_triangles == entry["triangles"], ident
    for socket_id, socket in entry["sockets"].items():
        if "opening" not in socket:
            continue
        x, _, z = socket["position"]
        width, height = socket["opening"]
        for geometry in entry["colliders"].values():
            lo, hi = geometry["min"], geometry["max"]
            assert hi[0] <= x-width/2+.001 or lo[0] >= x+width/2-.001 or (
                hi[2] <= z+.001 or lo[2] >= z+height-.001
            ), (ident, socket_id, geometry)

obstacles = []
floors = []
for ident, instance in placements.items():
    model = assets[instance["asset"]]
    if "anchor" in instance:
        parent = placements[instance["anchor"]["parent"]]
        slot = assets[parent["asset"]]["sockets"][instance["anchor"]["socket"]]
        assert slot["category"] in model["compatibleSockets"], ident
        assert math.dist(instance["position"],world(parent,slot["position"])) < 1e-5, ident
        assert instance["quarterTurnsZ"] == parent["quarterTurnsZ"], ident
    for bounds in model["colliders"].values():
        low, high = world(instance,bounds["min"]),world(instance,bounds["max"])
        if model["category"] != "ground":
            obstacles.append((ident,tuple(map(min,zip(low,high))),tuple(map(max,zip(low,high)))))
    if model["category"] == "ground":
        for plane in model["walkable"].values():
            x0,y0,x1,y1=plane["bounds"]
            a,b = (world(instance,(x,y,plane["height"])) for x,y in ((x0,y0),(x1,y1)))
            floors.append((min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1]),a[2]))

route=example["publicRoute"]
radius=route["clearWidth"]/2
for a,b in zip(route["points"],route["points"][1:]):
    intervals=math.ceil(math.dist(a,b)/.05)
    for i in range(intervals+1):
        x,y,z = [p+(q-p)*i/intervals for p,q in zip(a,b)]
        on_steps = 1.10-1e-5 <= x <= 2.70+1e-5 and abs(y-6.05) <= .775 and -.001 <= z <= .481
        assert on_steps or any(x0-1e-5<=x<=x1+1e-5 and y0-1e-5<=y<=y1+1e-5 and
                               abs(z-height)<.005 for x0,y0,x1,y1,height in floors), (x,y,z)
        for ident,lo,hi in obstacles:
            dx = max(lo[0]-x,0,x-hi[0])
            dy = max(lo[1]-y,0,y-hi[1])
            assert (z+.018 >= hi[2] or z+route["clearHeight"] <= lo[2] or
                    math.hypot(dx,dy) >= radius-.001), (ident,(x,y,z))
print(f"{len(assets)} GLB files, {len(placements)} editable placements and an unobstructed street-to-yard route")
