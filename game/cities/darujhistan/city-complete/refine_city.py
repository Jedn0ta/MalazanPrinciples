"""User-approved art direction: existing medina assets and an irregular diorama.
Only game adaptation choices; source map XY and landmark anchors are retained.
"""
import collections, json, math, random
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CATALOG=ROOT.parent/'assets/medina/medina-catalog.json'
MAP_XY_SCALE=.65

def house_catalog():
    raw=json.loads(CATALOG.read_text(encoding='utf-8'))['houses'];result={k:dict(v,sourceModel=k,runtimeSource='../assets/medina/'+v['mesh']) for k,v in raw.items()}
    for base,levels in [('medina_storehouse',1),('medina_storehouse',2),('medina_arcade_house',2),('medina_merchant_house',2),('medina_merchant_house',3),('medina_corner_house',3)]:
        name=base+'_low'+str(levels);spec=dict(raw[base]);spec.update(sourceModel=base,sourceRoofHeight=spec['roofHeight'],floors=levels,roofHeight=levels*2.8,runtimeSource='../city-complete/house-models/'+name+'.glb',derivedLowerVariant=True)
        result[name]=spec
    return result

def hull(points):
    points=sorted(set(tuple(p[:2]) for p in points))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def half(ps):
        out=[]
        for p in ps:
            while len(out)>1 and cross(out[-2],out[-1],p)<=0:out.pop()
            out.append(p)
        return out
    return half(points)[:-1]+half(points[::-1])[:-1]

def adapt_layout(doc,p):
    catalog=house_catalog();rng=random.Random(612060314)
    prototypes=['medina_storehouse_low1','medina_storehouse_low2','medina_arcade_house_low2','medina_merchant_house_low2','medina_merchant_house_low3','medina_corner_house_low3','medina_arcade_house','medina_storehouse']
    counts=collections.Counter()
    for b in doc['buildings']:
        if 'reservedParcel' in b:
            b['footprint']=b['reservedParcel'];b['width']=b['reservedWidth'];b['depth']=b['reservedDepth']
        b['reservedParcel']=b['footprint'];b['reservedWidth']=b['width'];b['reservedDepth']=b['depth']
        weights=[8,13,20,20,23,12,2,2]
        if p.coast_distance(b['position'])<145:weights=[65,25,5,0,5,0,0,0]
        model=rng.choices(prototypes,weights)[0]
        spec=catalog[model];scale=rng.uniform(.96,1.04)
        # Preserve physical window/storey proportions with UNIFORM scale only.
        # The doorway remains on the existing lane; leftover depth is a courtyard.
        scale=min(scale,(b['width']*MAP_XY_SCALE-.5)/(spec['width']+1.3),(b['depth']*MAP_XY_SCALE-.5)/(spec['depth']+1.3))
        b.update(asset=model,assetSource=spec['runtimeSource'],floors=spec['floors'],
                 roof='terrace' if model=='medina_terrace_house' else 'flat',
                 width=spec['width']*scale/MAP_XY_SCALE,depth=spec['depth']*scale/MAP_XY_SCALE,heightScale=scale,
                 modelScale=scale,roofHeight=spec['roofHeight']*scale,architecture='approved-medina-asset')
        nx,ny=-math.sin(b['angle']),math.cos(b['angle'])
        b['position'][:2]=[b['door'][0]+nx*b['depth']/2,b['door'][1]+ny*b['depth']/2]
        b['footprint']=p.rect(b['position'],b['width'],b['depth'],b['angle'])
        counts[model]+=1
    points=list(doc['urbanBoundary'])
    for f in doc['mapFeatures']:
        if f['kind'] in ('island','mole'):points.extend(f['points'])
    core=hull(points)
    outline=hull([(x+240*math.cos(t*math.tau/48),y+240*math.sin(t*math.tau/48)) for x,y in core for t in range(48)])
    doc['playableOutline']=[list(p) for p in outline]
    doc['worldXYScale']=MAP_XY_SCALE
    doc['refinement']={'status':'USER_DIRECTION_2026_12_06','architecture':'Tunisian medina / existing authored assets',
                       'models':dict(counts),'uniformScaleOnly':True,'outline':'Rounded offset hull of city, harbour and island; proposed cutout, not a map claim',
                       'terrain':'Four rising districts with rolling ground and distinct inner hills; proposed elevations'}
    return doc

def import_medina_lods(scene,collection,lod_ratio=.14):
    import bpy
    from mathutils import Matrix
    import bmesh
    catalog=house_catalog();models={};statistics={}
    for ident,spec in catalog.items():
        before=set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(CATALOG.parent/spec['mesh']))
        imported=set(bpy.data.objects)-before;imported_names=[o.name for o in imported];meshes=[o for o in imported if o.type=='MESH']
        bpy.context.view_layer.update();bpy.ops.object.select_all(action='DESELECT')
        for ob in meshes:
            matrix=ob.matrix_world.copy();ob.parent=None;ob.matrix_world=matrix;ob.select_set(True)
        bpy.context.view_layer.objects.active=meshes[0];bpy.ops.object.join();merged=bpy.context.view_layer.objects.active
        # Bake the source transforms into prototype geometry at the authored origin.
        merged.data.transform(merged.matrix_world);merged.matrix_world=Matrix.Identity(4)
        if spec.get('derivedLowerVariant'):
            # Remove whole upper storeys. Keep the original floor spacing, door and
            # window dimensions, UVs and roof furniture; do not squash the facade.
            original=merged.data;parts=[]
            for role,z,clear_inner,clear_outer in [('base',spec['roofHeight']-.18,False,True),('roof',spec['sourceRoofHeight']-.18,True,False)]:
                bm=bmesh.new();bm.from_mesh(original)
                bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.00001,plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=clear_inner,clear_outer=clear_outer)
                if role=='roof':
                    for v in bm.verts:v.co.z-=spec['sourceRoofHeight']-spec['roofHeight']
                mesh=bpy.data.meshes.new(ident+' '+role)
                for material in original.materials:mesh.materials.append(material)
                bm.to_mesh(mesh);bm.free();mesh.update();part=bpy.data.objects.new(ident+' '+role,mesh);scene.collection.objects.link(part);parts.append(part)
            bpy.ops.object.select_all(action='DESELECT')
            for part in parts:part.select_set(True)
            bpy.context.view_layer.objects.active=parts[0];bpy.ops.object.join();low=bpy.context.view_layer.objects.active
            merged.data=low.data;bpy.data.objects.remove(low,do_unlink=True)
            if lod_ratio<1:
                out=ROOT/'house-models'/f'{ident}.glb';out.parent.mkdir(exist_ok=True)
                bpy.ops.object.select_all(action='DESELECT');merged.select_set(True);bpy.context.view_layer.objects.active=merged
                merged.name=ident
                bpy.ops.export_scene.gltf(filepath=str(out),use_selection=True,export_format='GLB',export_extras=False,export_cameras=False,export_lights=False)
                imported_names.append(ident)
        merged.data.calc_loop_triangles();full=len(merged.data.loop_triangles)
        # Medium-distance city representation retains authored silhouette, openings,
        # UV and materials. Full editable recipes/GLBs remain the close-up asset.
        if lod_ratio<1:
            # Keep small rooftop structures intact. Global decimation can remove
            # pergola uprights while leaving a floating beam above the roof.
            original=merged.data;roof_mesh=bpy.data.meshes.new(ident+' protected roof')
            for role in ('facade','roof'):
                bm=bmesh.new();bm.from_mesh(original)
                protected=lambda face:max(v.co.z for v in face.verts)>=spec['roofHeight']-.20
                remove=[face for face in bm.faces if protected(face)==(role=='facade')]
                bmesh.ops.delete(bm,geom=remove,context='FACES')
                target=roof_mesh if role=='roof' else bpy.data.meshes.new(ident+' simplified facade')
                for material in original.materials:target.materials.append(material)
                bm.to_mesh(target);bm.free();target.update()
                if role=='facade':merged.data=target
            dec=merged.modifiers.new('City distance LOD from authored medina','DECIMATE');dec.ratio=lod_ratio;dec.use_collapse_triangulate=True
            bpy.ops.object.modifier_apply(modifier=dec.name)
            roof_ob=bpy.data.objects.new(ident+' roof detail',roof_mesh);scene.collection.objects.link(roof_ob)
            bpy.ops.object.select_all(action='DESELECT');merged.select_set(True);roof_ob.select_set(True)
            bpy.context.view_layer.objects.active=merged;bpy.ops.object.join()
        merged.data.name=('Medina LOD1 ' if lod_ratio<1 else 'Medina LOD0 ')+ident;merged.data.calc_loop_triangles()
        models[ident]=merged.data;statistics[ident]={'sourceTriangles':full,'cityLodTriangles':len(merged.data.loop_triangles),
            'source':spec['runtimeSource'],'sourceModel':spec['sourceModel'],'floors':spec['floors'],'uniformScaleOnly':True}
        for name in imported_names:
            ob=bpy.data.objects.get(name)
            if ob is not None:bpy.data.objects.remove(ob,do_unlink=True)
    for img in bpy.data.images:
        if img.source=='FILE' and img.has_data:
            if not img.packed_file:img.pack()
            img.filepath='//'+Path(img.filepath).name
    if lod_ratio<1:(ROOT/'architecture-catalog.json').write_text(json.dumps(statistics,indent=2)+'\n',encoding='utf-8')
    return models,statistics

def import_single_asset(path):
    import bpy
    from mathutils import Matrix
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(path));objects=set(bpy.data.objects)-before
    names=[o.name for o in objects];meshes=[o for o in objects if o.type=='MESH'];bpy.context.view_layer.update();bpy.ops.object.select_all(action='DESELECT')
    for ob in meshes:
        matrix=ob.matrix_world.copy();ob.parent=None;ob.matrix_world=matrix;ob.select_set(True)
    bpy.context.view_layer.objects.active=meshes[0];bpy.ops.object.join();ob=bpy.context.view_layer.objects.active;data=ob.data
    data.transform(ob.matrix_world);ob.matrix_world=Matrix.Identity(4)
    for name in names:
        obj=bpy.data.objects.get(name)
        if obj is not None:bpy.data.objects.remove(obj,do_unlink=True)
    for image in bpy.data.images:
        if image.source=='FILE' and image.has_data:
            if not image.packed_file:image.pack()
            image.filepath='//'+Path(image.filepath).name
    return data

def cut_ground(ground,outline):
    """Clip triangles to a convex rounded outline without moving interior vertices."""
    import bpy
    from mathutils import Vector
    ground.data.calc_loop_triangles();vertices=[];faces=[];lookup={};edges=collections.Counter()
    def add(q):
        key=tuple(round(float(v),5) for v in q)
        if key not in lookup:lookup[key]=len(vertices);vertices.append(tuple(q))
        return lookup[key]
    for tri in ground.data.loop_triangles:
        polygon=[tuple(ground.data.vertices[i].co) for i in tri.vertices]
        for a,b in zip(outline,outline[1:]+outline[:1]):
            if not polygon:break
            result=[]
            for u,v in zip(polygon,polygon[1:]+polygon[:1]):
                du=(b[0]-a[0])*(u[1]-a[1])-(b[1]-a[1])*(u[0]-a[0]);dv=(b[0]-a[0])*(v[1]-a[1])-(b[1]-a[1])*(v[0]-a[0])
                if du>=-1e-7:result.append(u)
                if (du<0)!=(dv<0):
                    t=du/(du-dv);result.append(tuple(u[k]+(v[k]-u[k])*t for k in range(3)))
            polygon=result
        if len(polygon)<3:continue
        ids=[add(q) for q in polygon]
        for j in range(1,len(ids)-1):
            f=(ids[0],ids[j],ids[j+1])
            if len(set(f))<3:continue
            if (Vector(vertices[f[1]])-Vector(vertices[f[0]])).cross(Vector(vertices[f[2]])-Vector(vertices[f[0]])).length<1e-6:continue
            faces.append(f)
    mesh=bpy.data.meshes.new('Irregular cutout terrain with inner hills');mesh.from_pydata(vertices,[],faces);mesh.update()
    for material in ground.data.materials:mesh.materials.append(material)
    ground.data=mesh
    # Dark, finite cut sides make the extent legible without a rectangular base.
    for f in faces:
        for a,b in zip(f,f[1:]+f[:1]):edges[tuple(sorted((a,b)))]+=1
    skirts=[]
    for (a,b),count in edges.items():
        if count!=1:continue
        u,v=vertices[a],vertices[b]
        # Shoreline stays a shoreline; sides are only on the outside cut boundary.
        if min(abs((q[0]-p[0])*(u[1]-p[1])-(q[1]-p[1])*(u[0]-p[0]))/max(.001,math.dist(p,q)) for p,q in zip(outline,outline[1:]+outline[:1]))<.02:
            start=len(vertices);vertices.extend([u,v,(v[0],v[1],-18),(u[0],u[1],-18)]);skirts.append((start,start+1,start+2,start+3))
    side=bpy.data.meshes.new('Irregular terrain cut sides');side.from_pydata(vertices,[],skirts);side.update()
    for material in ground.data.materials:side.materials.append(material)
    return side
