"""Draw the north-up map trace without embedding the original scan."""
import html
import json
import math
from pathlib import Path

root=Path(__file__).resolve().parent
layout=json.loads((root/"layout.json").read_text())
trace=json.loads((root/layout["sourceTrace"]).read_text())
controls=json.loads((root.parent/"maps/control-points.json").read_text())
arrow=trace["northArrowPx"]
dx=arrow["tip"][0]-arrow["base"][0]
dy=arrow["base"][1]-arrow["tip"][1]
norm=math.hypot(dx,dy)
origin=(827,747)
cx,cy=580,440
lines={line["id"]:line for line in trace["lines"]}
extensions={line["id"]:line for line in layout["extensions"]}
styles={"shore":("#f2e7c7",3),"wall":("#604832",6),"primary":("#fff8e4",7),
        "secondary":("#f9edd3",3.3),"mole":("#b09772",6)}


def point(pair):
    x,y=pair[0]-origin[0],origin[1]-pair[1]
    return (cx+(x*dy-y*dx)/norm*.69,cy-(x*dx+y*dy)/norm*.69)


def polyline(points):
    return " ".join(f"{x:.2f},{y:.2f}" for x,y in map(point,points))


def label(x,y,value,size=14,fill="#302920",weight="500",stroke="none",width=0):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'stroke="{stroke}" stroke-width="{width}" paint-order="stroke">{html.escape(value)}</text>')


elements=[
    '<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="850" viewBox="0 0 1160 850">',
    '<title>Darujhistan — sever nahoře, přepis mapy a pracovní doplnění</title>',
    '<defs><clipPath id="frame"><rect x="22" y="96" width="1116" height="654" rx="14"/></clipPath></defs>',
    '<rect width="1160" height="850" fill="#171c1d"/>',
    '<g font-family="DejaVu Sans, sans-serif">',
    label(30,53,"Darujhistan",34,"#fff4dd","700"),
    label(32,77,"Toll the Hounds · PDF str. 6 · orientační přepis pro herní model",14,"#d1c9b8"),
    '<g clip-path="url(#frame)">',
    '<rect x="22" y="96" width="1116" height="654" fill="#245464"/>'
]
coast=(lines["shore-left"]["points"]+extensions["shore-binding-bridge"]["points"][1:-1]+
       lines["shore-right"]["points"]+[[1690,515],[2080,1890],[-330,1810],[-320,409]])
elements.append(f'<polygon points="{polyline(coast)}" fill="#998764"/>')
urban=[[437,699],[475,602],[552,658],[636,744],[686,809],[731,775],[783,757],
       [830,740],[948,660],[1060,567],[1097,548],[1108,713],[1104,865],
       [1039,922],[927,1018],[832,1015],[752,1010],[443,1007],[427,1001],[345,823],[396,771]]
elements.append(f'<polygon points="{polyline(urban)}" fill="#bba37d" opacity=".8"/>')
island=lines["tender-island"]["points"]
elements.append(f'<polygon points="{polyline(island)}" fill="#a38f68" stroke="#f2e7c7" stroke-width="2"/>')
elements.append(f'<polygon points="{polyline([[784,756],[829,735],[829,1027],[784,1027]])}" fill="#f3a45f" opacity=".24"/>')
for line in [*lines.values(),*extensions.values()]:
    uncertain=line["id"] in extensions
    if line["kind"] not in styles:
        continue
    color,width=styles[line["kind"]]
    dash=' stroke-dasharray="7 5"' if uncertain else ""
    if uncertain:
        color="#df6c35"
    elements.append(f'<polyline points="{polyline(line["points"])}" fill="none" stroke="{color}" '
                    f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
for item in layout["districtLabels"]:
    x,y=point(item["point"])
    elements.append(label(x-40,y-12,item["name"],13,"#392d21","700","#d8c6a9",2.5))
for name,pair,size in (("Lake Azur",(759,494),25),("Daru Bay",(740,644),21),("Tender Island",(1217,483),13)):
    x,y=point(pair)
    elements.append(label(x-32,y,name,size,"#d3e6e4","600"))
for marker in controls["points"]:
    x,y=point((marker["x"],marker["y"]))
    elements.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#1e3437" stroke="#f5ecda" stroke-width="1.5"/>')
    elements.append(f'<text x="{x}" y="{y+3.1}" text-anchor="middle" font-size="8" fill="#fff4dd">{marker["mapNumber"]}</text>')
x,y=point(layout["bazaar"]["centrePx"])
elements.extend([f'<rect x="{x-5.3}" y="{y-5.3}" width="10.6" height="10.6" fill="#bf582d" stroke="#fff4dd" stroke-width="1.5"/>',
                 label(x+11,y+17,"Bazar · návrh",13,"#6b2b1d","700","#dfcca6",2.5)])
elements.extend([
    '<path d="M1080 172v-40l-7 11 7-11 7 11" fill="none" stroke="#fff4dd" stroke-width="2.4"/>',
    label(1074,122,"S",16,"#fff4dd","700"),
    '</g>'
])
legend=[("Hradby","#a68d70"),("Hlavní a vedlejší cesty","#f9edd3"),("Zakrytý úsek / návrhové spojky","#df6c35")]
for x,(name,color) in zip((34,174,404),legend):
    elements.append(f'<path d="M{x} 778h24" stroke="{color}" stroke-width="4"/>')
    elements.append(label(x+31,783,name,13,"#efe3cc"))
elements.extend([
    label(34,815,"4 Phoenix Inn  ·  6 Majesty Hill  ·  8 K’rul’s Hill  ·  10 High Gallows Hill  ·  11 Baruk’s Estate  ·  13 Hinter’s Tower",13,"#efe3cc"),
    label(805,783,"Orientace přibližná · jednotka měřítka neověřená",12,"#d1c9b8"),
    "</g></svg>"
])
(root/"map-plan.svg").write_text("\n".join(elements)+"\n",encoding="utf-8")
