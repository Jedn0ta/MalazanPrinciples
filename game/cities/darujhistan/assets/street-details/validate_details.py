"""Check GLB pivots, independent lids, vegetation and continuity of the pipe grips."""
import json
import math
import struct
from pathlib import Path

root=Path(__file__).resolve().parent
kit=json.loads((root/"details.json").read_text())
assets=kit["assets"]
poses=kit["example"]["placements"]


def world(pose, point):
    x,y,z=point
    yaw=math.radians(pose["headingDegrees"])
    pitch=math.radians(pose["pitchDegrees"])
    y,z=y*math.cos(pitch)-z*math.sin(pitch),y*math.sin(pitch)+z*math.cos(pitch)
    a,b,c=pose["position"]
    return a+x*math.cos(yaw)-y*math.sin(yaw), b+x*math.sin(yaw)+y*math.cos(yaw), c+z


for name, entry in assets.items():
    raw=(root/entry["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII",raw)==(b"glTF",2,len(raw)),name
    size,kind=struct.unpack_from("<I4s",raw,12)
    assert kind==b"JSON",name
    gltf=json.loads(raw[20:20+size])
    assert len(gltf["nodes"])==1 and len(gltf["meshes"])==1,name
    assert "images" not in gltf and "textures" not in gltf,name
    node=gltf["nodes"][0]
    assert node["extras"]["module_id"]==name and "translation" not in node,name
    meta=json.loads(node["extras"]["street_detail"])
    if entry["category"]=="gaspipe":
        rails=json.loads(node["extras"]["wall_grips"])
        assert rails==entry["gripEdges"] and len(meta["pipeSockets"])==2,name
        for rail in rails:
            assert len(rail["outwardPerSegment"])+1==len(rail["hands"]),name
            assert all(math.isclose(math.hypot(*vector),1,abs_tol=1e-5)
                       for vector in rail["outwardPerSegment"]),name
    if entry["category"]=="door":
        assert meta["pivot"]=="hinge_at_threshold" and meta["suggestedSwingDegrees"][0]<0,name
    if entry["category"]=="chest_lid":
        assert meta["pivot"]=="rear_hinge"
        assert assets[meta["pairsWith"]]["category"]=="chest_base" and meta["pairsWith"]==entry["pairsWith"]
    if entry["category"]=="vegetation":
        assert not entry["colliders"] and meta["placementHint"],name

route=[(poses[name],assets[poses[name]["module"]]) for name in kit["example"]["pipeRoute"]]
for (a, asset_a),(b, asset_b) in zip(route,route[1:]):
    p=world(a,asset_a["pipeSockets"][1]["position"])
    q=world(b,asset_b["pipeSockets"][0]["position"])
    assert math.dist(p,q)<.001,(a,b,p,q)
    last=world(a,asset_a["gripEdges"][0]["hands"][-1])
    first=world(b,asset_b["gripEdges"][0]["hands"][0])
    assert math.dist(last,first)<.16,(a,b,last,first)
for base,lid in (("chest","chest_lid"),("chest_wide","chest_wide_lid")):
    p=world(poses[base],assets[poses[base]["module"]]["sockets"]["lid"])
    assert math.dist(p,poses[lid]["position"])<.002,(p,poses[lid]["position"])
for base,wheel,role in (("inline_valve","inline_wheel","local"),("main_valve","main_wheel","main")):
    body=assets[poses[base]["module"]]
    turn=assets[poses[wheel]["module"]]
    assert body["valveRole"]==role and body["wheelModule"]==poses[wheel]["module"]
    assert turn["pairsWith"]==poses[base]["module"] and turn["axis"]==[0,1,0]
    assert math.dist(world(poses[base],body["sockets"]["wheel"]),poses[wheel]["position"])<.001
assert assets["gasvalve_inline_body"]["pipeSockets"]==assets["gaspipe_lamp_feed"]["pipeSockets"]
assert assets["broken_crossing_ends"]["gapBetweenSafeEnds"]>1.2
assert not assets["broken_crossing_ends"]["walkable"]
print(f"{len(assets)} texture-free GLBs, two fitted lids, two valve assemblies and {len(route)} connected pipe sections verified.")
