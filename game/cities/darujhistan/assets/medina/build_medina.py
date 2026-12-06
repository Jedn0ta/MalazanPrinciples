"""Six editable house recipes. Run after ../builder-kit/build_modules.py, Blender 4.0+."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent
MODELS = OUT / 'models'
MODELS.mkdir(exist_ok=True)
sys.dont_write_bytecode = True
sys.path.insert(0, str(OUT.parent / 'rooftops'))
from build_kit import Asset, PALETTE, MATS, arch, make_material

scene = bpy.context.scene
BASE = OUT.parent / 'builder-kit'
catalog = json.loads((BASE / 'builder-catalog.json').read_text(encoding='utf-8'))
with bpy.data.libraries.load(str(BASE / 'darujhistan-builder-kit.blend'), link=False) as (src, dst):
    dst.objects = list(catalog['assets'])
templates = {o.name: o for o in dst.objects}
library = bpy.data.collections.new('Module library | hidden originals')
scene.collection.children.link(library)
library.hide_render = True
library.hide_viewport = True
for obj in templates.values():
    library.objects.link(obj)
    obj.location = (0, 0, 0)
    obj.rotation_euler = (0, 0, 0)

for name, values in {
    'ivory': ((.82, .78, .65), 'plaster', 3.1),
    'ochre_wash': ((.70, .55, .38), 'plaster', 3.1),
    'pale_rose': ((.72, .57, .49), 'plaster', 3.1),
    'indigo': ((.18, .32, .39), 'wood', .92),
}.items():
    PALETTE[name] = values
    MATS[name] = make_material(name, *values)

extras = {}
houses = {}


def export_selection(path, selected):
    bpy.ops.object.select_all(action='DESELECT')
    for obj in selected:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = selected[0]
    bpy.ops.export_scene.gltf(filepath=str(path), use_selection=True,
        export_format='GLB', export_extras=True, export_image_format='JPEG', export_image_quality=86)


def register(part, label, category):
    obj = part.finish()
    obj['asset_id'] = part.ident
    obj['source_status'] = 'NAVRH'
    export_selection(MODELS / (part.ident + '.glb'), [obj])
    scene.collection.objects.unlink(obj)
    library.objects.link(obj)
    templates[part.ident] = obj
    obj.asset_mark()
    obj.asset_data.description = label
    extras[part.ident] = dict(name=label, category=category, mesh='models/' + part.ident + '.glb',
        triangles=part.triangles, colliders=part.colliders, walkable=part.surfaces, traversal=part.traversal,
        bounds=dict(min=[min(v[i] for v in part.vertices) for i in range(3)],
                    max=[max(v[i] for v in part.vertices) for i in range(3)]))


# Real latticework: an independent timber window box, not a texture on a plane.
a = Asset('window_lattice_oriel')
for z in (0, 1.52):
    for offset, width, depth in ((0, 1.43, .73), (.07, 1.53, .80)):
        a.box(0, -.33, z + offset, width, depth, .09, 'wood')
for x in (-.64, .64):
    a.box(x, -.35, .1, .105, .66, 1.42, 'indigo')
    a.beam((x, -.06, -.46), (x, -.58, 0), .075, 'wood', 6)
for row in range(9):
    z = .21 + row * .145
    a.box(0, -.705, z, 1.24, .038, .025, 'indigo')
    for x in (-.65, .65):
        a.box(x, -.37, z, .035, .60, .025, 'indigo')
for col in range(9):
    x = -.57 + col * .143
    a.box(x, -.72, .16, .025, .04, 1.28, 'wood')
    for z in (.32, .61, .90, 1.19):
        a.beam((x-.055, -.745, z), (x, -.745, z+.07), .014, 'trim', 4)
        a.beam((x, -.745, z+.07), (x+.055, -.745, z), .014, 'trim', 4)
for x in (-.65, .65):
    for y in (-.19, -.36, -.53):
        a.box(x, y, .16, .036, .026, 1.28, 'wood')
a.box(0, -.025, .06, 1.17, .05, 1.44, 'recess')
a.colliders['oriel'] = dict(min=[-.76, -.77, 0], max=[.76, .07, 1.68])
register(a, 'Dřevěný okenní arkýř s mřížovinou', 'window_overlay')

a = Asset('ladder_floor_280')
for x in (-.34, .34):
    a.beam((x, -.35, .04), (x, -.35, 3.42), .055, 'wood', 8)
    for z in (.4, 1.55, 2.65):
        a.beam((x, 0, z), (x, -.35, z), .043, 'iron', 6)
for i in range(10):
    z = .20 + i * .28
    a.beam((-.38, -.35, z), (.38, -.35, z), .039, 'wood', 8)
a.route('climb', 'ladder', [[0, -.64, 0], [0, -.64, 2.8], [0, .48, 2.8]], facing=[0, 1, 0],
        clearWidth=.68, requiresLanding=True)
register(a, 'Žebřík mezi patry; výlez vyžaduje otvor v parapetu', 'traversal')

a = Asset('roof_pergola_240')
for x in (-1.08, 1.08):
    for y in (-1.08, 1.08):
        a.box(x, y, 0, .16, .16, 2.30, 'wood', f'post_{x}_{y}')
        a.box(x, y, 0, .24, .24, .17, 'ashlar')
        a.beam((x, y, 1.62), (x*.48, y, 2.24), .055, 'wood', 6)
for y in (-1.08, 1.08):
    a.box(0, y, 2.24, 2.52, .16, .18, 'wood')
for i in range(11):
    a.box(-1.15+i*.23, 0, 2.42, .075, 2.6, .11, 'wood')
register(a, 'Dřevěná střešní pergola', 'roof_prop')

a = Asset('roof_water_jar')
profile = [(0,.29),(.12,.39),(.35,.47),(.75,.49),(1.05,.40),(1.20,.24),(1.32,.23)]
for (z0, r0), (z1, r1) in zip(profile, profile[1:]):
    a.beam((0,0,z0), (0,0,z1), r0, 'tile', 20, r1)
a.beam((0,0,1.31), (0,0,1.35), .26, 'trim', 20)
a.beam((0,0,1.35), (0,0,1.36), .20, 'recess', 20)
for side in (-1, 1):
    pts = [(side*(.29+.17*math.sin(math.pi*i/8)),0,1.12-.43*i/8) for i in range(9)]
    for p,q in zip(pts,pts[1:]):
        a.beam(p,q,.045,'tile',8)
a.colliders['jar'] = dict(min=[-.49,-.49,0], max=[.49,.49,1.36])
register(a, 'Keramická nádoba s uchy', 'roof_prop')

a = Asset('arcade_bay_240')
for x in (-1.1, 1.1):
    a.box(x, .18, 0, .20, .36, 1.60, 'ashlar', 'pier_'+str(x))
    a.box(x, .18, .04, .28, .42, .20, 'trim')
    a.box(x, .18, 1.49, .29, .43, .12, 'trim')
for i in range(16):
    t0,t1 = math.pi*i/16, math.pi*(i+1)/16
    x0,x1 = math.cos(t0),math.cos(t1)
    z0,z1 = 1.60+math.sin(t0),1.60+math.sin(t1)
    p = [(x0,z0),(x1,z1),(x1,2.8),(x0,2.8)]
    a.prism([(x,0,z) for x,z in p], [(x,.36,z) for x,z in p], 'ivory')
arch(a,0,-.045,1.60,1.0,1.17,.23)
a.colliders['lintel'] = dict(min=[-1.2,0,2.6], max=[1.2,.36,2.8])
a.route('passage','walk',[[0,-.5,0],[0,.8,0]],clearWidth=1.45,clearHeight=2.1)
register(a, 'Průchozí obloukové pole podloubí', 'arcade')


def rotate(point, quarter):
    x,y,z = point
    angle = quarter*math.pi/2
    return (x*math.cos(angle)-y*math.sin(angle), x*math.sin(angle)+y*math.cos(angle), z)


def new_root(name):
    root = bpy.data.objects.new(name, None)
    scene.collection.objects.link(root)
    root['asset_id'] = name
    root['source_status'] = 'NAVRH'
    return root


def child(asset_id, name, xyz, quarter, root, recipe):
    obj = templates[asset_id].copy()
    obj.data = templates[asset_id].data
    scene.collection.objects.link(obj)
    obj.name = name
    obj.parent = root
    obj.location = xyz
    obj.rotation_euler = (0,0,quarter*math.pi/2)
    obj['asset_id'] = asset_id
    recipe.append(dict(id=name, asset=asset_id, position=list(xyz), quarterTurnsZ=quarter))
    return obj


def transformed_bounds(bounds, xyz, quarter):
    low, high = bounds['min'], bounds['max']
    pts = [rotate((x,y,z),quarter) for x in (low[0],high[0]) for y in (low[1],high[1]) for z in (low[2],high[2])]
    return dict(min=[min(p[i] for p in pts)+xyz[i] for i in range(3)],
                max=[max(p[i] for p in pts)+xyz[i] for i in range(3)])


SPECS = [
    dict(id='medina_needle_house', name='Úzký sedmipodlažní dům', bays=2, depth=2, floors=7, finish='ivory', style='needle', xy=(-4.8,0)),
    dict(id='medina_merchant_house', name='Kupecký dům s balkony', bays=4, depth=3, floors=5, finish='ochre_wash', style='merchant', xy=(6,0)),
    dict(id='medina_terrace_house', name='Dům s ustupujícími patry', bays=3, depth=3, floors=6, finish='ivory', style='terrace', xy=(-6,8.4)),
    dict(id='medina_arcade_house', name='Dům s průchozím podloubím', bays=4, depth=2, floors=4, finish='pale_rose', style='arcade', xy=(6,8.4)),
    dict(id='medina_corner_house', name='Nárožní dům s arkýři', bays=3, depth=3, floors=6, finish='ivory', style='corner', xy=(-6,18)),
    dict(id='medina_storehouse', name='Kamenný sklad s obytnými patry', bays=4, depth=2, floors=4, finish='ashlar', style='storehouse', xy=(6,18)),
]


def build_house(spec):
    ident = spec['id']
    root = new_root(ident)
    shell = Asset(ident+'_shell')
    recipe = []
    w,d,h = spec['bays']*2.4,spec['depth']*2.4,spec['floors']*2.8
    terrace_z = (spec['floors']-2)*2.8
    roof_front = -d/2 + (2.4 if spec['style']=='terrace' else 0)
    def add(asset_id, key, xyz, q=0):
        return child(asset_id, ident+'_'+key, xyz,q,root,recipe)
    for floor in range(spec['floors']):
        z = floor*2.8
        setback = 2.4 if spec['style']=='terrace' and floor>=spec['floors']-2 else 0
        faces = [(spec['bays'],(-w/2,-d/2+setback,z),0),
                 (spec['depth']-int(setback/2.4),(w/2,-d/2+setback,z),1),
                 (spec['bays'],(w/2,d/2,z),2),
                 (spec['depth']-int(setback/2.4),(-w/2,d/2,z),3)]
        for side,(count,origin,q) in enumerate(faces):
            for bay in range(count):
                base = rotate((bay*2.4,0,0),q)
                pos = tuple(origin[i]+base[i] for i in range(3))
                def at(x,y,zoff):
                    p = rotate((x,y,zoff),q)
                    return tuple(pos[i]+p[i] for i in range(3))
                key = f'{floor}_{side}_{bay}'
                is_arcade = spec['style']=='arcade' and floor==0 and (side==0 or (side in (1,3) and (bay==0 if side==1 else bay==count-1)))
                door = side==0 and bay==spec['bays']//2 and (floor==0 or (floor in (1,3) and spec['style'] in ('merchant','corner')))
                closed = floor==0 and side!=0 and (bay+side)%2==0
                if is_arcade:
                    add('arcade_bay_240',key,at(1.2,0,0),q)
                    continue
                kind = 'door' if door else ('closed' if closed else 'window')
                panel_id = 'wall_stone_'+kind if floor==0 or spec['style']=='storehouse' else 'wall_plaster_'+kind
                panel = templates[panel_id].data
                offset = len(shell.vertices)
                # Butt side walls against front/back walls; overlapping coplanar corner
                # faces produce black strips in ray tracing and flicker in an engine.
                clip0 = .36 if side in (1,3) and bay==0 else 0
                clip1 = 2.04 if side in (1,3) and bay==count-1 else 2.4
                shell.vertices.extend(at(max(clip0,min(clip1,v.co.x)),v.co.y,v.co.z) for v in panel.vertices)
                for poly in panel.polygons:
                    shell.faces.append(tuple(offset+i for i in poly.vertices))
                    shell.materials.append('ashlar' if floor==0 else spec['finish'])
                # Accurate panel AABBs preserve door/window openings.
                blocks = [(0,2.4,0,2.8)] if closed else ([(0,.6,0,2.8),(1.8,2.4,0,2.8),(.6,1.8,2.24,2.8)] if door else
                    [(0,.72,0,2.8),(1.68,2.4,0,2.8),(.72,1.68,0,.78),(.72,1.68,2.30,2.8)])
                for n,(x0,x1,z0,z1) in enumerate(blocks):
                    shell.colliders[key+'_'+str(n)] = transformed_bounds(dict(min=[max(x0,clip0),0,z0],max=[min(x1,clip1),.36,z1]),pos,q)
                if not closed:
                    add('door_arch_plank' if door else 'window_arch_shutters',key+'_infill',at(1.2,0,0 if door else .78),q)
                if door and floor:
                    add('balcony_wrought',key+'_balcony',at(1.2,0,0),q)
                    if spec['style']=='merchant':
                        add('balcony_painted_arch',key+'_painted_frame',at(1.2,0,0),q)
                if not closed and not door and floor in (2,4) and side in (0,1) and (bay+side)%2==0:
                    add('window_lattice_oriel',key+'_oriel',at(1.2,-.12,.78),q)
                ladder_gap = spec['style']=='terrace' and side==0 and bay==spec['bays']//2
                if (floor==spec['floors']-1 or (floor==1 and spec['style'] in ('merchant','corner'))) and not ladder_gap:
                    add('cornice_carved' if spec['style']=='merchant' else 'cornice_stepped',key+'_cornice',at(1.2,0,2.61),q)
                if floor in (0,2) and not door:
                    add('tile_band_glazed',key+'_tiles',at(1.2,0,.46),q)
                # Corner masonry and narrow recessed horizontal bands shape the wall itself.
                if bay==0:
                    for j in range(5):
                        point = at(.12,-.04,.10+j*.53)
                        ww,dd = (.32,.48) if q%2 else (.48,.32)
                        shell.box(*point,ww,dd,.24,'trim')
    # Arcade is open across the full front bay. Its rear wall provides a shop frontage.
    if spec['style']=='arcade':
        shell.box(0,0,0,w,.34,2.8,'ashlar','arcade_back')
        for bay in range(spec['bays']):
            add('door_arch_glazed','arcade_shop_'+str(bay),(-w/2+1.2+bay*2.4,-.20,0))
        shell.box(0,-d/4,2.65,w,d/2,.15,'slab','arcade_ceiling')
        shell.surface('arcade',0,-d/4,0,w-.72,d/2-.72)
        shell.route('arcade_walk','walk',[[-w/2-.6,-1.2,0],[w/2+.6,-1.2,0]],clearWidth=1.2,clearHeight=2.1)
    # Roof slabs and proper parapets; upper setback has a lower accessible terrace.
    levels = [(h,roof_front,d/2,'roof')]
    if spec['style']=='terrace':
        levels.append((terrace_z,-d/2,roof_front,'terrace'))
    for z,y0,y1,key in levels:
        shell.box(0,(y0+y1)/2,z-.18,w,y1-y0,.18,'slab',key+'_deck')
        shell.surface(key,0,(y0+y1)/2,z,w-.6,y1-y0-.6)
        for x in (-w/2+.12,w/2-.12):
            shell.box(x,(y0+y1)/2,z,.24,y1-y0-.48,.64,'ivory',key+'_side_'+str(x))
            shell.box(x,(y0+y1)/2,z+.64,.32,y1-y0-.56,.08,'trim')
        # Rear terrace edge abuts upper house, so no parapet there.
        for y in ([y0+.12,y1-.12] if key=='roof' else [y0+.12]):
            # Opening for the two-floor ladder only on upper roof, center front.
            if spec['style']=='terrace' and key=='roof' and y==y0+.12:
                for x in (-w/4-.25,w/4+.25):
                    shell.box(x,y,z,w/2-.50,.24,.64,'ivory',key+'_front_'+str(x))
            else:
                shell.box(0,y,z,w,.24,.64,'ivory',key+'_end_'+str(y))
                shell.box(0,y,z+.64,w,.32,.08,'trim')
    if spec['style']=='terrace':
        # Two modules form a 5.6 rise; intermediate exit is disabled in recipe metadata.
        for floor in range(2):
            add('ladder_floor_280','terrace_ladder_'+str(floor),(0,roof_front,terrace_z+floor*2.8))
        shell.route('terrace_ladder','ladder',[[0,roof_front-.64,terrace_z],[0,roof_front-.64,h],[0,roof_front+.64,h]],facing=[0,1,0],clearWidth=.68)
    if spec['bays']>=3:
        add('roof_pergola_240','pergola',(-w/2+1.6,d/2-1.65,h))
    add('roof_water_jar','jar',(w/2-.85,d/2-.85,h))
    add('roof_water_jar','jar_small',(w/2-1.55,d/2-.90,h))
    add('lamp_gas_wall','lamp',(-w/2+.70,-d/2,2.65))
    obj = shell.finish()
    obj['asset_id'] = shell.ident
    obj['source_status'] = 'NAVRH'
    export_selection(MODELS/(shell.ident+'.glb'),[obj])
    obj.parent = root
    recipe.insert(0,dict(id=shell.ident,asset=shell.ident,position=[0,0,0],quarterTurnsZ=0))
    selected = [root,*list(root.children)]
    export_selection(MODELS/(ident+'.glb'),selected)
    for component in root.children:
        if component.type=='MESH':
            component.data.calc_loop_triangles()
    triangles = sum(len(o.data.loop_triangles) for o in root.children if o.type=='MESH')
    houses[ident] = dict(name=spec['name'],floors=spec['floors'],width=w,depth=d,roofHeight=h,
        mesh='models/'+ident+'.glb',shell='models/'+shell.ident+'.glb',triangles=triangles,
        recipe=recipe,colliders=shell.colliders,walkable=shell.surfaces,traversal=shell.traversal,
        collisionPolicy='shell AABBs plus transformed component colliders; no whole-building box',
        status='NAVRH',position_status='unassigned_book_parcel',height_status='proposed',period='open')
    root.location = (*spec['xy'],0)
    return root


roots = [build_house(spec) for spec in SPECS]
props = new_root('Street dressing')
street_recipe = []
for y in (-3,5.5,16.5,25):
    child('lamp_gas_street','streetlamp_'+str(y),(.85,y,0),0,props,street_recipe)
    data = bpy.data.lights.new('Blue-green gas','POINT')
    data.color = (.10,.80,.72)
    data.energy = 45
    data.shadow_soft_size = .35
    obj = bpy.data.objects.new(data.name,data)
    scene.collection.objects.link(obj)
    obj.location = (.85,y,2.74)
for asset_id,xy in [('stall_market_canopy',(6,-6)),('fountain_octagonal',(-4,-6)),('planter_courtyard_palm',(3,-6)),('crate_braced',(8,-6.5)),('barrel_hooped',(9,-5.7))]:
    child(asset_id,asset_id,(*xy,0),0,props,street_recipe)
ground = Asset('presentation_ground')
ground.box(0,10,-.3,36,39,.27,'basalt')
for i in range(27):
    y = -8.5+i*1.42
    for j in range(25):
        x=-17.4+j*1.42
        ground.box(x,y,-.04,1.39,1.39,.04,'slab')
ground.finish()

manifest = dict(schema=1,status='NAVRH',unit='prototype_metre',up='+Z',gltfPositionFromAuthoring=['x','z','-y'],
    grid=dict(bayWidth=2.4,floorHeight=2.8),decision_ids=['GAME-010','GAME-012','GAME-013','GAME-014'],
    externalCatalog='../builder-kit/builder-catalog.json',modules=extras,houses=houses,
    example=dict(placements={s['id']:dict(position=[*s['xy'],0],quarterTurnsZ=0) for s in SPECS},
                 street=street_recipe,streetRoute=dict(points=[[-.6,-9,0],[-.6,28,0]],clearWidth=2.0,clearHeight=2.0)),
    notes=['No placement on the book map. Dimensions are prototype units.',
           'Interiors and engine controller are not implemented.',
           'Use house traversal for assembled terrace ladder, not individual ladder exit points.'])
(OUT/'medina-catalog.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

world = bpy.data.worlds.new('Medina sky')
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.31,.42,.59,1)
world.node_tree.nodes['Background'].inputs[1].default_value = .5
data = bpy.data.lights.new('Afternoon','SUN')
data.energy = 2.4
data.angle = .12
data.color = (1,.87,.69)
sun = bpy.data.objects.new('Afternoon',data)
scene.collection.objects.link(sun)
sun.rotation_euler = Vector((.7,1,-1.5)).to_track_quat('-Z','Y').to_euler()
data = bpy.data.lights.new('Sky fill','AREA')
data.energy = 1700
data.size = 18
light = bpy.data.objects.new('Sky fill',data)
scene.collection.objects.link(light)
light.location = (0,-8,24)
camera = bpy.data.objects.new('District overview',bpy.data.cameras.new('District overview'))
scene.collection.objects.link(camera)
scene.camera = camera
scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'JPEG'
scene.render.image_settings.quality = 94
scene.view_settings.view_transform = 'AgX'


def view(location,target,ortho=None,lens=28,width=1600,height=1200):
    direction = Vector(location)-Vector(target)
    camera.location = Vector(target)+direction.normalized()*max(direction.length,60) if ortho else location
    camera.rotation_euler = (Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.type = 'ORTHO' if ortho else 'PERSP'
    camera.data.ortho_scale = ortho or 20
    camera.data.lens = lens
    scene.render.resolution_x = width
    scene.render.resolution_y = height


view((45,-53,43),(0,10,7),ortho=53)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
bpy.ops.object.select_all(action='DESELECT')
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'darujhistan-medina.blend'),compress=True)
if '--render' in sys.argv:
    scene.render.filepath = str(OUT/'medina-overview.jpg')
    bpy.ops.render.render(write_still=True)
    view((.3,-9,2.1),(0,15,7.5),lens=21,width=1400,height=1400)
    scene.render.filepath = str(OUT/'medina-street.jpg')
    bpy.ops.render.render(write_still=True)
    view((-1.5,2.0,19),(-8.5,10,13),ortho=17,width=1400,height=1100)
    scene.render.filepath = str(OUT/'medina-terraces.jpg')
    bpy.ops.render.render(write_still=True)
print('MEDINA_COMPLETE',len(houses),'houses',len(extras),'new modules')
