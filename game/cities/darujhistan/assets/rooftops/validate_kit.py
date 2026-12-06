"""Check the nine GLB files and the sample block against the traversal contract."""
import json
import math
import struct
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "traversal.json").read_text())
assets = data["assets"]
block = data["sampleBlock"]
positions = block["placements"]
controller = data["sampleController"]
expected_actions = {"ladder", "wall_climb", "ledge", "walk", "mantle", "hand_over_hand"}
actions = set()


def world(point, asset):
    return [a + b for a, b in zip(point, positions[asset])]


def supported(point, ref):
    asset, name = ref.split("/")
    x, y, z = [a-b for a,b in zip(point,positions[asset])]
    surface = assets[asset]["walkable"][name]
    x0, y0, x1, y1 = surface["bounds"]
    return x0 <= x <= x1 and y0 <= y <= y1 and math.isclose(z,surface["height"],abs_tol=.001)


for name, asset in assets.items():
    raw = (root / asset["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII", raw) == (b"glTF", 2, len(raw)), name
    length, kind = struct.unpack_from("<I4s", raw, 12)
    assert kind == b"JSON", name
    gltf = json.loads(raw[20:20+length])
    assert gltf["nodes"][0]["extras"]["asset_id"] == name, name
    assert "translation" not in gltf["nodes"][0], name
    assert all("bufferView" in image for image in gltf["images"]), name
    primitives = gltf["meshes"][0]["primitives"]
    assert sum(gltf["accessors"][p["indices"]]["count"] // 3 for p in primitives) == asset["triangles"], name
    for collider in asset["colliders"].values():
        assert all(lo < hi for lo,hi in zip(collider["min"],collider["max"])), name
    for route_id, route in asset["traversal"].items():
        actions.add(route["action"])
        points = route["points"]
        assert len(points) >= 2 and all(len(p)==3 and all(map(math.isfinite,p)) for p in points), name
        if route["action"] in {"ladder","wall_climb"}:
            assert any(supported(world(points[-1],name), name+"/"+surface)
                       for surface in asset["walkable"]), (name,route_id)
        if "connects" in route:
            assert all(supported(world(p,name),name+"/"+surface)
                       for p,surface in zip((points[0],points[-1]),route["connects"])), (name,route_id)
        if route["action"] == "mantle":
            assert points[-1][2]-points[0][2] <= controller["mantleRise"], name
        if route["action"] == "hand_over_hand":
            assert all(math.isclose(point[2]-base[2],route["handHeight"],abs_tol=.001)
                       for point,base in zip((points[0],points[-1]),route["entry"])), name

assert actions == expected_actions
buildings = {name for name,asset in assets.items() if asset["layer"] == "buildings_proposed"}
assert len(buildings) == 7 and len(assets)-len(buildings) == 2
assert all(4 <= assets[name]["floors"] <= 6 for name in buildings)
assert buildings <= positions.keys()

graph = defaultdict(set)
for name in buildings:
    for route in assets[name]["traversal"].values():
        if "connects" in route:
            a,b = (name+"/"+surface for surface in route["connects"])
            graph[a].add(b)
            graph[b].add(a)
for link in block["connections"]:
    start, end = link["origin"],link["target"]
    graph[start].add(end)
    graph[end].add(start)
    if link["action"] == "jump":
        p,q = link["points"]
        assert math.dist(p[:2],q[:2]) <= controller["jumpSpan"], link
        assert abs(q[2]-p[2]) <= min(controller["jumpRise"], controller["jumpDrop"]), link
    else:
        source = link["asset"]
        route = assets[source]["traversal"][link["route"]]
        p,q = [world(point,source) for point in route["entry"]]
    assert supported(p,start) and supported(q,end), link

visited = set()
pending = ["daru_narrow_house/roof"]
while pending:
    name = pending.pop()
    if name not in visited:
        visited.add(name)
        pending.extend(graph[name] - visited)
assert {surface.split("/")[0] for surface in visited} == buildings
assert "daru_corner_house/attic_roof" in visited

print(f"{len(buildings)} buildings, {len(assets)} GLB files, {len(block['connections'])} cross-building links")
print("Triangles per building:", {name: assets[name]["triangles"] for name in sorted(buildings)})
