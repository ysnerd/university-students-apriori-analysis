import argparse, csv, math
from pathlib import Path
from scipy.stats import fisher_exact
import verify_perm_apriori as v

RULES = [(5, 1, 'DASS_11=1', 'DASS_12=1', 'DASS_07=1', (68, 100, 50), 0.133, 0.00013615),
 (5, 2, 'DASS_11=1', 'DASS_14=1', 'DASS_13=1', (71, 117, 61), 0.179, 1.183e-06),
 (5, 3, 'DASS_08=0', 'DASS_19=0', 'DASS_09=0', (92, 125, 82), 0.132, 1.5829e-07),
 (5, 4, 'DASS_07=1', 'DASS_12=1', 'DASS_11=1', (69, 103, 50), 0.105, 0.00146282),
 (5, 5, 'DASS_12=1', 'DASS_13=1', 'DASS_11=1', (76, 103, 55), 0.142, 2.3252e-05),
 (5, 6, 'DASS_05=0', 'Uyku_farkedilme=Hiç_fark_edilmez', 'Uyku_endişe=Hiç', (60, 121, 51), 0.226, 1.7223e-07),
 (5, 7, 'DASS_08=0', 'DASS_10=0', 'DASS_09=0', (98, 125, 86), 0.118, 1.9444e-07),
 (5, 8, 'DASS_06=1', 'DASS_14=1', 'DASS_08=1', (58, 123, 50), 0.208, 8.1149e-07),
 (5, 9, 'DASS_11=1', 'DASS_13=1', 'DASS_14=1', (68, 128, 61), 0.153, 9.0396e-06),
 (5, 10, 'DASS_14=1', 'DASS_15=1', 'DASS_16=1', (75, 101, 53), 0.123, 0.00021941),
 (6, 1, 'DASS_08=0', 'Sosyal_medya=1-3_hours', 'DASS_09=0', (92, 125, 73), 0.034, 0.11834886),
 (6, 2, 'DASS_11=1', 'Günlük_çalışma=1-3_hours', 'DASS_15=1', (74, 113, 53), 0.075, 0.01077933),
 (6, 3, 'DASS_14=1', 'Sosyal_medya=1-3_hours', 'DASS_13=1', (81, 117, 60), 0.061, 0.04106145),
 (6, 4, 'DASS_16=1', 'Günlük_çalışma=1-3_hours', 'DASS_15=1', (76, 113, 54), 0.057, 0.03296723),
 (6, 5, 'DASS_07=1', 'Günlük_çalışma=1-3_hours', 'DASS_08=1', (70, 123, 54), 0.061, 0.03547699),
 (6, 6, 'Akademik_memnuniyet=Evet', 'DASS_09=0', 'DASS_08=0', (88, 129, 70), 0.011, 0.39784183),
 (6, 7, 'DASS_08=0', 'Mesleğin_sosyal_değeri=agree', 'DASS_09=0', (65, 125, 50), 0.01, 0.48017399),
 (6, 8, 'DASS_09=0', 'Ders_dışı_katılım=Evet', 'DASS_08=0', (70, 129, 55), 0.002, 0.56399408),
 (6, 9, 'Akademik_memnuniyet=Evet', 'Uyku_endişe=Hiç', 'Uyku_farkedilme=Hiç_fark_edilmez', (85, 117, 60), 0.103, 0.00043931),
 (6, 10, 'DASS_13=1', 'Sosyal_medya=1-3_hours', 'DASS_14=1', (79, 128, 60), 0.016, 0.36207144),
 (7, 1, 'DASS_08=0', 'Daimi_ikamet=rural', 'DASS_09=0', (65, 125, 53), 0.056, 0.09904958),
 (7, 2, 'Aile_tipi=nuclear', 'DASS_09=0', 'DASS_08=0', (83, 129, 67), 0.023, 0.25315493),
 (7, 3, 'Aile_tipi=nuclear', 'DASS_08=0', 'DASS_09=0', (86, 125, 67), 0.019, 0.30196804),
 (7, 4, 'Aile_tipi=nuclear', 'DASS_07=1', 'DASS_12=1', (77, 121, 58), 0.063, 0.01389125),
 (7, 5, 'Aile_ortamı=strongly-agree', 'DASS_14=0', 'DASS_13=0', (54, 149, 50), 0.113, 0.0055032),
 (7, 6, 'DASS_13=1', 'Mevcut_ikamet=rented_house_or_mess', 'DASS_14=1', (77, 128, 59), 0.023, 0.28691172),
 (7, 7, 'DASS_07=1', 'Mevcut_ikamet=rented_house_or_mess', 'DASS_08=1', (71, 123, 52), 0.022, 0.29493697),
 (7, 8, 'DASS_09=0', 'Daimi_ikamet=rural', 'DASS_08=0', (69, 129, 53), -0.016, 0.75630048),
 (7, 9, 'Aile_tipi=nuclear', 'DASS_15=1', 'DASS_12=1', (81, 121, 58), 0.07, 0.01267316),
 (7, 10, 'Aile_tipi=nuclear', 'DASS_13=1', 'DASS_14=1', (88, 128, 65), -0.005, 0.67052252)]

def component(added, kept, c):
    n_k=kept.bit_count()
    n_kc=(kept&c).bit_count()
    n_ab=(added&kept).bit_count()
    n_abc=(added&kept&c).bit_count()
    cells=[[n_abc,n_ab-n_abc],[n_kc-n_abc,n_k-n_ab-n_kc+n_abc]]
    p=float(fisher_exact(cells,alternative="greater").pvalue)
    delta=n_abc/n_ab-n_kc/n_k
    return delta,p,n_k,n_kc

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--excel',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path('Tablo_B6_Fisher_Bilesenleri.csv'))
    args=ap.parse_args()
    v.INPUT=args.excel.resolve()
    coded,meta,_=v.load_codes()
    assert coded.shape==(328,49)
    masks=dict(zip([x[2] for x in meta],v.masks_from_codes(coded,meta)))
    rows=[]
    for t,j,aa,bb,cc,counts,delta_print,p_print in RULES:
        a,b,c=(masks[x] for x in (aa,bb,cc))
        n_ab=(a&b).bit_count(); n_c=c.bit_count(); n_abc=(a&b&c).bit_count()
        assert (n_ab,n_c,n_abc)==counts,(t,j,counts,(n_ab,n_c,n_abc))
        da,pa,nb,nbc=component(a,b,c)
        db,pb,na,nac=component(b,a,c)
        dm=min(da,db); pm=max(pa,pb)
        assert abs(dm-delta_print)<=.00050001,(t,j,dm,delta_print)
        assert math.isclose(pm,p_print,rel_tol=5e-5,abs_tol=5e-9),(t,j,pm,p_print)
        rows.append(dict(Tablo=t,Sira=j,A=aa,B=bb,C=cc,nA=na,nB=nb,nC=n_c,nAC=nac,nBC=nbc,nAB=n_ab,nABC=n_abc,Delta_A_given_B=da,p_A_given_B=pa,Delta_B_given_A=db,p_B_given_A=pb,Delta_min=dm,p_max=pm,p_max_Bonferroni=min(1,pm*360625)))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print('Validated counts, delta and raw p for all',len(rows),'rules.')
if __name__=='__main__':main()
