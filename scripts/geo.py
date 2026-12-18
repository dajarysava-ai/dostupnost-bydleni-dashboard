import json
def rnd(c,p):
    if isinstance(c[0],(int,float)): return [round(c[0],p),round(c[1],p)]
    return [rnd(x,p) for x in c]
def inbox(poly):
    xs=[p[0] for p in poly[0]];ys=[p[1] for p in poly[0]]
    cx=sum(xs)/len(xs);cy=sum(ys)/len(ys)
    return -25<cx<45 and 34<cy<72
c=json.load(open('/home/user/dl/geo/v2_2024_4326_20M_nutsrg_0.json'))
feats=[]
for f in c['features']:
    g=f['geometry']
    polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    polys=[rnd(p,2) for p in polys if inbox(p)]
    if not polys: continue
    feats.append({'type':'Feature','id':f['properties']['id'],'properties':{'na':f['properties']['na']},'geometry':{'type':'MultiPolygon','coordinates':polys}})
k=json.load(open('/home/user/dl/geo/v2_2024_4326_10M_nutsrg_3.json'))
kf=[]
for f in k['features']:
    if not f['properties']['id'].startswith('CZ'): continue
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    kf.append({'type':'Feature','id':f['properties']['id'],'properties':{},'geometry':{'type':'MultiPolygon','coordinates':rnd(polys,3)}})
json.dump({'eu':{'type':'FeatureCollection','features':feats},'cz':{'type':'FeatureCollection','features':kf}},open('geo.json','w'),separators=(',',':'))
print([f['id'] for f in feats]); 
