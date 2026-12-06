"""Verify module GLBs, bearing sockets and demonstration connectivity."""
import json
import math
import struct
from pathlib import Path

root=Path(__file__).resolve().parent
kit=json.loads((root/"crossings.json").read_text())
assets=kit["assets"]
poses=kit["example"]["placements"]


def world(pose, point):
    angle=pose["quarterTurnsZ"]*math.pi/2
    x,y,z=point
    a,b,c=pose["position"]
    return a+x*math.cos(angle)-y*math.sin(angle), b+x*math.sin(angle)+y*math.cos(angle), c+z


def landing_contains(ident, point):
    pose=poses[ident]
    deck=assets[pose["module"]]["walkable"]["deck"]
    x0,y0,x1,y1=deck["bounds"]
    a,b=world(pose,(x0,y0,deck["height"])),world(pose,(x1,y1,deck["height"]))
    return (min(a[0],b[0])-.001<=point[0]<=max(a[0],b[0])+.001
            and min(a[1],b[1])-.001<=point[1]<=max(a[1],b[1])+.001
            and math.isclose(a[2],point[2],abs_tol=.026))


for ident, entry in assets.items():
    raw=(root/entry["mesh"]).read_bytes()
    assert struct.unpack_from("<4sII",raw)==(b"glTF",2,len(raw)),ident
    length,kind=struct.unpack_from("<I4s",raw,12)
    assert kind==b"JSON",ident
    data=json.loads(raw[20:20+length])
    assert len(data["nodes"])==1 and len(data["meshes"])==1,ident
    node=data["nodes"][0]
    assert node["extras"]["module_id"]==ident and not node.get("translation"),ident
    assert "textures" not in data and "images" not in data,ident
    assert json.loads(node["extras"]["roof_crossing"])=={
        "routes":entry["routes"],"mounts":entry.get("mounts",[])},ident
    for box in entry["colliders"].values():
        assert all(lo<hi for lo,hi in zip(box["min"],box["max"])),ident
    if "deckSurface" in entry:
        left,right=entry["mounts"]
        assert left["position"]==[0,0,0] and right["position"]==[entry["nominalGap"],0,entry["rise"]],ident
        assert left["bearing"]>.2 and right["bearing"]>.2,ident
        assert entry["routes"]["crossing"]["clearWidth"]==entry["clearWidth"],ident

for bridge,ends in kit["example"]["walkableLinks"].items():
    pose=poses[bridge]
    points=[world(pose,mount["position"]) for mount in assets[pose["module"]]["mounts"]]
    if bridge=="roof_bridge":
        assert all(math.dist(p,q)<=.026 for p,q in zip(points,kit["example"]["roofAnchors"])),bridge
    else:
        assert landing_contains(ends["from"],points[0]),bridge
        assert landing_contains(ends["to"],points[1]),bridge

for bridge,ends in kit["example"]["handLinks"].items():
    pose=poses[bridge]
    route=assets[pose["module"]]["routes"]["hands"]
    assert landing_contains(ends["from"],world(pose,route["startStand"])),bridge
    assert landing_contains(ends["to"],world(pose,route["endStand"])),bridge

print(f"{len(assets)} texture-free modules and four connected example crossings verified.")
