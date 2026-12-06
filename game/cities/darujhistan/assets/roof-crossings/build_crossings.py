"""Generate modular Darujhistan roof crossings and an editable demonstration."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"
MODELS.mkdir(exist_ok=True)
sys.dont_write_bytecode = True
sys.path.insert(0,str(ROOT.parent/"rooftops"))
from build_kit import Asset, ARGS, MATS, PALETTE, lamp, window

scene = bpy.context.scene
scene.name = "Darujhistan | přechody nad uličkou"
for name, color in {
    "timber": (.32,.186,.095), "lighttimber": (.47,.29,.145), "darktimber": (.21,.112,.058),
    "wrought": (.11,.13,.14), "rope": (.54,.41,.23), "clay": (.47,.26,.18),
    "lime": (.81,.72,.54), "ochrelime": (.69,.51,.31), "limestone": (.55,.46,.35),
    "cutstone": (.70,.59,.42), "bluepaint": (.12,.28,.34), "patina": (.17,.34,.29),
    "gaslight": (.09,.56,.67), "warmglass": (.70,.37,.14), "canvas": (.35,.47,.42),
    "paving": (.42,.37,.29), "step": (.50,.43,.33), "shadow": (.19,.16,.13),
}.items():
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color,1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*color,1)
    shader.inputs["Roughness"].default_value = .83
    if name in {"gaslight","warmglass"}:
        shader.inputs["Emission Color"].default_value = (*color,1)
        shader.inputs["Emission Strength"].default_value = 1.8 if name == "gaslight" else .28
    MATS[name] = mat
    PALETTE[name] = (color,"flat",1)
for old,new in {"ashlar":"limestone","sandstone":"cutstone","trim":"cutstone","basalt":"paving",
                "wood":"timber","bluewood":"bluepaint","recess":"shadow","iron":"wrought",
                "glass":"warmglass","gas":"gaslight","copper":"patina"}.items():
    MATS[old] = MATS[new]


def collection(name,parent):
    group=bpy.data.collections.new(name)
    parent.children.link(group)
    return group


catalog_scene=bpy.data.scenes.new("Darujhistan | katalog přechodů")
catalog_group=collection("Samostatné moduly",catalog_scene.collection)
demo_group=collection("Ukázka | přechody mezi domy",scene.collection)
building_group=collection("Ukázka | fasády a dlažba",scene.collection)
modules={}
cards={}


def add(asset, name, category, **meta):
    obj=asset.finish()
    scene.collection.objects.unlink(obj)
    catalog_group.objects.link(obj)
    obj.asset_mark()
    obj.asset_data.description=name
    obj["module_id"]=asset.ident
    obj["status"]="NÁVRH"
    obj["roof_crossing"]=json.dumps({"routes":asset.traversal,"mounts":meta.get("mounts",[])},
                                    ensure_ascii=False,separators=(",",":"))
    modules[asset.ident]=obj
    cards[asset.ident]={"name":name,"category":category,"mesh":f"models/{asset.ident}.glb",
                       "status":"NÁVRH","decisionId":"GAME-018","colliders":asset.colliders,
                       "walkable":asset.surfaces,"routes":asset.traversal,**meta}


def board(asset,x0,x1,y0,y1,z0,z1,thickness,material):
    # The upper plane is the walking surface, including on the ramp.
    top=[(x0,y0,z0),(x1,y0,z1),(x1,y1,z1),(x0,y1,z0)]
    asset.prism([(x,y,z-thickness) for x,y,z in top],top,material)


def nails(asset,x,y,z):
    asset.beam((x,y,z-.012),(x,y,z+.006),.022,"wrought",6)


def binding(asset,x,y,z,width):
    for i in range(3):
        asset.box(x+i*.043-.043,y,z+.008,.026,width,.019,"rope")


def span(ident,name,gap,width,style,rise=0):
    asset=Asset(ident)
    bearing=.22 if style in {"single","pair","laid"} else .28
    def top(x):
        return rise*x/gap
    if style in {"single","pair","laid"}:
        count={"single":1,"pair":2,"laid":3}[style]
        step=width/count
        for i in range(count):
            y=(i-(count-1)/2)*step
            x0=-bearing+(.055 if i%2 else 0)
            x1=gap+bearing-(.06 if i%2 else 0)
            board(asset,x0,x1,y-step*.47,y+step*.47,top(x0),top(x1),.072,
                  "timber" if i%2 else "lighttimber")
            for x in (-.05,gap+.07):
                nails(asset,x,y,top(x))
        if count>1:
            for x in (.12,gap-.12):
                asset.box(x,0,-.116,.13,width+.08,.042,"darktimber")
                binding(asset,x,0,top(x),width*.91)
    else:
        for y in (-width*.36,width*.36):
            board(asset,-bearing,gap+bearing,y-.065,y+.065,top(-bearing)-.13,
                  top(gap+bearing)-.13,.14,"darktimber")
        count=round((gap+2*bearing)/.25)
        step=(gap+2*bearing)/count
        for i in range(count):
            x0=-bearing+i*step
            x1=x0+step-.012
            board(asset,x0,x1,-width/2,width/2,top(x0),top(x1),.102,
                  "lighttimber" if i%3==0 else "timber")
            for y in (-width*.36,width*.36):
                nails(asset,(x0+x1)/2,y,top((x0+x1)/2))
        side_y=(-width*.47,width*.47) if style=="rail" else (width*.47,)
        for y in side_y:
            for i in range(5):
                x=.15+(gap-.30)*i/4
                asset.box(x,y,top(x)-.19,.073,.073,.94,"darktimber")
            board(asset,.08,gap-.08,y-.048,y+.048,top(.08)+.75,top(gap-.08)+.75,.066,"lighttimber")
            if style=="rail":
                for i in range(4):
                    a=.17+(gap-.35)*i/4
                    b=.17+(gap-.35)*(i+1)/4
                    asset.beam((a,y,top(a)+.21),(b,y,top(b)+.60),.039,"timber",4)
        if style=="rail":
            for y in side_y:
                asset.colliders["guard_"+str(y)]={"min":[.08,y-.045,.12],"max":[gap-.08,y+.045,.75]}
    asset.route("crossing","walk" if width>=.75 else "balance",
                [[-bearing*.82,0,top(-bearing*.82)],[gap+bearing*.82,0,top(gap+bearing*.82)]],
                clearWidth=width, bidirectional=True)
    if rise:
        collision_surface={"kind":"inclined_strip","points":[[-bearing,0,top(-bearing)],[gap+bearing,0,top(gap+bearing)]],
                           "width":width}
    else:
        asset.box(gap/2,0,-.065,gap+bearing*2-.007,width*.94,.008,"darktimber","deck")
        asset.surface("deck",gap/2,0,0,gap+bearing*2,width)
        collision_surface={"kind":"flat_strip","height":0,"width":width}
    add(asset,name,"crossing",nominalGap=gap,clearWidth=width,rise=rise,mounting="wall_to_wall",
        deckSurface=collision_surface,
        mounts=[{"position":[0,0,0],"inward":[-1,0,0],"bearing":bearing},
                {"position":[gap,0,rise],"inward":[1,0,0],"bearing":bearing}])


span("daru_plank_single","Položené samostatné prkno",2.20,.34,"single")
span("daru_plank_pair","Dvojice prken přes uličku",3.20,.60,"pair")
span("daru_planks_offset","Tři nepravidelně položená prkna",3.85,.88,"laid")
span("daru_bridge_railed","Široká lávka se zábradlím",4.60,1.31,"rail")
span("daru_bridge_service","Servisní lávka s jednostranným madlem",3.20,.96,"service")
span("daru_bridge_ramp","Šikmá lávka mezi různými patry",3.20,1.04,"ramp",.46)


def support(ident,name,variant):
    part=Asset(ident)
    # The wall lies at local X=0. The socket extends onto its street side.
    if variant=="timber":
        for y in (-.25,.25):
            part.box(-.033,y,-.77,.16,.14,.72,"darktimber")
            part.box(.29,y,-.15,.70,.14,.15,"timber")
            part.beam((.02,y,-.69),(.55,y,-.16),.078,"timber",4)
        part.box(.245,0,-.068,.57,.72,.068,"lighttimber","seat")
    elif variant=="stone":
        part.box(.08,0,-.50,.24,.68,.39,"limestone")
        part.box(.187,0,-.24,.46,.75,.19,"cutstone")
        part.box(.245,0,-.098,.57,.81,.098,"cutstone","seat")
        for y in (-.25,.25):
            part.box(.105,y,-.65,.21,.18,.28,"limestone")
    else:
        part.box(.125,0,-.079,.35,.52,.079,"darktimber","seat")
        for y in (-.22,.22):
            part.box(.115,y,-.19,.32,.052,.19,"wrought")
            part.box(.087,y,-.32,.19,.04,.16,"wrought")
            nails(part,.10,y,0)
    add(part,name,"support",mounting="wall_face",socket=[0,0,0],outward=[1,0,0])


support("daru_bracket_timber","Dřevěná nástěnná konzola","timber")
support("daru_bracket_stone","Kamenný krakorec pod lávkou","stone")
support("daru_bridgeend_iron","Železné sedlo pro konec prkna","iron")

gallery=Asset("daru_roof_gallery")
for i in range(9):
    y=(i-4)*.26
    gallery.box(.48,y,-.10,.96,.248,.10,"timber" if i%3 else "lighttimber")
for y in (-.88,0,.88):
    gallery.box(.17,y,-.59,.31,.12,.43,"darktimber")
    gallery.beam((.04,y,-.57),(.89,y,-.12),.065,"darktimber",4)
gallery.box(.48,0,-.115,.96,2.32,.014,"darktimber","walk_deck")
gallery.route("walk_along_wall","walk",[[.53,-1.05,0],[.53,1.05,0]],clearWidth=.96)
gallery.surface("deck",.48,0,0,.96,2.32)
add(gallery,"Vysunutý dřevěný ochoz pod římsou","landing",mounting="wall_face",outward=[1,0,0])

hands=Asset("daru_underside_beam")
hands.box(1.60,0,0,3.54,.20,.205,"darktimber","beam")
for x in (.14,3.06):
    hands.box(x,0,-.035,.13,.27,.273,"wrought")
for i in range(9):
    x=.26+i*.335
    hands.beam((x,-.21,-.098),(x,.21,-.098),.048,"lighttimber",8)
    for y in (-.131,.131):
        hands.box(x,y,-.086,.072,.054,.15,"timber")
hands.route("hands","hand_over_hand",[[.26,-.174,-.097],[2.94,-.174,-.097]],
            startStand=[.18,-.12,-1.85],endStand=[3.02,-.12,-1.85], bidirectional=True)
add(hands,"Podvěšený trám s ručkovacími příčkami","crossing",mounting="overhead",
    nominalGap=3.20,mounts=[{"position":[0,0,0],"inward":[-1,0,0]},
                            {"position":[3.20,0,0],"inward":[1,0,0]}])

cloth=Asset("daru_alley_shade")
for j in range(4):
    y=(j-1.5)*.49
    for i in range(18):
        x0=3.2*i/18
        x1=3.2*(i+1)/18
        z=lambda x: -.27*math.sin(math.pi*x/3.2)
        board(cloth,x0,x1,y-.236,y+.236,z(x0),z(x1),.022,"canvas" if j%2 else "bluepaint")
for x in (0,3.2):
    cloth.beam((x,-1.05,-.015),(x,1.05,-.015),.042,"darktimber",6)
add(cloth,"Plátěné zastínění uličky","detail",mounting="wall_to_wall",nominalGap=3.20,
    mounts=[{"position":[0,0,0],"inward":[-1,0,0]},{"position":[3.20,0,0],"inward":[1,0,0]}])

hatch=Asset("daru_roof_hatch_open")
for y in (-.57,.57):
    hatch.box(0,y,-.04,1.19,.13,.13,"darktimber")
for x in (-.55,.55):
    hatch.box(x,0,-.04,.13,1.02,.13,"darktimber")
for x in (-.46,-.23,0,.23,.46):
    z=.65
    low=[(x-.104,.54,0),(x+.104,.54,0),(x+.104,.855,z),(x-.104,.855,z)]
    hatch.prism(low,[(a,b-.053,c+.023) for a,b,c in low],"lighttimber")
for x in (-.40,.4):
    hatch.beam((x,.532,.058),(x,.598,.17),.034,"wrought",6)
add(hatch,"Otevřený střešní poklop","detail",mounting="replace_floor_hole",opening=[.97,1.01])

placements={}


def place(ident, module, point, turn=0):
    obj=bpy.data.objects.new(ident,modules[module].data)
    demo_group.objects.link(obj)
    obj.location=point
    obj.rotation_euler.z=turn*math.pi/2
    obj["module_id"]=module
    obj["roof_crossing"]=modules[module]["roof_crossing"]
    placements[ident]={"module":module,"position":point,"quarterTurnsZ":turn}


for args in [
    ("planks","daru_plank_pair",(-1.6,-1.7,4.35)),
    ("planks_west_seat","daru_bridgeend_iron",(-1.6,-1.7,4.277)),
    ("planks_east_seat","daru_bridgeend_iron",(1.6,-1.7,4.277),2),
    ("west_gallery","daru_roof_gallery",(-1.6,-1.7,4.332)),
    ("east_gallery","daru_roof_gallery",(1.6,-1.7,4.332),2),
    ("ramp","daru_bridge_ramp",(-1.6,2.1,7.19)),
    ("ramp_west_seat","daru_bracket_timber",(-1.6,2.1,7.09)),
    ("ramp_east_seat","daru_bracket_stone",(1.6,2.1,7.56),2),
    ("ramp_west_gallery","daru_roof_gallery",(-1.6,2.1,7.172)),
    ("ramp_east_gallery","daru_roof_gallery",(1.6,2.1,7.632),2),
    ("roof_bridge","daru_bridge_railed",(-2.3,.22,10.245)),
    ("beam","daru_underside_beam",(-1.6,.33,6.20)),
    ("beam_west_landing","daru_roof_gallery",(-1.6,.75,4.35)),
    ("beam_east_landing","daru_roof_gallery",(1.6,.75,4.35),2),
    ("shade","daru_alley_shade",(-1.6,-4.55,3.54)),
    ("hatch","daru_roof_hatch_open",(4.695,1.67,10.22)),
]:
    place(*args)


def rotate_around(asset, start, x0,y0, turn):
    angle=turn*math.pi/2
    pts=asset.vertices[start:]
    asset.vertices[start:]=[(x0+x*math.cos(angle)-y*math.sin(angle),
                            y0+x*math.sin(angle)+y*math.cos(angle),z) for x,y,z in pts]


def gate(asset, horizontal, side, bottom, width):
    start=len(asset.vertices)
    for i in (-1,1):
        asset.box(i*(width/2+.065),-.024,bottom,.11,.21,1.64,"cutstone")
    asset.box(0,-.071,bottom+1.64,width+.31,.23,.17,"cutstone")
    asset.box(0,.29,bottom,width,.08,1.63,"shadow")
    rotate_around(asset,start,side,horizontal,1 if side<0 else -1)


# Side openings are real cutouts in the facade, backed by recessed dark geometry.
for sign,label in [(-1,"west"),(1,"east")]:
    asset=Asset(label+"_facade_demo")
    side=sign*1.6
    inner=sign*2.3
    xmid=(side+sign*7.0)/2
    finish="lime" if sign<0 else "ochrelime"
    asset.box(xmid,4.22,0,5.4,.28,8.35,finish)
    asset.box(sign*6.86,-.42,0,.28,9.3,10.015,finish)
    asset.box(xmid,-4.88,0,5.40,.26,8.40,finish)
    for z in (4.35,7.19 if sign<0 else 7.65):
        asset.box(xmid,-.38,z-.18,4.85,9.20,.18,"step")
    stops=[(-1.7,4.35),(2.1,7.19 if sign<0 else 7.65)]
    ybreaks=[-5,4.08]
    for yy,zz in stops:
        ybreaks.extend((yy-.55,yy+.55))
    ybreaks.sort()
    for lo,hi in zip(ybreaks,ybreaks[1:]):
        centre=(lo+hi)/2
        within=next(((yy,zz) for yy,zz in stops if yy-.55 < centre < yy+.55),None)
        x=side+sign*.15
        if within:
            yy,zz=within
            asset.box(x,centre,0,.30,hi-lo,zz,finish)
            asset.box(x,centre,zz+1.64,.30,hi-lo,9.41-zz-1.64,finish)
            gate(asset,yy,side,zz,1.10)
            asset.box(side+sign*.146,yy,zz-.095,.292,1.078,.095,"cutstone")
        else:
            asset.box(x,centre,0,.30,hi-lo,9.41,finish)
    # Setback creates wider top span and a continuous roof.
    upper_x=(inner+sign*7)/2
    for y in (-4.84,4.04):
        asset.box(upper_x,y,8.39,4.70,.22,1.63,finish)
    asset.box(inner+sign*.13,-.42,8.39,.26,8.69,1.63,finish)
    if sign>0:
        asset.box(3.24,-.38,10.02,1.88,9.19,.20,"paving")
        asset.box(6.11,-.38,10.02,1.80,9.19,.20,"paving")
        asset.box(4.695,-1.93,10.02,1.03,6.08,.20,"paving")
        asset.box(4.695,3.18,10.02,1.03,1.95,.20,"paving")
    else:
        asset.box((inner+sign*7)/2,-.38,10.02,4.70,9.19,.20,"paving")
    for x in (sign*6.79,inner):
        for y in (-2.67,2.625):
            asset.box(x,y,10.22,.16,3.33,.36,"cutstone")
    for level,z in enumerate((1.17,3.04,5.78,8.30)):
        for idx,x in enumerate((sign*2.96,sign*4.29,sign*5.72)):
            if (idx+level+(sign>0))%3!=0:
                window(asset,x,-5.01,z,.58,.71,"bluewood",shutters=bool(level%2))
    for z in (2.03,4.34,8.11):
        asset.box(xmid,-5.00,z,5.49,.18,.12,"cutstone")
    for z in (2.15,5.31):
        start=len(asset.vertices)
        lamp(asset,0,0,z)
        rotate_around(asset,start,side,-2.62,1 if sign<0 else -1)
    lamp(asset,xmid,-5.07,2.35)
    obj=asset.finish()
    scene.collection.objects.unlink(obj)
    building_group.objects.link(obj)

street=Asset("street_paving")
street.box(0,-.63,-.25,15.2,11.93,.20,"limestone")
for row in range(20):
    y=-6.22+row*.58
    for col in range(10):
        x=-1.52+col*.337+(.17 if row%2 else 0)
        if x>1.61:
            continue
        street.box(x,y,-.059,.316,.557,.057,"step" if (col+row*3)%11==0 else "paving")
obj=street.finish()
scene.collection.objects.unlink(obj)
building_group.objects.link(obj)

catalog_scene.unit_settings.system="METRIC"
bpy.context.window.scene=catalog_scene
for i,(ident,obj) in enumerate(modules.items()):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
    bpy.ops.export_scene.gltf(filepath=str(ROOT/cards[ident]["mesh"]),export_format="GLB",
                              use_active_scene=True,use_selection=True,export_extras=True)
    obj.location=((i%3)*6.8,(i//3)*3.12,0)
bpy.ops.object.select_all(action="DESELECT")

manifest={
    "schemaVersion":1,"status":"NÁVRH","unit":"prototype_metre","up":"+Z",
    "gltfPositionFromAuthoring":["x","z","-y"],
    "reference":[{"book":"Gardens of the Moon","projectPdfPages":[176,177,178,179],
                  "scope":"Střechy jako trasy, úzké uličky, provazy a plynové světlo. Dřevěné přechody jsou herní návrh."}],
    "assets":cards,"example":{"placements":placements,"walkableLinks":{
        "planks":{"from":"west_gallery","to":"east_gallery"},
        "ramp":{"from":"ramp_west_gallery","to":"ramp_east_gallery"},
        "roof_bridge":{"from":"west_roof","to":"east_roof"}
    },"roofAnchors":[[-2.3,.22,10.22],[2.3,.22,10.22]],
       "handLinks":{"beam":{"from":"beam_west_landing","to":"beam_east_landing"}}}
}
(ROOT/"crossings.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def camera_for(scene,position,aim,width,resolution):
    world=bpy.data.worlds.new(scene.name+" · obloha")
    scene.world=world
    world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(.24,.32,.44,1)
    world.node_tree.nodes["Background"].inputs[1].default_value=.49
    source=bpy.data.lights.new("Slunce","SUN")
    source.energy=2.15
    source.angle=.19
    source.color=(1,.87,.71)
    light=bpy.data.objects.new("Slunce",source)
    scene.collection.objects.link(light)
    light.rotation_euler=Vector((.50,.77,-1.48)).to_track_quat("-Z","Y").to_euler()
    data=bpy.data.cameras.new("Náhled")
    data.type="ORTHO"
    data.ortho_scale=width
    camera=bpy.data.objects.new("Náhled",data)
    scene.collection.objects.link(camera)
    camera.location=position
    camera.rotation_euler=(Vector(aim)-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.samples=28
    scene.cycles.use_denoising=False
    scene.render.resolution_x,scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="JPEG"
    scene.render.image_settings.quality=93
    scene.render.use_stamp_filename=False
    return camera


camera=camera_for(scene,(6,-27,19),(0,-.29,5.07),20,(1460,1080))
camera_for(catalog_scene,(13,-19,25),(8.2,5.9,.05),22.2,(1450,985))
bpy.context.window.scene=scene
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            region=area.spaces.active.region_3d
            region.view_distance=21
            region.view_location=Vector((0,-.37,5.01))
            region.view_rotation=camera.rotation_euler.to_quaternion()
            region.view_perspective="ORTHO"
for material in tuple(bpy.data.materials):
    if not material.users:
        bpy.data.materials.remove(material)
for image in tuple(bpy.data.images):
    if not image.users:
        bpy.data.images.remove(image)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"darujhistan-roof-crossings.blend"),compress=True)
if ARGS.render:
    for item,name in ((scene,"alley-crossings.jpg"),(catalog_scene,"crossing-modules.jpg")):
        bpy.context.window.scene=item
        item.render.filepath=str(ROOT/name)
        bpy.ops.render.render(write_still=True)
