"""blender -b -t 6 --python build_variants.py -- --render"""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from meshkit import *

DRY=[material('dry foliage '+str(i),c) for i,c in enumerate([(.24,.21,.10),(.32,.28,.13),(.40,.35,.19),(.46,.40,.23)])]
CLAY=material('terracotta',(.43,.20,.11))
CLAY_LIGHT=material('terracotta rim',(.57,.30,.18))

def variant_tree(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    settings={
      'young':(3.2,.09,7,.90), 'umbrella':(5.3,.28,10,2.4),
      'wind':(4.4,.22,9,1.8),'pollard':(3.3,.34,6,1.0),
      'half_dry':(5.0,.29,9,1.9),'dead':(4.6,.33,7,1.7),
      'twin':(4.3,.19,7,1.55)}
    h,radius,branches,spread=settings[kind]
    stems=2 if kind=='twin' else 1
    for stem in range(stems):
        shift=(stem-.5)*.34 if stems==2 else 0
        lean=1.5 if kind=='wind' else (-.3 if stem==0 else .5)
        trunk=[(shift,0,0),(shift+lean*.15,.02,h*.25),(shift+lean*.5,-.05,h*.5),(shift+lean,.05,h*.78)]
        a.tube(trunk,[radius,radius*.85,radius*.65,radius*.26],9)
        for k in range(4):
            t=k*math.tau/4+.2
            a.tube([(shift+math.cos(t)*radius*2.7,math.sin(t)*radius*2.3,.01),
                    (shift+math.cos(t)*radius*.7,math.sin(t)*radius*.7,.12),
                    (shift+lean*.02,0,.24)], [.025,radius*.32,radius*.45],6)
        for j in range(branches):
            theta=j*2.399+stem*.7
            if kind=='wind': theta=theta*.45-.5
            start=Vector(trunk[2]).lerp(Vector(trunk[3]),j/max(1,branches-1))
            if kind=='umbrella': start.z=h*.58+r.uniform(-.12,.12)
            end=start+Vector((math.cos(theta)*spread*r.uniform(.65,1),math.sin(theta)*spread*r.uniform(.65,1),h*r.uniform(.15,.26)))
            if kind=='pollard': end=start+Vector((math.cos(theta)*.7,math.sin(theta)*.7,.2))
            mid=start.lerp(end,.55)-Vector((0,0,.12))
            a.tube([start,mid,end],[radius*.43,.065 if kind!='young' else .025,.019],7)
            bare=kind=='dead' or (kind=='half_dry' and j%3!=0)
            for k in range(2 if kind=='young' else 3):
                t=theta+(k-1)*.8
                tip=end+Vector((math.cos(t)*.43,math.sin(t)*.43,r.uniform(.06,.45)))
                a.tube([mid.lerp(end,.7),tip],[.024,.005],5)
                if bare: continue
                size=.37 if kind=='young' else (.52 if kind=='pollard' else .69)
                a.crown(tip,(size*(1.35 if kind in ('umbrella','wind') else 1),size,.32 if kind=='umbrella' else size*.65),DRY if kind=='half_dry' else GREEN)
                if kind=='pollard': a.crown(end,(.29,.29,.26),WOOD,.1)
        if kind=='umbrella':
            a.crown((lean,.05,h*.85),(1.15,1.05,.43),GREEN)
            a.crown((lean+.65,.32,h*.87),(.85,.78,.36),GREEN)
    return a

def variant_bush(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    count=9 if kind=='hedge' else 7
    for j in range(count):
        if kind=='hedge': p=Vector((-1.15+j*.29,r.uniform(-.10,.10),.78))
        else:
            t=j*2.399;p=Vector((math.cos(t)*r.uniform(.35,.8),math.sin(t)*r.uniform(.3,.7),r.uniform(.4,.9)))
        a.tube([(p.x*.3,p.y*.3,0),p*.55,p],[.035,.021,.006],5)
        if kind=='sparse' and j%2: continue
        for k in range(2):
            end=p+Vector((0,0,k*.3))
            a.crown(end,(.33,.40,.33),DRY if kind=='dry' else GREEN,.14 if kind=='hedge' else .26)
    return a

def vine_variant(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    if kind=='corner':
        for side in range(2):
            for j in range(3):
                points=[Vector((-.9+j*.35+.10*math.sin(i*.8+j),-.08,i*.31)) for i in range(10)]
                if side: points=[Vector((-.08,-p.x,p.z)) for p in points]
                a.tube(points,[.022*(1-.085*i) for i in range(10)],5)
                for i,p in enumerate(points[2:]):
                    a.crown(p,(.24,.12,.25) if not side else (.12,.24,.25),GREEN,.28)
    elif kind=='window':
        # Clear opening x=-.6..+.6, z=.8..2.0; foliage remains outside it.
        for side in (-1,1):
            points=[(side*(.91+.06*math.sin(i)), -.09, .12+i*.27) for i in range(10)]
            a.tube(points,[.022*(1-.085*i) for i in range(10)],5)
            for p in points[1:]: a.crown(p,(.22,.13,.23),GREEN)
        for j in range(7): a.crown((-.84+j*.28,-.10,2.48),(.24,.15,.20),GREEN)
    else:
        for j in range(3):
            p=Vector((-.4+j*.34,-.07,0));points=[p+Vector((.12*math.sin(i+j),0,i*.22)) for i in range(8-j)]
            a.tube(points,[.018*(1-i*.1) for i in range(len(points))],5)
            for i,p in enumerate(points[1:]):
                if (i+j)%3: a.crown(p,(.24,.09,.24),GREEN)
    return a

def ground_variant(name,seed,kind,lod):
    a=Mesh(name,seed,lod);r=a.rng
    if kind=='moss':
        for i in range(9):
            p=(r.uniform(-.6,.6),r.uniform(-.4,.4),.025)
            a.crown(p,(.22,.18,.055),[MOSS,MOSS,GREEN[1]],.3)
        return a
    # Jagged continuous tuft ribbons, not individual modelled leaves.
    for j in range(6 if not lod else 4):
        t=j*2.399;c=Vector((math.cos(t)*.18,math.sin(t)*.18,0))
        side=Vector((math.cos(t),math.sin(t),0));vs=[]
        for k in range(7):
            p=c+side*(k-3)*.07;vs.extend([p,p+Vector((.08,.04,r.uniform(.15,.48)*(1 if k%2 else .65)))])
        a.add(vs,[(k*2,k*2+2,k*2+3,k*2+1) for k in range(6)],DRY[2] if kind=='dry' else GREEN[3])
    return a

def planter(name,seed,kind,lod):
    a=Mesh(name,seed,lod);radius=.55 if kind=='tree' else .42;h=.66 if kind=='tree' else .42
    recolor_tube(a,[(0,0,0),(0,0,h)],[radius*.7,radius],CLAY,12)
    ring(a,(0,0,h),radius,.055,CLAY_LIGHT,segments=16)
    recolor_tube(a,[(0,0,h-.018),(0,0,h-.005)],[radius*.92]*2,EARTH,12)
    plant=variant_tree(name+' plant',seed,'young',lod) if kind=='tree' else variant_bush(name+' plant',seed,'sparse',lod)
    scale=.65 if kind=='tree' else .56
    transform(plant,lambda p:p*scale+Vector((0,0,h)));join_mesh(a,plant)
    return a

specs=[]
for i,(kind,label) in enumerate([('young','Mladý úzký strom'),('umbrella','Široká plochá koruna'),('wind','Strom ohnutý větrem'),('pollard','Prořezaný dvorní strom'),('half_dry','Částečně suchý strom'),('dead','Suchý rozvětvený strom'),('twin','Dvojkmen')]):
    specs.append(('tree_'+kind,label,variant_tree,kind,201+i,{'category':'tree','placement':'ground','collision':'trunk_only_manual'}))
for i,(kind,label) in enumerate([('hedge','Zastřižený dlouhý keř'),('sparse','Řídký nepravidelný keř'),('dry','Suchý keř')]):
    specs.append(('bush_'+kind,label,variant_bush,kind,220+i,{'category':'bush','collision':None}))
for i,(kind,label) in enumerate([('corner','Porost vnějšího nároží'),('window','Porost kolem okna'),('patch','Nepravidelný ostrůvek porostu')]):
    specs.append(('ivy_'+kind,label,vine_variant,kind,230+i,{'category':'vine','wallFace':'-Y','collision':None}))
for i,(kind,label) in enumerate([('green','Zelené trsy u zdi'),('dry','Suché trsy'),('moss','Nízké ostrůvky mechu')]):
    specs.append(('ground_'+kind,label,ground_variant,kind,240+i,{'category':'ground_cover','collision':None}))
for i,(kind,label) in enumerate([('tree','Stromek v nádobě'),('bush','Keř v hliněné nádobě')]):
    specs.append(('planter_'+kind,label,planter,kind,250+i,{'category':'planter','collision':'pot_only_manual'}))

catalogues,assets,objects=register(specs,ROOT,'vegetation_variants',spacing=7,columns=6)
manifest={'schemaVersion':2,'status':'NAVRH','unit':'prototype_unit_not_map_calibrated','up':'+Z',
 'gltfPositionFromAuthoring':['x','z','-y'],'geometry':'clustered foliage; no individual leaves or textures',
 'delivery':'Each GLB is a named-node asset library. Instantiate mesh in local space; catalogue node translations are display-only.',
 'assets':assets}
(ROOT/'variants.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Render catalogue in three legible family panels instead of overlapping small props behind trees.
for s in catalogues: setup(s,(0,-32,23),(0,7,2),45,(1900,1150))
panels=[]
for label,ids,width in [('trees',[x for x in objects if x.startswith('tree_')],42),
                        ('shrubs',[x for x in objects if x.startswith(('bush_','planter_','ground_'))],32),
                        ('climbers',[x for x in objects if x.startswith('ivy_')],11)]:
    s=bpy.data.scenes.new(label+' preview')
    for i,ident in enumerate(ids):
        spacing=5.8 if label=='trees' else (3.4 if label=='climbers' else 3.8)
        columns=7 if label=='trees' else (3 if label=='climbers' else 8)
        instance(s,objects,ident,((i%columns-(columns-1)/2)*spacing,(i//columns)*4,0))
    setup(s,(2,-24,13),(0,1.5,2 if label=='trees' else 1),width,(1800,800))
    panels.append((s,label+'-variants.jpg'))
save_and_render(ROOT,'vegetation-variants.blend',catalogues,panels)
print('VARIANTS_COMPLETE',len(assets))
