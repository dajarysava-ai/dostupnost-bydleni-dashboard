import json,glob,sys,collections
out=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    try: d=json.load(open(f))
    except Exception as e: print('ERR',f,e); continue
    if 'observations' not in d: print('noobs',f); continue
    code=d['datasetCode']
    print(f.split('/')[-1][:40],code,d.get('obsCount'),d.get('truncated'),len(d['observations']))
    for o in d['observations']:
        dims={k:v['code'] for k,v in o['dimensions'].items() if k not in('freq',)}
        out[code].append({**dims,'v':o['value'],'f':(o.get('status') or {}).get('code')})
json.dump(out,open(sys.argv[2],'w'))
