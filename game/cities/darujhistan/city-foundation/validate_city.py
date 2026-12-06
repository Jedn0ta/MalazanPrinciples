"""Check map provenance, separation of the covered strip and portable GLB exports."""
import json
import math
import struct
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from map_geometry import load_map

root=Path(__file__).resolve().parent
layout=json.loads((root/"layout.json").read_text())
trace, online, observations, shore, markers = load_map(root,layout)
control=json.loads((root.parent/"maps/control-points.json").read_text())
placement=json.loads((root/"city-placements.json").read_text())
assert trace["sourceId"] == control["sourceId"] == placement["sourceId"]
assert trace["sourcePdfSha256"] == control["sourcePdfSha256"]
assert trace["sourcePdfPageOneBased"] == control["sourcePdfPageOneBased"] == 6
assert layout["modelTransform"]["metricCalibration"] is None and trace["scaleBarPx"]["verifiedUnit"] is None
left,right=trace["bindingBandPx"]
old_lines={line["id"]:line for line in trace["lines"]}
assert len(old_lines)==len(trace["lines"])
for ident,feature in old_lines.items():
    path=feature["points"]
    assert len(path)>=2 and all(a!=b for a,b in zip(path,path[1:])), ident
    assert all(0<=x<trace["canvasPx"][0] and 0<=y<trace["canvasPx"][1] for x,y in path), ident
    assert all(x < left for x,y in path) or all(x > right for x,y in path), ident
assert online["sourceId"] == placement["supplementalSourceId"]
assert all(a[0]<b[0] for a,b in zip(shore,shore[1:]))
for feature in online["lines"]:
    registered=observations[feature["id"]]
    assert registered["sourceId"]==online["sourceId"]
    for field,i,j in (("joinFrom",0,-1),("joinTo",-1,0)):
        if field in feature:
            assert registered["points"][i]==observations[feature[field]]["points"][j]
for name in ("shore-centre","second-tier-way-centre","south-wall-east-of-gate"):
    assert any(left<x<right for x,y in observations[name]["points"]), name
assert markers["inner-gate-label"]["label"]=="Two-Ox Gate"
assert {p["number"] for p in markers.values() if "number" in p} | {p["mapNumber"] for p in control["points"]} == set(range(1,14))
arrow=trace["northArrowPx"]
vx,vy=arrow["tip"][0]-arrow["base"][0],arrow["base"][1]-arrow["tip"][1]
angle=math.atan2(vx,vy)
ox,oy=layout["modelTransform"]["originPx"]
units=layout["modelTransform"]["modelUnitsPerPixel"]
for point in control["points"]:
    x,y=point["x"]-ox,oy-point["y"]
    expected=(units*(x*math.cos(angle)-y*math.sin(angle)),units*(x*math.sin(angle)+y*math.cos(angle)))
    assert math.dist(expected,placement["sourceAnchorModels"][point["id"]]) < 1e-8
assert {item["pointId"] for item in layout["landmarkProxies"]} <= placement["sourceAnchorModels"].keys()

modules=placement["modules"]
assert {"blind","plaster","workshop","court","barrel_roof","towerbase","stall","arch","bridge","ladder"} <= {
    module["family"] for module in modules.values()
}
bazaar=placement["bazaar"]
local=bazaar["localPlacements"]
assert {"market_arch","market_stall_blue","market_stall_ochre","market_shade","fountain","roof_ladder"} <= {
    item["module"] for item in local
}
assert all(item["module"] in modules for item in local+placement["cityPlacements"])
for item in local:
    if item["module"] not in {"market_arch","market_shade"}:
        w,d,_=modules[item["module"]]["modelBoundsHint"]
        theta=item["rotationZ"]
        extent=.5*item["scale"]*(abs(w*math.cos(theta))+abs(d*math.sin(theta)))
        assert abs(item["position"][0])-extent>.56, item["id"]

for filename,count_min in (("darujhistan-city.glb",250),("darujhistan-modules.glb",len(modules))):
    raw=(root/filename).read_bytes()
    assert struct.unpack_from("<4sII",raw)==(b"glTF",2,len(raw)),filename
    length,kind=struct.unpack_from("<I4s",raw,12)
    assert kind==b"JSON",filename
    gltf=json.loads(raw[20:20+length])
    assert len(gltf["scenes"])==1 and len(gltf["nodes"])>=count_min,filename
    assert "images" not in gltf and "textures" not in gltf,filename
    nodes_with_modules={node.get("extras",{}).get("module_id") for node in gltf["nodes"]}
    if filename.endswith("modules.glb"):
        assert nodes_with_modules==modules.keys()
    else:
        mapped={node["name"]:node["extras"]["source_id"] for node in gltf["nodes"]
                if node.get("extras",{}).get("source_status","").startswith("MAPA")}
        assert mapped=={"MAPA | "+ident:feature["sourceId"]
                        for ident,feature in observations.items() if feature["kind"]!="island"}
        assert not any("binding-bridge" in node.get("name","") or "Okraj nejistoty" in node.get("name","")
                       for node in gltf["nodes"])

housing=sum(p["collection"].startswith("05") for p in placement["cityPlacements"])
print(f"{len(observations)} source lines including {len(online['lines'])} from the clean map, {housing} editable buildings, "
      f"{len(modules)} modules and {len(local)} bazaar placements verified.")
