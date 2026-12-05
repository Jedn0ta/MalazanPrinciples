"""Generate modular Darujhistan GLBs, recipes and an editable example in Blender 4.3."""
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent
MODELS = OUT / "models"
MODELS.mkdir(exist_ok=True)
sys.dont_write_bytecode = True
sys.path.insert(0,str(OUT.parent/"rooftops"))
from build_kit import Asset, PALETTE, MATS, arch, export, lamp, make_material, window

scene = bpy.context.scene
catalog = {}
objects = {}
sources = {
    "gotm_estates": {"book":"Gardens of the Moon","pdfPages":[176,177,178,179,191],
                    "scope":"Modrý plyn, dlažba, balkony D’Arlů, ploché střechy se šňůrami na prádlo, obloukové štíty, věže, výškové terasy a tmavé úzké uličky."},
    "tth_facades": {"book":"Toll the Hounds","pdfPages":[108,205],
                    "scope":"Tesané zdivo, tvrdá omítka, trámy, římsy, ploty zahrad, kašny, ozdobné metopy, pletené falešné sloupy a okenice."},
    "tth_streets": {"book":"Toll the Hounds","pdfPages":[238],
                    "scope":"Modré plynové lampy hlavních ulic v popsané čtvrti a dlažba v přilehlých uličkách."},
}
for name, values in {
    "limewash": ((.88,.84,.71),"plaster",3.1),
    "warm_limewash": ((.81,.68,.49),"plaster",3.1),
    "indigo_wood": ((.21,.38,.50),"wood",.93),
    "ceramic_blue": ((.14,.37,.57),"grain",.68),
    "ceramic_ivory": ((.90,.84,.66),"grain",.63),
    "ceramic_amber": ((.77,.57,.27),"grain",.61),
    "water": ((.23,.54,.56),"grain",1.3),
    "textile": ((.35,.48,.42),"wood",.9),
    "pale_linen": ((.71,.66,.48),"grain",1.1),
}.items():
    PALETTE[name] = values
    MATS[name] = make_material(name,*values)
MATS["water"].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .25
for name in ("ceramic_blue","ceramic_ivory","ceramic_amber"):
    MATS[name].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .36
MATS["gas"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.9


def register(part, label, category, pivot, source_ids=(), compatible=None, sockets=None):
    obj = export(part,model_dir=MODELS)
    objects[part.ident] = obj
    catalog[part.ident] = {
        "name": label, "category": category, "mesh": "models/"+part.ident+".glb",
        "status":"NÁVRH", "source_ids":list(source_ids), "decision_ids":["GAME-012"],
        "pivot":pivot, "triangles":part.triangles,
        "bounds":{"min":[min(p[i] for p in part.vertices) for i in range(3)],
                  "max":[max(p[i] for p in part.vertices) for i in range(3)]},
        "colliders":part.colliders, "walkable":part.surfaces, "traversal":part.traversal,
        "compatibleSockets":compatible or [], "sockets":sockets or {},
    }


def wall_panel(ident, label, finish, opening=None):
    part = Asset(ident)
    w, h, depth = 2.4, 2.8, .36
    sockets = {"next_bay":{"position":[w,0,0],"category":"bay"},
               "next_floor":{"position":[0,0,h],"category":"bay"},
               "cornice":{"position":[w/2,0,h-.19],"category":"cornice"},
               "pilaster":{"position":[0,0,0],"category":"pilaster"},
               "ceramic_band":{"position":[w/2,0,.62],"category":"ceramic_band"}}
    def solid(x1,x2,z1,z2,name):
        if z2 > z1:
            part.box((x1+x2)/2,depth/2,z1,x2-x1,depth,z2-z1,finish,name)
    if opening:
        center, width, bottom, height = opening
        x1,x2 = center-width/2,center+width/2
        top = bottom+height
        solid(0,x1,0,h,"left")
        solid(x2,w,0,h,"right")
        solid(x1,x2,0,bottom,"sill")
        solid(x1,x2,top,h,"head")
        tag = "window" if bottom else "door"
        sockets[tag] = {"position":[center,0,bottom],"category":tag,"opening":[width,height]}
        if not bottom:
            sockets["balcony"] = {"position":[center,0,0],"category":"balcony"}
    else:
        solid(0,w,0,h,"wall")
    register(part,label,"bay","levý dolní roh líce",["tth_facades"],["bay"],sockets)


wall_panel("wall_stone_closed","Pískovcové pole bez otvoru","sandstone")
wall_panel("wall_plaster_closed","Vápenná omítka bez otvoru","limewash")
wall_panel("wall_plaster_window","Vápenná omítka s okenním otvorem","limewash",(1.2,.96,.78,1.52))
wall_panel("wall_stone_window","Pískovcové pole s okenním otvorem","sandstone",(1.2,.96,.78,1.52))
wall_panel("wall_plaster_door","Vápenná omítka s dveřním otvorem","warm_limewash",(1.2,1.2,0,2.24))
wall_panel("wall_stone_door","Pískovcové pole s dveřním otvorem","sandstone",(1.2,1.2,0,2.24))


def make_window(ident, label, variant):
    part = Asset(ident)
    if variant == "shutters":
        window(part,0,0,.03,.87,1.07,"indigo_wood")
        part.box(0,.09,0,.957,.19,1.517,"recess")
        for x in (-.68,.68):
            part.beam((x,-.18,.16),(x,-.18,.96),.018,"iron",6)
    else:
        part.box(0,.06,0,.96,.26,1.52,"recess")
        part.box(0,-.106,.12,.76,.045,1.09,"glass")
        for x in (-.485,.485):
            part.box(x,-.035,.035,.15,.25,1.29,"trim")
        part.box(0,-.07,0,1.31,.43,.115,"trim")
        arch(part,0,-.09,1.15,.42,.55,.24)
        for x in (-.26,-.13,0,.13,.26):
            part.beam((x,-.16,.19),(x,-.16,1.29),.021,"iron",6)
        for z in (.36,.94):
            part.beam((-.38,-.16,z),(.38,-.16,z),.02,"iron",6)
        for z in (.40,.86):
            part.beam((-.31,-.17,z),(.31,-.17,z+.14),.012,"copper",6)
    part.box(0,.07,0,.96,.18,1.52,"recess","infill")
    register(part,label,"window","střed dolní hrany otvoru",["tth_facades"],["window"])


make_window("window_arch_shutters","Obloukové okno s okenicemi","shutters")
make_window("window_arch_grille","Obloukové okno s kovovou mříží","grille")


def door(ident,label,shop):
    part = Asset(ident)
    wood = "indigo_wood"
    part.box(0,.09,0,1.2,.18,2.24,"recess","closed_door")
    for x in (-.61,.61):
        part.box(x,-.08,0,.17,.28,1.83,"trim")
        part.box(x,-.115,.08,.23,.31,.24,"ashlar")
    arch(part,0,-.07,1.81,.53,.70,.27)
    for x in (-.268,.268):
        part.box(x,-.065,.044,.51,.092,1.78,wood)
        if shop:
            part.box(x,-.125,.77,.31,.026,.87,"glass")
            part.box(x,-.154,.79,.055,.05,.83,"wood")
        for stud_z in (.27,.55,.72,1.48):
            for stud_x in (-.185,.185):
                center=x+stud_x
                part.beam((center,-.119,stud_z),(center,-.15,stud_z),.022,"iron",8,.014)
        for height in (.21,1.64):
            part.box(x,-.132,height,.48,.046,.09,"iron")
        part.beam((x/3,-.17,.92),(x/3,-.17,1.03),.029,"copper",8)
    peak = 1.81+.50
    for i in range(4):
        x=(i-1.5)*.212
        top = 1.81+math.sqrt(max(0,(peak-1.81)**2-x*x))
        part.box(x,-.049,1.81,.19,.102,top-1.81,"glass" if shop else wood)
    register(part,label,"door","střed prahu",["tth_facades"],["door"],
             {"sign":{"position":[.88,0,2.27],"category":"sign"}})


door("door_arch_glazed","Dvoukřídlé prosklené dveře",True)
door("door_arch_plank","Dvoukřídlé pobíjené dveře",False)


def scroll(part,cx,y,cz,radius,turns=1.05,mat="iron"):
    points = []
    for i in range(19):
        t=i/18
        theta=2*math.pi*turns*t
        r=radius*(1-.83*t)
        points.append((cx+r*math.cos(theta),y,cz+r*math.sin(theta)))
    for a,b in zip(points,points[1:]):
        part.beam(a,b,.015,mat,6)


def balcony(ident,label,stone):
    part = Asset(ident)
    w,d = 2.06,1.06
    part.box(0,-d/2,-.20,w,d,.20,"trim","deck")
    part.box(0,-d/2,-.25,w+.07,d+.06,.087,"ashlar")
    part.surface("deck",0,-d/2,0,w,d)
    for x in (-.64,.64):
        part.beam((x,-.015,-.76),(x,-.78,-.2),.097,"trim",6,.145)
        part.box(x,-.046,-.83,.24,.21,.33,"ashlar")
    y = -d+.05
    part.box(0,y,.72,w,.10,.10,"trim" if stone else "iron","front_rail")
    for x in (-w/2+.065,w/2-.065):
        part.box(x,-d/2,.72,.10,d,.1,"trim" if stone else "iron","side_"+str(x))
        part.box(x,y,0,.146,.146,.81,"ashlar" if stone else "iron")
        for t in (.21,.45,.69):
            part.beam((x,-t,.03),(x,-t,.75),.03,"iron",6)
    for i in range(7):
        x=(i-3)*.255
        if stone:
            for z0,z1,r0,r1 in ((.04,.19,.09,.062),(.19,.35,.062,.105),(.35,.52,.105,.065),(.52,.72,.065,.09)):
                part.beam((x,y,z0),(x,y,z1),r0,"trim",9,r1)
        else:
            part.beam((x,y,.04),(x,y,.72),.022,"iron",6)
            scroll(part,x,y,.37,.11)
    register(part,label,"balcony","střed zadní hrany podlahy",["gotm_estates"],["balcony"],
             {"frame":{"position":[0,0,0],"category":"balcony_frame"}})


balcony("balcony_wrought","Balkon s kovaným zábradlím",False)
balcony("balcony_balusters","Balkon s kamennou balustrádou",True)


def cornice(ident,label,ornamented):
    part=Asset(ident)
    for y,z,depth,h,material in [
        (-.11,-.20,.30,.15,"ashlar"),(-.16,-.082,.37,.09,"trim"),(-.24,0,.53,.09,"trim"),
        (-.25,.069,.57,.07,"ashlar"),
    ]:
        part.box(0,y,z,2.4,depth,h,material)
    part.colliders["projecting_cap"]={"min":[-1.2,-.535,-.20],"max":[1.2,.035,.139]}
    part.surface("cap",0,-.25,.139,2.4,.51)
    part.route("edge","ledge",[[-1.16,-.39,.139],[1.16,-.39,.139]],facing=[0,1,0],clearWidth=.52)
    for i in range(8):
        x=(i-3.5)*.30
        part.box(x,-.21,-.255,.122,.27,.12,"trim")
        if ornamented:
            part.box(x,-.215,-.45,.25,.23,.20,"basalt")
            scroll(part,x,-.345,-.35,.087,1.15,"trim")
            part.box(x,-.31,-.467,.23,.13,.042,"trim")
    register(part,label,"cornice","střed líce na úrovni římsy",["tth_facades"],["cornice"])


cornice("cornice_stepped","Článkovaná pochozí římsa",False)
cornice("cornice_carved","Pochozí římsa s tesanými metopami",True)


def pilaster():
    part=Asset("pilaster_braided")
    part.box(0,-.04,0,.40,.23,2.8,"ashlar")
    for z,h,w,d in ((0,.17,.55,.39),(.17,.18,.44,.33),(2.43,.2,.44,.34),(2.63,.17,.56,.40)):
        part.box(0,-.105,z,w,d,h,"trim")
    for strand in range(3):
        points=[]
        for i in range(49):
            t=i/48
            theta=2*math.pi*3*t+strand*2*math.pi/3
            points.append((.129*math.cos(theta),-.162+.061*math.sin(theta),.33+2.10*t))
        for a,b in zip(points,points[1:]):
            part.beam(a,b,.044,"trim",7)
    for i,z in enumerate((.47,.85,1.23,1.61,1.99,2.34)):
        part.box(((-1)**i)*.16,-.158,z,.17,.15,.094,"ashlar")
    part.route("ornament","wall_climb",[[0,-.40,0],[0,-.40,2.8]],facing=[0,1,0],
               clearWidth=.62, requiresExitSocket=True)
    register(part,"Pletený falešný sloup s chyty","pilaster","střed patky na fasádě",
             ["tth_facades"],["pilaster"])


pilaster()


def ring_wall(part, x, y, z, outer, inner, h, mat, sides=12):
    for i in range(sides):
        a,b = (math.tau*j/sides for j in (i,i+1))
        polygon = [(x+r*math.cos(t),y+r*math.sin(t),z)
                   for t,r in ((a,inner),(a,outer),(b,outer),(b,inner))]
        part.prism(polygon,[(x2,y2,z2+h) for x2,y2,z2 in polygon],mat)


def street_lights():
    wall=Asset("lamp_gas_wall")
    lamp(wall,0,0,0)
    wall.box(0,-.035,-.09,.16,.12,.37,"iron")
    for x in (-.052,.052):
        wall.beam((x,0,.19),(x,-.12,.19),.021,"copper",6)
    register(wall,"Nástěnná plynová lucerna","wall_prop","bod montáže na líci",
             ["gotm_estates","tth_streets"],["lighting"])
    post=Asset("lamp_gas_street")
    for z0,z1,r0,r1,mat in [
        (0,.10,.27,.25,"ashlar"),(.10,.29,.25,.16,"basalt"),(.29,.50,.16,.075,"iron"),
        (.50,2.50,.075,.051,"iron"),(2.40,2.53,.105,.082,"copper"),
    ]:
        post.beam((0,0,z0),(0,0,z1),r0,mat,12,r1)
    post.beam((0,0,2.48),(0,0,2.93),.149,"gas",8)
    post.beam((0,0,2.93),(0,0,3.10),.185,"copper",8,.030)
    post.beam((0,0,2.46),(0,0,2.57),.158,"copper",8)
    for i in range(8):
        theta=i*math.tau/8
        x,y=.147*math.cos(theta),.147*math.sin(theta)
        post.beam((x,y,2.53),(x*.95,y*.95,2.96),.018,"iron",6)
    post.colliders["post"]={"min":[-.17,-.17,0],"max":[.17,.17,3.1]}
    register(post,"Modrá plynová lampa na sloupku","street_prop","střed patky u země",
             ["gotm_estates","tth_streets"])


street_lights()
fountain=Asset("fountain_octagonal")
fountain.beam((0,0,0),(0,0,.12),1.27,"ashlar",8)
ring_wall(fountain,0,0,.11,1.14,.91,.39,"basalt",8)
ring_wall(fountain,0,0,.43,1.155,.91,.078,"ceramic_blue",8)
ring_wall(fountain,0,0,.49,1.21,.86,.10,"ceramic_ivory",8)
fountain.beam((0,0,.22),(0,0,.34),.915,"water",8)
fountain.beam((0,0,.12),(0,0,.96),.19,"ashlar",8,.15)
fountain.beam((0,0,.88),(0,0,1.02),.17,"trim",10,.47)
ring_wall(fountain,0,0,1.012,.47,.39,.09,"trim",10)
fountain.beam((0,0,.98),(0,0,1.085),.394,"water",10)
for axis in range(4):
    a=axis*math.pi/2
    pts=[(math.cos(a)*r,math.sin(a)*r,z) for r,z in [(.31,1.085),(.47,.99),(.57,.76),(.61,.51),(.61,.34)]]
    for p,q in zip(pts,pts[1:]):
        fountain.beam(p,q,.017,"water",6)
fountain.colliders["basin"]={"min":[-1.17,-1.17,0],"max":[1.17,1.17,.59]}
register(fountain,"Osmiboká kamenná kašna","street_prop","střed podstavce u země",["tth_facades"])


def barrel():
    part=Asset("barrel_hooped")
    tiers=[(.03,.257),(.22,.313),(.48,.335),(.74,.313),(.94,.259)]
    for (z0,r0),(z1,r1) in zip(tiers,tiers[1:]):
        for i in range(16):
            a,b=(j*math.tau/16 for j in (i+.018,i+.982))
            low=[(.22*math.cos(a),.22*math.sin(a),z0),(r0*math.cos(a),r0*math.sin(a),z0),
                 (r0*math.cos(b),r0*math.sin(b),z0),(.22*math.cos(b),.22*math.sin(b),z0)]
            top=[(.22*math.cos(a),.22*math.sin(a),z1),(r1*math.cos(a),r1*math.sin(a),z1),
                 (r1*math.cos(b),r1*math.sin(b),z1),(.22*math.cos(b),.22*math.sin(b),z1)]
            part.prism(low,top,"wood")
    part.beam((0,0,.9),(0,0,.92),.247,"wood",16)
    for z,r in ((.14,.299),(.38,.334),(.61,.332),(.83,.30)):
        ring_wall(part,0,0,z,r,.23,.041,"iron",16)
        part.box(.044,-r+.008,z+.01,.034,.023,.023,"copper")
    for x in (-.11,0,.11):
        part.box(x,0,.92,.013,.43 if x else .48,.006,"recess")
    part.colliders["barrel"]={"min":[-.31,-.31,0],"max":[.31,.31,.94]}
    register(part,"Sud s dřevěnými dužinami a obručemi","street_prop","střed dna u země")


barrel()
crate=Asset("crate_braced")
for z in (0,.093,.186,.279,.372):
    crate.box(0,0,z,.82,.59,.083,"wood")
for x in (-.34,.34):
    for y in (-.28,.28):
        crate.box(x,y,0,.088,.085,.513,"wood")
        for z in (.105,.434):
            crate.beam((x,y-.035,z),(x,y+.035,z),.018,"iron",7)
for i in range(5):
    crate.box((i-2)*.164,0,.49,.153,.60,.075,"wood")
for y in (-.323,.323):
    crate.beam((-.33,y,.077),(.33,y,.469),.047,"wood",4)
crate.colliders["crate"]={"min":[-.41,-.32,0],"max":[.41,.32,.566]}
register(crate,"Bedna s přiznanými prkny a vzpěrami","street_prop","střed dna u země")


sign=Asset("sign_trade_hanging")
sign.beam((0,0,0),(0,-.69,0),.046,"iron",8)
sign.beam((0,0,-.24),(0,-.54,0),.033,"iron",8)
for y in (-.27,-.63):
    sign.beam((0,y,0),(0,y,-.28),.018,"iron",6)
sign.box(0,-.45,-.66,.08,.51,.38,"bluewood")
for x in (-.047,.047):
    for y in (-.58,-.32):
        sign.beam((x,y,-.62),(x,y+.135,-.35),.017,"copper",6)
    sign.beam((x,-.60,-.608),(x,-.31,-.608),.027,"trim",6)
register(sign,"Kovaný závěs s obchodním štítem","wall_prop","patka závěsu na líci",compatible=["sign"])


stall=Asset("stall_market_canopy")
for x in (-1.05,1.05):
    for y in (-.59,.61):
        top=2.00 if y<0 else 2.43
        stall.beam((x,y,0),(x,y,top),.071,"wood",7)
        stall.beam((x,y,.04),(x,y,.19),.091,"iron",7)
        stall.beam((x,y,.84),(x*.76,y,1.03),.045,"wood",6)
for i in range(8):
    x=-1.24+i*.31
    mat="textile" if i%2 else "pale_linen"
    tarp = [(x,-.76,1.94),(x+.305,-.76,1.94),(x+.305,.73,2.43),(x,.73,2.43)]
    stall.prism(tarp,[(a,b,z+.019) for a,b,z in tarp],mat)
    stall.box(x+.15,-.76,1.80,.305,.04,.16,mat)
for i in range(7):
    stall.box((i-3)*.295,-.26,.91,.287,.71,.084,"wood")
    stall.box((i-3)*.29,-.58,.44,.28,.082,.47,"bluewood")
stall.box(0,-.28,.43,2.08,.67,.54,"wood","counter")
register(stall,"Tržní stánek s pruhovanou plachtou","street_prop","střed podlahy")


def paving():
    part=Asset("paving_cobbles_240")
    rng=random.Random(67)
    mortar=.022
    part.box(1.2,1.2,-.12,2.4,2.4,.09,"basalt","floor")
    for row in range(8):
        edges=([0,.24,.72,1.2,1.68,2.16,2.4] if row%2 else [0,.48,.96,1.44,1.92,2.4])
        for lo,hi in zip(edges,edges[1:]):
            x=(lo+hi)/2
            y=(row+.5)*.30
            w=(hi-lo-mortar)/2
            d=(.30-mortar)/2
            z=rng.uniform(-.027,-.004)
            low=[(x-w,y-d,-.042),(x+w,y-d,-.042),(x+w,y+d,-.042),(x-w,y+d,-.042)]
            upper=[(x+(a-x)*.91,y+(b-y)*.91,z) for a,b,_ in low]
            part.prism(low,upper,rng.choice(("ashlar","slab","slab","basalt")))
    part.surface("paving",1.2,1.2,0,2.4,2.4)
    register(part,"Kamenná dlažba 2,4 × 2,4 m","ground","jihozápadní roh horní plochy",
             ["gotm_estates","tth_streets"])


paving()

def balcony_frame():
    part=Asset("balcony_painted_arch")
    for x in (-.90,.90):
        part.box(x,-.20,0,.26,.26,.15,"wood")
        part.beam((x,-.20,.12),(x,-.20,1.72),.102,"bluewood",8,.091)
        for z in (.27,.58,.89,1.2,1.51):
            part.beam((x,-.20,z),(x,-.20,z+.055),.115,"wood",8)
        part.box(x,-.20,1.68,.275,.25,.13,"wood")
    for i in range(12):
        a,b = (math.pi*j/12 for j in (i,i+1))
        profile=[(.82*math.cos(a),1.78+.61*math.sin(a)),(.82*math.cos(b),1.78+.61*math.sin(b)),
                 (.99*math.cos(b),1.78+.76*math.sin(b)),(.99*math.cos(a),1.78+.76*math.sin(a))]
        part.prism([(x,-.275,z) for x,z in profile],[(x,-.115,z) for x,z in profile],
                   "wood" if i%3==0 else "bluewood")
    register(part,"Malovaný dřevěný oblouk k balkonu","balcony_frame","střed podlahy na líci",
             ["gotm_estates"],["balcony_frame"])


def clothesline():
    part=Asset("roof_clothesline")
    for x in (-1.24,1.24):
        part.box(x,0,0,.26,.23,.12,"ashlar")
        part.beam((x,0,.08),(x,0,1.68),.054,"wood",7)
        part.beam((x,0,1.65),(x,0,1.73),.077,"copper",8,.035)
    def line_z(x):
        return 1.62-.16*(1-(x/1.24)**2)
    xs=[-1.24+i*2.48/16 for i in range(17)]
    for a,b in zip(xs,xs[1:]):
        part.beam((a,0,line_z(a)),(b,0,line_z(b)),.016,"hemp",6)
    for x,w,length,mat in ((-.95,.41,.62,"pale_linen"),(-.32,.49,.79,"textile"),(.42,.52,.56,"pale_linen")):
        for i in range(6):
            a,b=(x+j*w/6 for j in (i,i+1))
            ya,yb=.065*math.sin(i*1.1),.065*math.sin((i+1)*1.1)
            part.mesh([(a,0,line_z(a)),(a,ya+.12,line_z(a)-length),
                       (b,yb+.12,line_z(b)-length),(b,0,line_z(b))],[(0,1,2,3)],mat)
        for j in (.09,.89):
            px=x+w*j
            part.box(px,0,line_z(px)-.033,.035,.038,.08,"wood")
    register(part,"Střešní šňůra s prádlem","roof_prop","střed podstavců v úrovni střechy",
             ["gotm_estates"])


balcony_frame()
clothesline()

def alley_arch():
    part=Asset("alley_arch_180")
    width,depth,spring = 1.86,1.17,2.06
    for side in (-1,1):
        x=side*.815
        part.box(x,0,0,.24,depth,2.84,"ashlar","pier_"+str(side))
        part.box(x,0,0,.27,depth+.07,.23,"basalt")
        part.box(x,0,1.99,.28,depth+.08,.12,"trim")
    for j in range(13):
        a,b = (math.pi*k/13 for k in (j,j+1))
        profile=[(.70*math.cos(a),spring+.55*math.sin(a)),(.70*math.cos(b),spring+.55*math.sin(b)),
                 (.81*math.cos(b),spring+.67*math.sin(b)),(.81*math.cos(a),spring+.67*math.sin(a))]
        part.prism([(x,-depth/2,z) for x,z in profile],[(x,depth/2,z) for x,z in profile],
                   "ashlar" if j%2==0 else "trim")
        fill=[profile[3],profile[2],(profile[2][0],2.96),(profile[3][0],2.96)]
        part.prism([(x,-depth/2,z) for x,z in fill],[(x,depth/2,z) for x,z in fill],"ashlar")
    part.box(0,0,2.83,width+.06,depth+.16,.17,"trim","lintel")
    part.route("passage","walk",[[0,-.8,0],[0,0,0],[0,.8,0]],clearWidth=1.38,clearHeight=2.06)
    register(part,"Průchozí kamenný oblouk do uličky","passage","střed průchodu u země",["gotm_estates"])


def alley_steps():
    part=Asset("alley_steps_155")
    for i in range(4):
        center=.20+.40*i
        height=.12*(i+1)
        part.box(0,center,0,1.55,.40,height-.045,"ashlar","step_"+str(i))
        part.box(0,center-.022,height-.054,1.58,.44,.054,"trim")
    part.colliders["walk_ramp_hint"]={"min":[-.775,0,0],"max":[.775,1.6,.48],"kind":"stairEnvelope"}
    part.route("stair","stairs",[[0,0,0],[0,.4,.12],[0,.8,.24],[0,1.2,.36],[0,1.6,.48]],
               clearWidth=1.55)
    register(part,"Čtyři kamenné stupně do dvora","ground","střed nástupní hrany",
             ["gotm_estates"])


def roof_gable():
    part=Asset("roof_curved_gable")
    w,d=2.4,2.4
    part.box(0,0,0,w,d,.18,"ashlar")
    for i in range(12):
        a,b=(j/12 for j in (i,i+1))
        x0,x1=w*(a-.5),w*(b-.5)
        z0,z1=(.16+.91*math.sin(math.pi*t)**.69 for t in (a,b))
        part.prism([(x0,-d/2,.12),(x1,-d/2,.12),(x1,-d/2,z1),(x0,-d/2,z0)],
                   [(x0,d/2,.12),(x1,d/2,.12),(x1,d/2,z1),(x0,d/2,z0)],"brick")
        for j in range(6):
            y=(j-3)*d/6
            low=[(x0,y,z0),(x1,y,z1),(x1,y+.407,z1),(x0,y+.407,z0)]
            part.prism(low,[(x,y,z+.065) for x,y,z in low],"tile" if (i+j)%3 else "brick")
        part.beam((x0,-d/2-.022,z0),(x1,-d/2-.022,z1),.044,"trim",6)
    window(part,0,-1.23,.25,.32,.38,"wood",False)
    register(part,"Nízká přístavba s obloukovým štítem","roof_prop","střed základny na střeše",
             ["gotm_estates"])


alley_arch()
alley_steps()
roof_gable()

def ceramic_band():
    part=Asset("tile_band_glazed")
    part.box(0,-.021,-.11,2.4,.046,.22,"trim")
    for i in range(12):
        x=(i-5.5)*.20
        part.box(x,-.049,-.084,.19,.019,.168,"ceramic_ivory")
        for size,y,material in ((.075,-.061,"ceramic_blue"),(.032,-.066,"ceramic_amber")):
            poly=[(x-size,-.0),(x,-size),(x+size,0),(x,size)]
            part.prism([(a,y,b) for a,b in poly],[(a,y+.012,b) for a,b in poly],material)
    for z in (-.119,.092):
        part.box(0,-.045,z,2.4,.071,.025,"ceramic_blue")
    register(part,"Glazovaný keramický pás s geometrickým vzorem","ornament","střed pásu na líci",
             compatible=["ceramic_band"])


def courtyard_planter():
    part=Asset("planter_courtyard_palm")
    part.beam((0,0,0),(0,0,.14),.36,"tile",12,.36)
    part.beam((0,0,.13),(0,0,.44),.35,"tile",12,.44)
    ring_wall(part,0,0,.37,.46,.40,.10,"ceramic_blue",12)
    part.beam((0,0,.37),(0,0,.432),.40,"earth",12)
    trunk=[(0,0,.43),(.025,0,.83),(.046,-.036,1.29),(.014,-.02,1.92)]
    for i,(a,b) in enumerate(zip(trunk,trunk[1:])):
        part.beam(a,b,.083-i*.013,"wood",8,.068-i*.010)
    for i in range(9):
        angle=i*math.tau/9
        c,s=math.cos(angle),math.sin(angle)
        extent=.65+.11*(i%3)
        heights=[1.86,2.13+(i%2)*.10,2.12,1.86+(i%2)*.12]
        points=[(c*extent*t,s*extent*t,h) for t,h in zip((0,.30,.68,1),heights)]
        for j,(a,b) in enumerate(zip(points,points[1:])):
            aw,bw=(.016,.134,.119,.006)[j:j+2]
            part.mesh([(a[0]-s*aw,a[1]+c*aw,a[2]),(b[0]-s*bw,b[1]+c*bw,b[2]),
                       (b[0]+s*bw,b[1]-c*bw,b[2]),(a[0]+s*aw,a[1]-c*aw,a[2])],
                      [(0,1,2,3)],"foliage")
    register(part,"Dvorní palma v hliněném květináči","street_prop","střed základny")


ceramic_band()
courtyard_planter()

templates = bpy.data.collections.new("Katalog | přetáhni z Asset Browseru")
scene.collection.children.link(templates)
templates.hide_render = True
templates.hide_viewport = True
for ident,obj in objects.items():
    scene.collection.objects.unlink(obj)
    templates.objects.link(obj)
    obj.asset_mark()
    obj.asset_data.description = catalog[ident]["name"]
    obj.asset_data.tags.new(catalog[ident]["category"])

example = bpy.data.collections.new("Ukázka | samostatně editovatelné objekty")
scene.collection.children.link(example)
placements = {}


def place(asset_id, ident, xyz, quarter_turn=0, anchor=None):
    original=objects[asset_id]
    obj=original.copy()
    obj.data=original.data
    example.objects.link(obj)
    obj.name=ident
    obj.location=xyz
    obj.rotation_euler.z=quarter_turn*math.pi/2
    placements[ident]={"asset":asset_id,"position":list(xyz),"quarterTurnsZ":quarter_turn}
    if anchor:
        placements[ident]["anchor"]={"parent":anchor[0],"socket":anchor[1]}


def attach(asset_id, ident, parent, socket_name):
    parent_data=placements[parent]
    socket=catalog[parent_data["asset"]]["sockets"][socket_name]
    assert socket["category"] in catalog[asset_id]["compatibleSockets"]
    ax,ay,az=parent_data["position"]
    x,y,z=socket["position"]
    angle=parent_data["quarterTurnsZ"]*math.pi/2
    offset=(x*math.cos(angle)-y*math.sin(angle),x*math.sin(angle)+y*math.cos(angle))
    place(asset_id,ident,(ax+offset[0],ay+offset[1],az+z),parent_data["quarterTurnsZ"],(parent,socket_name))


def frontage(name,x0,y0,bays,floors,stone,balcony_bay):
    finish="stone" if stone else "plaster"
    for floor in range(floors):
        z=2.8*floor
        for bay in range(bays):
            x=x0+2.4*bay
            key=f"{name}_{floor}_{bay}"
            door_here = (floor==0 and bay==1) or (floor==1 and bay==balcony_bay)
            panel = f"wall_{finish}_{'door' if door_here else 'window'}"
            place(panel,key,(x,y0,z))
            if door_here:
                attach("door_arch_glazed" if floor else "door_arch_plank",key+"_door",key,"door")
                if floor:
                    attach("balcony_balusters" if stone else "balcony_wrought",key+"_balcony",key,"balcony")
                    if not stone:
                        attach("balcony_painted_arch",key+"_frame",key+"_balcony","frame")
            else:
                window_id="window_arch_shutters" if (bay+floor)%3 else "window_arch_grille"
                attach(window_id,key+"_window",key,"window")
            if (floor==0 or floor==2) and not door_here:
                attach("tile_band_glazed",key+"_tiles",key,"ceramic_band")
            if floor==floors-1 or (floor==1 and stone):
                attach("cornice_carved" if stone else "cornice_stepped",key+"_cornice",key,"cornice")
            if bay==0 or (bay==bays-1 and stone):
                attach("pilaster_braided",key+"_pilaster",key,"pilaster")
        for side in range(2):
            key=f"{name}_return_{floor}_{side}"
            place(f"wall_{finish}_{'window' if side==0 else 'closed'}",key,
                  (x0+bays*2.4,y0+2.4*side,z),1)
            if side==0:
                attach("window_arch_grille",key+"_window",key,"window")
            if floor==floors-1:
                attach("cornice_stepped",key+"_cornice",key,"cornice")
    for bay in range(bays):
        for side in range(2):
            place("paving_cobbles_240",f"{name}_roof_{bay}_{side}",
                  (x0+2.4*bay,y0+2.4*side-.012,floors*2.8))


frontage("townhouse",-8.4,0,3,4,False,1)
frontage("stone_house",.6,.45,3,5,True,0)
for floor in range(5):
    for bay in range(2):
        key=f"alley_east_{floor}_{bay}"
        panel="wall_stone_closed" if floor<2 else "wall_stone_window"
        place(panel,key,(.6,5.25-bay*2.4,floor*2.8),-1)
        if floor>=2:
            attach("window_arch_grille",key+"_grille",key,"window")
    for bay in range(3):
        key=f"stone_house_back_{floor}_{bay}"
        panel="wall_stone_window" if floor else "wall_stone_closed"
        place(panel,key,(7.8-bay*2.4,5.25,floor*2.8),2)
        if floor:
            attach("window_arch_shutters",key+"_window",key,"window")
for floor in range(3):
    place("wall_stone_closed",f"dogleg_return_{floor}",(-1.2,4.8,floor*2.8),1)
    key=f"dogleg_end_{floor}"
    place("wall_stone_closed",key,(-1.2,6.91,floor*2.8))
    for bay in range(2):
        name=f"yard_back_{floor}_{bay}"
        place("wall_plaster_window",name,(2.7+bay*2.4,10.05,.48+floor*2.8))
        attach("window_arch_shutters",name+"_window",name,"window")
        if floor==0:
            attach("tile_band_glazed",name+"_ceramics",name,"ceramic_band")
        name=f"yard_east_{floor}_{bay}"
        place("wall_plaster_window",name,(7.5,10.05-bay*2.4,.48+floor*2.8),-1)
        attach("window_arch_grille",name+"_window",name,"window")
        if floor==0:
            attach("tile_band_glazed",name+"_ceramics",name,"ceramic_band")
    place("wall_plaster_closed",f"yard_west_{floor}",(2.7,7.23,.48+floor*2.8),1)
place("alley_arch_180","alley_entrance",(-.3,1.5,0))
place("alley_steps_155","yard_steps",(1.10,6.05,0),-1)
place("roof_curved_gable","gable_addition",(5.84,3.98,14))
for i in range(2):
    for j in range(2):
        place("paving_cobbles_240",f"courtyard_{i}_{j}",(2.70+i*2.4,5.25+j*2.4,.48))
place("barrel_hooped","yard_barrel",(6.3,6.2,.48))
place("crate_braced","yard_crate",(5.9,6.4,.48),1)
place("lamp_gas_wall","yard_light",(3.43,10.05,2.64))
place("lamp_gas_wall","lantern_mount",(-4.41,0,2.52))
place("lamp_gas_wall","stone_lantern_mount",(4.57,.45,2.54))
attach("sign_trade_hanging","shop_sign","stone_house_0_1_door","sign")
place("roof_clothesline","rooftop_laundry",(-4.18,1.27,11.2))
place("fountain_octagonal","fountain",(3.30,-3.56,0))
place("fountain_octagonal","yard_fountain",(5.98,8.48,.48))
place("planter_courtyard_palm","yard_palm",(3.42,8.8,.48))
place("planter_courtyard_palm","market_palm",(-6.48,-1.34,0))
place("stall_market_canopy","market",(-3.68,-2.36,0))
place("barrel_hooped","barrel_by_door",(1.27,-.63,0))
place("barrel_hooped","barrel_by_stall",(-4.98,-1.69,0))
place("crate_braced","crate_by_stall",(-2.39,-2.76,0),1)
place("crate_braced","crate_by_door",(5.67,-.64,0),3)
place("lamp_gas_street","streetlight_left",(-6.10,-3.11,0))
place("lamp_gas_street","streetlight_right",(5.8,-2.36,0))
for i in range(-4,4):
    for j in range(-3,3):
        place("paving_cobbles_240",f"paving_{i}_{j}",(i*2.4,j*2.4,0))

manifest={
    "schema":1,"status":"NÁVRH","unit":"prototype_metre","up":"+Z","outside":"-Y",
    "gltfPositionFromAuthoring":["x","z","-y"],"grid":{"bayWidth":2.4,"floorHeight":2.8,"streetTile":2.4},
    "sources":sources,"assets":catalog,
    "examples":{"facade_and_street":{"placements":placements,
        "publicRoute":{"clearWidth":1.25,"clearHeight":1.9,
                       "points":[[-.3,-4.8,0],[-.3,1.5,0],[-.3,6.05,0],
                                 [1.1,6.05,0],[2.7,6.05,.48],[4.15,7.35,.48]]}}},

}
(OUT/"builder-catalog.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

world=bpy.data.worlds.new("Sky")
scene.world=world
world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.24,.33,.51,1)
world.node_tree.nodes["Background"].inputs[1].default_value=.48
sun_data=bpy.data.lights.new("Morning","SUN")
sun_data.energy=2.45
sun_data.angle=.18
sun_data.color=(1,.91,.78)
sun=bpy.data.objects.new("Morning",sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler=Vector((.56,1,-1.4)).to_track_quat("-Z","Y").to_euler()
for x,y,z in ((-4.41,-.51,2.25),(4.57,-.08,2.25),(-6.10,-3.11,2.72),(5.8,-2.36,2.72),(3.43,9.54,2.39)):
    data=bpy.data.lights.new("Gas glow","POINT")
    data.color=(.19,.47,1)
    data.energy=29
    data.shadow_soft_size=.26
    obj=bpy.data.objects.new("Gas glow",data)
    scene.collection.objects.link(obj)
    obj.location=(x,y,z)
yard_fill=bpy.data.lights.new("Courtyard sky","AREA")
yard_fill.energy=360
yard_fill.color=(.65,.78,1)
yard_fill.size=4.5
yard_light=bpy.data.objects.new("Courtyard sky",yard_fill)
scene.collection.objects.link(yard_light)
yard_light.location=(5.2,8.0,8.2)
camera=bpy.data.objects.new("Architecture view",bpy.data.cameras.new("Architecture view"))
scene.collection.objects.link(camera)
scene.camera=camera
camera.data.type="ORTHO"
camera.data.ortho_scale=23
camera.location=(17,-27,20)
camera.rotation_euler=(Vector((0,-.8,6.7))-camera.location).to_track_quat("-Z","Y").to_euler()
scene.render.engine="CYCLES"
scene.cycles.samples=34
scene.cycles.use_denoising=False
scene.render.resolution_x=1460
scene.render.resolution_y=1180
scene.render.image_settings.file_format="JPEG"
scene.render.image_settings.quality=91
scene.render.filepath=str(OUT/"facade-and-street.jpg")
# Leave the linked section visible and ready to select in a normal Blender viewport.
for obj in bpy.context.selected_objects:
    obj.select_set(False)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.region_3d.view_perspective="CAMERA"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"darujhistan-builder-kit.blend"),compress=True)
if "--render" in sys.argv:
    bpy.ops.render.render(write_still=True)
    camera.data.type="PERSP"
    camera.data.lens=17
    camera.location=(-.18,-.34,1.65)
    camera.rotation_euler=(Vector((-.38,3.7,1.76))-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.render.resolution_x=1220
    scene.render.resolution_y=1060
    scene.render.filepath=str(OUT/"alley-passage.jpg")
    bpy.ops.render.render(write_still=True)
    camera.data.lens=20
    camera.location=(1.68,6.12,2.10)
    camera.rotation_euler=(Vector((5.5,8.48,2.05))-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.render.filepath=str(OUT/"courtyard-steps.jpg")
    bpy.ops.render.render(write_still=True)
