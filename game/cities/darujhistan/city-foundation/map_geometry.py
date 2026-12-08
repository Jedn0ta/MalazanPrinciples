"""Combine the original page trace with registered observations from the clean map."""
import json
from pathlib import Path


def load_map(root, layout):
    old = json.loads((root / layout["sourceTrace"]).read_text())
    online = json.loads((root / layout["supplementalTrace"]).read_text())
    registration = online["registration"]
    x0, x1 = registration["blendX"]

    def interpolate(a, b, weight):
        return [p + (q - p) * weight for p, q in zip(a, b)]

    def register(point):
        x, y = point
        weight = min(1, max(0, (x - x0) / (x1 - x0)))
        estimates = [[a*x+b*y+c for a,b,c in registration[side]]
                     for side in ("left", "right")]
        return interpolate(*estimates, weight)

    lines = {line["id"]: dict(line, sourceId=old["sourceId"]) for line in old["lines"]}
    for name, (start, stop) in online["trimExisting"].items():
        lines[name]["points"] = lines[name]["points"][start:stop]
    for feature in online["lines"]:
        observed = [register(point) for point in feature["points"]]
        first, last = observed[0], observed[-1]
        entry = lines[feature["joinFrom"]]["points"][-1] if "joinFrom" in feature else first
        exit = lines[feature["joinTo"]]["points"][0] if "joinTo" in feature else last
        corrections = [[p-q for p,q in zip(target, original)]
                       for target, original in ((entry, first), (exit, last))]
        corrected = []
        for i, point in enumerate(observed):
            offset = interpolate(*corrections, i/(len(observed)-1))
            corrected.append([round(p+shift, 2) for p,shift in zip(point,offset)])
        lines[feature["id"]] = dict(feature, points=corrected, sourceId=online["sourceId"])
    coast = (lines["shore-left"]["points"] + lines["shore-centre"]["points"][1:-1]
             + lines["shore-right"]["points"])
    markers = {point["id"]: dict(point, sourceId=old["sourceId"]) for point in old["pointObservations"]}
    for point in online["pointObservations"]:
        markers[point["id"]] = dict(point, point=[round(x,2) for x in register(point["point"])],
                                    sourceId=online["sourceId"])
    return old, online, lines, coast, markers
