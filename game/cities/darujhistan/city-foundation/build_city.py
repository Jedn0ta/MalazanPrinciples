"""Blender 4.3: blender -b --python build_city.py -- --render"""
import bisect
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
layout = json.loads((ROOT/"layout.json").read_text())
trace = json.loads((ROOT/layout["sourceTrace"]).read_text())
controls = json.loads((ROOT.parent/"maps/control-points.json").read_text())["points"]


def lerp(a,b,t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def position(point):
    origin = layout["modelTransform"]["originPx"]
    scale = layout["modelTransform"]["modelUnitsPerPixel"]
    x,y = point[0]-origin[0],origin[1]-point[1]
    arrow = trace["northArrowPx"]
    ex,ey = (arrow["tip"][0]-arrow["base"][0],arrow["base"][1]-arrow["tip"][1])
    length = math.hypot(ex,ey)
    return ((x*ey-y*ex)*scale/length,(x*ex+y*ey)*scale/length)


def model_angle(degrees):
    origin = layout["modelTransform"]["originPx"]
    a=math.radians(degrees)
    x,y = position((origin[0]+math.cos(a),origin[1]+math.sin(a)))
    return math.atan2(y,x)


def inside(point, polygon):
    x,y = point
    result = False
    for (x0,y0),(x1,y1) in zip(polygon,polygon[1:]+polygon[:1]):
        if (y0>y) != (y1>y) and x < x0+(y-y0)*(x1-x0)/(y1-y0):
            result = not result
    return result


def segment_distance(point, a, b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((point[0]-a[0])*dx+(point[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return math.dist(point,(a[0]+t*dx,a[1]+t*dy))


def ground_height(point):
    x,y=point
    # Deliberately hypothetical relief; hills remain controlled by the map points.
    hills = [(1075,613,4.0,43),(1086,742,2.7,36),(1061,776,2.0,32),
             (993,825,1.35,65),(696,948,1.25,117),(441,876,.95,70)]
    return .28+sum(height*math.exp(-.5*((x-cx)**2+(y-cy)**2)/spread**2)
                   for cx,cy,height,spread in hills)


bpy.ops.wm.read_factory_settings(use_empty=True)
city = bpy.context.scene
city.name = "Darujhistan | městský model"
city.unit_settings.system = "NONE"
COLORS = {
    "water": (.075,.31,.39), "land": (.48,.46,.32), "earth": (.59,.52,.36),
    "bank": (.77,.69,.49), "road": (.90,.84,.71), "alley": (.74,.67,.53),
    "wall": (.62,.56,.45), "cap": (.76,.68,.53), "ivory": (.93,.86,.73),
    "sand": (.85,.70,.49), "ochre": (.74,.53,.30), "terracotta": (.63,.34,.23),
    "stone": (.63,.62,.55), "blue": (.18,.44,.55), "green": (.28,.55,.49),
    "shadow": (.30,.29,.26), "uncertain": (.86,.34,.13), "market_floor": (.82,.75,.63),
    "civic": (.83,.78,.62),
}
MATS={}
for key,color in COLORS.items():
    material = bpy.data.materials.new(key)
    material.diffuse_color = (*color,1)
    material.use_nodes = True
    shader = material.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value=(*color,1)
    shader.inputs["Roughness"].default_value=.84
    MATS[key]=material


def collection(name, scene=city, parent=None):
    value=bpy.data.collections.new(name)
    (parent or scene.collection).children.link(value)
    return value


terrain_col = collection("01 · Voda, pobřeží a pracovní reliéf")
source_col = collection("02 · Hradby a cesty · čitelné úseky z mapy")
proposal_col = collection("03 · Vazba · návrhové spojky a vyznačená nejistota")
landmark_col = collection("04 · Orientační body · objemové zástupné stavby")
housing_col = collection("05 · Návrhová zástavba · editovatelné instance")
bazaar_col = collection("06 · Návrhový bazar · samostatné moduly")
guide_col = collection("07 · Mapové značky a popisy")
module_scene = bpy.data.scenes.new("Darujhistan | katalog modulů")
module_scene.unit_settings.system = "NONE"
module_col = collection("Díly | samostatně vybratelné",module_scene)


class Geometry:
    def __init__(self):
        self.vertices=[]
        self.faces=[]
        self.materials=[]

    def add(self, vertices, faces, material):
        index=len(self.vertices)
        self.vertices.extend(vertices)
        self.faces.extend(tuple(index+i for i in face) for face in faces)
        self.materials.extend([material]*len(faces))

    def solid(self, polygon, z0,z1,material):
        n=len(polygon)
        lower=[(x,y,z0) for x,y in polygon]
        upper=[(x,y,z1) for x,y in polygon]
        area=sum(x0*y1-x1*y0 for (x0,y0),(x1,y1) in zip(polygon,polygon[1:]+polygon[:1]))
        if area<0:
            lower.reverse()
            upper.reverse()
        self.add(lower+upper,[tuple(reversed(range(n))),tuple(range(n,n*2))]+
                 [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],material)

    def box(self,x,y,z,w,d,h,material):
        self.solid([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],z,z+h,material)

    def cylinder(self,x,y,z,r,h,material,sides=8):
        polygon=[(x+r*math.cos(i*math.tau/sides),y+r*math.sin(i*math.tau/sides)) for i in range(sides)]
        self.solid(polygon,z,z+h,material)

    def span(self,x0,x1,y,z0,z1,depth,material):
        self.box((x0+x1)/2,y,z0,x1-x0,depth,z1-z0,material)

    def build(self,ident, group):
        mesh=bpy.data.meshes.new(ident)
        mesh.from_pydata(self.vertices,[],self.faces)
        mesh.update()
        names=list(dict.fromkeys(self.materials))
        for key in names:
            mesh.materials.append(MATS[key])
        for polygon,key in zip(mesh.polygons,self.materials):
            polygon.material_index=names.index(key)
        obj=bpy.data.objects.new(ident,mesh)
        group.objects.link(obj)
        return obj


def page_mesh(name, path, group, width, material, wall=False, flat_height=None):
    shape=Geometry()
    segments=[(a,b) for a,b in zip(path,path[1:]) if a!=b]
    samples=[]
    for a,b in segments:
        count=math.ceil(math.dist(a,b)/5)
        samples.extend(lerp(a,b,i/count) for i in range(count))
    samples.append(tuple(segments[-1][1]))
    xy=[Vector(position(p)) for p in samples]
    sides=[]
    for i,point in enumerate(xy):
        left=(point-xy[i-1]).normalized() if i else (xy[1]-point).normalized()
        right=(xy[i+1]-point).normalized() if i+1<len(xy) else left
        blend=(left+right).normalized()
        normal=Vector((-blend.y,blend.x))*width/(2*max(.48,blend.dot(left)))
        z=flat_height if flat_height is not None else ground_height(samples[i])+.066
        sides.append(((point.x+normal.x,point.y+normal.y,z),(point.x-normal.x,point.y-normal.y,z)))
    low=[p for edge in sides for p in edge]
    faces=[(i,i+1,i+3,i+2) for i in range(0,len(low)-2,2)]
    if not wall:
        shape.add(low,faces,material)
    else:
        n=len(low)
        high=[(x,y,z+1.50) for x,y,z in low]
        sides=[(i,i+2,i+2+n,i+n) for i in range(0,n-2,2)]
        sides += [(i,i+n,i+2+n,i+2) for i in range(1,n-2,2)]
        sides.extend([(0,n,n+1,1),(n-2,n-1,2*n-1,2*n-2)])
        shape.add(low+high,[tuple(n+i for i in face) for face in faces]+sides,material)
    return shape.build(name,group)


def asset(ident,w,d,h,floors,kind,finish):
    a=Geometry()
    if kind in {"row","blind","workshop","plaster","towerbase"}:
        a.box(0,0,-.25,w,d,h+.12,finish)
        a.box(0,0,h-.19,w+.13,d+.13,.19,"cap")
        if kind in {"blind","plaster","towerbase"}:
            a.box(0,0,h-.03,w+.02,d+.02,.14,finish)
            for x in (-w/2+.065,w/2-.065):
                a.box(x,0,h,.13,d,.24,finish)
            a.box(0,d/2-.065,h,w-.26,.13,.24,finish)
        if kind!="blind":
            a.box(.25,-d/2-.025,0,min(w*.27,.49),.07,.75,"shadow")
        if kind in {"row","towerbase"}:
            for i in range(floors-1):
                z=.95+i*(h-.6)/floors
                x=-w*.22 if i%2 else w*.15
                a.box(x,-d/2-.022,z,.31,.05,.33,"shadow")
                a.box(x,-d/2-.052,z-.05,.39,.11,.07,"cap")
        if kind=="workshop":
            a.box(w*.2,d*.15,h,.43,.43,.96,"terracotta")
            a.box(w*.2,d*.15,h+.85,.59,.56,.13,"cap")
            a.box(0,-d/2-.32,.91,w*.68,.66,.095,"ochre")
        if kind=="towerbase":
            a.box(w*.24,d*.18,h,w*.50,d*.57,.78,"sand")
            a.box(w*.24,d*.18,h+.78,w*.56,d*.63,.12,"cap")
    elif kind == "court":
        a.box(0,d*.32,-.25,w,d*.36,h+.25,finish)
        for s in (-1,1):
            a.box(s*w*.37,-d*.13,-.25,w*.26,d*.75,h*.77+.25,finish)
            a.box(s*w*.37,-d*.13,h*.77,w*.27,d*.77,.15,"cap")
        for s in (-1,1):
            a.box(s*w*.23,-d*.43,-.25,w*.21,d*.18,h*.57+.25,finish)
        a.box(0,-d*.43,h*.32,w*.48,d*.18,h*.25,finish)
        a.box(0,d*.32,h,w+.09,d*.38,.15,"cap")
        a.box(0,-d*.43,h*.57,w,d*.19,.12,"cap")
    elif kind == "civic":
        for z,width,depth,hi in ((-.25,w,d,h*.33+.25),(h*.33,w*.76,d*.74,h*.34),
                                  (h*.67,w*.49,d*.48,h*.33)):
            a.box(0,0,z,width,depth,hi,finish)
            a.box(0,0,z+hi,width+.12,depth+.12,.14,"cap")
        a.box(0,-d*.47,0,w*.58,d*.32,.23,"stone")
    elif kind in {"belfry","lookout","lighthouse"}:
        a.box(0,0,-.25,w*.75,d*.77,h*.71+.25,finish)
        a.box(0,0,h*.66,w,d,.19,"cap")
        if kind=="belfry":
            for x in (-w*.32,w*.32):
                for y in (-d*.31,d*.31):
                    a.box(x,y,h*.70,.16,.16,h*.24,"terracotta")
            a.box(0,0,h*.92,w,d,h*.07,"green")
            a.add([(-w/2,-d/2,h*.99),(w/2,-d/2,h*.99),(w/2,d/2,h*.99),
                   (-w/2,d/2,h*.99),(0,0,h*1.14)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],"green")
        else:
            a.box(0,0,h*.72,w*.64,d*.67,h*.2,"ivory")
            a.cylinder(0,0,h*.92,w*.50,.18,"blue" if kind=="lighthouse" else "cap")
    elif kind == "barrel_roof":
        a.box(0,0,-.25,w,d,h*.69+.25,finish)
        n=12
        lower=[(-w/2,h*.69),(w/2,h*.69)]
        profile=lower+[(w/2*math.cos(i*math.pi/n),h*.69+h*.36*math.sin(i*math.pi/n)) for i in range(1,n)]
        vertices=[(x,y,z) for y in (-d/2,d/2) for x,z in profile]
        m=len(profile)
        a.add(vertices,[tuple(range(m)),tuple(reversed(range(m,m*2)))]+
              [(i,i+m,(i+1)%m+m,(i+1)%m) for i in range(m)],"terracotta")
    elif kind == "arch":
        spring=h*.54
        inside_radius=w*.33
        outside_radius=w*.49
        for sign in (-1,1):
            a.box(sign*w*.41,0,-.1,w*.18,d,spring+.1,"sand")
        for i in range(11):
            angle0,angle1=(math.pi*j/11 for j in (i,i+1))
            profile=[(r*math.cos(angle),spring+r*math.sin(angle))
                     for angle,r in ((angle0,inside_radius),(angle1,inside_radius),
                                     (angle1,outside_radius),(angle0,outside_radius))]
            a.add([(x,y,z) for y in (-d/2,d/2) for x,z in profile],
                  [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],
                  "cap" if i%2 else "ivory")
    elif kind == "stall":
        for x in (-w*.41,w*.41):
            for y in (-d*.35,d*.35):
                a.box(x,y,0,.088,.088,h*.82,"shadow")
        a.box(0,-d*.23,h*.41,w*.89,d*.39,.15,"sand")
        for i in range(6):
            x=(i-2.5)*w/6
            a.box(x,0,h*.81,w/6-.009,d,.067,finish if i%2 else "ivory")
    elif kind == "shade":
        for x in (-w*.47,w*.47):
            for y in (-d*.46,d*.46):
                a.box(x,y,0,.105,.105,h,"shadow")
        for i in range(8):
            x=(i-3.5)*w/8
            if i%2:
                a.box(x,0,h,w/8-.05,d,.068,finish)
    elif kind == "steps":
        for index in range(4):
            a.box(0,-d/2+(index+.5)*d/4,-.14,w,d/4,(index+1)*h/4+.14,"cap")
    elif kind=="fountain":
        for i in range(8):
            angle0,angle1=(j*math.tau/8 for j in (i,i+1))
            ring=[(r*math.cos(angle),r*math.sin(angle))
                  for angle,r in ((angle0,w*.34),(angle0,w*.5),(angle1,w*.5),(angle1,w*.34))]
            a.solid(ring,0,h,"ivory")
        a.cylinder(0,0,.07,w*.35,h*.45,"blue")
        a.cylinder(0,0,.05,.14,h*1.4,"stone")
    elif kind=="bridge":
        for i in range(10):
            t=(i+.5)/10
            a.box(0,d*(t-.5),h*t,w,d/10-.010,.077,"ochre")
        for x in (-w*.43,w*.43):
            for i in range(4):
                t=i/3
                a.box(x,d*(t-.5),h*t,.06,.06,.31,"shadow")
        for x in (-w*.43,w*.43):
            vertices=[(x+u,y,z) for u in (-.032,.032) for y,z in
                      ((-d/2,.27),(d/2,h+.27),(d/2,h+.33),(-d/2,.33))]
            a.add(vertices,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],"shadow")
    elif kind=="ladder":
        for x in (-w*.43,w*.43):
            a.box(x,0,0,.056,d,h,"ochre")
        for i in range(8):
            a.box(0,-.013,.15+i*.20,w,.069,.049,"shadow")
    elif kind=="wallpanel":
        a.box(0,0,0,w,d,h,finish)
    elif kind=="window":
        a.box(0,0,0,w,d,h,"blue")
        for x in (-w*.54,0,w*.54):
            a.box(x,-d/2,.01,.055,.09,h,"cap")
        a.box(0,-d/2,.01,w+.2,.14,.08,"cap")
    obj=a.build(ident,module_col)
    obj.asset_mark()
    obj.asset_data.description=kind
    obj["module_id"]=ident
    obj["status"]="NÁVRH"
    obj["level_hint"]=floors
    return obj


SPECS = {
    "plain_house": (2.14,2.70,2.47,3,"blind","ivory"),
    "tall_row": (2.11,2.55,3.54,5,"row","ochre"),
    "plaster_house": (2.65,2.86,2.88,4,"plaster","sand"),
    "step_house": (2.72,2.95,2.99,4,"towerbase","ivory"),
    "workshop": (2.14,2.45,1.55,2,"workshop","stone"),
    "courtyard_house": (4.72,4.26,3.19,4,"court","sand"),
    "arched_house": (2.25,2.75,2.36,3,"barrel_roof","sand"),
    "civic_terraces": (4.5,3.8,2.12,3,"civic","civic"),
    "belfry": (1.72,1.65,4.45,5,"belfry","stone"),
    "lookout": (1.5,1.6,4.62,6,"lookout","ochre"),
    "lighthouse": (1.38,1.44,4.84,5,"lighthouse","ivory"),
    "market_arch": (2.50,.43,1.46,0,"arch","sand"),
    "market_stall_blue": (1.64,1.12,1.14,0,"stall","blue"),
    "market_stall_ochre": (1.64,1.12,1.14,0,"stall","terracotta"),
    "market_shade": (3.18,2.9,1.68,0,"shade","green"),
    "yard_steps": (1.15,1.05,.44,0,"steps","cap"),
    "fountain": (1.65,1.65,.39,0,"fountain","stone"),
    "roof_bridge": (.70,1.40,.64,0,"bridge","ochre"),
    "roof_ladder": (.43,.11,1.97,0,"ladder","ochre"),
    "wall_blank": (1.8,.22,1.18,0,"wallpanel","ivory"),
    "window_optional": (.48,.13,.51,0,"window","blue")
}
modules = {ident: asset(ident,*spec) for ident,spec in SPECS.items()}
for i,obj in enumerate(modules.values()):
    obj.location=((i%5)*6.2,(i//5)*6,0)
placements=[]


def instance(module, ident, xyz, angle=0, scale=1, group=housing_col, record=True):
    obj=bpy.data.objects.new(ident,modules[module].data)
    group.objects.link(obj)
    obj.location=xyz
    obj.rotation_euler.z=angle
    obj.scale=(scale,scale,scale)
    obj["module_id"]=module
    obj["status"]="NÁVRH"
    if record:
        placements.append(dict(id=ident,module=module,position=list(xyz),rotationZ=angle,scale=scale,
                               collection=group.name))
    return obj


lines={line["id"]:line for line in trace["lines"]}
extensions={line["id"]:line for line in layout["extensions"]}
shore=(lines["shore-left"]["points"]+extensions["shore-binding-bridge"]["points"][1:-1]+
       lines["shore-right"]["points"])
shore_x=[p[0] for p in shore]
water=Geometry()
water.box(*position((804,748)),-.26,540,470,.16,"water")
water.build("Lake Azur / Daru Bay",terrain_col)

# Generate a common terrain under water, roads and all proposed buildings.
ground=Geometry()
columns=[]
terrain_shore=[[-130,410],*shore,[1690,449]]
for left,right in zip(terrain_shore,terrain_shore[1:]):
    count=math.ceil((right[0]-left[0])/5)
    columns.extend(lerp(left,right,i/count) for i in range(count))
columns.append(terrain_shore[-1])
rows=132
vertices=[]
for point in columns:
    for row in range(rows+1):
        p=lerp(point,(point[0],1520),row/rows)
        vertices.append((*position(p),ground_height(p)))
faces=[[],[]]
for column in range(len(columns)-1):
    for row in range(rows):
        index=column*(rows+1)+row
        faces[int(row>=61)].append((index,index+1,index+rows+2,index+rows+1))
ground.add(vertices,faces[0]+faces[1],"land")
ground.materials[len(faces[0]):]=["earth"]*len(faces[1])
ground_mesh=ground.build("Břeh a terén · výšky navržené",terrain_col)
for face in ground_mesh.data.polygons:
    face.use_smooth=True

island=Geometry()
island.solid([position(p) for p in lines["tender-island"]["points"][:-1]],-.11,.28,"land")
island.build("Tender Island",terrain_col)
for line in [*lines.values(),*extensions.values()]:
    uncertain=line["id"] in extensions
    kind=line["kind"]
    if kind=="island":
        continue
    width,material={"shore":(.61,"bank"),"wall":(.78,"wall"),"primary":(1.63,"road"),
                    "secondary":(.88,"alley"),"mole":(1.12,"stone")}[kind]
    label=("NÁVRH | " if uncertain else "MAPA | ")+line["id"]
    obj=page_mesh(label,line["points"],proposal_col if uncertain else source_col,width,
                  "uncertain" if uncertain else material,wall=(kind=="wall"),flat_height=.22 if kind=="mole" else None)
    obj["source_status"]="NÁVRH · zakryto vazbou" if uncertain else "MAPA · přibližný přepis linie"

for px in (788,826):
    for y in range(756,1017,16):
        ix=bisect.bisect_right(shore_x,px)-1
        a,b=shore[ix:ix+2]
        coast=lerp(a,b,(px-a[0])/(b[0]-a[0]))[1]
        if y>=coast+6:
            page_mesh("Okraj nejistoty",[(px,y),(px,y+8)],proposal_col,.25,"uncertain")

points={point["id"]:dict(point=point.get("point",[point.get("x"),point.get("y")]),
                        label=point.get("label",point["id"])) for point in controls+trace["pointObservations"]}
for landmark in layout["landmarkProxies"]:
    ident=landmark["pointId"]
    anchor=points[ident]["point"]
    z=.20 if ident=="lighthouse" else ground_height(anchor)
    obj=instance(landmark["module"],points[ident]["label"],(*position(anchor),z),
                 model_angle(landmark["angle"]),landmark["scale"],landmark_col)
    obj["point_source"]=ident

for ident,note in points.items():
    pin=bpy.data.objects.new(note["label"],None)
    pin.empty_display_size=.52
    pin.show_name=True
    pin.location=(*position(note["point"]),ground_height(note["point"]))
    pin["map_id"]=ident
    guide_col.objects.link(pin)
guide_col.hide_render=True

# Blocks are proposed fill. Keep the traced streets, shore and covered strip free.
urban = [[437,699],[475,602],[500,608],[552,658],[607,713],[661,776],[686,809],[731,775],
         [783,757],[830,740],[890,700],[948,660],[1004,610],[1060,567],[1097,548],
         [1108,675],[1108,838],[1104,865],[1039,922],[964,984],[927,1018],[904,1021],
         [832,1015],[752,1010],[443,1007],[427,1001],[379,904],[345,823],[396,771]]
street_segments=[]
for line in [*lines.values(),*extensions.values()]:
    kind=line["kind"]
    if kind in {"primary","secondary","wall","shore"}:
        clearance={"primary":5.2,"secondary":3.35,"wall":5.4,"shore":5.7}[kind]
        for a,b in zip(line["points"],line["points"][1:]):
            if a!=b:
                street_segments.append((a,b,clearance))
occupied=[]
pixel_scale=layout["modelTransform"]["modelUnitsPerPixel"]
for mark in layout["landmarkProxies"]:
    point=points[mark["pointId"]]["point"]
    occupied.append((*point,math.hypot(*SPECS[mark["module"]][:2])*mark["scale"]/(2*pixel_scale)+2))
occupied.append((*layout["bazaar"]["centrePx"],30.0))

rng=random.Random(44)
candidates=[(x+rng.uniform(-3,3),y+rng.uniform(-3,3)) for y in range(580,1012,10)
            for x in range(360,1104,10)]
rng.shuffle(candidates)
housing_ids=["plain_house","tall_row","plaster_house","step_house","workshop","courtyard_house","arched_house"]
count=0
for point in candidates:
    x,y=point
    checks=[(a,b,r) for a,b,r in street_segments
            if min(a[0],b[0])-27<x<max(a[0],b[0])+27 and min(a[1],b[1])-27<y<max(a[1],b[1])+27]
    if not inside(point,urban) or 776<x<836:
        continue
    ids_weights=[25,12,16,12,22,4,9] if x<780 else [12,16,15,12,8,19,18]
    ident=rng.choices(housing_ids,ids_weights)[0]
    w,d,*_=SPECS[ident]
    scale=rng.uniform(.78,1.14)
    radius=math.hypot(w,d)*scale/(2*pixel_scale)
    if any(math.hypot(x-a,y-b)<radius+other+1.6 for a,b,other in occupied):
        continue
    if checks:
        a,b,_=min(checks,key=lambda t:segment_distance(point,t[0],t[1]))
        direction=math.atan2(b[1]-a[1],b[0]-a[0])
    else:
        direction=math.radians(26 if x<780 else -35)
    direction+=rng.choice((0,0,math.pi,math.pi/2)) + rng.uniform(-.11,.11)
    u=Vector((math.cos(direction),math.sin(direction)))
    v=Vector((-u.y,u.x))
    perimeter=[Vector(point)+u*dx*w*scale/(2*pixel_scale)+v*dy*d*scale/(2*pixel_scale)
               for dx,dy in ((-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0))]
    if not all(inside(p,urban) for p in perimeter):
        continue
    if any(any(segment_distance(p,a,b)<clearance for a,b,clearance in checks)
           for p in [point,*perimeter]):
        continue
    z=min(ground_height(p) for p in perimeter)+.04
    count+=1
    instance(ident,f"Blok {count:03d} · {ident}",(*position(point),z),model_angle(math.degrees(direction)),scale)
    occupied.append((x,y,radius))


market_spec = layout["bazaar"]
bxy=position(market_spec["centrePx"])
bz=ground_height(market_spec["centrePx"])+.07
bangle=model_angle(market_spec["angleDegreesPage"])
bazaar_scene=bpy.data.scenes.new("Darujhistan | výřez bazaru")
bazaar_scene.unit_settings.system="NONE"
market_example_col=collection("Trh | plocha, budovy a volné stavební díly",bazaar_scene)
market_pieces=[]


def market_piece(ident,module,x,y,z=0,angle=0,scale=1):
    rotation=math.radians(angle)
    instance(module,ident,(x,y,z),rotation,scale,market_example_col,record=False)
    xx=bxy[0]+x*math.cos(bangle)-y*math.sin(bangle)
    yy=bxy[1]+x*math.sin(bangle)+y*math.cos(bangle)
    instance(module,ident, (xx,yy,bz+z),bangle+rotation,scale,bazaar_col)
    market_pieces.append({"id":ident,"module":module,"position":[x,y,z],
                          "rotationZ":rotation,"scale":scale})


# The center remains open, while the entry axis and side alleys use different widths.
market_piece("Přední oblouk","market_arch",0,-4.0)
market_piece("Zadní oblouk","market_arch",0,3.98)
market_piece("Pergola nad krytou uličkou","market_shade",0,-1.74)
market_piece("Západní dům se slepou stěnou","plain_house",-4.1,-2.46,0,90,1.2)
market_piece("Úzký patrový dům","tall_row",4.45,-2.49,0,-90,1.06)
market_piece("Dílna u vedlejšího průchodu","workshop",-4.3,.46,0,90,1.05)
market_piece("Oblouková střecha","arched_house",4.47,.66,0,-90,1.13)
market_piece("Dům se dvorem","courtyard_house",-3.37,3.73,.18,0,.90)
market_piece("Dům s ustoupeným patrem","step_house",4.36,3.78,0,-90,1.05)
market_piece("Voda otevřeného dvorku","fountain",-1.56,1.53)
market_piece("Stupně k soukromému dvoru","yard_steps",-3.36,2.25,0)
market_piece("Nízký oddělovací panel","wall_blank",1.56,4.15,0,0)
for i,(x,y,angle) in enumerate([(-2.04,-3.04,90),(2.02,-3.10,-90),(-2.08,-1.38,90),
                                   (2.05,-1.36,-90),(1.72,.96,0),(2.43,2.54,-90)]):
    market_piece("Stánek "+str(i+1),"market_stall_blue" if i%2 else "market_stall_ochre",x,y,0,angle,.83)
market_piece("Dřevěná lávka na střechu dvora","roof_bridge",-4.94,1.73,1.57)
market_piece("Žebřík k dílně","roof_ladder",-2.99,.23,0,90)
market_piece("Volitelná okenice","window_optional",4.25,-3.84,1.72,0,.94)

market_floor=Geometry()
market_floor.box(0,0,-.17,12.2,11.3,.16,"market_floor")
market_floor.box(0,0,-.008,2.53,10.05,.011,"road")
market_floor.box(0,1.63,-.007,8.2,2.16,.009,"alley")
market_floor.build("Trh · vyrovnaná parcela a dvě průchozí osy",market_example_col)
city_floor=bpy.data.objects.new("Trh · vyrovnaná parcela",bpy.data.meshes["Trh · vyrovnaná parcela a dvě průchozí osy"])
bazaar_col.objects.link(city_floor)
city_floor.location=(*bxy,bz)
city_floor.rotation_euler.z=bangle
market_pin=bpy.data.objects.new("Bazar Gadrobi · NÁVRH",None)
market_pin.show_name=True
market_pin.location=(*bxy,bz)
guide_col.objects.link(market_pin)


def studio(scene,location,target,width,resolution):
    scene.world=bpy.data.worlds.new(scene.name+" | obloha")
    scene.world.use_nodes=True
    background=scene.world.node_tree.nodes["Background"]
    background.inputs[0].default_value=(.24,.31,.43,1)
    background.inputs[1].default_value=.36
    sun_data=bpy.data.lights.new("Slunce","SUN")
    sun_data.energy=2.2
    sun_data.angle=.16
    sun_data.color=(1,.90,.76)
    sun=bpy.data.objects.new("Slunce",sun_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler=Vector((.45,.65,-1.1)).to_track_quat("-Z","Y").to_euler()
    data=bpy.data.cameras.new("Náhled")
    data.type="ORTHO"
    data.ortho_scale=width
    data.clip_end=1600
    camera=bpy.data.objects.new("Náhled",data)
    scene.collection.objects.link(camera)
    camera.location=location
    rotation=(Vector(target)-camera.location).to_track_quat("-Z","Y")
    camera.rotation_euler=rotation.to_euler()
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.samples=28
    scene.cycles.use_denoising=False
    scene.render.resolution_x,scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="JPEG"
    scene.render.image_settings.quality=91
    scene.view_settings.view_transform="AgX"
    return camera


target=position((805,782))
city_camera=studio(city,(target[0]+91,target[1]-184,208),(*target,1.9),229,(1460,956))
bazaar_camera=studio(bazaar_scene,(13.4,-20.3,17),(0,.2,1.3),16.7,(1250,950))
studio(module_scene,(38,-28,31),(11,9,0),37,(1200,850))

data={
    "schemaVersion":1,"status":"NÁVRH","sourceId":trace["sourceId"],"unit":"arbitrary-model-unit",
    "gltfPositionFromAuthoring":["x","z","-y"],
    "modules":{ident:{"modelBoundsHint":list(spec[:3]),"levels":spec[3],"family":spec[4],
                      "catalogTranslation":list(modules[ident].location),
                      "status":"NÁVRH"} for ident,spec in SPECS.items()},
    "cityPlacements":placements,
    "bazaar": {"localPlacements":market_pieces,"worldOrigin":[*bxy,bz],"rotationZ":bangle,
               "walkAxisLocal":[[0,-5,0],[0,-3,0],[0,-1,0],[0,2,0],[0,5,0]],
               "sideConnectionLocal":[[0,1.52,0],[2.7,1.52,0],[3.32,1.73,0]]},
    "sourceAnchorModels": {ident: list(position(note["point"])) for ident,note in points.items()},
}
placement_rows = data.pop("cityPlacements")
metadata = json.dumps(data,ensure_ascii=False,indent=2).rstrip()[:-1].rstrip()
encoded_rows = ",\n".join("    "+json.dumps(row,ensure_ascii=False) for row in placement_rows)
(ROOT/"city-placements.json").write_text(
    metadata+',\n  "cityPlacements": [\n'+encoded_rows+"\n  ]\n}\n",encoding="utf-8")


def export(scene,filename):
    bpy.context.window.scene=scene
    bpy.ops.export_scene.gltf(filepath=str(ROOT/filename),export_format="GLB",
                              export_extras=True,export_cameras=False,export_lights=False,use_active_scene=True)


export(city,"darujhistan-city.glb")
export(module_scene,"darujhistan-modules.glb")
bpy.context.window.scene=city
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            region=area.spaces.active.region_3d
            region.view_distance=139
            region.view_location=Vector((*target,0))
            region.view_rotation=city_camera.rotation_euler.to_quaternion()
            region.view_perspective="ORTHO"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"darujhistan-foundation.blend"),compress=True)

if "--render" in sys.argv:
    for scene,filename in [(city,"city-overview.jpg"),(bazaar_scene,"bazaar.jpg")]:
        bpy.context.window.scene=scene
        scene.render.filepath=str(ROOT/filename)
        bpy.ops.render.render(write_still=True)
