"""Build three book-informed landmark prototypes. Blender 4.0+, -- --render.
Geometry and dimensions are adaptations, never a canonical reconstruction.
"""
import sys, json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'vegetation/variants'))
from meshkit import *
ROOT=HERE
ROOT.mkdir(exist_ok=True)
PLASTER=material('warm weathered lime',(.63,.54,.39))
PALE=material('worn pale limestone',(.68,.65,.53))
PINK=material('rose marble',(.57,.34,.31))
BRONZE=material('aged green bronze',(.17,.33,.28))
DARK=material('recess shadow',(.075,.067,.053))
BLUE=material('blue glass',(.055,.24,.31))
IRON=material('blackened iron',(.10,.12,.12))
ALGAE=material('still algae water',(.12,.19,.085))

def box(a,x,y,z,w,d,h,mat):
    # z is the base. Closed solids, outward normals.
    vs=[(x+u*w/2,y+v*d/2,z+t*h) for t in (0,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    a.add(vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)

def prism(a,polygon,z,h,mat):
    n=len(polygon)
    a.add([(x,y,zz) for zz in (z,z+h) for x,y in polygon],
          [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],mat)

def arch(a,x,y,z,width,spring,thickness,depth,mat):
    r=width/2;n=12 if not a.lod else 8
    for sign in (-1,1): box(a,x+sign*(r+thickness/2),y,z,thickness,depth,spring,mat)
    for i in range(n):
        lo,hi=i*math.pi/n,(i+1)*math.pi/n
        poly=[(x+rr*math.cos(t),z+spring+rr*math.sin(t)) for rr,t in [(r,lo),(r+thickness,lo),(r+thickness,hi),(r,hi)]]
        a.add([(xx,yy,zz) for yy in (y-depth/2,y+depth/2) for xx,zz in poly],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)

def entrance_wall(a,x,y,z,w,h,opening=2.2,spring=2.3,depth=.48,mat=STONE[1]):
    r=opening/2;th=min(.34,(w-opening)/4);side=(w-opening-2*th)/2
    for s in (-1,1):box(a,x+s*(w/2-side/2),y,z,side,depth,h,mat)
    arch(a,x,y,z,opening,spring,th,depth,PALE)
    # Fill the spandrel above the curved opening, no wall across its aperture.
    n=12 if not a.lod else 8
    for i in range(n):
        t0,t1=i*math.pi/n,(i+1)*math.pi/n
        x0,x1=(r+th)*math.cos(t0),(r+th)*math.cos(t1)
        z0,z1=spring+(r+th)*math.sin(t0),spring+(r+th)*math.sin(t1)
        a.add([(x+xx,yy,z+zz) for yy in (y-depth/2,y+depth/2) for xx,zz in [(x0,z0),(x1,z1),(x1,h),(x0,h)]],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)

def wall(a,x,y,z,w,h,depth=.48,mat=STONE[1],detail=True):
    box(a,x,y,z,w,depth,h,mat)
    if detail and not a.lod:
        for row in range(int(h/.68)):
            for col in range(max(1,int(w/1.2))):
                xx=x-w/2+.63+col*1.2+(.36 if row%2 else 0)
                if xx+.47>x+w/2:continue
                if a.rng.random()<.30:continue
                block(a,(xx,y-depth/2-.022,z+.31+row*.68),(.93,.065,.48),a.rng.choice(STONE))
    box(a,x,y,z+h,w+.12,depth+.13,.16,PALE)

def sidewall(a,x,y,z,d,h,mat=STONE[1]):
    b=Mesh('side',12,a.lod);wall(b,0,0,z,d,h,mat=mat)
    transform(b,lambda p:Vector((x-p.y,y+p.x,p.z)));join_mesh(a,b)

def window(a,x,y,z,w=.85,h=1.15):
    box(a,x,y,z,w,.09,h,DARK)
    for s in (-1,1):box(a,x+s*(w/2+.08),y-.04,z-.07,.14,.18,h+.2,PALE)
    box(a,x,y-.06,z-.10,w+.35,.36,.15,PALE)
    box(a,x,y-.07,z+h,w+.30,.23,.14,PALE)
    for xx in (-.23,0,.23):box(a,x+xx*w,y-.075,z,.055,.07,h,WOOD[0])

def parapet(a,x,y,z,w,d,mat=STONE[1],front=True):
    for s in (-1,1):box(a,x+s*(w/2-.15),y,z,.30,d,.65,mat)
    box(a,x,y+d/2-.15,z,w-.6,.30,.65,mat)
    if front:box(a,x,y-d/2+.15,z,w-.6,.30,.65,mat)

def stairs(a,x,y,z,w,run,rise,count=14):
    for i in range(count): box(a,x,y+(i+.5)*run/count,z,w,run/count,(i+1)*rise/count,STONE[2])

def rail(a,x,y,z,w):
    for i in range(max(2,int(w/.8))+1):
        xx=x-w/2+i*w/max(2,int(w/.8));box(a,xx,y,z,.09,.09,.92,WOOD[0])
    box(a,x,y,z+.86,w,.12,.12,WOOD[1])

def paving(a,x,y,w,d):
    box(a,x,y,-.28,w,d,.28,STONE[1])
    if not a.lod:
        for i in range(int(w/1.1)):
            for j in range(int(d/1.1)):
                if a.rng.random()<.20:continue
                box(a,x-w/2+.6+i*1.1,y-d/2+.6+j*1.1,0,.99,.97,.05,a.rng.choice(STONE[1:]))

def ivy_patch(a,x,y,z,height=3):
    for j in range(3):
        for i in range(4 if not a.lod else 3):
            a.crown((x+j*.34+math.sin(i)*.15,y-.13,z+i*height/4),(.38,.17,.48),GREEN[:5],.26)

def krul(name,seed,kind,lod):
    a=Mesh(name,seed,lod)
    paving(a,0,0,18,17)
    # Three low wings around a genuinely open inner courtyard.
    for s in (-1,1):
        x=s*6.8;sidewall(a,x+s*1.65,0,0,15,4.35)
        sidewall(a,x-s*1.65,1,0,13,4.35)
        wall(a,x,-7.3,0,3.8,4.35)
        box(a,x,0,4.35,3.8,15.2,.30,STONE[2]);parapet(a,x,0,4.65,3.8,15.2)
    wall(a,0,7.3,0,10,4.35)
    box(a,0,6,4.35,10,3.1,.3,STONE[2]);parapet(a,0,6,4.65,10,3.1)
    entrance_wall(a,0,-7.3,0,10,3.85,3.2,1.9)
    box(a,0,-7.3,3.85,10,.63,.24,PALE)
    # Belfry: square shaft, four rose-marble posts, bronze peaked roof.
    tx,ty=0,2.25;w=4.25;base=1.25;deck=10.4
    box(a,tx,ty,0,w+.8,w+.8,base,STONE[1])
    stairs(a,tx,ty-4.1,0,2.2,1.6,base,7)
    entrance_wall(a,tx,ty-w/2,base,w,deck-base,1.65,1.9,.38,STONE[0])
    sidewall(a,tx-w/2,ty,base,w,deck-base,STONE[0]);sidewall(a,tx+w/2,ty,base,w,deck-base,STONE[0])
    wall(a,tx,ty+w/2,base,w,deck-base,.38,STONE[0])
    # Continuous spiral steps remain real geometry inside the shaft.
    n=54
    for i in range(n):
        t0=-math.pi/2+i*math.tau*2.35/n;t1=t0+math.tau*2.35/n+.012
        poly=[(tx+r*math.cos(t),ty+r*math.sin(t)) for r,t in [(.22,t0),(1.72,t0),(1.72,t1),(.22,t1)]]
        prism(a,poly,base+i*(deck-base)/n,.16,STONE[2])
    recolor_tube(a,[(tx,ty,base),(tx,ty,deck)],[.18]*2,STONE[0],10)
    # Annular landing leaves the staircase opening uncovered.
    for x,y,ww,dd in [(0,ty+1.6,5.15,1.5),(0,ty-2,5.15,.7),(-2.2,ty-.2,.75,3),(2.2,ty-.2,.75,3)]:box(a,x,y,deck,ww,dd,.3,PALE)
    for sx in (-1,1):
        for sy in (-1,1):
            xx,yy=tx+sx*2.12,ty+sy*2.12
            box(a,xx,yy,deck+.3,.72,.72,.24,PINK)
            recolor_tube(a,[(xx,yy,deck+.54),(xx,yy,13.3)],[.24,.21],PINK,10)
            box(a,xx,yy,13.3,.75,.75,.32,PINK)
    box(a,tx,ty,13.62,5.4,5.4,.22,BRONZE)
    top=16.5
    a.add([(-2.8,ty-2.8,13.84),(2.8,ty-2.8,13.84),(2.8,ty+2.8,13.84),(-2.8,ty+2.8,13.84),(0,ty,top)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],BRONZE)
    if not lod:
        for j in range(1,8):
            t=j/9;r=2.8*(1-t);z=13.84+(top-13.84)*t
            for p,q in [((-r,ty-r,z),(r,ty-r,z)),((r,ty-r,z),(r,ty+r,z)),((r,ty+r,z),(-r,ty+r,z)),((-r,ty+r,z),(-r,ty-r,z))]:recolor_tube(a,[p,q],[.025]*2,BRONZE,4)
    for x,y in [(-7,-7.56),(5.5,-7.56),(-1,7.03)]:ivy_patch(a,x,y,.25,2.6)
    for j in range(7):
        t=j*2.399;a.crown((math.cos(t)*3.7,math.sin(t)*3.7-1,.12),(.42,.42,.18),GREEN[:5])
    return a

def phoenix(name,seed,kind,lod):
    a=Mesh(name,seed,lod);paving(a,0,0,14,13)
    # Main tavern hall, accessible front arch, rear service wing, gallery above.
    entrance_wall(a,-1,-5.7,0,10,6.65,2.1,2.1,.5,STONE[1])
    sidewall(a,-6,-.4,0,10.6,6.65,PLASTER)
    sidewall(a,4,-.4,0,10.6,6.65,PLASTER)
    wall(a,-1,4.9,0,10,6.65,.5,PLASTER)
    for x in (-4.2,2.15):window(a,x,-5.99,1,.95,1.25)
    for x in (-4.35,-1,2.35):window(a,x,-5.99,4.5,1.02,1.28)
    # Gallery and room floor, large central opening over the tavern.
    box(a,-4.65,-.2,3.3,2.25,10,.24,WOOD[1]);box(a,2.65,-.2,3.3,2.25,10,.24,WOOD[1])
    box(a,-1,3.7,3.3,5,2.3,.24,WOOD[1])
    for x in (-3.5,1.5):
        b=Mesh('gallery rail',1,lod);rail(b,0,0,3.54,8.4)
        transform(b,lambda p:Vector((x-p.y,-.4+p.x,p.z)));join_mesh(a,b)
    stairs(a,2.6,-4.5,0,1.65,6.7,3.3,19)
    # Main roof is continuous for traversal; interior remains a rough shell.
    box(a,-1,-.4,6.7,10.8,11.3,.26,PLASTER);parapet(a,-1,-.4,6.96,10.8,11.3,PLASTER)
    # Lower kitchen side wing with a roof reached by external stone steps.
    sidewall(a,6.35,1.8,0,6.4,3.4,STONE[1]);wall(a,5.2,5,0,2.8,3.4)
    entrance_wall(a,5.2,-1.4,0,2.8,3.4,1.3,1.5,.35,STONE[1])
    box(a,5.2,1.8,3.4,2.95,6.65,.25,PLASTER);parapet(a,5.2,1.8,3.65,2.95,6.65,PLASTER,False)
    stairs(a,5.25,-5.8,0,1.6,4.1,3.4,19)
    box(a,2.3,3.7,6.96,1.0,1.1,1.65,STONE[1]);box(a,2.3,3.7,8.61,1.25,1.35,.2,PALE)
    box(a,2.3,3.7,8.82,.73,.8,.025,DARK)
    for x in (-5.1,-3.6,-2.1,-.6,.9,2.4):box(a,x,-6.02,3.45,.20,.75,.20,WOOD[0])
    # Modest awning and visibly skewed hanging bird sign, no modern lettering.
    for x in (-3.6,1.6):box(a,x,-6.25,0,.13,.13,2.65,WOOD[0])
    box(a,-1,-6.07,2.65,5.7,1.05,.14,WOOD[1])
    box(a,2.8,-6.4,3.6,.13,1.45,.13,IRON)
    b=Mesh('crooked wooden sign',1,lod);box(b,0,0,0,1.2,.14,.85,WOOD[2])
    # Bird lies on its back; symbolic carving is a game simplification.
    b.crown((0,-.10,.34),(.31,.045,.15),[PALE]*3,.1)
    recolor_tube(b,[(-.07,-.16,.41),(-.13,-.16,.70)],[.025]*2,PALE,4)
    recolor_tube(b,[(.10,-.16,.41),(.18,-.16,.68)],[.025]*2,PALE,4)
    transform(b,lambda p:Vector((2.8+p.x*math.cos(.10)+p.z*math.sin(.10),-6.9+p.y,2.6-p.x*math.sin(.10)+p.z*math.cos(.10))));join_mesh(a,b)
    # Basic bar and tables, editable with the complete building mesh.
    box(a,-3.8,2.1,0,3.1,.8,1.05,WOOD[0]);box(a,-3.8,2.1,1.05,3.35,1,.12,WOOD[2])
    for x,y in [(-2,-2.7),(1,-.4),(-1,2.8)]:
        box(a,x,y,.75,1.5,1.1,.12,WOOD[2])
        for xx in (-.55,.55):box(a,x+xx,y,0,.12,.65,.75,WOOD[0])
    # The book describes a long narrow attic with a sloping ceiling (GotM p532).
    wall(a,-1,4.7,6.96,9.5,1.84,.32,PLASTER,False)
    wall(a,-1,1.9,6.96,9.5,1.84,.32,PLASTER,False)
    for x in (-5.75,3.75):
        sidewall(a,x,3.3,6.96,2.8,2.39 if x<0 else 1.82,PLASTER)
    # Local -X is west: the placement planner preserves this text-derived axis.
    a.add([(-5.95,1.65,9.56),(3.95,1.65,8.96),(3.95,4.95,8.96),(-5.95,4.95,9.56),
           (-5.95,1.65,9.72),(3.95,1.65,9.12),(3.95,4.95,9.12),(-5.95,4.95,9.72)],
          [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],WOOD[1])
    # Fill the wedge under the slope and add small attic windows.
    for yy in (1.9,4.7):
        a.add([(-5.75,yy-.16,8.96),(3.75,yy-.16,8.96),(-5.75,yy-.16,9.54),
               (-5.75,yy+.16,8.96),(3.75,yy+.16,8.96),(-5.75,yy+.16,9.54)],
              [(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],PLASTER)
    # Windows at both short ends of the long attic, not its long front wall.
    for x,sign in [(-5.75,-1),(3.75,1)]:
        win=Mesh('attic end window',13,lod)
        window(win,0,-.27,7.65,.62,.75)
        transform(win,lambda p,x=x,sign=sign:Vector((x-sign*p.y,3.3+sign*p.x,p.z)))
        join_mesh(a,win)
    transform(a,lambda p:p+Vector((0,0,.42)))
    box(a,0,0,-.28,14,13,.42,STONE[0])
    stairs(a,-1,-7.65,0,2.8,1.15,.42,3)
    return a

def hinter(name,seed,kind,lod):
    a=Mesh(name,seed,lod)
    box(a,0,-.7,-.62,14,16,.22,EARTH)
    paving(a,0,3.8,8,7)
    # Lower garden terrace has sunk below the tower platform.
    box(a,0,-2.8,-.4,12,2.4,.15,EARTH)
    # Footprint/upper silhouette are proposed; text fixes doorless arch and decay.
    ty=2.2;r=3.0;n=12
    for j in range(1,n):
        t0=-math.pi/2-math.pi/n+j*math.tau/n;t1=t0+math.tau/n
        poly=[(rr*math.cos(t),ty+rr*math.sin(t)) for rr,t in [(r-.42,t0),(r,t0),(r,t1),(r-.42,t1)]]
        prism(a,poly,0,12.4,STONE[(j+1)%len(STONE)])
    yfront=ty-r*math.cos(math.pi/n)
    entrance_wall(a,0,yfront,0,2*r*math.sin(math.pi/n),12.4,1.08,2.3,.40,STONE[0])
    for z in (4.1,8.3,12.4):
        # A polygonal cornice, hollow inside.
        for j in range(n):
            t0=j*math.tau/n;t1=(j+1)*math.tau/n
            poly=[(rr*math.cos(t),ty+rr*math.sin(t)) for rr,t in [(r-.46,t0),(r+.16,t0),(r+.16,t1),(r-.46,t1)]]
            prism(a,poly,z,.18,STONE[2])
    box(a,0,ty,12.58,4.5,4.5,.24,STONE[0])
    for j in range(n):
        t=j*math.tau/n;a.stone((2.85*math.cos(t),ty+2.85*math.sin(t),13.1),(.60,.54,.9 if j%4 else .55),STONE[1])
    for z in (5.0,9.0):window(a,0,yfront-.24,z,.46,1.2)
    if not lod:
        for row in range(17):
            for j in range(n):
                if (row+j)%3==0:continue
                t=j*math.tau/n+(row%2)*.16
                a.stone((3.015*math.cos(t),ty+3.015*math.sin(t),.4+row*.68),(.42,.36,.35),a.rng.choice(STONE))
    # Terrace, white stone benches, small algae pool and displaced cobbles.
    for x in (-5,5):
        box(a,x,-2.7,-.25,.32,2.1,.5,PALE);box(a,x,-2.7,.25,.75,2.4,.18,PALE)
    recolor_tube(a,[(3.7,-4.8,-.40),(3.7,-4.8,-.30)],[1.28,1.28],STONE[0],14)
    recolor_tube(a,[(3.7,-4.8,-.29),(3.7,-4.8,-.27)],[1.09,1.09],ALGAE,14)
    for j in range(8):
        for s in (-1,1):a.stone((s*.48+math.sin(j)*.08,-7.5+j*.86,-.27+j*.045+.035*(j%3)),(.83,.72,.18),STONE[(j+2)%5])
    for x,y,ss in [(-3.5,-4.5,.57),(3.7,-1.8,.45),(-4.3,3,.44)]:
        t=tree('scrub oak',seed+int(y*10),'crooked',lod)
        transform(t,lambda p:Vector((x+p.x*ss,y+p.y*ss,p.z*ss-.4)));join_mesh(a,t)
    ivy_patch(a,-1.9,yfront-.06,.1,3.8)
    for j in range(38):
        x=a.rng.uniform(-6,6);y=a.rng.uniform(-7,6)
        if abs(x)<1.4 or math.hypot(x,y-ty)<3.2:continue
        a.crown((x,y,-.24),(.39,.45,.23),[MOSS,STONE[1],STONE[2]],.3)
    return a

specs=[('krul_temple','K’rulův chrám a zvonice',krul,'temple',401,{'sourceEvidence':['ENV-GOTM-179','ENV-GOTM-181'],'scope':'courtyard, roof wings, square belfry and spiral stair'}),
       ('phoenix_inn','Phoenix Inn',phoenix,'inn',402,{'sourceEvidence':['ENV-GOTM-188','ENV-GOTM-189','ENV-GOTM-372','ENV-GOTM-532'],'scope':'exterior, tavern shell, gallery, service wing, sloped attic'}),
       ('hinter_tower','Hinterova věž',hinter,'tower',403,{'sourceEvidence':['ENV-GOTM-240','ENV-GOTM-241'],'scope':'doorless entrance, tower shell, garden terrace'})]
catalogues,assets,objects=register(specs,ROOT,'landmarks',spacing=24,columns=3)
for s in catalogues:
    for ob in s.objects:
        if ob.type=='MESH':
            ob['decision_ids']='DARU-LANDMARKS-2026-12-06';ob['period']='unspecified; early-book visual reference'
            ob['source_ids']=json.dumps(assets[ob['asset_id']]['sourceEvidence'])
    export_collection(s,ROOT/('landmarks_lod1.glb' if 'LOD1' in s.name else 'landmarks_lod0.glb'))
manifest={'schemaVersion':2,'status':'NAVRH','unit':'prototype_unit_not_map_calibrated','up':'+Z',
          'gltfPositionFromAuthoring':['x','z','-y'],'geometry':'no textures; vertex colours; clustered foliage',
          'limitations':['Dimensions and all unreferenced shapes are proposed.','Interiors are shells, not finished game levels.','No engine colliders or navigation mesh.'],
          'assets':assets}
(ROOT/'landmarks.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
previews=[]
for ident,width in [('krul_temple',27),('phoenix_inn',22),('hinter_tower',23)]:
    s=bpy.data.scenes.new(ident+' preview');instance(s,objects,ident,(0,0,0))
    setup(s,(24,-36,27),(0,0,5),width,(1400,1150));previews.append((s,ident+'.jpg'))
s=bpy.data.scenes.new('Three landmarks overview')
for i,ident in enumerate(objects):instance(s,objects,ident,((i-1)*23,0,0))
setup(s,(20,-65,46),(0,0,5),72,(1900,900));previews.insert(0,(s,'landmarks-overview.jpg'))
for cat in catalogues:setup(cat,(20,-65,46),(0,0,5),72,(1900,900))
save_and_render(ROOT,'darujhistan-landmarks.blend',catalogues,previews)
print('LANDMARKS_COMPLETE',[(k,v['lods'][0]['triangles']) for k,v in assets.items()])
