from pathlib import Path
import sys
import numpy as np
import verify_perm_apriori as base

REPEATS = 499
SEED = 20261208

def main():
    base.OUT.mkdir(parents=True, exist_ok=True)
    coded, meta, _ = base.load_codes()
    n = coded.shape[0]
    dass = sorted({j for j, _, _, name in meta if name.startswith('DASS_')})
    assert n == 328 and coded.shape[1] == 49 and len(dass) == 21
    other = [j for j in range(coded.shape[1]) if j not in dass]
    obs, _, _, _, _, _ = base.evaluate(base.masks_from_codes(coded, meta), meta, n)
    assert [obs[g] for g in base.GROUPS] == [293,3232,1259,2246,6]
    rng = np.random.default_rng(SEED)
    results = []
    for i in range(REPEATS):
        shuffled = coded.copy()
        order = rng.permutation(n)
        shuffled[:, dass] = coded[order][:, dass]
        assert np.array_equal(shuffled[:, other], coded[:, other])
        rules, _, _, _, _, _ = base.evaluate(base.masks_from_codes(shuffled, meta), meta, n)
        assert rules[base.GROUPS[0]] == obs[base.GROUPS[0]]
        assert rules[base.GROUPS[1]] == obs[base.GROUPS[1]]
        results.append([rules[g] for g in base.GROUPS])
        if (i+1) % 100 == 0 or i+1 == REPEATS:
            print(f'{i+1}/{REPEATS}', flush=True)
    arr = np.asarray(results, dtype=int)
    output = []
    for j,g in enumerate([*base.GROUPS, 'TOPLAM']):
        vals = arr[:,j] if j < len(base.GROUPS) else arr.sum(axis=1)
        observed = obs[g] if j < len(base.GROUPS) else sum(obs.values())
        ge = int((vals >= observed).sum())
        output.append([g, observed, REPEATS, float(vals.mean()), int(vals.min()), int(vals.max()), ge, (1+ge)/(REPEATS+1)])
    base.write_csv(base.OUT/'DASS21_Blok_Permutasyon_Ozeti.csv', ['Kural grubu','Gozlenen','Tekrar','Ortalama','En_dusuk','En_yuksek','Gozlenenden_buyuk_esit','Monte_Carlo_p'],output)
    base.write_csv(base.OUT/'DASS21_Blok_Permutasyon_499_Ham_Tekrarlar.csv', ['Tekrar',*base.GROUPS,'TOPLAM'], [[i+1,*r,sum(r)] for i,r in enumerate(arr.tolist())])
    for row in output: print(row, flush=True)

if __name__ == '__main__': main()
