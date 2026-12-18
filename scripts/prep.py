import json,sys
eu=json.load(open('eu.json'));man=json.load(open('manual.json'));csu=json.load(open('csu.json'))
G=["BE","BG","CZ","DK","DE","EE","IE","EL","ES","FR","HR","IT","CY","LV","LT","LU","HU","MT","NL","AT","PL","PT","RO","SI","SK","FI","SE","EU27_2020"]
def ser(ds,**kw):
    o={}
    for r in eu[ds]:
        if all(r.get(a)==b for a,b in kw.items()):
            o.setdefault(r['geo'],{})[r['time']]=r['v']
    return o
S={
 'hpi':ser('prc_hpi_a'),
 'hicp':ser('prc_hicp_aind',coicop='CP00'),
 'rent':ser('prc_hicp_aind',coicop='CP041'),
 'pti_lt':ser('tipsho60',unit='PTIR_LT_AVG'),
 'pti_i':ser('tipsho60',unit='PTIR_I25'),
 'inc_pps':ser('ilc_di03',unit='PPS'),
 'inc_eur':ser('ilc_di03',unit='EUR'),
 'burden':ser('ilc_lvho07a'),
 'share':ser('ilc_mded01'),
 'crowd':ser('ilc_lvho05a'),
 'parents':ser('ilc_lvps08'),
 'arrears':ser('ilc_mdes06'),
 'depriv':ser('ilc_mdho06a'),
}
for t in ['TOTAL','OWN_L','OWN_NL','RENT_MKT','RENT_FR']:
    S['burden_'+t]=ser('ilc_lvho07c',tenure=t)
for t in ['OWN_L','OWN_NL','RENT_MKT','RENT_FR']:
    S['tenure_'+t]=ser('ilc_lvho02',tenure=t)
# real hpi
S['hpi_real']={g:{y:round(v/S['hicp'][g][y]*100,1) for y,v in s.items() if g in S['hicp'] and y in S['hicp'][g]} for g,s in S['hpi'].items()}
# report coverage
for k,v in S.items():
    miss=[g for g in G if g not in v]
    last={g:max(v[g]) for g in v}
    print(k, 'missing:',miss, 'CZ:', {y:v.get('CZ',{}).get(y) for y in sorted(v.get('CZ',{}))[-3:]}, 'EU:',v.get('EU27_2020',{}).get('2025') or v.get('EU27_2020',{}).get('2024'))
json.dump({'S':S,'man':man,'csu':csu},open('data_all.json','w'))
