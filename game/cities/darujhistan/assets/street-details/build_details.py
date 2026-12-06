"""Generate individual Darujhistan street props, hinged parts and pipe grips."""
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"
MODELS.mkdir(exist_ok=True)
sys.dont_write_bytecode = True
sys.path.insert(0,str(ROOT.parent/"rooftops"))
from build_kit import Asset, ARGS, MATS, PALETTE, lamp

scene = bpy.context.scene
scene.name = "Darujhistan | dvůr a plynové trubky"
palette = {
    "wood": (.31,.18,.087), "oldwood": (.255,.212,.158), "rawwood": (.42,.305,.178),
    "blackwood": (.115,.085,.057), "iron": (.098,.104,.104), "bluewood": (.09,.235,.284),
    "copper": (.26,.23,.145), "patina": (.125,.295,.25), "sandstone": (.73,.62,.44),
    "trim": (.83,.72,.52), "basalt": (.38,.35,.291), "clay": (.50,.24,.14),
    "earth": (.255,.203,.13), "stem": (.28,.25,.13), "leaf": (.247,.36,.15),
    "olive": (.357,.431,.20), "sage": (.36,.425,.287), "grass": (.46,.46,.20),
    "dry": (.565,.469,.262), "gas": (.09,.57,.65),
}
for name,color in palette.items():
    material=bpy.data.materials.new(name+" | jednobarevný")
    material.diffuse_color=(*color,1)
    material.use_nodes=True
    shader=material.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value=(*color,1)
    shader.inputs["Roughness"].default_value=.82
    if name=="gas":
        shader.inputs["Emission Color"].default_value=(*color,1)
        shader.inputs["Emission Strength"].default_value=2.2
    MATS[name]=material
    PALETTE[name]=(color,"flat",1)


def collection(name,parent):
    group=bpy.data.collections.new(name)
    parent.children.link(group)
    return group


catalog_scene=bpy.data.scenes.new("Darujhistan | katalog městských detailů")
catalog_group=collection("Samostatné moduly",catalog_scene.collection)
demo_group=collection("Dvůr | umístěné moduly",scene.collection)
shell_group=collection("Dvůr | terén a stěny",scene.collection)
modules={}
cards={}


def add(part,name,category,**metadata):
    obj=part.finish()
    scene.collection.objects.unlink(obj)
    catalog_group.objects.link(obj)
    obj.asset_mark()
    obj.asset_data.description=name
    obj["module_id"]=part.ident
    obj["status"]="NÁVRH"
    obj["street_detail"]=json.dumps(metadata,ensure_ascii=False,separators=(",",":"))
    if "gripEdges" in metadata:
        obj["wall_grips"]=json.dumps(metadata["gripEdges"],separators=(",",":"))
    modules[part.ident]=obj
    cards[part.ident]=dict(name=name,category=category,status="NÁVRH",decisionId="GAME-019",
                           mesh=f"models/{part.ident}.glb",colliders=part.colliders,
                           walkable=part.surfaces,**metadata)


def splinter(part,x0,x1,y,z,w,h,variant,finish="oldwood"):
    # A jagged end, a missing corner and dark recessed-looking fissures.
    if variant % 2:
        outline=[(x0,y-w/2),(x1-.18,y-w/2),(x1-.044,y-w*.26),(x1-.23,y-w*.12),
                 (x1,y+w*.13),(x1-.12,y+w/2),(x0+.09,y+w/2),(x0+.15,y+w*.22)]
    else:
        outline=[(x0+.06,y-w/2),(x1-.17,y-w/2),(x1-.05,y-w*.19),(x1-.22,y+w*.05),
                 (x1-.03,y+w*.28),(x1-.08,y+w/2),(x0+.16,y+w/2),(x0,y+w*.11)]
    lower=[(x,yy,z) for x,yy in outline]
    upper=[(x,yy,z+h-(.019 if i in (0,3) else 0)) for i,(x,yy) in enumerate(outline)]
    part.prism(lower,upper,finish)
    for i in range(3):
        a=(x0+x1)/2+(i-1)*.142
        yy=y+(i-1)*w*.19
        part.mesh([(a-.19,yy,z+h+.001),(a+.15,yy-.009,z+h+.001),
                   (a+.24,yy+.018,z+h+.001),(a-.13,yy+.013,z+h+.001)],[(0,1,2,3)],"blackwood")


plank=Asset("weathered_plank")
splinter(plank,-.18,2.52,0,-.074,.34,.074,1)
plank.surface("deck",1.14,0,0,2.30,.30)
plank.colliders["deck"]={"min":[-.01,-.15,-.074],"max":[2.29,.15,0]}
add(plank,"Zvětralé prkno s vyštípnutými konci","weathered_wood",role="walk",nominalGap=2.20)

broken=Asset("broken_crossing_ends")
splinter(broken,-.20,.74,.02,-.083,.34,.083,1)
splinter(broken,1.63,2.46,.0,-.09,.34,.09,0)
broken.colliders.update(left={"min":[-.08,-.14,-.083],"max":[.51,.19,0]},
                        right={"min":[1.82,-.15,-.09],"max":[2.28,.15,0]})
add(broken,"Přelomený přechod s chybějícím prostředkem","weathered_wood",
    role="broken_crossing",gapBetweenSafeEnds=1.31)

beam=Asset("split_roof_beam")
splinter(beam,0,1.56,0,-.20,.33,.20,1)
splinter(beam,.76,1.64,.11,-.073,.115,.073,0,"rawwood")
beam.box(.105,0,-.23,.175,.42,.25,"blackwood")
for y in (-.165,.165):
    beam.beam((.19,y,-.069),(.19,y,.016),.021,"iron",6)
add(beam,"Rozštípnutý trám vyčnívající ze zdi","weathered_wood",role="scenery")

brace=Asset("rotten_wall_bracket")
brace.box(.023,0,-.67,.17,.21,.65,"blackwood")
splinter(brace,.03,.69,0,-.15,.24,.15,0)
brace.beam((.06,0,-.59),(.40,0,-.22),.067,"oldwood",4,.044)
brace.beam((.49,0,-.19),(.58,0,-.125),.042,"rawwood",4,.022)
add(brace,"Nalomená dřevěná konzola","weathered_wood",role="scenery")

salvage=Asset("salvage_planks")
for i in range(5):
    splinter(salvage,-.53+i*.06,.48+i*.13,(i-2)*.138,.055*(i%2),.16,.058,i,
             "oldwood" if i%2 else "rawwood")
add(salvage,"Hromádka starých odřezků","weathered_wood",role="scenery")


def make_door(ident,name,width,height,finish):
    part=Asset(ident)
    for i in range(7):
        x=(i+.5)*width/7
        part.box(x,0,0,width/7-.009,.106,height-(.028 if i%3==0 else .008),finish)
        if i%2:
            part.box(x+.013,-.054,.16,.012,.007,height-.32,"blackwood")
    for z in (.23,height-.36):
        part.box(width*.43,-.061,z,width*.81,.05,.083,"iron")
        for i in range(4):
            x=.10+width*.18*i
            part.beam((x,-.078,z+.039),(x,-.097,z+.039),.021,"rawwood",7,.015)
        part.beam((.018,0,z-.034),(.018,0,z+.115),.036,"iron",8)
    part.beam((width*.82,-.061,height*.53),(width*.82,-.114,height*.53),.046,"iron",9)
    part.beam((width*.82,-.112,height*.50),(width*.82,-.144,height*.50),.025,"copper",8)
    part.colliders["closed_leaf"]={"min":[0,-.054,0],"max":[width,.054,height]}
    add(part,name,"door",pivot="hinge_at_threshold",leafDimensions=[width,height],
        closedLeafDirection="+X",suggestedSwingDegrees=[-105,0])


make_door("daru_door_weathered","Zvětralé dveře s železnými pásy",1.15,2.17,"oldwood")
make_door("daru_door_blue","Modré dřevěné dveře do dvora",1.15,2.17,"bluewood")
make_door("daru_door_service","Úzké servisní dveře",.86,1.96,"wood")


def container(ident,name,w,d,h,chest=False,open_top=False):
    part=Asset(ident)
    part.box(0,0,0,w,d,.104,"blackwood")
    wall_h=h-.10
    for i in range(4):
        z=.09+i*wall_h/4
        for y in (-d*.464,d*.464):
            part.box(0,y,z,w,.071,wall_h/4-.011,"oldwood" if open_top else "wood")
        for x in (-w*.465,w*.465):
            part.box(x,0,z,.071,d-.13,wall_h/4-.011,"rawwood" if i%2 else "wood")
    for x in (-w*.40,w*.40):
        for y in (-d*.45,d*.45):
            part.box(x,y,.017,.089,.092,h-.017,"iron" if chest else "rawwood")
            for z in (.13,h-.12):
                part.beam((x,y-.053,z),(x,y-.069,z),.021,"iron",7)
    if not chest and not open_top:
        for i in range(6):
            part.box((i-2.5)*w/6,0,h-.049,w/6-.009,d+.019,.058,"oldwood" if i%3 else "rawwood")
        for y in (-d*.51,d*.51):
            part.beam((-w*.38,y,.13),(w*.38,y,h-.108),.043,"wood",4)
    if chest:
        part.box(0,-d*.507,h-.216,.143,.044,.179,"iron")
        part.beam((0,-d*.54,h-.145),(0,-d*.57,h-.145),.032,"copper",8)
    part.colliders["body"]={"min":[-w/2,-d/2,0],"max":[w/2,d/2,h]}
    add(part,name,"chest_base" if chest else "crate",
        **({"sockets":{"lid":[0,d/2,h]}} if chest else {"openTop":open_top}))


container("daru_crate_closed","Zavřená přepravní bedna",.86,.64,.59)
container("daru_crate_open","Otevřená bedna s viditelným vnitřkem",.76,.55,.49,open_top=True)
for style,w,d,h in (("merchant",1.03,.63,.54),("ironbound",1.22,.72,.64)):
    container("daru_chest_"+style,"Kupecká truhla" if style=="merchant" else "Široká kovaná truhla",
              w,d,h,chest=True,open_top=True)
    part=Asset("daru_chest_lid_"+style)
    if style=="merchant":
        points=[(-d,0),(0,0)]+[(-d/2+d/2*math.cos(i*math.pi/10),.18*math.sin(i*math.pi/10))
                                for i in range(1,10)]
        vertices=[(x,y,z) for x in (-w/2,w/2) for y,z in points]
        n=len(points)
        part.mesh(vertices,[tuple(reversed(range(n))),tuple(range(n,2*n))]+
                  [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],"rawwood")
        for x in (-w*.34,w*.34):
            for i in range(9):
                a,b=(j*math.pi/9 for j in (i,i+1))
                p=(x,-d/2+d/2*math.cos(a),.183*math.sin(a))
                q=(x,-d/2+d/2*math.cos(b),.183*math.sin(b))
                part.beam(p,q,.021,"iron",6)
    else:
        for i in range(6):
            part.box((i-2.5)*w/6,-d/2,0,w/6-.008,d,.11,"wood" if i%2 else "oldwood")
        for x in (-w*.32,w*.32):
            part.box(x,-d/2,.095,.075,d,.038,"iron")
    part.box(0,-d,.012,.133,.049,.104,"iron")
    add(part,"Víko kupecké truhly" if style=="merchant" else "Víko široké kované truhly",
        "chest_lid",pivot="rear_hinge",suggestedPitchDegrees=[-95,0],pairsWith="daru_chest_"+style)


def pipe_sections(part, path):
    for i,(a,b) in enumerate(zip(path,path[1:])):
        part.beam(a,b,.055,"patina" if i%4==1 else "copper",12)


def fastener(part,x,z):
    part.box(x,-.018,z-.12,.129,.054,.24,"iron")
    part.beam((x,0,z),(x,-.263,z),.033,"iron",8)
    part.beam((x-.046,-.25,z),(x+.046,-.25,z),.073,"patina",12)
    for off in (-.08,.08):
        part.beam((x,-.049,z+off),(x,-.066,z+off),.016,"rawwood",7)


def pipe_edge(points,normals=None,action="hand_over_hand"):
    return {"id":"pipe_handrail","hands":points,
            "outwardPerSegment":normals or [[0,-1,0] for _ in points[1:]],"action":action}


def flow_sockets(points, directions=None):
    if directions is None:
        directions=[[-1,0,0],[1,0,0]]
    return [{"position":point,"axis":direction,"diameter":.11}
            for point,direction in zip(points,directions)]


for ident,name,size in (("gaspipe_straight","Dlouhá plynová trubka pro ručkování",2.4),
                        ("gaspipe_short","Krátký navazující úsek plynové trubky",.94)):
    part=Asset(ident)
    pipe_sections(part,[(0,-.25,0),(size*.34,-.25,0),(size*.71,-.25,0),(size,-.25,0)])
    for x in (.12,size-.12):
        fastener(part,x,0)
    add(part,name,"gaspipe",mounting="wall_face",pipeSockets=flow_sockets([[0,-.25,0],[size,-.25,0]]),
        gripEdges=[pipe_edge([[.055,-.313,0],[size-.055,-.313,0]])])

rising=Asset("gaspipe_rising_elbow")
rising_path=[(0,-.25,0),(.30,-.25,0),(.42,-.25,.04),(.47,-.25,.15),
             (.47,-.25,.70),(.53,-.25,.79),(.62,-.25,.83),(.97,-.25,.83)]
pipe_sections(rising,rising_path)
fastener(rising,.13,0)
fastener(rising,.84,.83)
add(rising,"Zalomené plynové vedení s výškovým přehmatem","gaspipe",mounting="wall_face",
    pipeSockets=flow_sockets([list(rising_path[0]),list(rising_path[-1])]),
    gripEdges=[pipe_edge([[x,-.313,z] for x,y,z in rising_path],action="climb_offset")])

corner=Asset("gaspipe_outside_corner")
corner_path=[(-.88,-.25,0),(-.10,-.25,0),(.10,-.25,0),(.195,-.218,0),
             (.25,-.13,0),(.25,.05,0),(.25,.82,0)]
pipe_sections(corner,corner_path)
fastener(corner,-.71,0)
corner.box(.013,.65,-.10,.046,.16,.20,"iron")
corner.beam((0,.65,0),(.26,.65,0),.035,"iron",8)
corner.beam((.25,.60,0),(.25,.70,0),.073,"patina",12)
add(corner,"Plynové koleno kolem vnějšího nároží","gaspipe",mounting="outside_corner",
    pipeSockets=flow_sockets([list(corner_path[0]),list(corner_path[-1])],[[-1,0,0],[0,1,0]]),
    gripEdges=[pipe_edge([[-.83,-.313,0],[.09,-.313,0],[.26,-.26,0],[.313,-.13,0],
                         [.313,.78,0]],[[0,-1,0],[.707107,-.707107,0],[.707107,-.707107,0],[1,0,0]])])

junction=Asset("gaspipe_lamp_feed")
pipe_sections(junction,[(0,-.25,0),(.60,-.25,0),(1.2,-.25,0)])
pipe_sections(junction,[(.60,-.25,0),(.60,-.25,-.44),(.60,-.36,-.61)])
fastener(junction,.13,0)
fastener(junction,1.07,0)
junction.beam((.60,-.36,-.67),(.60,-.36,-.58),.12,"iron",10)
junction.beam((.60,-.36,-.60),(.60,-.36,-.34),.091,"gas",8)
for x in (.51,.69):
    junction.box(x,-.36,-.65,.026,.067,.32,"iron")
add(junction,"Odbočka měděného plynového vedení k lucerně","gaspipe",mounting="wall_face",
    pipeSockets=flow_sockets([[0,-.25,0],[1.2,-.25,0]]),
    gripEdges=[pipe_edge([[.055,-.313,0],[1.145,-.313,0]])])


def foliage_leaf(part,start,end,width,material):
    a,b=Vector(start),Vector(end)
    d=b-a
    side=d.cross(Vector((0,0,1)))
    if side.length<.0001:
        side=Vector((1,0,0))
    side.normalize()
    centre=a+d*.46
    p=centre+side*width
    q=centre-side*width
    # Folded low-poly leaf, no texture atlas or opacity.
    crest=centre+Vector((0,0,width*.37))
    part.mesh([a,p,b,q,crest],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],material)


def pot(part, radius, height, finish):
    part.beam((0,0,0),(0,0,height-.032),radius*.69,finish,12,radius)
    part.beam((0,0,height-.089),(0,0,height-.020),radius*1.052,finish,12)
    part.beam((0,0,height-.017),(0,0,height+.001),radius*.88,"earth",12)


def twig_cluster(part,anchor,seed,spread,height,count,thin=False):
    rng=random.Random(seed)
    for i in range(count):
        theta=rng.random()*math.tau
        radius=rng.uniform(.17,1)*spread
        end=Vector((anchor[0]+radius*math.cos(theta),anchor[1]+radius*math.sin(theta),
                    anchor[2]+rng.uniform(.24,1)*height))
        part.beam(anchor,end,.011 if thin else .022,"stem",5)
        for t in (.51,.81,1):
            p=Vector(anchor).lerp(end,t)
            axis=theta+t*3.1
            q=p+Vector((math.cos(axis)*spread*.35,math.sin(axis)*spread*.35,.055))
            foliage_leaf(part,p,q,spread*(.066 if thin else .13),("leaf","olive","sage")[i%3])


herbs=Asset("courtyard_herb_pot")
pot(herbs,.28,.35,"clay")
twig_cluster(herbs,(0,0,.35),4,.31,.52,16)
add(herbs,"Byliny v nízkém hliněném květináči","vegetation",placementHint="courtyard_or_balcony")

tree=Asset("courtyard_potted_tree")
pot(tree,.46,.54,"clay")
tree.beam((0,0,.52),(.028,0,1.72),.063,"stem",9,.038)
for i in range(7):
    angle=i*2.399
    tip=(.43*math.cos(angle),.40*math.sin(angle),1.51+(i%3)*.17)
    tree.beam((.027,0,1.08+i*.087),tip,.029,"stem",6,.013)
    twig_cluster(tree,tip,19+i,.34,.34,9,True)
add(tree,"Vzdušný dvorní strom v nádobě","vegetation",placementHint="courtyard")

vine=Asset("daru_wall_vine")
rng=random.Random(741)
for branch in range(4):
    points=[(-.56+branch*.35+.10*math.sin(i*.62+branch),-.07-.069*math.sin(i*.71),
             i*(1.93+branch*.25)/16) for i in range(17)]
    for a,b in zip(points,points[1:]):
        vine.beam(a,b,.011,"stem",5)
    for i,p in enumerate(points[3:]):
        x,y,z=p
        tip=(x+(-1 if i%2 else 1)*rng.uniform(.11,.25),y-.10,z+rng.uniform(.09,.23))
        foliage_leaf(vine,p,tip,rng.uniform(.032,.086),("leaf","olive","sage")[i%3])
add(vine,"Řídká popínavka na omítanou stěnu","vegetation",placementHint="wall_face_minus_y")

for ident,name,seed,width,high,tag in (
    ("daru_dry_tuft","Suchá tráva a nízké trsy u zdí",98,.35,.37,"paving_edges"),
    ("lake_azur_reeds","Rákos v mělké vodě při břehu",16,.41,1.16,"lake_edge"),
):
    part=Asset(ident)
    rng=random.Random(seed)
    for i in range(20):
        theta=rng.random()*math.tau
        radius=rng.uniform(.01,width)
        x,y=math.cos(theta)*radius,math.sin(theta)*radius
        h=rng.uniform(.35,1)*high
        outer=(x+.1*math.cos(theta),y+.1*math.sin(theta),h)
        foliage_leaf(part,(x,y,0),outer,.022 if high<.5 else .056,"dry" if i%4==0 else "grass")
        if high>.5 and i%3==0:
            part.beam((x,y,0),outer,.012,"stem",5)
            part.beam(outer,(outer[0]+.02,outer[1],outer[2]+.16),.024,"dry",6,.012)
    add(part,name,"vegetation",placementHint=tag)

def handwheel(ident, name, radius, body):
    part=Asset(ident)
    # The pivot is the axle at the centre of the decorative handwheel.
    for i in range(24):
        a,b=(j*math.tau/24 for j in (i,i+1))
        p=(radius*math.cos(a),0,radius*math.sin(a))
        q=(radius*math.cos(b),0,radius*math.sin(b))
        part.beam(p,q,.029 if radius<.25 else .048,"iron",8)
    for i in range(4):
        angle=i*math.pi/2
        part.beam((0,0,0),(.93*radius*math.cos(angle),0,.93*radius*math.sin(angle)),
                  .022 if radius<.25 else .037,"patina",7)
    part.beam((0,-.061,0),(0,.068,0),radius*.24,"copper",12)
    add(part,name,"valve_wheel",pivot="wheel_axle",axis=[0,1,0],
        pairsWith=body,role="game_interaction_prop")


inline=Asset("gasvalve_inline_body")
pipe_sections(inline,[(0,-.25,0),(.30,-.25,0),(.90,-.25,0),(1.2,-.25,0)])
for x in (.12,1.08):
    fastener(inline,x,0)
for x in (.43,.77):
    inline.beam((x-.033,-.25,0),(x+.033,-.25,0),.132,"iron",12)
inline.beam((.42,-.25,0),(.78,-.25,0),.101,"patina",12)
inline.beam((.60,-.245,0),(.60,-.43,0),.095,"copper",10)
inline.beam((.60,-.43,0),(.60,-.49,0),.045,"iron",10)
add(inline,"Malý domovní uzávěr na plynové trubce","valve_body",mounting="wall_face",
    valveRole="local",pipeSockets=flow_sockets([[0,-.25,0],[1.2,-.25,0]]),
    sockets={"wheel":[.60,-.493,0]},wheelModule="gasvalve_inline_wheel",
    climbable=False)
handwheel("gasvalve_inline_wheel","Ovládací kolo domovního uzávěru",.176,"gasvalve_inline_body")

main=Asset("gasvalve_main_body")
main.box(0,.01,0,1.44,.80,.17,"basalt","plinth")
main.box(0,.024,.17,1.27,.70,.094,"trim")
for x in (-.475,.475):
    main.box(x,.082,.256,.208,.218,1.11,"iron")
    main.box(x,.082,1.36,.27,.25,.11,"patina")
    main.beam((x,-.01,.31),(x*.38,-.24,.79),.048,"iron",6)
main.box(0,.082,1.42,1.43,.27,.154,"iron")
main.box(0,.037,.39,.57,.53,.73,"iron","body")
main.beam((-.71,-.182,.90),(.71,-.182,.90),.116,"copper",14)
for x in (-.39,.39):
    main.beam((x-.058,-.182,.90),(x+.058,-.182,.90),.174,"patina",12)
    for i in range(6):
        t=i*math.tau/6
        main.beam((x-.085,-.182+.143*math.cos(t),.90+.143*math.sin(t)),
                  (x+.085,-.182+.143*math.cos(t),.90+.143*math.sin(t)),.023,"iron",7)
main.beam((0,-.185,.90),(0,-.402,.90),.218,"patina",12)
main.beam((0,-.389,.90),(0,-.601,.90),.094,"copper",12)
main.box(0,-.133,1.48,.63,.079,.12,"copper")
add(main,"Hlavní uzávěr plynu v kovovém rámu","valve_body",mounting="ground",
    valveRole="main",pipeSockets=flow_sockets([[-.71,-.182,.90],[.71,-.182,.90]]),
    sockets={"wheel":[0,-.61,.90]},wheelModule="gasvalve_main_wheel",climbable=False)
handwheel("gasvalve_main_wheel","Velké kolo hlavního plynového uzávěru",.347,"gasvalve_main_body")

placements={}


def place(ident,module,point,heading=0,pitch=0):
    obj=bpy.data.objects.new(ident,modules[module].data)
    demo_group.objects.link(obj)
    obj.location=point
    obj.rotation_euler=(math.radians(pitch),0,math.radians(heading))
    obj["module_id"]=module
    placements[ident]={"module":module,"position":point,"headingDegrees":heading,"pitchDegrees":pitch}


for row in [
    ("pipe_start","gaspipe_straight",(-5.16,0,2.85)),
    ("pipe_feed","gaspipe_lamp_feed",(-2.76,0,2.85)),
    ("pipe_rise","gaspipe_rising_elbow",(-1.56,0,2.85)),
    ("pipe_upper_west","gaspipe_straight",(-.59,0,3.68)),
    ("pipe_upper_east","gaspipe_straight",(1.81,0,3.68)),
    ("pipe_short","gaspipe_short",(4.21,0,3.68)),
    ("pipe_corner","gaspipe_outside_corner",(6.03,0,3.68)),
    ("pipe_side","gaspipe_straight",(6.03,.82,3.68),90),
    ("inline_valve","gasvalve_inline_body",(6.03,1.03,2.24),90),
    ("inline_wheel","gasvalve_inline_wheel",(6.523,1.63,2.24),90,0),
    ("main_valve","gasvalve_main_body",(-2.01,-.53,0),0),
    ("main_wheel","gasvalve_main_wheel",(-2.01,-1.14,.90),0,0),
    ("blue_door","daru_door_blue",(-4.05,.01,0),-24),
    ("old_door","daru_door_weathered",(-.62,.01,0),-12),
    ("service_door","daru_door_service",(2.77,.01,0),0),
    ("crate","daru_crate_closed",(2.1,-.77,0),7),
    ("crate_open","daru_crate_open",(2.85,-1.7,0),-12),
    ("chest","daru_chest_merchant",(-.34,-2.14,0),-8),
    ("chest_lid","daru_chest_lid_merchant",(-.296,-1.828,.54),-8,-69),
    ("chest_wide","daru_chest_ironbound",(1.02,-1.73,0),11),
    ("chest_wide_lid","daru_chest_lid_ironbound",(.951,-1.377,.64),11,0),
    ("salvage","salvage_planks",(4.77,-1.94,0),-9),
    ("old_plank","weathered_plank",(3.15,-3.04,.02),-15),
    ("old_crossing","broken_crossing_ends",(3.45,-.08,2.22),-12),
    ("broken_brace","rotten_wall_bracket",(3.95,.0,2.14),-90),
    ("broken_beam","split_roof_beam",(5.58,0,3.1),-90),
    ("vine","daru_wall_vine",(4.5,-.05,0)),
    ("herbs","courtyard_herb_pot",(-4.85,-.57,0),12),
    ("tree","courtyard_potted_tree",(-5.09,-2.05,0),14),
    ("tuft_west","daru_dry_tuft",(-2.63,-.25,0),40),
    ("tuft_east","daru_dry_tuft",(5.35,-.3,0),21),
    ("reeds_display","lake_azur_reeds",(7.31,1.02,-.038),43),
]:
    place(*row)

wall=Asset("omítaná_zed")
openings=[(-4.065,-2.895,2.24),(-.64,.53,2.24),(2.75,3.64,2.02)]
left=-6.03
for a,b,h in openings:
    wall.box((a+left)/2,.18,0,a-left,.36,5.0,"sandstone")
    wall.box((a+b)/2,.18,h,b-a,.36,5-h,"sandstone")
    wall.box((a+b)/2,-.019,h,b-a+.26,.12,.17,"trim")
    for x in (a-.061,b+.061):
        wall.box(x,-.03,0,.101,.15,h+.01,"trim")
    wall.box((a+b)/2,.53,.0,b-a,.16,h,"blackwood")
    left=b
wall.box((left+6.03)/2,.18,0,6.03-left,.36,5,"sandstone")
wall.box(5.85,1.735,0,.36,2.75,5,"sandstone")
wall.box(0,.15,5,12.12,.49,.155,"trim")
wall.box(5.84,1.78,5,.44,2.85,.155,"trim")
wall.box(.76,-.85,-.21,14.4,8.0,.172,"basalt")
for j in range(10):
    for i in range(23):
        x=-5.85+i*.57+(.26 if j%2 else 0)
        y=-4.53+j*.47
        if x>6.36:
            continue
        wall.box(x,y,-.041,.542,.447,.041,"basalt" if (j*7+i)%9 else "sandstone")
lamp(wall,-3.46,-.10,2.55)
obj=wall.finish()
scene.collection.objects.unlink(obj)
shell_group.objects.link(obj)

catalog_scene.unit_settings.system="METRIC"
bpy.context.window.scene=catalog_scene
for i,(ident,obj) in enumerate(modules.items()):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
    bpy.ops.export_scene.gltf(filepath=str(ROOT/cards[ident]["mesh"]),export_format="GLB",
                              use_active_scene=True,use_selection=True,export_extras=True)
    obj.location=((i%6-2.5)*3.2,(i//6)*3.29,0)
bpy.ops.object.select_all(action="DESELECT")

pipe_route=["pipe_start","pipe_feed","pipe_rise","pipe_upper_west","pipe_upper_east",
            "pipe_short","pipe_corner","pipe_side"]
manifest={
    "schemaVersion":1,"status":"NÁVRH","unit":"prototype_metre","up":"+Z","outside":"-Y",
    "gltfPositionFromAuthoring":["x","z","-y"],
    "reference":[{"book":"Gardens of the Moon","projectPdfPages":[176,177,178,179,191],
                  "scope":"Kovové plynové vedení a městská zeleň jako podklad. Úchopy a konkrétní moduly jsou herní návrh."}],
    "assets":cards,"example":{"placements":placements,"pipeRoute":pipe_route}
}
(ROOT/"details.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def camera_for(scene,position,aim,width,resolution):
    world=bpy.data.worlds.new(scene.name+" · obloha")
    scene.world=world
    world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(.24,.32,.44,1)
    world.node_tree.nodes["Background"].inputs[1].default_value=.48
    source=bpy.data.lights.new("Slunce","SUN")
    source.energy=2.1
    source.angle=.23
    source.color=(1,.90,.76)
    light=bpy.data.objects.new("Slunce",source)
    scene.collection.objects.link(light)
    light.rotation_euler=Vector((.4,.74,-1.30)).to_track_quat("-Z","Y").to_euler()
    data=bpy.data.cameras.new("Náhled")
    data.type="ORTHO"
    data.ortho_scale=width
    camera=bpy.data.objects.new("Náhled",data)
    scene.collection.objects.link(camera)
    camera.location=position
    camera.rotation_euler=(Vector(aim)-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.samples=32
    scene.cycles.use_denoising=False
    scene.render.resolution_x,scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="JPEG"
    scene.render.image_settings.quality=93
    scene.render.use_stamp_filename=False
    return camera


camera=camera_for(scene,(9,-22,13),(.67,-.29,2.16),16.7,(1520,1000))
camera_for(catalog_scene,(5,-18,26),(0,6.69,.2),23.6,(1490,1070))
bpy.context.window.scene=scene
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            region=area.spaces.active.region_3d
            region.view_distance=21
            region.view_location=Vector((.67,-.29,2.16))
            region.view_rotation=camera.rotation_euler.to_quaternion()
            region.view_perspective="ORTHO"
for material in tuple(bpy.data.materials):
    if not material.users:
        bpy.data.materials.remove(material)
for image in tuple(bpy.data.images):
    if not image.users:
        bpy.data.images.remove(image)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"darujhistan-street-details.blend"),compress=True)
if ARGS.render:
    for item,name in ((scene,"courtyard-and-pipes.jpg"),(catalog_scene,"street-details-catalog.jpg")):
        bpy.context.window.scene=item
        item.render.filepath=str(ROOT/name)
        bpy.ops.render.render(write_still=True)
