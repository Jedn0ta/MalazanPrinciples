"""Generate wall grips, a route example and separate GLBs with Blender 4.3."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"
MODELS.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = "Darujhistan | ručkování"
scene.unit_settings.system = "METRIC"
palette = {
    "ivory": (.80,.67,.49), "stone": (.61,.48,.33), "sand": (.71,.56,.39),
    "shadow": (.37,.28,.19), "cobalt": (.055,.23,.40), "joint": (.49,.38,.27),
    "route": (.08,.68,.67),
}
materials = {}
for ident, color in palette.items():
    material = bpy.data.materials.new(ident)
    material.diffuse_color = (*color,1)
    material.use_nodes = True
    shader = material.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*color,1)
    shader.inputs["Roughness"].default_value = .82
    if ident == "route":
        shader.inputs["Emission Color"].default_value = (*color,1)
        shader.inputs["Emission Strength"].default_value = .8
    materials[ident] = material


class Part:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.colors = []
        self.colliders = []

    def extrusion(self, outline, z0, z1, material):
        count = len(outline)
        start = len(self.vertices)
        self.vertices.extend([(x,y,z) for z in (z0,z1) for x,y in outline])
        faces = [tuple(reversed(range(count))),tuple(range(count,count*2))]
        faces.extend((i,(i+1)%count,(i+1)%count+count,i+count) for i in range(count))
        self.faces.extend(tuple(start+i for i in face) for face in faces)
        self.colors.extend([material]*len(faces))

    def box(self,x,y,z,w,d,h,material,collision=False):
        bounds = [x-w/2,y-d/2,z,x+w/2,y+d/2,z+h]
        x0,y0,z0,x1,y1,z1 = bounds
        self.extrusion([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,material)
        if collision:
            self.colliders.append({"min":bounds[:3],"max":bounds[3:]})

    def object(self, ident, target):
        mesh = bpy.data.meshes.new(ident)
        mesh.from_pydata(self.vertices,[],self.faces)
        mesh.update()
        for material in materials.values():
            mesh.materials.append(material)
        order = list(materials)
        for face, color in zip(mesh.polygons,self.colors):
            face.material_index = order.index(color)
        obj = bpy.data.objects.new(ident,mesh)
        target.objects.link(obj)
        return obj


def ledge(part,x,z,width,depth,trim=False):
    for inset,height,offset,material in [
        (.115,.115,-.23,"stone"),(.055,.078,-.12,"sand"),(0,.067,-.067,"ivory")
    ]:
        projection=depth-inset
        part.box(x,-projection/2+.011,z+offset,width-inset,projection+.022,height,material,
                 collision=offset==-.067)
    if trim:
        for i in range(round(width/.29)):
            count=round(width/.29)
            a=x-width/2+(i+.5)*width/count
            part.box(a,-.117,z-.305,.106,.181,.079,"stone")
            if i%2==1:
                part.box(a,-depth+.027,z-.106,.087,.033,.036,"cobalt")


def edge(name, points, normals, exit_point=None):
    value={"id":name,"hands":points,"outwardPerSegment":normals}
    if exit_point is not None:
        value["exitStand"]=exit_point
    return value


catalog_scene=bpy.data.scenes.new("Darujhistan | katalog chytů")
catalog_collection=bpy.data.collections.new("Chyty | samostatné moduly")
catalog_scene.collection.children.link(catalog_collection)
records={}
catalog={}


def add(ident, name, part, edges, mounting="wall_overlay"):
    obj=part.object(ident,catalog_collection)
    obj.asset_mark()
    obj.asset_data.description=name
    obj["module_id"]=ident
    obj["status"]="NÁVRH"
    obj["wall_grips"]=json.dumps(edges,separators=(",",":"))
    catalog[ident]=obj
    records[ident]=dict(name=name,mesh=f"models/{ident}.glb",mounting=mounting,gripEdges=edges,
                        colliders=part.colliders)


long=Part()
ledge(long,0,0,2.4,.28,True)
add("grip_long","Dlouhá fasádní římsa",long,[edge("lip",[[-1.10,-.27,0],[1.10,-.27,0]],[[0,-1,0]])])
short=Part()
ledge(short,0,0,.98,.25)
add("grip_short","Krátká kamenná římsa",short,[edge("lip",[[-.41,-.24,0],[.41,-.24,0]],[[0,-1,0]])])
block=Part()
block.box(0,-.071,-.178,.32,.18,.133,"stone",True)
block.box(0,-.103,-.058,.42,.225,.058,"ivory",True)
add("grip_block","Jediný vystouplý kámen",block,[edge("lip",[[-.15,-.21,0],[.15,-.21,0]],[[0,-1,0]])])
sill=Part()
ledge(sill,0,0,1.07,.33)
for x in (-.43,.43):
    sill.box(x,-.06,-.31,.11,.14,.12,"stone")
add("grip_sill","Hluboký parapet",sill,[edge("lip",[[-.44,-.32,0],[.44,-.32,0]],[[0,-1,0]])])
recess=Part()
# 2.4 × 2.8 face bay. Its masonry back is recessed towards +Y.
recess.box(0,.28,0,2.4,.16,2.8,"shadow",True)
for x in (-.89,.89):
    recess.box(x,.106,0,.62,.22,2.8,"ivory",True)
recess.box(0,.106,0,1.16,.22,.52,"ivory",True)
recess.box(0,.106,1.97,1.16,.22,.83,"ivory",True)
ledge(recess,0,.60,1.36,.19,True)
for i in range(9):
    a,b=(j*math.pi/9 for j in (i,i+1))
    vertices=[(r*math.cos(t),y,1.35+r*math.sin(t))
              for y in (-.078,.015) for r,t in ((.57,a),(.57,b),(.67,b),(.67,a))]
    start=len(recess.vertices)
    recess.vertices.extend(vertices)
    faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    recess.faces.extend(tuple(start+i for i in face) for face in faces)
    recess.colors.extend(["sand" if i%2 else "ivory"]*len(faces))
    xa,xb=.57*math.cos(a),.57*math.cos(b)
    za,zb=1.35+.57*math.sin(a),1.35+.57*math.sin(b)
    fill=[(xa,za),(xb,zb),(xb,1.975),(xa,1.975)]
    start=len(recess.vertices)
    recess.vertices.extend((x,y,z) for y in (.006,.223) for x,z in fill)
    recess.faces.extend(tuple(start+j for j in face) for face in faces)
    recess.colors.extend(["ivory"]*len(faces))

add("grip_recess","Stěnové pole s hlubokým výklenkem",recess,
    [edge("lip",[[-.58,-.18,.60],[.58,-.18,.60]],[[0,-1,0]])],"replace_bay")
corner=Part()
for z0,z1,r,m in ((-.23,-.115,.17,"stone"),(-.115,-.065,.211,"sand"),(-.065,0,.255,"ivory")):
    polygon=[(-.94,-r),(r-.07,-r),(r,-r+.07),(r,.91),(-.012,.91),(-.012,.012),(-.94,.012)]
    corner.extrusion(polygon,z0,z1,m)
corner.colliders.extend([dict(min=[-.94,-.255,-.065],max=[.20,.012,0]),
                         dict(min=[-.012,-.19,-.065],max=[.255,.91,0])])
add("grip_corner","Ručkovací římsa kolem vnějšího nároží",corner,
    [edge("lip",[[-.87,-.25,0],[.18,-.25,0],[.25,-.18,0],[.25,.84,0]],
          [[0,-1,0],[.707107,-.707107,0],[1,0,0]])],"outside_corner")
roof=Part()
ledge(roof,0,0,1.66,.35,True)
add("grip_roof","Výlez přes okraj pochozí střechy",roof,
    [edge("lip",[[-.70,-.34,0],[.70,-.34,0]],[[0,-1,0]],[0,.51,0])],"roof_edge")


def balcony(ident, name, width, depth, rail):
    part = Part()
    part.box(0,-depth/2,-.20,width,depth,.20,"ivory",True)
    part.box(0,-depth/2,-.285,width+.095,depth+.07,.11,"stone")
    for x in (-width*.36,width*.36) if width<3 else (-width*.38,0,width*.38):
        part.box(x,-.10,-.62,.24,.21,.33,"stone")
        part.box(x,-.23,-.49,.27,.39,.19,"sand")
        part.box(x,-.30,-.37,.32,.54,.11,"ivory")
    y = -depth+.045
    for x in (-width/2+.065,width/2-.065):
        part.box(x,-depth/2,0,.115,depth,.73,"stone",True)
        part.box(x,y,0,.16,.18,.91,"ivory")
    if rail == "iron":
        for i in range(math.floor(width/.16)):
            x = -.45*width+.16*i
            part.box(x,y,.035,.034,.044,.74,"shadow")
        part.box(0,y,.76,width,.087,.067,"shadow")
    elif rail == "screen":
        part.box(0,y,0,width,.124,.21,"sand")
        for i in range(math.floor(width/.19)):
            x = -.45*width+.19*i
            part.box(x,y,.19,.083,.086,.59,"sand")
            for z in (.30,.54):
                part.box(x+.041,y,z,.127,.077,.077,"cobalt")
        part.box(0,y,.76,width,.15,.09,"ivory")
    else:
        for i in range(math.floor(width/.24)):
            x = -.45*width+.24*i
            part.box(x,y,.055,.094,.116,.71,"sand")
            part.box(x,y,.23,.145,.145,.19,"ivory")
        part.box(0,y,.76,width,.16,.083,"ivory")
    part.colliders.append(dict(min=[-width/2,y-.061,0],max=[width/2,y+.061,.83]))
    # Outward face doubles as an optional lower handhold, away from the rail.
    add(ident,name,part,[edge("deck_edge",[[-width/2+.12,-depth-.021,-.08],
                                           [width/2-.12,-depth-.021,-.08]],[[0,-1,0]])],"door_bay")
    records[ident]["walkable"] = {"height":0,"bounds":[-width/2,-depth,width/2,0]}
    records[ident]["doorAnchor"]=[0,0,0]


balcony("balcony_slim","Úzký balkon s kovaným zábradlím",1.82,.81,"iron")
balcony("balcony_stone","Balkon s kamennou balustrádou",2.32,1.08,"stone")
balcony("balcony_long","Dlouhý balkon",3.42,1.14,"iron")
balcony("balcony_gallery","Dvoupolová lodžie s dekorativní clonou",4.58,1.39,"screen")

door_bay=Part()
for x in (-.90,.90):
    door_bay.box(x,.18,0,.60,.36,2.8,"ivory",True)
door_bay.box(0,.18,2.24,1.20,.36,.56,"ivory",True)
for x in (-.635,.635):
    door_bay.box(x,-.048,0,.066,.12,2.28,"sand")
door_bay.box(0,-.045,2.24,1.36,.15,.12,"stone")
add("balcony_door_bay","Fasádní pole s průchozím vstupem na balkon",door_bay,[],"replace_bay")
records["balcony_door_bay"]["opening"] = {"width":1.20,"height":2.24,"depth":.36}
records["balcony_door_bay"]["passage"] = [[0,.76,0],[0,.18,0],[0,-.55,0]]
records["balcony_door_bay"]["sockets"]={"balcony":[0,0,0],"doorLeaf":[0,.03,0]}

leaf=Part()
# This insert is a closed leaf with a hinge at its local origin.
leaf.box(.565,0,0,1.13,.106,2.19,"cobalt",True)
for x in (.12,.34,.56,.78,1.01):
    leaf.box(x,-.059,.09,.024,.016,2.01,"shadow")
for z in (.29,1.05,1.83):
    leaf.box(.565,-.066,z,1.06,.023,.076,"stone")
leaf.box(1.02,-.081,1.05,.085,.041,.092,"sand")
add("balcony_door_leaf","Samostatné modré dveřní křídlo",leaf,[],"door_leaf")
records["balcony_door_bay"]["sockets"]["doorLeaf"]=[-.575,.03,0]


def window(ident,name,variant):
    part=Part()
    part.box(0,.105,0,.958,.20,1.515,"shadow",True)
    part.box(0,-.014,.08,.82,.078,1.32,"cobalt")
    for x in (-.448,.448):
        part.box(x,-.094,.04,.099,.31,1.40,"sand")
    part.box(0,-.10,1.43,1.09,.27,.10,"ivory")
    part.box(0,-.13,0,1.17,.37,.09,"stone")
    if variant == "shutter":
        for x in (-.63,.63):
            part.box(x,-.195,.12,.25,.081,1.19,"cobalt")
            for z in (.22,.63,1.16):
                part.box(x,-.241,z,.247,.037,.056,"shadow")
        part.box(0,-.065,.11,.053,.063,1.27,"stone")
    else:
        spacing=.085 if variant=="lattice" else .18
        for i in range(round(.76/spacing)+1):
            x=-.38+i*spacing
            part.box(x,-.138,.12,.025,.05,1.26,"shadow")
        for z in ((.25,.43,.61,.79,.97,1.15,1.33) if variant=="lattice" else (.36,.94)):
            part.box(0,-.15,z,.78,.062,.032,"stone")
        if variant=="arch":
            for i in range(10):
                a=(i+.5)*math.pi/10
                part.box(math.cos(a)*.47,-.116,1.02+math.sin(a)*.47,.125,.23,.117,"ivory")
    add(ident,name,part,[],"window_socket")
    records[ident]["openingFit"]=[.96,1.52]


window("window_shutters_blue","Okno s otevřenými modrými okenicemi","shutter")
window("window_wrought","Okno s jednoduchou kovanou mříží","iron")
window("window_arched_grille","Okno s obloukovým ostěním a mříží","arch")
window("window_wood_lattice","Okno s hustou dřevěnou mřížkou","lattice")

gas=Part()
gas.box(0,-.08,-.43,.10,.10,.45,"sand")
gas.box(0,-.16,-.05,.10,.25,.10,"sand")
gas.box(0,-.25,0,.17,.16,.124,"shadow")
for x,y in ((-.09,-.26),(.09,-.26),(0,-.35),(0,-.18)):
    gas.box(x,y,.04,.03,.035,.26,"shadow")
gas.box(0,-.26,.105,.148,.158,.195,"stone")
gas.box(0,-.26,.23,.126,.14,.12,"cobalt")
add("daru_pumice_gas","Nástěnné plynové svítidlo s měděným přívodem",gas,[])

laundry=Part()
for x in (-1.09,1.09):
    laundry.box(x,0,0,.27,.27,.135,"stone")
    laundry.box(x,0,.1,.086,.086,1.52,"shadow")
laundry.box(0,0,1.47,2.16,.025,.025,"stone")
for x,w,h,m in ((-.73,.43,.42,"ivory"),(-.12,.52,.52,"cobalt"),(.58,.47,.36,"sand")):
    laundry.box(x,0,1.48-h,w,.028,h,m)
add("daru_roof_laundry","Střešní šňůra s prádlem",laundry,[],"roof_prop")

example=bpy.data.collections.new("Ukázková fasáda")
guides=bpy.data.collections.new("Vodítka · trasa rukou")
scene.collection.children.link(example)
scene.collection.children.link(guides)
poses={}


def place(ident,module,position,quarter_turn=0):
    obj=bpy.data.objects.new(ident,catalog[module].data)
    example.objects.link(obj)
    obj.location=position
    obj.rotation_euler.z=quarter_turn*math.pi/2
    obj["module_id"]=module
    obj["status"]="NÁVRH"
    poses[ident]={"module":module,"position":position,"quarterTurnsZ":quarter_turn}


wall=Part()
for x in (-3.6,-1.2,1.2,3.6):
    for z in (0,2.8):
        if (x,z) in {(-3.6,2.8),(1.2,2.8)}:
            continue
        wall.box(x,.18,z,2.398,.36,2.8,"ivory")
        wall.box(x,.159,z,2.398,.337,.085,"sand")
for x in (-4.65,4.65):
    wall.box(x,2.49,0,.30,4.258,5.60,"sand")
wall.box(0,2.49,5.405,9.0,4.26,.195,"ivory")
wall.box(0,4.50,5.60,9.6,.18,.43,"sand")
wall.box(-4.71,2.37,5.6,.18,4.27,.43,"sand")
wall.box(0,1.75,-.24,15,12,.24,"joint")
wall.object("Tělo ukázkové budovy",example)

places=[
    ("01_long","grip_long",(-3,0,1.68),0),
    ("02_short","grip_short",(-1.18,0,2.11),0),
    ("03_block","grip_block",(0,0,2.58),0),
    ("04_sill","grip_sill",(.62,0,2.99),0),
    ("05_recess","grip_recess",(1.20,0,2.8),0),
    ("06_short","grip_short",(2.45,0,3.83),0),
    ("07_short","grip_short",(3.36,0,3.83),0),
    ("08_corner","grip_corner",(4.8,0,3.83),0),
    ("09_side","grip_short",(4.8,1.42,4.28),1),
    ("10_side","grip_block",(4.8,1.88,4.77),1),
    ("11_side","grip_short",(4.8,2.31,5.16),1),
    ("12_roof","grip_roof",(4.8,2.75,5.60),1),
    ("left_balcony","balcony_stone",(-3.60,0,2.8),0),
    ("left_door_bay","balcony_door_bay",(-3.60,0,2.8),0),
    ("roof_laundry","daru_roof_laundry",(-2.70,2.9,5.6),0),
    ("door_light","daru_pumice_gas",(-4.27,0,2.33),0),
]
for row in places:
    place(*row)
# Inside the display, a floor meets the balcony threshold.
interior=Part()
interior.box(-3.60,.87,2.65,1.45,1.03,.15,"stone")
interior.object("Podlaha za průchozím balkonovým vstupem",example)


def transform(value, point):
    angle=value["quarterTurnsZ"]*math.pi/2
    x,y,z=point
    a,b,c=value["position"]
    return (a+x*math.cos(angle)-y*math.sin(angle),b+x*math.sin(angle)+y*math.cos(angle),c+z)


def curve(ident, points, group, radius):
    data=bpy.data.curves.new(ident,"CURVE")
    data.dimensions="3D"
    data.bevel_depth=radius
    data.bevel_resolution=3
    data.materials.append(materials["route"])
    spline=data.splines.new("POLY")
    spline.points.add(len(points)-1)
    for vertex, point in zip(spline.points,points):
        vertex.co=(*point,1)
    obj=bpy.data.objects.new(ident,data)
    group.objects.link(obj)


route=[row[0] for row in places[:12]]
hands=[[transform(poses[ident],p) for p in records[poses[ident]["module"]]["gripEdges"][0]["hands"]]
       for ident in route]
for chain in hands:
    curve("Hrana úchopu",[(x,y-.027,z+.026) for x,y,z in chain],guides,.015)
for a,b in zip(hands,hands[1:]):
    p=Vector(a[-1]); q=Vector(b[0])
    if (q-p).length < .025:
        continue
    for i in range(3):
        curve("Přehmat", [tuple(p.lerp(q,i/3)),tuple(p.lerp(q,(i+.50)/3))],guides,.009)

# Catalog objects are kept at their mounting pivots when exporting one GLB per asset.
bpy.context.window.scene=catalog_scene
for i,(ident,obj) in enumerate(catalog.items()):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
    bpy.ops.export_scene.gltf(filepath=str(ROOT/records[ident]["mesh"]),export_format="GLB",
                              use_active_scene=True,use_selection=True,export_extras=True)
    obj.location=((i%5)*5.5,(i//5)*4,0)
bpy.ops.object.select_all(action="DESELECT")

manifest={
    "schemaVersion":1,"status":"NÁVRH","unit":"prototype_metre","up":"+Z","outside":"-Y",
    "gltfPositionFromAuthoring":["x","z","-y"],
    "reference":["Gardens of the Moon, project PDF pp. 176–179","Toll the Hounds, project PDF pp. 108 and 205"],
    "prototype": {"maxHandTransferHorizontal":.85,"maxHandTransferVertical":.58,
                  "suggestedBodyOffset":.36,"suggestedBodyRadius":.26},
    "assets":records,
    "example":{"placements":poses,"route":route,"initialGrab":{"position":[-3,0,0],
               "hands": [-3,-.27,1.68]},"roofExit":[4.29,2.75,5.60]}
}
(ROOT/"grips.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def camera_for(scene,position,aim,width):
    world=bpy.data.worlds.new(scene.name+" · světlo")
    scene.world=world
    world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(.24,.32,.44,1)
    world.node_tree.nodes["Background"].inputs[1].default_value=.48
    source=bpy.data.lights.new("Slunce","SUN")
    source.energy=2.2
    source.angle=.16
    source.color=(1,.88,.72)
    light=bpy.data.objects.new("Slunce",source)
    scene.collection.objects.link(light)
    light.rotation_euler=Vector((.44,.68,-1.2)).to_track_quat("-Z","Y").to_euler()
    data=bpy.data.cameras.new("Náhled")
    data.type="ORTHO"
    data.ortho_scale=width
    camera=bpy.data.objects.new("Náhled",data)
    scene.collection.objects.link(camera)
    camera.location=position
    camera.rotation_euler=(Vector(aim)-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.samples=30
    scene.cycles.use_denoising=False
    scene.render.resolution_x=1440
    scene.render.resolution_y=1000
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="JPEG"
    scene.render.image_settings.quality=93
    scene.render.use_stamp_filename=False
    return camera


camera=camera_for(scene,(14,-22,13),(0,.79,2.96),13.9)
camera_for(catalog_scene,(18,-28,31),(10,5.0,1.1),29)
bpy.context.window.scene=scene
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            region=area.spaces.active.region_3d
            region.view_distance=14.5
            region.view_location=Vector((0,.75,2.6))
            region.view_rotation=camera.rotation_euler.to_quaternion()
            region.view_perspective="ORTHO"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"darujhistan-wall-grips.blend"),compress=True)
if "--render" in sys.argv:
    for item,name in ((scene,"wall-route.jpg"),(catalog_scene,"facade-modules.jpg")):
        bpy.context.window.scene=item
        item.render.filepath=str(ROOT/name)
        bpy.ops.render.render(write_still=True)
