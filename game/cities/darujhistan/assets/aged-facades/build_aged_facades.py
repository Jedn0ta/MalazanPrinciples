"""Generate texture-free weathering modules and Darujhistan building variants."""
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
from build_kit import Asset, ARGS, MATS, PALETTE, arch, window

scene=bpy.context.scene
scene.name="Darujhistan | opotřebené fasády"
colors={
    "pale":(.79,.705,.535),"lime":(.67,.575,.404),"cream":(.84,.76,.62),
    "ochre":(.65,.45,.28),"rose":(.62,.44,.34),"sage":(.49,.53,.42),
    "stone":(.54,.44,.335),"ashlar":(.50,.42,.338),"trim":(.72,.60,.426),
    "brick":(.49,.333,.244),"mortar":(.43,.36,.288),"shadow":(.235,.216,.176),
    "darkwash":(.422,.391,.295),"oldwood":(.255,.186,.121),"wood":(.348,.217,.132),
    "bluewood":(.12,.27,.325),"iron":(.13,.135,.13),"copper":(.23,.36,.32),
    "glass":(.650,.40,.164),"recess":(.20,.163,.129),"ground":(.42,.364,.29),
}
for key,color in colors.items():
    mat=bpy.data.materials.new(key+" · plná barva")
    mat.diffuse_color=(*color,1)
    mat.use_nodes=True
    shader=mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value=(*color,1)
    shader.inputs["Roughness"].default_value=.9
    MATS[key]=mat
    PALETTE[key]=(color,"flat",1)


def collection(name,parent):
    group=bpy.data.collections.new(name)
    parent.children.link(group)
    return group


catalog_scene=bpy.data.scenes.new("Darujhistan | katalog opotřebených fasád")
catalog_group=collection("Samostatné díly",catalog_scene.collection)
demo_group=collection("Ukázková čtvrť",scene.collection)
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
    modules[part.ident]=obj
    cards[part.ident]=dict(name=name,category=category,mesh=f"models/{part.ident}.glb",status="NÁVRH",
                           decisionId="GAME-020",colliders=part.colliders,
                           walkable=part.surfaces,**metadata)


def wall_relief(part, polygon, y, depth, material):
    n=len(polygon)
    base=[(x,y,z) for x,z in polygon]
    face=[(x,y-depth,z) for x,z in polygon]
    faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    faces.extend((i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n))
    part.mesh(base+face,faces,material)


def broken_bricks(part,x,y,z,width,height,seed):
    rng=random.Random(seed)
    for row in range(5):
        zh=z+row*height/5
        row_scale=(.54,.91,1,.83,.44)[row]
        span=width*row_scale
        centre=x+rng.uniform(-.075,.075)*width
        count=max(2,round(span/(width*.244)))
        for i in range(count):
            w=span/count
            a=centre-span/2+i*w+rng.uniform(.012,.065)*w
            b=a+w*rng.uniform(.83,.94)
            h=height/5*rng.uniform(.78,.89)
            shape=[(a+.04*w,zh),(b-.05*w,zh+.02*h),(b,zh+.77*h),
                   (b-.08*w,zh+h),(a+.07*w,zh+h*.94),(a,zh+.24*h)]
            wall_relief(part,shape,y,rng.uniform(.011,.028),rng.choice(("brick","stone","mortar","ashlar")))


def patch(part,x,y,z,w,h,material):
    pattern=[(-.51,.13),(-.49,.56),(-.38,.69),(-.31,.91),(-.06,1),(.12,.95),
             (.34,.88),(.42,.70),(.53,.56),(.38,.41),(.42,.19),(.20,.11),(.14,.02),(-.28,0)]
    wall_relief(part,[(x+p*w,z+q*h) for p,q in pattern],y,.017,material)


def drips(part,x,y,z,count,height,finish):
    for i in range(count):
        xx=x+(i-(count-1)/2)*.071
        h=height*(.45+(i*7%5)*.11)
        wall_relief(part,[(xx-.036,z),(xx+.024,z),(xx+.018,z-h*.63),(xx-.016,z-h),
                          (xx-.032,z-h*.47)],y,.0075,finish)


def coping(part,x,y,z,w,depth):
    pieces=round(w/.25)
    for i in range(pieces):
        length=w/pieces
        a=x-w/2+i*length
        b=a+length-(.015 if i%4==0 else .006)
        peak=z+.118-(.03 if i%5==1 else 0)
        lower=[(a,y-depth/2,z),(b,y-depth/2,z),(b,y+depth/2,z),(a,y+depth/2,z)]
        upper=[(a+.022,y-depth/2+.011,peak),(b-.019,y-depth/2+.011,peak),
               (b-.012,y+depth/2-.012,peak),(a+.014,y+depth/2-.014,peak)]
        part.prism(lower,upper,"trim" if i%3 else "stone")


def doorway(part,x,y,z,width,wood="oldwood"):
    spring=z+1.12
    part.box(x,y-.025,z,width,.09,1.12,"recess")
    for j in range(6):
        part.box(x+(j-2.5)*width/6,y-.078,z+.04,width/6-.009,.048,1.066,wood)
    for i in (-1,1):
        part.box(x+i*(width/2+.07),y-.07,z,.132,.23,1.12,"stone")
    arch(part,x,y-.051,spring,width/2,width/2+.133,.17)
    part.box(x+width*.24,y-.115,z+.72,.07,.07,.092,"iron")


def building(ident,name,variant,w,d,h):
    part=Asset(ident)
    front=-d/2
    west,east=-w/2,w/2
    if variant=="tower":
        part.box(0,0,-.17,w,d,h-1.11,"pale")
        part.box(-w*.1,.18,h-1.28,w*.77,d*.77,1.136,"sage")
        part.box(-w*.1,.18,h-.14,w*.80,d*.79,.14,"trim")
        part.box(w*.36,-.57,h-1.28,.19,d*.43,.24,"stone")
        part.surface("upper_roof",-w*.1,.18,h,w*.77,d*.77)
        doorway(part,.21,front,0,.72,"bluewood")
        for z in (2.12,3.54):
            window(part,-w*.22,front,z,.49,.59,"bluewood",shutters=True)
        broken_bricks(part,w*.30,front-.012,.15,w*.34,.69,4)
        drips(part,-w*.34,front-.012,h-1.5,4,.94,"lime")
    elif variant=="overhang":
        part.box(0,.09,-.17,w*.84,d-.18,h-1.61,"lime")
        part.box(-.08,-.14,h-1.81,w+.075,d+.27,1.54,"ochre")
        part.box(-.08,-.14,h-.27,w+.14,d+.31,.19,"stone")
        for x in (-w*.38,w*.31):
            part.beam((x,front+.10,h-2.29),(x,front-.42,h-1.79),.066,"oldwood",4)
        for x in (-w*.20,w*.17):
            window(part,x,front-.275,h-1.43,.57,.65,"bluewood",shutters=x>0)
        doorway(part,.16,front+.18,0,.84)
        patch(part,-w*.20,front+.175,.55,w*.29,.61,"mortar")
        coping(part,0,front-.24,h-.08,w,.12)
        part.surface("roof",-.08,-.14,h-.08,w,d+.27)
    elif variant=="terrace":
        side=w*.26
        part.box(-side*.65,.05,-.17,w*.74,d-.10,h-1.26,"sage")
        part.box(w*.29,.22,-.17,w*.42,d*.83,h-2.13,"cream")
        part.box(-w*.29,.21,h-1.43,w*.40,d*.76,1.44,"lime")
        coping(part,-w*.29,.21-d*.38,h,w*.4,.15)
        coping(part,w*.31,front+.21,h-2.27,w*.39,.17)
        part.box(w*.37,.37,h-2.30,.26,.33,.62,"brick")
        doorway(part,-w*.24,front,0,.76)
        window(part,.28,front+.02,2.44,.55,.69,"bluewood",False)
        broken_bricks(part,-w*.34,front-.013,1.58,w*.36,.82,8)
        part.surface("lower_terrace",w*.29,.22,h-2.30,w*.42,d*.83)
        part.surface("upper_terrace",-w*.29,.21,h,w*.40,d*.76)
    else:
        for i in (-1,1):
            wing_x=i*w*.35
            top=h if i<0 else h-.73
            part.box(wing_x,0,-.17,w*.30,d,top+.17,"pale" if i<0 else "rose")
            coping(part,wing_x,front,top,w*.30,.15)
            part.surface("west_roof" if i<0 else "east_roof",wing_x,0,top,w*.30,d)
            window(part,wing_x,front,2.08,.56,.67,"bluewood",i>0)
            broken_bricks(part,wing_x-.27,front-.014,.12,w*.15,.64,34+i)
        part.box(0,d*.365,-.17,w*.43,d*.27,h-.79,"ochre")
        part.box(0,front+.12,2.25,w*.43,.24,.52,"lime")
        part.box(0,-d*.145,.03,w*.4,d*.715,.283,"stone")
        part.surface("courtyard",0,-d*.145,.313,w*.4,d*.715)
        arch(part,0,front-.04,1.70,.57,.74,.18)
        for x in (-.68,.68):
            part.box(x,front-.035,.313,.14,.23,1.387,"stone")
    if variant!="courtyard":
        part.box(0,front+.035,0,w*.84,.075,.22,"ashlar")
    add(part,name,"building",footprintHint=[w,d],heightHint=h,
        pivot="ground_center",character=variant)


building("aged_narrow_tower","Úzký vysoký dům s ustoupeným patrem","tower",2.32,3.18,5.55)
building("aged_overhanging_house","Dům s vysunutým dřevěným patrem","overhang",3.46,3.86,4.35)
building("aged_terrace_house","Nesouměrný terasový dům","terrace",3.85,4.28,5.55)
building("aged_courtyard_house","Dům s průchodem do dvora a různě vysokými křídly","courtyard",5.21,4.86,4.77)

chipped=Asset("aged_wall_bay")
chipped.box(0,.216,0,2.4,.288,2.8,"mortar","wall")
# A full-width wall core with a plaster skin missing at the lower corner.
skin=[(-1.20,.80),(-.94,.76),(-.88,.59),(-.69,.62),(-.63,.37),
      (-.40,.41),(-.28,.25),(-.11,.20),(0,0),(1.2,0),(1.2,2.8),(-1.2,2.8)]
wall_relief(chipped,skin,.073,.073,"pale")
for row in range(5):
    z=.025+row*.14
    x0=-1.195+(row%2)*.12
    extent=[1.11,.86,.63,.40,.28][row]
    for i in range(math.floor(extent/.21)):
        x=x0+(i+.5)*.198
        chipped.box(x,.032,z,.188,.064,.125,("stone","brick","ashlar")[i%3])
patch(chipped,.63,-.007,.43,.33,.51,"lime")
add(chipped,"Stěnové pole s odhalenou spodní vrstvou zdiva","wall_bay",
    mounting="replace_bay",moduleSize=[2.4,2.8],pivot="bottom_center_face")

masonry=Asset("aged_exposed_masonry")
patch(masonry,0,.006,0,1.08,.72,"mortar")
broken_bricks(masonry,0,-.013,.06,.96,.58,77)
add(masonry,"Otlučená omítka s vystupujícími kameny","weathering",mounting="wall_overlay")

repair=Asset("aged_plaster_repair")
patch(repair,0,.005,0,.86,1.02,"lime")
patch(repair,-.31,-.012,.07,.29,.49,"cream")
drips(repair,.08,.008,1.14,4,.34,"darkwash")
add(repair,"Nepravidelná oprava vápenné omítky","weathering",mounting="wall_overlay")

stains=Asset("aged_water_stains")
drips(stains,0,.006,.88,12,.83,"darkwash")
for x in (-.43,-.23,.19,.43):
    patch(stains,x,.008,0,.14,.124,"lime")
add(stains,"Zateklé pruhy pod římsou","weathering",mounting="wall_overlay")

parapet=Asset("aged_chipped_parapet")
for i in range(7):
    x=(i-3)*.338
    h=(.46,.42,.49,.28,.36,.49,.48)[i]
    parapet.box(x,0,0,.333,.24,h,"pale" if i%2 else "stone")
    coping(parapet,x,0,h,.335,.29)
add(parapet,"Nestejně vysoký otlučený parapet","roof_edge",mounting="roof_overlay")

buttress=Asset("aged_wall_buttress")
outer=[(-.26,-.64,0),(.26,-.64,0),(.26,0,0),(-.26,0,0)]
top=[(-.21,-.19,1.91),(.21,-.19,1.91),(.21,0,1.91),(-.21,0,1.91)]
buttress.prism(outer,top,"stone")
for i in range(5):
    height=.27+i*.32
    depth=.61-.078*i
    buttress.box(0,-depth/2,height,.49,depth+.025,.082,"trim")
add(buttress,"Nízký kamenný opěrák se stupňovaným lícem","projection",mounting="wall_overlay")

oriel=Asset("aged_timber_oriel")
oriel.box(0,-.29,0,1.54,.58,1.52,"oldwood")
oriel.box(0,-.31,-.125,1.66,.68,.145,"trim")
for x in (-.60,0,.60):
    oriel.box(x,-.57,.12,.075,.14,1.26,"wood")
    if x:
        oriel.beam((x,-.017,-.57),(x,-.55,-.12),.071,"oldwood",4)
for x in (-.37,.37):
    window(oriel,x,-.584,.36,.38,.63,"bluewood",False)
oriel.box(0,-.31,1.48,1.69,.72,.125,"shadow")
add(oriel,"Vysunutý dřevěný arkýř na zalomených konzolách","projection",mounting="wall_overlay")

pergola=Asset("aged_roof_pergola")
for x in (-.87,.87):
    for y in (-.63,.63):
        pergola.box(x,y,0,.24,.21,.17,"stone")
        pergola.box(x,y,.15,.103,.112,1.91,"oldwood")
        pergola.beam((x,y,1.69),(x*.68,y,2.0),.044,"wood",4)
    pergola.box(x,0,1.97,.145,1.65,.16,"wood")
for i in range(8):
    pergola.box(0,(i-3.5)*.201,2.08+(i%3)*.008,2.13+(i%2)*.07,.075,.086,"oldwood")
add(pergola,"Asymetrická střešní pergola","roof_detail",mounting="roof_overlay")

pavilion=Asset("aged_roof_pavilion")
pavilion.box(-.34,.04,0,1.09,1.31,1.27,"lime")
pavilion.box(.44,.07,0,.47,1.19,.93,"pale")
pavilion.box(-.34,.04,1.25,1.18,1.39,.14,"trim")
pavilion.box(.44,.07,.92,.50,1.29,.115,"trim")
pavilion.box(-.34,-.635,.30,.39,.066,.57,"shadow")
add(pavilion,"Střešní nástavba ve dvou výškách","roof_detail",mounting="roof_overlay")

stairs=Asset("aged_corner_stairs")
for i in range(5):
    h=(i+1)*.144
    stairs.box(0,i*.32-.64,0,1.58-i*.032,.318,h-.032,"stone")
    stairs.box(0,i*.32-.651,h-.062,1.62-i*.044,.337,.062,"trim")
stairs.route("steps","stairs",[[0,-.84,0],[0,.8,.72]],clearWidth=1.42)
add(stairs,"Opotřebené kamenné schody na terasu","ground_detail",mounting="floor")

placements={}


def place(ident,module,point,heading=0,scale=1):
    obj=bpy.data.objects.new(ident,modules[module].data)
    demo_group.objects.link(obj)
    obj.location=point
    obj.rotation_euler.z=math.radians(heading)
    obj.scale=(scale,scale,scale)
    obj["module_id"]=module
    obj["street_detail"]=modules[module]["street_detail"]
    placements[ident]={"module":module,"position":point,"headingDegrees":heading,"scale":scale}


for row in [
    ("narrow","aged_narrow_tower",(-6.20,.36,0),4),
    ("overhang","aged_overhanging_house",(-3.04,.42,0),-2),
    ("terrace","aged_terrace_house",(.80,.73,0),2),
    ("courtyard","aged_courtyard_house",(5.85,.88,0),-3),
    ("aged_parapet","aged_chipped_parapet",(-6.38,-.69,5.55),4,.72),
    ("pavilion","aged_roof_pavilion",(-3.15,.88,4.27),-2),
    ("roof_pergola","aged_roof_pergola",(-.31,.91,5.56),2,.73),
    ("oriel","aged_timber_oriel",(4.12,-1.47,2.66),-3),
    ("buttress","aged_wall_buttress",(7.68,-1.63,0),-3),
    ("masonry","aged_exposed_masonry",(-4.22,-1.42,1.71),-2),
    ("repair_patch","aged_plaster_repair",(.21,-1.44,.45),2),
    ("drips","aged_water_stains",(7.93,-1.66,2.98),-3),
    ("steps","aged_corner_stairs",(5.74,-1.89,0),-3,.435),
    ("wall_bay","aged_wall_bay",(-7.31,.64,0),90),
]:
    place(*row)
street=Asset("terraced_street")
street.box(0,-.93,-.21,18.3,9.0,.172,"ground")
for row in range(17):
    y=-5.0+row*.37
    for i in range(37):
        x=-9.08+i*.49+(.24 if row%2 else 0)
        if x>9:
            continue
        street.box(x,y,-.041,.47,.351,.041,"stone" if (i*3+row*7)%11==0 else "ground")
obj=street.finish()
scene.collection.objects.unlink(obj)
demo_group.objects.link(obj)

catalog_scene.unit_settings.system="METRIC"
bpy.context.window.scene=catalog_scene
for i,(ident,obj) in enumerate(modules.items()):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
    bpy.ops.export_scene.gltf(filepath=str(ROOT/cards[ident]["mesh"]),export_format="GLB",
                              use_active_scene=True,use_selection=True,export_extras=True)
    obj.location=((i%4-1.5)*6.20,(i//4)*5.35,0)
bpy.ops.object.select_all(action="DESELECT")
manual={
    "schemaVersion":1,"status":"NÁVRH","unit":"prototype_metre","up":"+Z","outside":"-Y",
    "gltfPositionFromAuthoring":["x","z","-y"],
    "reference":[{"book":"Toll the Hounds","projectPdfPages":[108,205],"scope":
                  "Kámen, omítka, římsy a členěné fasády. Tvarování a patina jsou herní návrh."}],
    "assets":cards,"example":{"placements":placements}
}
(ROOT/"aged-facades.json").write_text(json.dumps(manual,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def camera_for(scene,position,aim,width,resolution):
    world=bpy.data.worlds.new(scene.name+" · obloha")
    scene.world=world
    world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(.24,.32,.44,1)
    world.node_tree.nodes["Background"].inputs[1].default_value=.47
    d=bpy.data.lights.new("Slunce","SUN")
    d.energy=2.24
    d.angle=.21
    d.color=(1,.90,.76)
    light=bpy.data.objects.new("Slunce",d)
    scene.collection.objects.link(light)
    light.rotation_euler=Vector((.46,.71,-1.2)).to_track_quat("-Z","Y").to_euler()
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
    scene.render.resolution_x,scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="JPEG"
    scene.render.image_settings.quality=93
    scene.render.use_stamp_filename=False
    return camera


camera=camera_for(scene,(6,-27,13),(0,-.47,2.74),19.6,(1510,935))
camera_for(catalog_scene,(4,-24,24),(0,6.1,1.25),24.7,(1470,1070))
bpy.context.window.scene=scene
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            region=area.spaces.active.region_3d
            region.view_distance=21
            region.view_location=Vector((0,-.47,2.74))
            region.view_rotation=camera.rotation_euler.to_quaternion()
            region.view_perspective="ORTHO"
for material in tuple(bpy.data.materials):
    if not material.users:
        bpy.data.materials.remove(material)
for image in tuple(bpy.data.images):
    if not image.users:
        bpy.data.images.remove(image)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"darujhistan-aged-facades.blend"),compress=True)
if ARGS.render:
    for item,name in ((scene,"aged-street.jpg"),(catalog_scene,"aged-facades-catalog.jpg")):
        bpy.context.window.scene=item
        item.render.filepath=str(ROOT/name)
        bpy.ops.render.render(write_still=True)
