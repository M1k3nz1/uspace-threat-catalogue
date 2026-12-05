#!/usr/bin/env python3
"""Every number quoted in Sections 7.4-7.5 of the paper, computed from the raw ratings.
Usage: python3 analysis/paper_numbers.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out results/paper_numbers.md"""
import argparse, csv, itertools, os
import numpy as np
from scipy.stats import kendalltau, rankdata
ap = argparse.ArgumentParser(); ap.add_argument('--pub', required=True); ap.add_argument('--ratings', required=True); ap.add_argument('--out', default='results/paper_numbers.md'); A = ap.parse_args()
D = ['D', 'R', 'E', 'A', 'D2', 'S']; pr = list(csv.DictReader(open(A.pub))); ids = [r['id'] for r in pr]; n = len(ids); ix = {i: k for k, i in enumerate(ids)}
pub = np.array([[int(r[k]) for k in D] for r in pr], float); lead = np.array([r['batch'] == 'lead21' for r in pr])
raw = np.zeros((7, 3, n, 6))
for r in csv.DictReader(open(A.ratings)): raw[ord(r['model'].split()[1][0]) - 65, int(r['run']) - 1, ix[r['id']]] = [float(r[k]) for k in D]
assert (raw > 0).all()
nu = lambda x: 1 + 4 * (np.asarray(x, float) - 1) / 9; ds = lambda a: (nu(a[..., :5]).sum(-1) + a[..., 5]) / 6
band = lambda v: np.select([v <= 1.8, v <= 2.6, v <= 3.4, v <= 4.2], [0, 1, 2, 3], 4); base = ds(pub); bb = band(base)
def kalpha(M):
    m, nn = M.shape; do = sum(((M[:, u][:, None] - M[:, u][None, :]) ** 2).sum() / (m - 1) for u in range(nn)) / (m * nn); v = M.ravel(); N = m * nn
    return 1 - do / (((v[:, None] - v[None, :]) ** 2).sum() / (N * (N - 1)))
def kw(S):
    m, k = S.shape; R = np.array([rankdata(r) for r in S]); Rj = R.sum(0); ss = ((Rj - Rj.mean()) ** 2).sum()
    T = sum((c ** 3 - c).sum() for c in (np.unique(r, return_counts=True)[1] for r in S)); return 12 * ss / (m ** 2 * (k ** 3 - k) - m * T)
L = []; P = lambda s='': (print(s), L.append(s))
nm = 'ABCDEFG'; govk = 12; gov = [i for i, x in enumerate(ids) if x.startswith('GOV')]; anchor = ix['INF-02-D']; top = 10
P('## Per model (means over 3 runs)\n| Rater | Run MAD | DREAD MAD | +-1 | Offset DREAD | Offset S | Offset E | Offset D2 | S +-1 | Bands kept | tau | mean DS | alpha range dims | alpha DREAD-S | W DREAD-S |\n|' + '---|' * 15)
tab = {}
for m in range(7):
    rm = np.mean([np.abs(raw[m, a, :, :5] - raw[m, b, :, :5]).mean() for a, b in itertools.combinations(range(3), 2)])
    dm = np.abs(raw[m, :, :, :5] - pub[:, :5]).mean(); w1 = (np.abs(raw[m, :, :, :5] - pub[:, :5]) <= 1).mean()
    od = (raw[m, :, :, :5] - pub[:, :5]).mean(); os_ = (raw[m, :, :, 5] - pub[:, 5]).mean(); oe = (raw[m, :, :, 2] - pub[:, 2]).mean(); o2 = (raw[m, :, :, 4] - pub[:, 4]).mean()
    s1 = (np.abs(raw[m, :, :, 5] - pub[:, 5]) <= 1).mean(); bk = np.mean([(band(ds(raw[m, r])) == bb).mean() for r in range(3)]); tau = np.mean([kendalltau(base, ds(raw[m, r]))[0] for r in range(3)])
    al = [kalpha(raw[m, :, :, j]) for j in range(6)]; a_ds = kalpha(ds(raw[m])); w_ds = kw(ds(raw[m]))
    tab[nm[m]] = dict(rm=rm, dm=dm, w1=w1, od=od, os=os_, oe=oe, s1=s1, bk=bk, tau=tau, ads=a_ds)
    P(f'| {nm[m]} | {rm:.2f} | {dm:.2f} | {w1:.0%} | {od:+.2f} | {os_:+.2f} | {oe:+.2f} | {o2:+.2f} | {s1:.0%} | {bk:.0%} | {tau:.2f} | {ds(raw[m]).mean():.2f} | {min(al[:5]):.2f}-{max(al[:5]):.2f} | {a_ds:.2f} | {w_ds:.2f} |')
P(f'\nPublished mean DREAD-S {base.mean():.2f}; lead {base[lead].mean():.2f}; new {base[~lead].mean():.2f}')
P('\n## Ranges\n')
P(f"run MAD range {min(t['rm'] for t in tab.values()):.2f}-{max(t['rm'] for t in tab.values()):.2f}; models with run MAD <=0.58: {[k for k, t in tab.items() if t['rm'] <= .58]}")
dims_alpha = np.array([[kalpha(raw[m, :, :, j]) for j in range(6)] for m in range(7)])
P('alpha per dimension per model (min,max over models): ' + ', '.join(f'{D[j]} {dims_alpha[:, j].min():.2f}-{dims_alpha[:, j].max():.2f}' for j in range(6)))
P(f"models whose per-dimension alpha all >=0.63: {[nm[m] for m in range(7) if dims_alpha[m].min() >= .63]}; overall min {dims_alpha.min():.2f} max {dims_alpha.max():.2f}")
P(f"DREAD MAD range {min(t['dm'] for t in tab.values()):.2f}-{max(t['dm'] for t in tab.values()):.2f}; within1 {min(t['w1'] for t in tab.values()):.0%}-{max(t['w1'] for t in tab.values()):.0%}; S within1 {min(t['s1'] for t in tab.values()):.0%}-{max(t['s1'] for t in tab.values()):.0%}")
P('Exploitability offset per model: ' + ', '.join(f"{k} {t['oe']:+.2f}" for k, t in tab.items()))
P('model mean DREAD-S: ' + ', '.join(f'{nm[m]} {ds(raw[m]).mean():.2f}' for m in range(7)))
P('\n## Per run\n| run | tau | bands changed | raised | lowered | top10 overlap | INF-02-D rank | gov in 12 lowest | top band | Critical entries |\n|' + '---|' * 10)
rows = []
for m in range(7):
    for r in range(3):
        s = ds(raw[m, r]); b = band(s); o = np.argsort(-s); rk = int((s > s[anchor]).sum() + 1)
        row = dict(m=nm[m], tau=kendalltau(base, s)[0], ch=int((b != bb).sum()), up=int((b > bb).sum()), dn=int((b < bb).sum()), t10=len(set(o[:top]) & set(np.argsort(-base)[:top])) / top, rk=rk,
                   gv=len(set(gov) & set(np.argsort(s)[:govk])) / len(gov), crit=[ids[i] for i in range(n) if b[i] == 4], first=ids[o[0]])
        rows.append(row); P(f"| {nm[m]}{r + 1} | {row['tau']:.2f} | {row['ch']} | {row['up']} | {row['dn']} | {row['t10']:.0%} | {rk} | {row['gv']:.0%} | {row['first']} | {row['crit']} |")
cl = [r for r in rows if r['m'] in 'ABCDE']
P(f"\nall runs: tau {min(r['tau'] for r in rows):.2f}-{max(r['tau'] for r in rows):.2f}; Claude median tau {np.median([r['tau'] for r in cl]):.2f}; bands changed {min(r['ch'] for r in rows)}-{max(r['ch'] for r in rows)}; top10 overlap {min(r['t10'] for r in rows):.0%}-{max(r['t10'] for r in rows):.0%}; gov {min(r['gv'] for r in rows):.0%}-{max(r['gv'] for r in rows):.0%}")
fl = [r['first'] for r in rows]; mf = max(set(fl), key=fl.count)
P(f"anchor INF-02-D rank range {min(r['rk'] for r in rows)}-{max(r['rk'] for r in rows)}; first in {sum(r['rk'] == 1 for r in rows)} of 21 runs; most frequent first place: {mf} ({fl.count(mf)} runs)")
P(f"runs with a Critical entry: Claude {sum(bool(r['crit']) for r in cl)} of 15; F {sum(bool(r['crit']) for r in rows if r['m'] == 'F')} of 3; G {sum(bool(r['crit']) for r in rows if r['m'] == 'G')} of 3; entries reaching Critical (count of runs): " + str({e: sum(e in r['crit'] for r in rows) for e in sorted({e for r in rows for e in r['crit']})}))
P(f"bands raised per run: Claude max {max(r['up'] for r in cl)}, F {[r['up'] for r in rows if r['m'] == 'F']}, G {[r['up'] for r in rows if r['m'] == 'G']}; lowered per run Claude {min(r['dn'] for r in cl)}-{max(r['dn'] for r in cl)}")
mt = np.array([[kendalltau(ds(raw[a].mean(0)), ds(raw[b].mean(0)))[0] for b in range(7)] for a in range(7)])
cc = [mt[a, b] for a in range(5) for b in range(a + 1, 5)]; cx = [mt[a, b] for a in range(5) for b in (5, 6)]; fg = mt[5, 6]
P(f'tau between model means: within Claude {min(cc):.2f}-{max(cc):.2f}; Claude vs F/G {min(cx):.2f}-{max(cx):.2f}; F vs G {fg:.2f}; with published ranking (model means): ' + ', '.join(f'{nm[m]} {kendalltau(base, ds(raw[m].mean(0)))[0]:.2f}' for m in range(7)))
pairs = [np.mean(band(ds(raw[a].mean(0))) != band(ds(raw[b].mean(0)))) for a in range(7) for b in range(a + 1, 7)]
P(f'share of entries whose band differs between two models (model means): {min(pairs):.0%}-{max(pairs):.0%}')
P(f"S within 1 level overall {np.mean([(np.abs(raw[m, :, :, 5] - pub[:, 5]) <= 1).mean() for m in range(7)]):.0%}; total ratings {raw.shape[0] * raw.shape[1] * n * 6}")
P(f"pooled: 7 model means alpha {kalpha(ds(raw.mean(1))):.2f} W {kw(ds(raw.mean(1))):.2f}; 21 runs alpha {kalpha(ds(raw.reshape(21, n, 6))):.2f} W {kw(ds(raw.reshape(21, n, 6))):.2f}; with published alpha {kalpha(np.vstack([ds(raw.mean(1)), base])):.2f} W {kw(np.vstack([ds(raw.mean(1)), base])):.2f}")
os.makedirs(os.path.dirname(A.out) or '.', exist_ok=True); open(A.out, 'w').write('\n'.join(L) + '\n')
