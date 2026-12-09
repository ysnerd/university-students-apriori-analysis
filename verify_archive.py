from pathlib import Path
import csv, hashlib, argparse, itertools, math
from collections import Counter
import numpy as np
from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parent

def read(path, sep=','):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def close(a,b): return math.isclose(float(a),float(b),rel_tol=1e-8,abs_tol=1e-12)
def identity(r): return tuple(sorted(r['Oncul'].split(' + '))), r['Sonuc']

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results', type=Path, help='Compare regenerated CSVs with archive (quick or full)')
    args=parser.parse_args()
    for line in (ROOT/'ARCHIVE_SHA256.txt').read_text().splitlines():
        digest,name=line.split('  ',1)
        require(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,f'Checksum mismatch: {name}')
    print('PASS: archive SHA-256 manifest')
    p=ROOT/'primary'; s=ROOT/'supplementary'
    classes=['DASS_ayni_altolcek','DASS_altolcekler_arasi','Psikososyal_alan_ici','Alanlar_arasi','Psikososyal_olmayan']
    observed=[293,3232,1259,2246,6]
    primary=read(p/'06_A_ana_esik_tum_kurallar.csv')
    require(len(primary)==7036 and [Counter(r['Sinif'] for r in primary)[g] for g in classes]==observed,'Primary group counts')
    sets={}; maps={}
    for letter,nvar,n,expected in [('A',49,328,7036),('B',47,328,6973),('C',47,342,7144),('D',47,343,7120)]:
        rr=read(s/f'Kurallar_{letter}_{nvar}degisken_N{n}.csv')
        maps[letter]={identity(r):r for r in rr};sets[letter]=set(maps[letter])
        require(len(rr)==len(sets[letter])==expected,f'{letter}: duplicates or count mismatch')
        for r in rr:
            a,c,ac=map(int,(r['n_A'],r['n_C'],r['n_AC']))
            require(0<ac<=min(a,c)<=n and a+c-ac<=n and close(r['Destek'],ac/n) and close(r['Guven'],ac/a) and close(r['Lift'],ac/a/(c/n)),f'{letter}: rule arithmetic')
            require(ac/n>=.15-1e-12 and ac/a>=.70-1e-12 and ac/a/(c/n)>=1.4-1e-12,f'{letter}: threshold')
    for r in primary:
        q=maps['A'][identity(r)]
        require(all(close(r[k],q[j]) for k,j in [('nA','n_A'),('nC','n_C'),('nAC','n_AC'),('Destek','Destek'),('Guven','Guven'),('Lift','Lift')]),'Primary vs A rule values')
    require(len({identity(r) for r in primary})==7036,'Primary duplicates')
    for r in read(s/'Kural_Kumesi_Ortusme_Ozeti.csv'):
        a,b=sets[r['Analiz_1']],sets[r['Analiz_2']]; i=len(a&b); u=len(a|b)
        require([i,len(a-b),len(b-a),u]==[int(r[k]) for k in ('Ortak','Yalniz_1','Yalniz_2','Birlesim')] and close(r['Jaccard'],i/u),'Pairwise overlap')
    require(len(set.intersection(*sets.values()))==6762 and len(set.union(*sets.values()))==7413,'Four-way overlap')
    sens=next(r for r in read(p/'11_A_duyarlilik_esikleri.csv') if r['Model']=='49_degisken' and close(r['Destek'],.15) and close(r['Lift'],1.4))
    require(int(sens['Alanlar_arasi_psikososyal_sonuclu'])==sum(r['Sinif']=='Alanlar_arasi' and r['Sonuc_alani'] in ('DASS21_madde','Psikososyal_diger') for r in primary)==2238,'Directional subset')
    print('PASS: 28,273 rules, rule arithmetic, main archive match, overlaps, and directional subset')
    for rawname,sumname,meancol in [('Kural_Permutasyon_499_Ham_Tekrarlar.csv','Kural_Permutasyon_Yeniden_Dogrulama_Ozeti.csv','Bagimsizlik_nulu_ortalama'),('DASS21_Blok_Permutasyon_499_Ham_Tekrarlar.csv','DASS21_Blok_Permutasyon_Ozeti.csv','Ortalama')]:
        raw=read(s/rawname,';'); summary=read(s/sumname,';')
        require(len(raw)==499 and len(summary)==6,'Permutation count')
        require(all(sum(int(r[g]) for g in classes)==int(r['TOPLAM']) for r in raw),'Permutation row totals')
        for r,obs in zip(summary,observed+[sum(observed)]):
            group=r['Kural grubu'];v=np.array([int(x[group]) for x in raw]); ge=int((v>=obs).sum())
            require(int(r['Gozlenen'])==obs and abs(float(r[meancol])-v.mean())<.000051 and int(r['En_dusuk'])==v.min() and int(r['En_yuksek'])==v.max() and int(r['Gozlenenden_buyuk_esit'])==ge and close(r['Monte_Carlo_p'],(ge+1)/500),'Permutation summary')
        print('PASS:',sumname)
    table3=read(s/'Tablo_3_Kural_Olanaklari.csv',';')
    for r in table3:
        a,b,c=[int(r[k]) for k in ('Uygun aday hipotez (1 veya 2 öncül)','Destek >= 0.15 sağlayan aday','Tüm eşikleri geçen kural')]
        require(abs(float(r['Oran adayda (%)'])-100*c/a)<.001 and abs(float(r['Oran destekli adayda (%)'])-100*c/b)<.001,'Table 3 rates')
    require([int(table3[-1][k]) for k in ('Uygun aday hipotez (1 veya 2 öncül)','Destek >= 0.15 sağlayan aday','Tüm eşikleri geçen kural')]==[360625,34265,7036],'Table 3 totals')
    selected=[]
    for filename in ['07_A_Tablo4_psikososyal.csv','08_A_Tablo5_akademik_sosyal.csv','09_A_Tablo6_aile_yasam.csv']: selected+=read(p/filename)
    components=read(s/'Tablo_B6_Fisher_Bilesenleri.csv');boot=read(s/'Tablo_B2_30_Kural_Bootstrap.csv')
    require(len(selected)==len(components)==len(boot)==30,'Selected rules')
    for r,c,b in zip(selected,components,boot):
        require(identity(r)==(tuple(sorted([c['A'],c['B']])),c['C']) and b['rule']==r['Oncul']+' → '+r['Sonuc'],'Representative identity')
        ab,abc=int(c['nAB']),int(c['nABC'])
        ds=[];ps=[]
        for kept in ['B','A']:
            nk,nkc=int(c['n'+kept]),int(c['n'+kept+'C']);added='A' if kept=='B' else 'B'
            delta=abc/ab-nkc/nk; pv=fisher_exact([[abc,ab-abc],[nkc-abc,nk-ab-nkc+abc]],alternative='greater').pvalue
            require(close(delta,c[f'Delta_{added}_given_{kept}']) and close(pv,c[f'p_{added}_given_{kept}']),'Fisher component')
            ds.append(delta);ps.append(pv)
        require(close(min(ds),r['Uretkenlik_delta']) and close(max(ps),r['Uretkenlik_p']) and close(min(1,max(ps)*360625),r['Uretkenlik_Bonferroni_p']) and float(r['Uretkenlik_Bonferroni_p'])>=.05,'Joint Fisher test')
        require(close(b['delta'],min(ds)) and int(b['boot_valid'])==3000 and float(b['CI_low'])<=float(b['CI_high']),'Bootstrap metadata')
    print('PASS: Table 3; 30 Fisher component tests, joint adjustments and bootstrap metadata')
    for r in read(s/'Tablo_9_Lift_Esik_Uygunlugu.csv'):
        prev=int(r['n'])/int(r['N']);require(close(r['Prevalans'],prev) and close(r['Maksimum lift'],1/prev) and close(r['Gerekli asgari guven'],max(.7,1.4*prev)),'Table 9 arithmetic')
    require(len(read(p/'14_B_kisitli_ana_model_kurallari.csv'))==0,'Restricted primary rules')
    mw=read(s/'Tablo_B3_DASS21_12_Karsilastirma.csv'); require(len(mw)==12,'Mann-Whitney comparisons')
    for r in mw:
        require(abs(float(r['rank_biserial'])-(2*float(r['U_grup1'])/(int(r['n_1'])*int(r['n_0']))-1))<.000006 and abs(float(r['bonferroni_p_12'])-min(1,12*float(r['ham_p'])))<1e-8,'Mann-Whitney effect size/adjustment')
    require(sum(float(r['bonferroni_p_12'])<.05 for r in mw)==1,'Mann-Whitney adjusted count')
    print('PASS: restricted analysis, lift feasibility, and supplementary comparisons')
    if args.results:
        import pandas as pd
        result=args.results.resolve(); checked=0; absent=[]
        for folder in ['primary','supplementary']:
            for archived in sorted((ROOT/folder).glob('*.csv')):
                generated=result/folder/archived.name
                if not generated.exists(): absent.append(str(generated.relative_to(result)));continue
                sep=';' if ';' in archived.read_text(encoding='utf-8-sig').splitlines()[0] and ',' not in archived.read_text(encoding='utf-8-sig').splitlines()[0] else ','
                x=pd.read_csv(archived,sep=sep);y=pd.read_csv(generated,sep=sep)
                pd.testing.assert_frame_equal(x,y,check_dtype=False,check_exact=False,rtol=1e-8,atol=1e-12)
                checked+=1
        require(checked>0,'No generated CSVs to compare')
        print(f'Compared {checked} CSVs; not generated: {absent}')
    print('Archive checks passed. Raw-data calculations were not rerun by this script.')

if __name__=='__main__': main()
