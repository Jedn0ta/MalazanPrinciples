"""Deterministic exterior layout. Python 3.10+, standard library only.

Original map traces remain unchanged. Voronoi courts, gate positions, road widths,
grades and individual parcels are explicitly authored game adaptation.
"""
import collections, json, math, random, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CITY=ROOT.parent
sys.path.insert(0,str(CITY/'city-density'))
import plan_density as p
OLD=json.loads((CITY/'city-density/density-layout.json').read_text(encoding='utf-8'))
HAR=json.loads((CITY/'city-harbour/harbour-placements.json').read_text(encoding='utf-8'))
SEED=6120677

def clip(poly,nx,ny,d):
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        va=a[0]*nx+a[1]*ny-d;vb=b[0]*nx+b[1]*ny-d
        if va<=1e-8:out.append(a)
        if (va<0)!=(vb<0):
            t=va/(va-vb);out.append([a[k]+(b[k]-a[k])*t for k in (0,1)])
    return out

def nearest(q,a,b):
    l=sum((b[k]-a[k])**2 for k in (0,1))
    t=max(0,min(1,sum((q[k]-a[k])*(b[k]-a[k]) for k in (0,1))/l)) if l else 0
    return [a[k]+(b[k]-a[k])*t for k in (0,1)]

def organic_seeds(bb,rng,distance=83):
    """Isotropic Poisson-disc sites; no jittered world-axis lattice."""
    lo=[bb[0]-180,bb[1]-180];hi=[bb[2]+180,bb[3]+180]
    step=distance/math.sqrt(2);grid={};points=[];active=[]
    def key(q):return tuple(math.floor((q[k]-lo[k])/step) for k in (0,1))
    def add(q):grid[key(q)]=q;active.append(len(points));points.append(q)
    add([rng.uniform(lo[k],hi[k]) for k in (0,1)])
    while active:
        at=rng.randrange(len(active));centre=points[active[at]]
        for attempt in range(24):
            angle=rng.random()*math.tau;radius=distance*math.sqrt(1+3*rng.random())
            q=[centre[0]+radius*math.cos(angle),centre[1]+radius*math.sin(angle)]
            if not all(lo[k]<=q[k]<=hi[k] for k in (0,1)):continue
            ix,iy=key(q)
            if any(math.dist(q,grid[(x,y)])<distance for x in range(ix-2,ix+3) for y in range(iy-2,iy+3) if (x,y) in grid):continue
            add(q);break
        else:active.pop(at)
    return points

def main():
    rng=random.Random(SEED);bb=p.bounds(p.URBAN);sites=OLD['sites']
    roads=[];gates=[];ramps=[]
    for f in OLD['mapFeatures']:
        if f['kind'] in ('primary','secondary'):
            roads.append(dict(id=f['id'],points=f['points'],width=f['widthMProposal'],source='map',sourceId=f['sourceId']))
    # Exactly five lower trade ramps and twelve gates in each subsequent tier.
    for tier,count in ((0,5),(1,12),(2,12)):
        valid=[y for y in range(math.ceil(bb[1]),math.floor(bb[3]),5)
               if all(p.inside([p.tier_x(y,tier)+dx,y],p.URBAN) for dx in (-105,0,105))
               and p.coast_distance([p.tier_x(y,tier),y])>95]
        assert valid
        lo,hi=min(valid)+18,max(valid)-18
        for i in range(count):
            y=lo+(hi-lo)*(i+.5)/count
            x=p.tier_x(y,tier)
            ident=f'TRADE-{i+1:02d}' if tier==0 else f'GATE-{tier+1}-{i+1:02d}'
            angle=math.atan2(rng.uniform(-30,30),330)
            pts=[[x-180,y-math.tan(angle)*180],[x,y],[x+180,y+math.tan(angle)*180]]
            width=9 if tier==0 else 6.5
            roads.append(dict(id=ident,points=pts,width=width,source='proposal'))
            rec=dict(id=ident,tier=tier+1,position=[x,y],angle=angle,width=width,points=pts,status='NAVRH')
            (ramps if tier==0 else gates).append(rec)
    # Source streets have priority; proposed courts have no preferred compass axis.
    seeds=organic_seeds(bb,rng)
    cells=[];edgekeys=set()
    for i,c in enumerate(seeds):
        if not p.inside(c,p.URBAN):continue
        poly=[[c[0]-180,c[1]-180],[c[0]+180,c[1]-180],[c[0]+180,c[1]+180],[c[0]-180,c[1]+180]]
        for j,q in enumerate(seeds):
            if i==j or math.dist(c,q)>290:continue
            nx,ny=q[0]-c[0],q[1]-c[1]
            poly=clip(poly,nx,ny,(q[0]**2+q[1]**2-c[0]**2-c[1]**2)/2)
            if not poly:break
        if len(poly)<3:continue
        bid=f'COURT-{len(cells)+1:03d}'
        cells.append(dict(id=bid,centre=c,polygon=poly,buildingIds=[]))
        for a,b in zip(poly,poly[1:]+poly[:1]):
            key=tuple(sorted((tuple(round(x,2) for x in a),tuple(round(x,2) for x in b))))
            if key in edgekeys or math.dist(a,b)<4:continue
            edgekeys.add(key)
            # Keep continuous runs inside the urban outline, using short samples.
            n=max(1,math.ceil(math.dist(a,b)/4));run=[]
            for j in range(n+1):
                q=[a[k]+(b[k]-a[k])*j/n for k in (0,1)]
                if p.inside(q,p.URBAN):run.append(q)
                elif len(run)>1:
                    roads.append(dict(id=f'LANE-{len(roads):04d}',points=[run[0],run[-1]],width=3.6,source='proposal'));run=[]
                else:run=[]
            if len(run)>1:roads.append(dict(id=f'LANE-{len(roads):04d}',points=[run[0],run[-1]],width=3.6,source='proposal'))
    # Link landmark front courts to the road network before allocating any houses.
    for site in sites:
        c=site['position'][:2]
        candidates=[(math.dist(c,nearest(c,a,b)),nearest(c,a,b)) for r in roads for a,b in zip(r['points'],r['points'][1:])]
        _,q=min(candidates)
        if math.dist(c,q)>1:roads.append(dict(id='ACCESS-'+site['id'],points=[c,q],width=4.2,source='proposal'))
    index=p.Spatial();barriers=p.Spatial()
    for r in roads:
        for a,b in zip(r['points'],r['points'][1:]):index.add((a,b,r['width']/2+.8,r['id']),p.bounds([a,b],r['width']/2+1))
    for f in OLD['mapFeatures']:
        if f['kind']=='wall':
            for a,b in zip(f['points'],f['points'][1:]):barriers.add((a,b,3.8,f['id']),p.bounds([a,b],4))
    def height(q):
        x,y=q;h=5.
        near=min((p.distance(q,a,b) for a,b,w,n in index.query([x-40,y-40,x+40,y+40])),default=1000)
        weight=1-p.smooth((near-7)/22)
        for i,delta in enumerate((16,18,22)):
            boundary=p.tier_x(y,i)
            narrow=p.smooth((x-boundary+25)/50)
            ramp=p.smooth((x-boundary+175)/350)
            h+=delta*((1-weight)*narrow+weight*ramp)
        h=.8+(h-.8)*p.smooth(p.coast_distance(q)/130)
        mx,my=p.position([1075,613]);h+=10*math.exp(-((x-mx)**2+(y-my)**2)/(2*110**2))
        return h
    placed=p.Spatial();buildings=[];reject=collections.Counter()
    for row in HAR['warehouses']:placed.add(row,p.bounds(row['footprint']))
    def allowed(poly):
        if not all(p.inside(q,p.URBAN) for q in poly):return 'outside'
        for site in sites:
            q=site['position'][:2]
            if p.inside(q,poly) or min(p.distance(q,a,b) for a,b in zip(poly,poly[1:]+poly[:1]))<site['reservationRadiusMProposal']:return 'landmark'
        for a,b,w,n in index.query(p.bounds(poly,12))+barriers.query(p.bounds(poly,12)):
            if p.inside(a,poly) or p.inside(b,poly) or min(p.segment_distance(a,b,c,d) for c,d in zip(poly,poly[1:]+poly[:1]))<w:return 'route'
        if any(abs(q[0]-p.tier_x(q[1],t))<7 for q in poly for t in (1,2)):return 'tier-wall'
        if any(p.overlaps(poly,b['footprint']) for b in placed.query(p.bounds(poly))):return 'overlap'
        return None
    # Allocate observed street frontages BEFORE proposed courtyard infill.
    for road in [r for r in roads if r['source']=='map']:
        for a,b in zip(road['points'],road['points'][1:]):
            length=math.dist(a,b)
            if length<20:continue
            tx,ty=(b[0]-a[0])/length,(b[1]-a[1])/length
            for j in range(int(length/20)):
                t=(j+.5)/int(length/20)
                for side in (-1,1):
                    nx,ny=-ty*side,tx*side;w=rng.uniform(12,18);depth=rng.uniform(13,20)
                    offset=road['width']/2+1.6+depth/2
                    c=[a[0]+(b[0]-a[0])*t+nx*offset,a[1]+(b[1]-a[1])*t+ny*offset]
                    angle=math.atan2(ty*side,tx*side);foot=p.rect(c,w,depth,angle)
                    if allowed(foot):continue
                    zs=[height(q) for q in foot]
                    if max(zs)-min(zs)>5:continue
                    district=p.district(c);floors=rng.choice(p.DISTRICTS[district]['floors'])
                    door=[c[0]-nx*depth/2,c[1]-ny*depth/2]
                    lane=[door[0]-nx*2.6,door[1]-ny*2.6]
                    cell=min(cells,key=lambda x:math.dist(c,x['centre']))
                    row=dict(id=f'CITY-M2-{len(buildings)+1:05d}',block=cell['id'],district=district,type='street_frontage',
                             frontageSource='map',frontageRoad=road['id'],frontageSegment=[a,b],
                             position=c+[max(zs)+.08],width=w,depth=depth,angle=angle,footprint=foot,floors=floors,
                             roof=rng.choice(['flat','flat','flat','vault','gable']),tone=rng.randrange(8),heightScale=rng.uniform(.96,1.04),
                             door=door+[height(door)+.08],access=[lane,door],status='NAVRH')
                    buildings.append(row);cell['buildingIds'].append(row['id']);placed.add(row,p.bounds(foot))
    for cell in cells:
        poly=cell['polygon']
        for a,b in zip(poly,poly[1:]+poly[:1]):
            length=math.dist(a,b)
            if length<14:continue
            tx,ty=(b[0]-a[0])/length,(b[1]-a[1])/length
            nx,ny=-ty,tx
            # The houses face out onto the Voronoi lane, leaving a varied inner court.
            count=max(1,int((length-8)/rng.uniform(14,19)))
            cuts=[4]+[4+(length-8)*j/count+rng.uniform(-1.5,1.5) for j in range(1,count)]+[length-4]
            for l,r in zip(cuts,cuts[1:]):
                width=r-l-1.0;depth=rng.uniform(14,23);offset=2.8+depth/2
                c=[a[0]+tx*(l+r)/2+nx*offset,a[1]+ty*(l+r)/2+ny*offset]
                # Local X is street frontage; local -Y is the entrance side.
                angle=math.atan2(ty,tx);foot=p.rect(c,width,depth,angle)
                if not all(p.inside(q,poly) for q in foot):reject['court-corner']+=1;continue
                reason=allowed(foot)
                if reason:reject[reason]+=1;continue
                zs=[height(q) for q in foot]
                if max(zs)-min(zs)>6:reject['slope']+=1;continue
                district=p.district(c);floors=rng.choice(p.DISTRICTS[district]['floors'])
                roof=rng.choices(['flat','vault','gable','pavilion'],[72,11,11,6])[0]
                door=[a[0]+tx*(l+r)/2+nx*2.8,a[1]+ty*(l+r)/2+ny*2.8]
                lane=[a[0]+tx*(l+r)/2,a[1]+ty*(l+r)/2]
                typ='courtyard_residence' if district=='estates' else 'mixed_tenement'
                if p.coast_distance(c)<100:typ='warehouse';floors=rng.choice([2,3])
                elif rng.random()<.14:typ='workshop'
                row=dict(id=f'CITY-M2-{len(buildings)+1:05d}',block=cell['id'],district=district,type=typ,
                         frontageSource='proposed lane',frontageSegment=[a,b],
                         position=c+[max(zs)+.08],width=width,depth=depth,angle=angle,footprint=foot,
                         floors=floors,roof=roof,tone=rng.randrange(8),heightScale=rng.uniform(.96,1.04),
                         door=door+[height(door)+.08],access=[lane,door],status='NAVRH')
                buildings.append(row);cell['buildingIds'].append(row['id']);placed.add(row,p.bounds(foot))
    for s in sites:s['position'][2]=height(s['position'][:2])+.1
    for g in gates+ramps:g['position'].append(height(g['position'])+.08)
    # Retain exactly the map-anchored harbour and warehouses, not the old block grid.
    doc=dict(schemaVersion=1,status='NAVRH',seed=SEED,layoutRevision='medina-map-frontage-2',sourceCommit='018f9700dda2a2591a9f308b49a5c9360cf14e32',
             coordinates=OLD['coordinateSystem'],urbanBoundary=OLD['urbanBoundary'],mapFeatures=OLD['mapFeatures'],
             coast=OLD['coast'],sites=sites,roads=roads,gates=gates,tradeRamps=ramps,blocks=cells,buildings=buildings,
             counts=dict(ordinaryBuildings=len(buildings),harbourWarehouses=len(HAR['warehouses']),courts=len(cells),
                         woodenTierGates=12,ironTierGates=12,tradeRamps=5),
             limits=['Exterior city model; no furnished interiors or crowd simulation.',
                     'Map coordinates and source anchors retained; metric calibration and story period remain unverified.',
                     'Proposed local streets are not a claim to reconstruct all 20000 book alleys.'])
    (ROOT/'city-layout.json').write_text(json.dumps(doc,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    print(json.dumps(dict(**doc['counts'],rejected=dict(reject)),indent=2))

def load_height(doc):
    """The same grade used by the layout, terrain, streets and access steps."""
    index=p.Spatial()
    for r in doc['roads']:
        for a,b in zip(r['points'],r['points'][1:]):index.add((a,b),p.bounds([a,b],35))
    mx,my=p.position([1075,613])
    def height(q):
        x,y=q[:2];h=5.
        near=min((p.distance((x,y),a,b) for a,b in index.query([x-40,y-40,x+40,y+40])),default=1000)
        weight=1-p.smooth((near-7)/22)
        for i,delta in enumerate((16,18,22)):
            boundary=p.tier_x(y,i)
            h+=delta*((1-weight)*p.smooth((x-boundary+25)/50)+weight*p.smooth((x-boundary+175)/350))
        h=.8+(h-.8)*p.smooth(p.coast_distance((x,y))/130)
        return h+10*math.exp(-((x-mx)**2+(y-my)**2)/(2*110**2))
    original=height
    krul=next(s['position'][:2] for s in doc['sites'] if s['id']=='krul_temple')
    majesty=next(s['position'][:2] for s in doc['sites'] if s['id']=='majesty_hall')
    def relief(q):
        x,y=q[:2];coast=p.coast_distance((x,y));fade=p.smooth((coast-65)/220)
        # Source passages establish relative tiers and hills, not these dimensions.
        # Preserve quay elevation; make the inland rise and individual hills legible.
        hills=40*math.exp(-((x-krul[0])**2+(y-krul[1])**2)/(2*210**2))
        hills+=64*math.exp(-((x-majesty[0])**2+(y-majesty[1])**2)/(2*265**2))
        rolling=(7*math.sin(x/235+.4)*math.cos(y/310)+5*math.sin(y/170+x/410))*min(1,max(0,(original(q)-5)/20))
        rolling+=2+1.5*math.sin(x/280)*math.cos(y/310)
        return original(q)+fade*(.65*max(0,original(q)-5)+hills+rolling)
    return relief

if __name__=='__main__':main()
