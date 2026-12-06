"""Derive provisional parcels from existing map observations; never changes the trace."""
import json,math,sys,html
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CITY=ROOT.parent.parent
sys.path.insert(0,str(CITY/'city-foundation'))
from map_geometry import load_map
layout=json.loads((CITY/'city-foundation/layout.json').read_text(encoding='utf-8'))
trace,online,lines,shore,observations=load_map(CITY/'city-foundation',layout)
controls=json.loads((CITY/'maps/control-points.json').read_text(encoding='utf-8'))['points']
points={p['id']:dict(point=[p['x'],p['y']],sourceId=trace['sourceId']) for p in controls}
points.update(observations)
origin=layout['modelTransform']['originPx'];unit=layout['modelTransform']['modelUnitsPerPixel']
ex=trace['northArrowPx']['tip'][0]-trace['northArrowPx']['base'][0]
ey=trace['northArrowPx']['base'][1]-trace['northArrowPx']['tip'][1];norm=math.hypot(ex,ey)

def position(p):
    x,y=p[0]-origin[0],origin[1]-p[1]
    return [(x*ey-y*ex)*unit/norm,(x*ex+y*ey)*unit/norm]

def height(p):
    hills=[(1075,613,4.,43),(1086,742,2.7,36),(1061,776,2.,32),(993,825,1.35,65),(696,948,1.25,117),(441,876,.95,70)]
    return .28+sum(h*math.exp(-.5*((p[0]-x)**2+(p[1]-y)**2)/r**2) for x,y,h,r in hills)

def angle(deg):
    a=math.radians(deg);x,y=position([origin[0]+math.cos(a),origin[1]+math.sin(a)])
    return math.atan2(y,x)

def segment(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];dd=dx*dx+dy*dy
    if dd==0:return math.dist(p,a)
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/dd))
    return math.dist(p,[a[0]+t*dx,a[1]+t*dy])

specs=[
 ('krul_temple','K’rulův chrám a zvonice','map-poi-08',None,19,.24,[4.9,4.7],'hill-anchor; parcel proposed',['ENV-GOTM-179','ENV-GOTM-181']),
 ('phoenix_inn','Phoenix Inn','map-poi-04',None,-20,.27,[4.2,4.4],'approximate-map-symbol',['ENV-GOTM-188','ENV-GOTM-532']),
 ('hinter_tower','Hinterova věž','map-poi-13',None,16,.26,[4.1,4.6],'approximate-map-symbol',['ENV-GOTM-239','ENV-GOTM-240','ENV-GOTM-241']),
 ('baruk_estate','Barukovo sídlo','map-poi-11',None,26,1,[4.4,4.4],'approximate-map-symbol',['ENV-GOTM-667']),
 ('simtal_estate','Sídlo paní Simtal','map-poi-12',None,26,1,[5.0,5.0],'approximate-map-symbol',[]),
 ('orr_estate','Sídlo Orrovy rodiny','map-poi-09',None,26,1,[4.6,4.6],'approximate-map-symbol',[]),
 ('darle_estate','Sídlo D’Arleů',None,[1068,716],19,1,[4.1,4.2],'text-relation-only; provisional parcel',['ENV-GOTM-176','ENV-GOTM-177','ENV-GOTM-179']),
 ('despot_barbican','Despotův barbakan','map-poi-07',None,28,1,[3.2,2.0],'approximate-map-symbol',['ENV-GOTM-191']),
 ('majesty_hall','Majesty Hall / městská rada','map-poi-06',None,28,1,[6.0,5.0],'hill-anchor; parcel proposed',['ENV-GOTM-191']),
 ('quips_bar','Quipův bar','map-poi-03',None,-20,1,[3.0,2.6],'approximate-map-symbol',['ENV-GOTM-372','ENV-GOTM-373']),
 ('harbour_warehouses','Přístavní sklady a obchodní dvůr',None,[600,769],35,1,[8,5],'game-proposed-zone',['ENV-GOTM-406']),
 ('goldsmith_round','Zlatnické krámy / White Gold’s Round',None,[990,830],16,1,[9,9],'text-linked surrounding zone; not an extra building',['ENV-GOTM-239']),
 ('lakefront_market','Tržiště u Second Tier Wall',None,[818,818],35,1,[7,4],'text-linked zone; exact parcel unresolved',['ENV-GOTM-366']),
 ('gadrobi_workshops','Dílny a vozové dvory',None,[529,828],35,1,[7,5],'game-proposed-zone',[])]
manifest=json.loads((ROOT/'landmarks.json').read_text(encoding='utf-8'))
rows=[]
for ident,label,pid,point,heading,scale,reserve,status,sources in specs:
    observed=points[pid]['point'] if pid else point;xy=position(observed)
    source={'sourceId':points[pid]['sourceId'],'pointId':pid,'registeredPagePx':observed} if pid else None
    if pid in {p['id'] for p in online['pointObservations']}:
        source['originalOnlinePreviewPx']=next(p['point'] for p in online['pointObservations'] if p['id']==pid)
    elif pid:source['originalPagePx']=observed
    rot=0.0 if ident=='phoenix_inn' else angle(heading)
    if ident in manifest['assets']:
        b=manifest['assets'][ident]['lods'][0]['bounds'];lo,hi=b['min'],b['max']
        corners=[(x*scale,y*scale) for x,y in [(lo[0],lo[1]),(hi[0],lo[1]),(hi[0],hi[1]),(lo[0],hi[1])]]
    else:corners=[(x*reserve[0]/2,y*reserve[1]/2) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    # Model marker can lie over a road. Choose a close free parcel, explicitly a proposal.
    roads=[(l['id'],position(a),position(b),.92 if l['kind']=='primary' else .58) for l in lines.values() if l['kind'] in ('primary','secondary') for a,b in zip(l['points'],l['points'][1:])]
    def poly_at(dx,dy):return [[xy[0]+dx+x*math.cos(rot)-y*math.sin(rot),xy[1]+dy+x*math.sin(rot)+y*math.cos(rot)] for x,y in corners]
    def road_conflicts(poly):
        # Exact segment/convex-polygon clearance; sparse samples miss short crossings.
        def cross(a,b,p):return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        edges=list(zip(poly,poly[1:]+poly[:1]))
        def inside(p):
            signs=[cross(a,b,p) for a,b in edges]
            return min(signs)>=-1e-9 or max(signs)<=1e-9
        def distance(a,b,c,d):
            if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:return 0
            return min(segment(a,c,d),segment(b,c,d),segment(c,a,b),segment(d,a,b))
        return sorted({name for name,a,b,w in roads if inside(a) or inside(b) or any(distance(a,b,c,d)<w for c,d in edges)})
    dx=dy=0
    if ident in manifest['assets']:
        options=sorted([(i*.5,j*.5) for i in range(-9,10) for j in range(-9,10)],key=lambda p:p[0]**2+p[1]**2)
        free=[p for p in options if not road_conflicts(poly_at(*p))]
        assert free, f'No road-clear proposed parcel for {ident}'
        dx,dy=free[0]
    polygon=poly_at(dx,dy)
    z=height(observed)
    row={'id':ident,'label':label,'status':'NAVRH','priority':1 if ident in manifest['assets'] else 2,
         'sourceAnchor':source,'proposedPagePx':None if pid else observed,'positionStatus':status,
         'authoringPosition':[round(xy[0]+dx,5),round(xy[1]+dy,5),round(z,5)],
         'anchorModelXY':xy,'proposalOffsetModelXY':[dx,dy],'rotationZRadians':rot,'scale':scale,
         'reservationPolygonXY':polygon,'roadConflicts':road_conflicts(polygon),
         'modelState':'prototype-built' if ident in manifest['assets'] else 'reserved-only',
         'sourceEvidence':sources,'periodCompatibility':'unreviewed; map from TtH, early-book text references',
         'heightStatus':'proposed terrain function; no measured elevation'}
    row['gltfPosition']=[row['authoringPosition'][0],z,-row['authoringPosition'][1]]
    rows.append(row)
out={'schemaVersion':1,'status':'NAVRH','unit':'arbitrary-model-unit','north':'+Y','up':'+Z',
     'metricCalibration':None,'modelTransform':layout['modelTransform'],
     'northArrowPx':trace['northArrowPx'],'sourceBranchCommit':'d86271a1522efb2eadd4f0f1dcfda26d478106d4',
     'notes':['Map symbols do not establish footprints.','Offsets and all headings, dimensions and heights are game proposals.',
              'Reserved zones may overlap streets; only the three built parcels are cleared against traced roads.',
              'White Gold’s Round is a ring around Hinter, not a second building on top of it.',
              'D’Arle placement is provisional; the avenue itself needs a reviewed trace.',
              'The Gaussian base terrain is still a placeholder; GotM four-tier topology is queued.'],
     'placements':rows}
(ROOT/'placements.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Original diagram based on traced polylines, no scanned map or book image.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1550" height="1040" viewBox="0 0 1550 1040">',
 '<rect width="1550" height="1040" fill="#101e27"/>',
 '<style>text{font-family:Arial,sans-serif;fill:#e2e8eb} .s{font-size:15px}.n{font-size:14px;font-weight:bold}</style>',
 '<text x="45" y="46" font-size="28">DARUJHISTAN · plán dominant a navazujících bloků</text>',
 '<text x="45" y="74" class="s">NÁVRH · sever nahoře · neověřené měřítko · mapové značky ≠ přesné parcely</text>']
def screen(p):return (500+p[0]*3.35,535-p[1]*3.35)
def enc(poly):return ' '.join('%.2f,%.2f'%screen(p) for p in poly)
for l in lines.values():
    color={'shore':'#4f9fae','wall':'#ac9b82','primary':'#c6b996','secondary':'#687176','mole':'#a0b9bd','island':'#4f9fae'}[l['kind']]
    svg.append(f'<polyline points="{enc([position(p) for p in l["points"]])}" fill="none" stroke="{color}" stroke-width="{3 if l["kind"] in ("wall","shore") else 1.5}"/>')
for i,row in enumerate(rows,1):
    built=row['modelState']=='prototype-built';color='#86d6bc' if built else '#e6b56c'
    svg.append(f'<polygon points="{enc(row["reservationPolygonXY"])}" fill="{color}" fill-opacity=".20" stroke="{color}"/>')
    x,y=screen(row['authoringPosition'][:2]);ax,ay=screen(row['anchorModelXY'])
    svg.append(f'<path d="M {ax},{ay} L {x},{y}" stroke="white"/><circle cx="{ax}" cy="{ay}" r="2" fill="white"/>')
    # Numbers use radial displacement to keep the dense Estate District legible.
    tx=x+(i%3-1)*21;ty=y-16-(i%2)*17
    svg.append(f'<path d="M{x},{y} L{tx},{ty}" stroke="{color}"/><circle cx="{tx}" cy="{ty}" r="11" fill="#15242c" stroke="{color}"/><text x="{tx}" y="{ty+5}" text-anchor="middle" class="n">{i}</text>')
    yy=130+(i-1)*53
    svg.append(f'<circle cx="1034" cy="{yy}" r="12" fill="{color}"/><text x="1034" y="{yy+5}" text-anchor="middle" fill="#10202a" class="n">{i}</text><text x="1057" y="{yy+5}" font-size="17">{html.escape(row["label"])}</text>')
    svg.append(f'<text x="1057" y="{yy+25}" class="s">'+('Model v první sadě' if built else 'Rezervace / další etapa')+'</text>')
svg+=['<path d="M60 170V110l-6 14m6-14 6 14" stroke="#fff" fill="none"/><text x="55" y="100">N</text>',
 '<text x="45" y="960" class="s">Bílý bod: mapová značka. Barevná parcela: herní návrh; zelená = vytvořený model, okrová = rezervace.</text>',
 '<text x="45" y="989" class="s">Zdroj: vlastní přepis MAP-TTH-DARU-01 a MAP-DARU-ONLINE-02. Dějová shoda mezi knihami není automatická.</text>','</svg>']
(ROOT/'placement-plan.svg').write_text('\n'.join(svg),encoding='utf-8')
print(json.dumps([{'id':r['id'],'offset':r['proposalOffsetModelXY'],'roadConflicts':r['roadConflicts']} for r in rows],indent=2))
