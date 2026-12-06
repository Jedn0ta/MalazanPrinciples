"""Deterministic city massing proposal, using only the supplied map observations.
Run with Python 3.10+. No third-party packages. Does not publish source text.
"""
import argparse, bisect, collections, hashlib, json, math, random, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
CITY=ROOT.parent
sys.path.insert(0,str(CITY/'city-foundation'))
from map_geometry import load_map
SEED=6120635
METRES_PER_AUTHOR_UNIT_PROPOSAL=18.0
LAYOUT=json.loads((CITY/'city-foundation/layout.json').read_text(encoding='utf-8'))
TRACE,ONLINE,LINES,SHORE,OBS=load_map(CITY/'city-foundation',LAYOUT)
ORIGIN=LAYOUT['modelTransform']['originPx']
U=LAYOUT['modelTransform']['modelUnitsPerPixel']*METRES_PER_AUTHOR_UNIT_PROPOSAL
ARROW=TRACE['northArrowPx']
EX=ARROW['tip'][0]-ARROW['base'][0]
EY=ARROW['base'][1]-ARROW['tip'][1]
NORM=math.hypot(EX,EY)
EX,EY=EX/NORM,EY/NORM

def position(p):
    x,y=p[0]-ORIGIN[0],ORIGIN[1]-p[1]
    return [(x*EY-y*EX)*U,(x*EX+y*EY)*U]

def page_position(p):
    x,y=p[0]/U,p[1]/U
    return [ORIGIN[0]+x*EY+y*EX,ORIGIN[1]+x*EX-y*EY]

URBAN_PAGE=[[437,699],[475,602],[500,608],[552,658],[607,713],[661,776],[686,809],[731,775],
 *LINES['shore-centre']['points'],[890,700],[948,660],[1004,610],[1060,567],[1097,548],
 [1108,675],[1108,838],[1104,865],[1039,922],[964,984],[927,1018],[904,1021],
 [832,1015],[752,1010],[443,1007],[427,1001],[379,904],[345,823],[396,771]]
URBAN=[position(p) for p in URBAN_PAGE]

def inside(p,poly):
    x,y=p;result=False
    for a,b in zip(poly,poly[1:]+poly[:1]):
        if (a[1]>y)!=(b[1]>y) and x<a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]):result=not result
    return result

def area(poly):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(poly,poly[1:]+poly[:1])))*.5

def distance(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];dd=dx*dx+dy*dy
    if not dd:return math.dist(p,a)
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/dd))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)

def cross(a,b,p):return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])

def segment_distance(a,b,c,d):
    if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:return 0.0
    return min(distance(a,c,d),distance(b,c,d),distance(c,a,b),distance(d,a,b))

def overlaps(a,b):
    for poly in (a,b):
        for p,q in zip(poly,poly[1:]+poly[:1]):
            nx,ny=q[1]-p[1],p[0]-q[0]
            aa=[x*nx+y*ny for x,y in a];bb=[x*nx+y*ny for x,y in b]
            if max(aa)<=min(bb)+1e-6 or max(bb)<=min(aa)+1e-6:return False
    return True

class Spatial:
    def __init__(self,size=60):self.size=size;self.cells=collections.defaultdict(list);self.items=[]
    def keys(self,bb):
        for x in range(math.floor(bb[0]/self.size),math.floor(bb[2]/self.size)+1):
            for y in range(math.floor(bb[1]/self.size),math.floor(bb[3]/self.size)+1):yield x,y
    def add(self,item,bb):
        n=len(self.items);self.items.append(item)
        for key in self.keys(bb):self.cells[key].append(n)
    def query(self,bb):
        ids=set()
        for key in self.keys(bb):ids.update(self.cells.get(key,()))
        return [self.items[i] for i in sorted(ids)]

def bounds(poly,pad=0):return [min(p[0] for p in poly)-pad,min(p[1] for p in poly)-pad,max(p[0] for p in poly)+pad,max(p[1] for p in poly)+pad]

ROADS=Spatial()
MAP_FEATURES=[]
for ident,line in LINES.items():
    pts=[position(p) for p in line['points']]
    width={'primary':9.0,'secondary':4.5,'wall':3.5,'shore':5.0,'mole':10.0,'island':0}[line['kind']]
    MAP_FEATURES.append({'id':ident,'kind':line['kind'],'points':pts,'widthMProposal':width,'sourceId':line['sourceId']})
    if line['kind'] in ('primary','secondary','wall','shore'):
        for a,b in zip(pts,pts[1:]):
            if math.dist(a,b)<.01:continue
            w=width/2+1.5
            ROADS.add((a,b,w,ident),bounds([a,b],w))
COAST=[position(p) for p in SHORE]
COAST_SEGMENTS=list(zip(COAST,COAST[1:]))
BOUNDARY=list(zip(URBAN,URBAN[1:]+URBAN[:1]))

def coast_distance(p):return min(distance(p,a,b) for a,b in COAST_SEGMENTS)
def smooth(t):return max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
TIER_BOUNDARIES=[-38*18,-5*18,25*18]
TIER_HEIGHTS=[5,21,39,61]

def tier_x(y,index):return TIER_BOUNDARIES[index]+24*math.sin(y/380+index*.7)
def tier_number(p):return 1+sum(p[0]>tier_x(p[1],i) for i in range(3))

def terrain_height(p):
    x,y=p
    near_road=min((distance(p,a,b) for a,b,w,n in ROADS.query([x-40,y-40,x+40,y+40]) if 'wall' not in n and 'shore' not in n),default=1000)
    ramp_weight=1-smooth((near_road-10)/28)
    h=5.0
    for i,delta in enumerate((16,18,22)):
        boundary=tier_x(y,i)
        narrow=smooth((x-boundary+25)/50)
        ramp=smooth((x-boundary+175)/350)
        h+=delta*((1-ramp_weight)*narrow+ramp_weight*ramp)
    # Keep a low working quay along the lake; the detailed coastal retaining system is later work.
    h=.8+(h-.8)*smooth(coast_distance(p)/130)
    mx,my=position([1075,613])
    h+=10*math.exp(-((x-mx)**2+(y-my)**2)/(2*110**2))
    return h

DISTRICTS={
 'gadrobi':{'label':'Gadrobi','centre':position([480,856]),'floors':[3,4,5,5],'residentialShare':.66},
 'marsh':{'label':'Marsh','centre':position([543,968]),'floors':[4,5,5,6],'residentialShare':.82},
 'lakefront':{'label':'Lakefront','centre':position([746,813]),'floors':[4,5,6,6],'residentialShare':.72},
 'daru':{'label':'Daru','centre':position(OBS['daru-district-label']['point']),'floors':[4,5,6,6],'residentialShare':.86},
 'estates':{'label':'Higher Estates','centre':position([1057,817]),'floors':[2,3,3,4],'residentialShare':.65},
}
def district(p):return min(DISTRICTS,key=lambda k:math.dist(p,DISTRICTS[k]['centre']))

def warp(x,y):return [x+12*math.sin(y/170)+7*math.sin(x/260),y+9*math.sin(x/210)+5*math.sin(y/140)]
def rect(center,w,d,angle):
    c,s=math.cos(angle),math.sin(angle)
    return [[center[0]+x*c-y*s,center[1]+x*s+y*c] for x,y in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]]

def make_sites():
    previous=json.loads((CITY/'assets/landmarks/placements.json').read_text(encoding='utf-8'))
    sites=[]
    for row in previous['placements']:
        if row['sourceAnchor'] is None:continue
        x,y=row['authoringPosition'][:2];p=[x*18,y*18]
        radius={'krul_temple':27,'phoenix_inn':23,'hinter_tower':32,'majesty_hall':75,'baruk_estate':40,'simtal_estate':36,'orr_estate':36}.get(row['id'],25)
        sites.append({'id':row['id'],'label':row['label'],'position':[p[0],p[1],terrain_height(p)],'reservationRadiusMProposal':radius,
          'angle':row['rotationZRadians'],'sourceAnchor':row['sourceAnchor'],'status':'NAVRH','modelScaleProposal':2.0,
          'modelState':row['modelState'],'sourceEvidence':row['sourceEvidence']})
    park=position(OBS['map-poi-05']['point'])
    sites.append({'id':'borthen_park','label':'Borthen Park','position':park+[terrain_height(park)],'reservationRadiusMProposal':72,'status':'NAVRH','modelState':'park-reservation','sourceEvidence':[]})
    return sites

def plan(frontage=17.5):
    rng=random.Random(SEED);bb=bounds(URBAN)
    xs=[math.floor(bb[0]/100)*100-100];ys=[math.floor(bb[1]/100)*100-100]
    while xs[-1]<bb[2]+100:xs.append(xs[-1]+rng.uniform(106,132))
    while ys[-1]<bb[3]+100:ys.append(ys[-1]+rng.uniform(84,108))
    sites=make_sites();placed=Spatial();buildings=[];blocks=[];lanes=[];rejected=collections.Counter()
    def accepted(poly):
        centre=[sum(p[i] for p in poly)/4 for i in (0,1)]
        if not all(inside(p,URBAN) for p in poly+[centre]):return 'outside'
        for a,b in BOUNDARY:
            if any(segment_distance(a,b,c,d)<1.0 for c,d in zip(poly,poly[1:]+poly[:1])):return 'urban-edge'
        for site in sites:
            p=site['position'][:2];radius=site['reservationRadiusMProposal']
            if inside(p,poly) or min(distance(p,a,b) for a,b in zip(poly,poly[1:]+poly[:1]))<radius:return 'site'
        for a,b,w,name in ROADS.query(bounds(poly,8)):
            if inside(a,poly) or inside(b,poly) or min(segment_distance(a,b,c,d) for c,d in zip(poly,poly[1:]+poly[:1]))<w:return 'map-corridor'
        if any(overlaps(poly,old['footprint']) for old in placed.query(bounds(poly))):return 'overlap'
        return None
    def row_lots(start,end,depth,cx,cy,angle,block,along_x=True):
        length=end-start
        count=max(1,round(length/(frontage*rng.uniform(.90,1.10))))
        # A narrow cross-block passage connects the inner court to the block lane.
        passage=2.4;mid=(start+end)/2
        intervals=[(start,mid-passage/2),(mid+passage/2,end)]
        for lo,hi in intervals:
            n=max(1,round((hi-lo)/(frontage*rng.uniform(.9,1.1))))
            cuts=[lo]+[lo+(hi-lo)*i/n+rng.uniform(-1.0,1.0) for i in range(1,n)]+[hi]
            for a,b in zip(cuts,cuts[1:]):
                w=b-a-.12
                if w<7:continue
                px,py=(cx+(a+b)/2,cy) if along_x else (cx,cy+(a+b)/2)
                center=warp(px,py)
                # Local tangent follows the warped block grid. Most party walls have only a narrow seam.
                step=warp(px+1,py);heading=math.atan2(step[1]-center[1],step[0]-center[0])
                fw,fd=(w,depth-.15) if along_x else (depth-.15,w)
                # Account for the warped grid's local scale; keep a narrow seam between rows.
                sx=math.dist(warp(px+fw/2,py),warp(px-fw/2,py))/fw
                sy=math.dist(warp(px,py+fd/2),warp(px,py-fd/2))/fd
                fw*=sx*.955;fd*=sy*.955
                poly=rect(center,fw,fd,heading)
                reason=accepted(poly)
                if reason:rejected[reason]+=1;continue
                dist=district(center);typ='mixed_tenement';levels=rng.choice(DISTRICTS[dist]['floors'])
                if dist=='estates':typ='courtyard_residence'
                elif coast_distance(center)<90 and rng.random()<.58:typ='warehouse';levels=rng.choice([2,2,3])
                elif dist=='gadrobi' and rng.random()<.20:typ='workshop';levels=rng.choice([2,3,4])
                elif rng.random()<.08:typ='civic_or_trade';levels=rng.choice([2,3,4])
                ratio={'warehouse':.08,'workshop':.43,'civic_or_trade':.12}.get(typ,DISTRICTS[dist]['residentialShare'])
                heights=[terrain_height(p) for p in poly]
                z=max(heights)+.12
                if max(heights)-min(heights)>4.8:rejected['steep-terrace']+=1;continue
                roof=rng.choices(['flat','vault','gable','pavilion'],[76,10,10,4])[0]
                item={'id':f'DEN-{len(buildings)+1:05d}','block':block,'district':dist,'type':typ,'floors':levels,
                 'position':[round(center[0],3),round(center[1],3),round(z,3)],'width':round(fw,3),'depth':round(fd,3),'angle':heading,
                 'footprint':[[round(v,3) for v in p] for p in poly],'footprintM2Proposal':round(area(poly),2),
                 'residentialFloorShareProposal':ratio,'roof':roof,'tone':rng.randrange(8),'heightScale':round(rng.uniform(.96,1.04),3),'tier':tier_number(center),
                 'foundationDepth':round(z-min(heights)+.3,3),'status':'NAVRH'}
                buildings.append(item);placed.add(item,bounds(poly))
    for ix,(x0,x1) in enumerate(zip(xs,xs[1:])):
        for iy,(y0,y1) in enumerate(zip(ys,ys[1:])):
            center=warp((x0+x1)/2,(y0+y1)/2)
            if not inside(center,URBAN) and not any(inside(warp(x,y),URBAN) for x,y in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]):continue
            bid=f'BLOCK-{ix:02d}-{iy:02d}';start_count=len(buildings)
            gap=3.0;depth=rng.uniform(21,27)
            row_lots(x0+gap,x1-gap,depth,0,y0+gap+depth/2,0,bid)
            row_lots(x0+gap,x1-gap,depth,0,y1-gap-depth/2,0,bid)
            row_lots(y0+gap+depth,y1-gap-depth,depth,x0+gap+depth/2,0,0,bid,False)
            row_lots(y0+gap+depth,y1-gap-depth,depth,x1-gap-depth/2,0,0,bid,False)
            if len(buildings)>start_count:
                blocks.append({'id':bid,'centre':center,'count':len(buildings)-start_count,'district':district(center),'status':'NAVRH'})
                # These are generated local passage axes, NOT 20,000 distinct canonical alleys.
                for p in [warp((x0+x1)/2,y0),warp((x0+x1)/2,y1),warp(x0,(y0+y1)/2),warp(x1,(y0+y1)/2)]:
                    lanes.append({'kind':'courtyard-passage','points':[center,p],'width':2.4,'block':bid,'status':'NAVRH'})
    # Connected warped-grid lane axes, clipped to the working urban boundary.
    def clipped(a,b):
        n=max(1,math.ceil(math.dist(a,b)/8));run=[]
        for i in range(n+1):
            p=[a[k]+(b[k]-a[k])*i/n for k in (0,1)]
            if inside(p,URBAN):run.append(p)
            elif len(run)>1:lanes.append({'kind':'block-lane','points':run,'width':4.2,'status':'NAVRH'});run=[]
            else:run=[]
        if len(run)>1:lanes.append({'kind':'block-lane','points':run,'width':4.2,'status':'NAVRH'})
    for x in xs:
        for a,b in zip(ys,ys[1:]):clipped(warp(x,a),warp(x,b))
    for y in ys:
        for a,b in zip(xs,xs[1:]):clipped(warp(a,y),warp(b,y))
    stats={}
    for key in DISTRICTS:
        rows=[b for b in buildings if b['district']==key]
        gross=sum(b['footprintM2Proposal']*b['floors'] for b in rows)
        net=sum(b['footprintM2Proposal']*b['floors']*b['residentialFloorShareProposal']*.72 for b in rows)
        stats[key]={'buildings':len(rows),'meanFloors':round(sum(b['floors'] for b in rows)/max(1,len(rows)),2),
         'footprintM2':round(sum(b['footprintM2Proposal'] for b in rows)),'grossFloorM2':round(gross),'netResidentialM2':round(net),
         'residentScenarioAt20M2PerPerson':round(net/20),'residentScenarioAt16M2PerPerson':round(net/16),'residentScenarioAt12M2PerPerson':round(net/12)}
    net=sum(v['netResidentialM2'] for v in stats.values())
    summary={'buildings':len(buildings),'detailedLandmarks':3,'otherSiteReservations':len(sites)-3,'blocks':len(blocks),
     'urbanAreaKm2Proposal':round(area(URBAN)/1e6,3),'buildingCoveragePercent':round(100*sum(b['footprintM2Proposal'] for b in buildings)/area(URBAN),1),
     'districts':stats,'netResidentialM2Proposal':net,'residentScenarios':{f'{v}m2_per_person':round(net/v) for v in (20,16,12,8)},
     'visitors':{'count':None,'note':'Not quantified by this model; visitors and transit are separate from overnight residential capacity.'},
     'canonicalPeopleInCityReference':300000,'canonicalAlleysLowerBound':20000,'distinctCanonicalAlleysModelled':None,
     'generatedPassageAxisCount':len(lanes),'rejectedCandidates':dict(rejected)}
    doc={'schemaVersion':1,'status':'NAVRH','seed':SEED,'sourceCommit':'5610bbb2ff7085d384cb1d9cc6178bb52207b21e',
      'coordinateSystem':{'up':'+Z','north':'+Y','unit':'proposed design metre','metresPerAuthorUnitProposal':18,'verifiedMapMetricCalibration':False,'originalPageCoordinatesPreserved':True},
      'populationModel':{'netUsableFractionProposal':.72,'personsPerBuildingIsNotFixed':True,'residentVisitorSplitFromBook':None,'purpose':'Capacity scenarios, not a population census or proof of the 300,000 reference.'},
      'tiers':{'heightsMProposal':TIER_HEIGHTS,'boundaryXMProposal':TIER_BOUNDARIES,'boundaryShape':'curved eastward bands; proposed, not traced tier walls','roadRampBlendWidthMProposal':350},
      'urbanBoundary':URBAN,'urbanBoundaryOriginalPage':URBAN_PAGE,'mapFeatures':MAP_FEATURES,'coast':COAST,
      'districts':DISTRICTS,'sites':sites,'buildings':buildings,'blocks':blocks,'lanes':lanes,'summary':summary,
      'limits':['The model is a city-scale massing proposal, not individually finished buildings.',
       'The map is from TtH; identical geography across story periods is not established.',
       'The 20,000 alley reference is not fulfilled by counting generated segments.',
       'Twelve plus twelve tier gates and five trade ramps remain a topology requirement, not a completed simulation.',
       'No gameplay interiors, navigation mesh, crowd simulation or engine collision meshes.']}
    return doc

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--frontage',type=float,default=17.5);args=parser.parse_args()
    result=plan(args.frontage)
    ROOT.mkdir(exist_ok=True)
    (ROOT/'density-layout.json').write_text(json.dumps(result,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    (ROOT/'density-summary.json').write_text(json.dumps(result['summary'],ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result['summary'],ensure_ascii=False,indent=2))

if __name__=='__main__':main()
