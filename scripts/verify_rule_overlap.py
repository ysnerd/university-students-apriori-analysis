import argparse
import csv
import math
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path
import pandas as pd
import verify_perm_apriori as v

MODELS = [('A',49,328,7036),('B',47,328,6973),('C',47,342,7144),('D',47,343,7120)]

def read_records(path):
    df = pd.read_excel(path, sheet_name=0, dtype=object, keep_default_na=False)
    assert df.shape == (351,53)
    records, bad = [], []
    for r in df.itertuples(index=False, name=None):
        s = v.txt(r[9])
        excluded = s.lstrip('0').isdigit() and int(s)>1000
        row = {}
        for j in v.AD:
            x = v.encode_non_dass(j,r[j])
            if x is not None: row[j]=x
        for j in range(1,22):
            x = v.DASS_CEVAP.get(v.txt(r[31+j]))
            if x is None and not v.eksik(r[31+j]): raise ValueError('Unexpected DASS response')
            if x is not None: row[31+j]=f'DASS_{j:02d}={x}'
        records.append(row)
        bad.append(excluded)
    assert sum(bad)==1
    return records,bad

def generate(rows,fields):
    N=len(rows)
    masks=defaultdict(int)
    for i,r in enumerate(rows):
        for j in fields: masks[r[j]] |= 1<<i
    need=math.ceil(.15*N-1e-10)
    masks={k:m for k,m in masks.items() if need<=m.bit_count()<=.85*N}
    counts={k:m.bit_count() for k,m in masks.items()}
    keys=sorted(masks)
    variables={k:k.split('=',1)[0] for k in keys}
    pairs={}; neighbors=defaultdict(set); result={}
    def add(ant,c,n,n_a):
        n_c=counts[c]; conf=n/n_a; lift=conf/(n_c/N)
        if conf>=.70-1e-12 and lift>=1.40-1e-12:
            identity=(tuple(sorted(ant)),c)
            assert identity not in result
            result[identity]=(n_a,n_c,n,n/N,conf,lift)
    for a,b in combinations(keys,2):
        if variables[a]==variables[b]: continue
        n=(masks[a]&masks[b]).bit_count()
        if n<need:continue
        pairs[a,b]=n; neighbors[a].add(b)
        add((a,),b,n,counts[a]); add((b,),a,n,counts[b])
    for (a,b),n_ab in pairs.items():
        for c in neighbors[a]&neighbors[b]:
            if c<=b:continue
            n=(masks[a]&masks[b]&masks[c]).bit_count()
            if n<need:continue
            add((a,b),c,n,n_ab);add((a,c),b,n,pairs[a,c]);add((b,c),a,n,pairs[b,c])
    return result

def save(path,header,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('excel',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    records,bad=read_records(a.excel)
    f49=list(v.AD)+list(range(32,53));f47=[x for x in f49 if x not in (9,13)]
    r49=[r for r,b in zip(records,bad) if not b and all(j in r for j in f49)]
    r342=[r for r,b in zip(records,bad) if not b and all(j in r for j in f47)]
    r343=[r for r in records if all(j in r for j in f47)]
    sets={}
    for (name,nvar,n,expected),rows,fields in zip(MODELS,[r49,r49,r342,r343],[f49,f47,f47,f47]):
        assert (len(rows),len(fields))==(n,nvar)
        rules=generate(rows,fields);assert len(rules)==expected,(name,len(rules),expected)
        sets[name]=set(rules)
        save(a.output/f'Kurallar_{name}_{nvar}degisken_N{n}.csv', ['Oncul','Sonuc','n_A','n_C','n_AC','Destek','Guven','Lift'], [(' + '.join(ant),c,*rules[ant,c]) for ant,c in sorted(rules)])
        print(name,nvar,n,len(rules))
    assert sets['B'] <= sets['A']
    assert sets['B']=={(ant,c) for ant,c in sets['A'] if not any(k.split('=',1)[0] in ('CGPA','Kardeş_sayısı') for k in (*ant,c))}
    summary=[]
    for x,y in combinations(sets,2):
        p,q=sets[x],sets[y]; inter=len(p&q); union=len(p|q)
        row=[x,y,len(p),len(q),inter,len(p-q),len(q-p),union,inter/union,inter/len(p),inter/len(q)]
        summary.append(row);print(row)
    save(a.output/'Kural_Kumesi_Ortusme_Ozeti.csv',['Analiz_1','Analiz_2','Kural_1','Kural_2','Ortak','Yalniz_1','Yalniz_2','Birlesim','Jaccard','Ortak_1_orani','Ortak_2_orani'],summary)
    common=set.intersection(*sets.values());union=set.union(*sets.values())
    save(a.output/'Tum_Analizler_Ortusme.csv',['Dort_analizde_ortak','En_az_bir_analizde','Oran'],[[len(common),len(union),len(common)/len(union)]])
    print('All four:',len(common),len(union),len(common)/len(union))

if __name__=='__main__':main()
