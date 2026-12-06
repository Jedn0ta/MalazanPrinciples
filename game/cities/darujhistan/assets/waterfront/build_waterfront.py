"""blender -b -t 6 --python build_waterfront.py -- --render
Modular lakefront / generic coast kit. Proposed geometry, not a reconstruction.
"""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'vegetation'/'variants'))
from meshkit import *
ROOT=Path(__file__).resolve().parent

WET=material('wet masonry',(.22,.25,.19))
GREYWOOD=material('weathered timber',(.28,.25,.19))
IRON=material('iron',(.09,.11,.105))
ROPE=material('hemp rope',(.41,.32,.19))
SAND=material('dry shore sediment',(.54,.46,.32))
WETSAND=material('wet shore sediment',(.31,.28,.20))
WATER=material('lake water',(.035,.19,.22))
RUSH=material('rush stems',(.30,.34,.12))
DRY=material('dry grasses',(.46,.39,.19))

def masonry(a,xcenter,ycenter,width,depth):
    # Top at zero, front faces at Y=0; consistent end planes for module snapping.
    r=a.rng
    block(a,(xcenter,ycenter,-.915),(width,depth,1.57),STONE[0])
    rows=5
    for row in range(rows):
        z=-1.51+row*.30
        edges=[-width/2]+[x for x in [-width/2+(k+.5*(row%2))*.6 for k in range(1,8)] if -width/2<x<width/2]+[width/2]
        for left,right in zip(edges,edges[1:]):
            block(a,(xcenter+(left+right)/2,ycenter-depth/2-.035,z),(right-left-.025,.15,.28),WET if z<-.9 else r.choice(STONE))
    n=round(width/.6)
    for j in range(n): block(a,(xcenter-width/2+(j+.5)*width/n,ycenter,-.065),(width/n-.014,depth-.012,.13),STONE[3])

def quay(name,seed,kind,lod):
    a=Mesh(name,seed,lod)
    if kind=='stairs':
        for j in range(8):
            top=-1.4+j*.2;y=-2.175+j*.45
            block(a,(0,y,(-1.72+top)/2),(2.4,.45,top+1.72),WET if j<3 else STONE[2])
            block(a,(0,y-.20,top-.035),(2.4,.08,.07),STONE[3])
        for x in (-1.29,1.29):
            for j in range(4): block(a,(x,-1.95+j*.9,-.85+j*.20),(.18,.88,.5),STONE[1])
    elif kind=='slipway':
        a.add([(-1.2,-3,-1.4),(1.2,-3,-1.4),(1.2,1.2,0),(-1.2,1.2,0),
               (-1.2,-3,-1.7),(1.2,-3,-1.7),(1.2,1.2,-1.7),(-1.2,1.2,-1.7)],
              [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],STONE[2])
        for x in (-1.14,1.14): recolor_tube(a,[(x,-3,-1.35),(x,1.2,.05)],[.045]*2,STONE[3],4)
    else:
        masonry(a,0,.6,2.4,1.2)
        if kind=='corner': masonry(a,.6,1.8,1.2,1.2)
        if kind=='end':
            for j in range(4): block(a,(1.13,.15+j*.3,-.88),(.16,.28,1.64),STONE[j%4])
        if kind=='parapet':
            for x in (-.98,0,.98): block(a,(x,.13,.35),(.21,.25,.70),STONE[2])
            for z in (.19,.58): block(a,(0,.13,z),(2.4,.16,.12),STONE[3])
    return a

def pile(a,x,y,top=.25):
    recolor_tube(a,[(x,y,-2.1),(x+.025,y,top)],[.12,.105],GREYWOOD,9)
    for z in (-1.1,top-.09): ring(a,(x,y,z),.12,.015,IRON,segments=12)

def pier(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    length=2.4 if kind=='corner' else 3.6
    if kind=='ramp':
        for j in range(12):
            y=-(j+.5)*.3;z=.02-j*.07
            block(a,(0,y,z-.045),(2.1,.28,.09),GREYWOOD if j%3 else WOOD[2])
        for x in (-.82,.82): recolor_tube(a,[(x,0,-.12),(x,-3.6,-.96)],[.11]*2,GREYWOOD,4)
        return a
    for j in range(round(length/.24)):
        y=-(j+.5)*.24
        if kind=='broken' and 5<=j<=8: continue
        block(a,(r.uniform(-.015,.015),y,-.18),(2.4-r.uniform(0,.04),.22,.13),GREYWOOD if j%3 else WOOD[2])
    for x in (-.91,.91):
        block(a,(x,-length/2,-.33),(.16,length,.19),WOOD[0])
        for y in (-.18,-length+.18): pile(a,x,y)
    for y in (-.18,-length+.18):
        block(a,(0,y,-.55),(2.3,.17,.22),GREYWOOD)
        recolor_tube(a,[(-.91,y,-1.5),(.91,y,-.48)],[.065]*2,GREYWOOD,4)
    if kind=='broken':
        for x in (-.65,.35): recolor_tube(a,[(x,-1.1,-.16),(x+.13,-1.65,-.46)],[.07,.025],GREYWOOD,4)
    return a

def shore(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    profile=[(-2.4,-1.55),(-1.55,-1.1),(-.7,-.40),(0,0),(1.2,0)]
    mat=SAND if kind=='sand' else STONE[1]
    vs=[(x,y,z) for x in (-1.2,0,1.2) for y,z in profile]
    fs=[];ms=[]
    for x in range(2):
        for j in range(4):
            fs.append((x*5+j,(x+1)*5+j,(x+1)*5+j+1,x*5+j+1));ms.append(WETSAND if j<2 else mat)
    # Closed bottom and sides allow robust import/collision meshes.
    vs.extend([(-1.2,-2.4,-1.8),(1.2,-2.4,-1.8),(1.2,1.2,-1.8),(-1.2,1.2,-1.8)])
    fs.extend([(0,15,16,10),(10,11,12,13,14,17,16),(14,17,18,4),(0,15,18,4,3,2,1),(18,17,16,15)])
    ms.extend([mat]*5)
    a.add(vs,fs,ms)
    count=9 if kind=='rock' else (7 if kind=='gravel' else 3)
    for j in range(count):
        x=r.uniform(-.95,.95);y=r.uniform(-1.7,.1);z=min(0,(y+.0)*.62)
        s=r.uniform(.22,.48) if kind=='rock' else r.uniform(.08,.15)
        a.crown((x,y,z),(s,s*.8,s*.6),STONE,.27)
    return a

def props(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    if kind=='piles':
        for x,y in [(-.25,0),(.25,0),(0,.35)]: pile(a,x,y,.5)
        for z in (.12,.28): ring(a,(0,.13,z),.42,.022,ROPE,segments=18)
    elif kind=='bollard':
        block(a,(0,0,.06),(.62,.54,.12),STONE[2])
        recolor_tube(a,[(0,0,.11),(0,0,.65)],[.14,.11],IRON,10)
        recolor_tube(a,[(-.31,0,.49),(.31,0,.49)],[.07]*2,IRON,8)
        for x in (-.22,.22): recolor_tube(a,[(x,-.18,.12),(x,-.18,.15)],[.035]*2,IRON,6)
    elif kind=='ring':
        block(a,(0,.015,0),(.29,.07,.33),IRON)
        ring(a,(0,-.10,0),.19,.028,IRON,'Y',18)
    elif kind=='rope':
        for j in range(4): ring(a,(0,0,.033),.20+j*.065,.028,ROPE,segments=22)
        recolor_tube(a,[(.40,0,.035),(.61,.15,.035),(.82,.12,.035)],[.025]*3,ROPE,6)
    elif kind=='driftwood':
        for j in range(4):
            p=Vector((r.uniform(-.6,.6),r.uniform(-.4,.4),.12))
            recolor_tube(a,[p,p+Vector((.4,.2,.04)),p+Vector((.85,.35,.08))],[.11,.065,.025],GREYWOOD,7)
    elif kind in ('boulder','breakwater'):
        for j in range(1 if kind=='boulder' else 9):
            p=(0,0,.3) if kind=='boulder' else (r.uniform(-1,1),r.uniform(-.75,.75),r.uniform(.12,.45))
            a.crown(p,(.85,.67,.68) if kind=='boulder' else (.53,.46,.48),STONE,.3)
    elif kind in ('reeds','grass'):
        for j in range(10 if not lod else 6):
            t=j*2.399;p=Vector((math.cos(t)*r.uniform(.1,.45),math.sin(t)*r.uniform(.1,.45),0))
            height=r.uniform(.85,1.65) if kind=='reeds' else r.uniform(.25,.55)
            top=p+Vector((.16,.06,height))
            recolor_tube(a,[p,p.lerp(top,.6),top],[.015,.012,.007],RUSH if kind=='reeds' else DRY,5)
            if kind=='reeds': recolor_tube(a,[top,top+Vector((.025,0,.20))],[.035,.022],WOOD[0],6)
            # Each blade fan is a single connected folded ribbon.
            side=Vector((math.cos(t)*.12,math.sin(t)*.12,0));q=p.lerp(top,.65)
            a.add([p,q-side,q+Vector((.2,.1,.35)),q+side],[(0,1,2),(0,2,3)],RUSH if kind=='reeds' else DRY)
    return a

def boat(name,seed,kind,lod):
    a=Mesh(name,seed,lod)
    slices=[(-1.7,.04,.14),(-1.2,.49,-.26),(-.55,.65,-.43),(.55,.65,-.43),(1.2,.49,-.26),(1.7,.04,.14)]
    # Open hull with actual inner surface. Both ends are closed by small stem blocks.
    for side in (-1,1):
        for i in range(len(slices)-1):
            y,w,z=slices[i];yy,ww,zz=slices[i+1]
            a.add([(0,y,z),(side*w,y,.24),(side*ww,yy,.24),(0,yy,zz)],[(0,1,2,3)],WOOD[1 if side==1 else 2])
            a.add([(0,y,z+.065),(side*max(.015,w-.055),y,.24),(side*max(.015,ww-.055),yy,.24),(0,yy,zz+.065)],[(3,2,1,0)],WOOD[2])
        recolor_tube(a,[(side*w,y,.26) for y,w,z in slices],[.045]*len(slices),GREYWOOD,6)
    for y in (-.65,.65): block(a,(0,y,.10),(1.12,.27,.09),GREYWOOD)
    for y in (-1.7,1.7): block(a,(0,y,.20),(.09,.08,.22),WOOD[1])
    recolor_tube(a,[(0,-1.7,.14),(0,-.55,-.43),(0,.55,-.43),(0,1.7,.14)],[.035]*4,WOOD[0],6)
    for x in (-.36,.36):
        recolor_tube(a,[(x,-1.15,.18),(x,1.05,.18)],[.025]*2,GREYWOOD,6)
        block(a,(x,1.15,.18),(.13,.41,.035),GREYWOOD)
    return a

specs=[]
for i,(kind,label) in enumerate([('straight','Rovná hrana nábřeží'),('corner','Nároží nábřeží'),('end','Ukončení nábřeží'),('parapet','Nábřeží s nízkým zábradlím'),('stairs','Schody k vodě'),('slipway','Skluz k vodě')]):
    meta={'category':'quay','waterLevel':-1.05,'walkable':True,'collision':'solid_mesh_or_simplified_boxes'}
    if kind in ('stairs','slipway'): meta['sockets']={'land':[0,1.2,0],'water':[0,-2.4,-1.4] if kind=='stairs' else [0,-3,-1.4]}
    elif kind=='corner': meta['sockets']={'left':[-1.2,.6,0],'turn':[.6,2.4,0]}
    else: meta['sockets']={'left':[-1.2,.6,0],'right':[1.2,.6,0]}
    specs.append(('quay_'+kind,label,quay,kind,310+i,meta))
for i,(kind,label) in enumerate([('straight','Rovné dřevěné molo'),('corner','Rohový díl mola'),('ramp','Šikmý přístup na molo'),('broken','Poškozené molo s mezerou')]):
    sockets={'land':[0,0,-.115],'end':[0,-2.4 if kind=='corner' else -3.6,-.115]}
    if kind=='corner': sockets['right']=[1.2,-1.2,-.115]
    if kind=='ramp': sockets={'land':[0,0,.02],'end':[0,-3.6,-.75]}
    specs.append(('pier_'+kind,label,pier,kind,330+i,{'category':'pier','waterLevel':-1.05,'walkable':kind!='broken',
      'sockets':sockets,
      'collision':'deck_only; broken gap must remain open'}))
for i,(kind,label) in enumerate([('rock','Skalnatý břeh'),('gravel','Štěrkový břeh'),('sand','Písčitý břeh')]):
    specs.append(('shore_'+kind,label,shore,kind,350+i,{'category':'shore','waterLevel':-1.05,'sockets':{'left':[-1.2,0,0],'right':[1.2,0,0]},'collision':'terrain_mesh'}))
for i,(kind,label) in enumerate([('piles','Svazek přístavních pilot'),('bollard','Vyvazovací pachole'),('ring','Vyvazovací kruh do zdi'),('rope','Stočené lano'),('driftwood','Naplavené dřevo'),('boulder','Pobřežní balvan'),('breakwater','Skupina kamenů'),('reeds','Jezerní rákos'),('grass','Suché pobřežní trsy')]):
    specs.append(('waterfront_'+kind,label,props,kind,370+i,{'category':'prop','collision':'manual_simple' if kind in ('piles','bollard','boulder','breakwater') else None}))
specs.append(('rowboat_open','Otevřený člun s vesly',boat,'boat',390,{'category':'boat','collision':'hull_only_manual','waterlineLocal':-.38,'animation':'none'}))

catalogues,assets,objects=register(specs,ROOT,'waterfront',spacing=5.8,columns=6)
manifest={'schemaVersion':2,'status':'NAVRH','unit':'prototype_unit_not_map_calibrated','up':'+Z',
 'gltfPositionFromAuthoring':['x','z','-y'],'quayTop':0,'waterLevel':-1.05,
 'delivery':'Named-node libraries; catalogue transforms are display-only; instantiate local mesh at sockets.',
 'scope':'Proposed lakefront and generic shore modules. No asserted canonical harbour layout or seashore location.',
 'assets':assets}
(ROOT/'waterfront.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for s in catalogues: setup(s,(4,-28,25),(0,9,.2),40,(1900,1200))

demo=bpy.data.scenes.new('Proposed waterfront assembly')
for x in (-8.4,-6,-3.6,-1.2,1.2,3.6,6,8.4):
    instance(demo,objects,'quay_parapet' if x in (-8.4,8.4) else 'quay_straight',(x,0,0))
instance(demo,objects,'quay_stairs',(-10.8,0,0))
instance(demo,objects,'quay_slipway',(10.8,0,0))
for y in (0,-3.6): instance(demo,objects,'pier_straight',(-2.4,y,0))
instance(demo,objects,'pier_corner',(-2.4,-7.2,0))
instance(demo,objects,'pier_straight',(-1.2,-8.4,0),90)
instance(demo,objects,'pier_broken',(6,0,0))
for x in (-7.8,1.7,7.8): instance(demo,objects,'waterfront_bollard',(x,.7,0))
instance(demo,objects,'waterfront_rope',(-3.2,-1,-.115))
instance(demo,objects,'waterfront_piles',(1,-4,-.20))
instance(demo,objects,'rowboat_open',(.35,-6.2,-.67),-12)
for x in (-15.6,-13.2,13.2,15.6):
    instance(demo,objects,'shore_rock' if x<0 else 'shore_sand',(x,0,0))
    instance(demo,objects,'waterfront_reeds' if x<0 else 'waterfront_grass',(x,-.5,-.35),20)
instance(demo,objects,'waterfront_driftwood',(13.4,-1,-.5),28)
instance(demo,objects,'waterfront_breakwater',(-14,-3,-1.1))
base=Mesh('Demo terrain and water',400)
block(base,(0,4,-.28),(34,5.6,.4),STONE[1])
block(base,(0,-7,-1.10),(37,15,.10),WATER)
for row in range(4):
    for col in range(26): block(base,(-15.9+col*1.25,1.85+row*1.08,-.035),(1.22,1.05,.07),STONE[(row+col)%5])
base.finish(demo.collection)
# Place actual variant assets on the promenade if their .blend has been generated.
vp=ROOT.parent/'vegetation'/'variants'/'vegetation-variants.blend'
if vp.exists():
    names=['tree_umbrella','tree_young','planter_bush','bush_hedge']
    with bpy.data.libraries.load(str(vp),link=False) as (src,dst): dst.objects=[x for x in names if x in src.objects]
    imported={o.name:o for o in dst.objects}
    for ident,point in [('tree_umbrella',(-7,4,0)),('tree_young',(7,4,0)),('planter_bush',(-1,3,0)),('bush_hedge',(3,5,0))]:
        if ident in imported:
            ob=imported[ident];demo.collection.objects.link(ob);ob.location=point
setup(demo,(23,-33,24),(0,-1.2,.3),39,(1900,1200))
# A closer frame shows deck gaps, stairs, waterline and the open boat.
detail=bpy.data.scenes.new('Waterfront detail')
for ob in demo.objects:
    if ob.type=='MESH': detail.collection.objects.link(ob)
setup(detail,(10,-17,12),(-1,-3.8,-.4),20,(1600,1050))
save_and_render(ROOT,'waterfront.blend',[demo]+catalogues,[(demo,'waterfront-overview.jpg'),(detail,'waterfront-detail.jpg'),(catalogues[0],'waterfront-catalog.jpg')])
print('WATERFRONT_COMPLETE',len(assets))
