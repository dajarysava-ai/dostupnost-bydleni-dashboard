import json
t=open('template.html',encoding='utf-8').read()
d3=open('/home/user/dl/npm/package/dist/d3.min.js',encoding='utf-8').read()
d=json.load(open('data_all.json'));
# trim S to needed years/geos
G=set(["BE","BG","CZ","DK","DE","EE","IE","EL","ES","FR","HR","IT","CY","LV","LT","LU","HU","MT","NL","AT","PL","PT","RO","SI","SK","FI","SE","EU27_2020"])
d['S']={k:{g:s for g,s in v.items() if g in G} for k,v in d['S'].items()}
geo=open('geo.json').read()
out=t.replace('__D3__',d3).replace('__DATA__',json.dumps(d,ensure_ascii=False,separators=(',',':'))).replace('__GEO__',geo)
open('dashboard.html','w',encoding='utf-8').write(out)
print(len(out))
