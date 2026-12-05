#!/usr/bin/env python3
"""Lead threats (21, rated before) versus new threats (31): does the LLM panel treat them differently?
Writes results/lead_vs_new.md, figures/data/fig4*.csv and figures/fig4_leads_vs_new.(pdf|png).
Usage: python3 analysis/lead_vs_new.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out .
"""
import argparse, csv, os
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.stats import kendalltau, spearmanr, mannwhitneyu
ap = argparse.ArgumentParser(); ap.add_argument('--pub', required=True); ap.add_argument('--ratings', required=True); ap.add_argument('--out', default='.')
A = ap.parse_args()
D = ['D', 'R', 'E', 'A', 'D2', 'S']
pr = list(csv.DictReader(open(A.pub))); ids = [r['id'] for r in pr]; pub = np.array([[int(r[k]) for k in D] for r in pr], float)
lead = np.array([r['batch'] == 'lead21' for r in pr]); new = ~lead
raw = list(csv.DictReader(open(A.ratings))); models = list(dict.fromkeys(r['model'] for r in raw)); short = [m.split(' (')[0] for m in models]
idx = {i: k for k, i in enumerate(ids)}
R = {s: np.zeros((3, len(ids), 6)) for s in short}
for r in raw: R[r['model'].split(' (')[0]][int(r['run']) - 1, idx[r['id']]] = [float(r[k]) for k in D]
nu = lambda x: 1 + 4 * (x - 1) / 9; ds = lambda a: (nu(a[..., :5]).sum(-1) + a[..., 5]) / 6
band = lambda v: np.select([v <= 1.8, v <= 2.6, v <= 3.4, v <= 4.2], [0, 1, 2, 3], 4)
base = ds(pub); P = np.concatenate([R[s] for s in short]); mean_all = P.mean(0); dsm = ds(mean_all)
out = ['# Lead threats (21) versus new threats (31)\n']
def row(lbl, m):
    return (f'| {lbl} | {m.sum()} | {base[m].mean():.2f} | {np.mean([ds(r)[m].mean() for r in P]):.2f} | '
            f'{np.abs(P[:, m, :5] - pub[m, :5]).mean():.2f} | {np.abs(P[:, m, 5] - pub[m, 5]).mean():.2f} | '
            f'{np.mean([(band(ds(r))[m] == band(base)[m]).mean() for r in P]):.0%} | {kendalltau(base[m], dsm[m])[0]:.2f} |\n')
out.append('| Subset | n | Published mean DREAD-S | LLM mean DREAD-S | MAD five ratings | MAD S | Same band | tau (published vs LLM mean) |\n|---|---|---|---|---|---|---|---|\n')
out += [row('Lead', lead), row('New', new), row('All', lead | new)]
mad = {s: (np.abs(R[s][:, lead, :5] - pub[lead, :5]).mean(), np.abs(R[s][:, new, :5] - pub[new, :5]).mean()) for s in short}
out.append('\nPer model, MAD of the five DREAD ratings, lead vs new: ' + '; '.join(f'{s} {a:.2f} / {b:.2f}' for s, (a, b) in mad.items()) + '\n')
pm_l = np.array([np.abs(r[lead, :5] - pub[lead, :5]).mean() for r in P]); pm_n = np.array([np.abs(r[new, :5] - pub[new, :5]).mean() for r in P])
u = mannwhitneyu(pm_l, pm_n)
out.append(f'\nPer-run MAD lead {pm_l.mean():.2f} vs new {pm_n.mean():.2f} over {len(P)} runs (Mann-Whitney p = {u.pvalue:.1e}). Wins of new < lead: {sum(mad[s][1] < mad[s][0] for s in short)} of {len(short)} models.\n')
# alpha of the 7-model panel on lead and new
def kalpha(M):
    m, n = M.shape; vals = M.ravel(); do = sum(((M[:, u][:, None] - M[:, u][None, :]) ** 2).sum() / (m - 1) for u in range(n)); N = m * n
    return 1 - (do / N) / (((vals[:, None] - vals[None, :]) ** 2).sum() / (N * (N - 1)))
for lbl, m in (('lead', lead), ('new', new)):
    out.append(f'Krippendorff alpha across the 21 runs, DREAD-S, {lbl}: {kalpha(np.array([ds(r)[m] for r in P])):.2f}\n')
# threats where panel and analyst differ most
dd = dsm - base; o = np.argsort(dd)
out.append('\nLargest panel-minus-published DREAD-S differences (mean of 21 runs):\n')
out += [f'- {ids[i]} ({"lead" if lead[i] else "new"}): published {base[i]:.2f}, panel {dsm[i]:.2f}, diff {dd[i]:+.2f}\n' for i in list(o[:6]) + list(o[-6:][::-1])]
out.append(f'\nPanel mean DREAD-S exceeds published for {(dd > 0).sum()} of {len(ids)} threats.\n')
top = np.argsort(-dsm)[:10]; out.append('\nPanel top 10 (mean of 21 runs): ' + ', '.join(f'{ids[i]} {dsm[i]:.2f}' for i in top) + '\n')
pt = np.argsort(-base)[:10]; out.append('Published top 10: ' + ', '.join(f'{ids[i]} {base[i]:.2f}' for i in pt) + f'\nOverlap {len(set(top) & set(pt))} of 10.\n')
os.makedirs(os.path.join(A.out, 'results'), exist_ok=True); open(os.path.join(A.out, 'results', 'lead_vs_new.md'), 'w').write(''.join(out)); print(''.join(out))
# ---- figure
for f in font_manager.findSystemFonts():
    if 'Inter' in os.path.basename(f) and 'Display' not in os.path.basename(f): font_manager.fontManager.addfont(f)
INK, INK2, MUTED, GRID, AXIS, SURF = '#0b0b0b', '#52514e', '#898781', '#e1e0d9', '#c3c2b7', '#ffffff'
CAT = dict(zip(short, ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#6250d6']))
plt.rcParams.update({'font.family': 'Inter', 'font.size': 7.2, 'axes.edgecolor': AXIS, 'axes.linewidth': 0.7, 'axes.labelcolor': INK2, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'text.color': INK, 'pdf.fonttype': 42, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(6.5, 3.5)); gs = fig.add_gridspec(1, 2, width_ratios=[1.15, 1], wspace=0.34, left=0.075, right=0.985, top=0.80, bottom=0.14)
ax = fig.add_subplot(gs[0, 0])
for t in (1.8, 2.6, 3.4, 4.2): ax.axvline(t, color=GRID, lw=0.6, zorder=0); ax.axhline(t, color=GRID, lw=0.6, zorder=0)
ax.plot([1.8, 4.8], [1.8, 4.8], color=AXIS, lw=0.8, ls=(0, (4, 2)), zorder=1)
ax.scatter(base[new], dsm[new], s=15, color='#9ec5f4', edgecolor='#256abf', lw=0.6, zorder=3, label=f'New threats ({new.sum()})')
ax.scatter(base[lead], dsm[lead], s=17, color='#184f95', edgecolor='#ffffff', lw=0.5, zorder=4, marker='D', label=f'Lead threats ({lead.sum()})')
for nm, off, ha in (('INF-02-D', (0, 7), 'center'), ('INF-01-D', (5, 6), 'left'), ('SVC-04-D', (-6, 1), 'right'), ('INF-07-T', (5, -8), 'left'), ('GOV-03-R', (5, -8), 'left')):
    i = ids.index(nm); ax.annotate(nm, (base[i], dsm[i]), xytext=off, textcoords='offset points', fontsize=5.6, color=INK2, ha=ha)
ax.set_xlim(1.9, 4.6); ax.set_ylim(1.9, 4.6); ax.set_xlabel('Published DREAD-S', fontsize=6.8); ax.set_ylabel(f'LLM panel DREAD-S (mean of {len(P)} runs)', fontsize=6.8)
ax.legend(frameon=False, fontsize=6, loc='upper left', handletextpad=0.3)
ax.annotate('a', (0, 1), xytext=(-2, 24), xycoords='axes fraction', textcoords='offset points', fontsize=8.6, fontweight='bold')
ax.annotate('The panel ranks threats like the analyst, but lower', (0, 1), xytext=(10, 24), xycoords='axes fraction', textcoords='offset points', fontsize=8.0, fontweight='semibold')
ax.annotate(f'Grid lines: band limits; dashed: equality; τ = {kendalltau(base, dsm)[0]:.2f}', (0, 1), xytext=(0, 12), xycoords='axes fraction', textcoords='offset points', fontsize=6.3, color=INK2)
ax = fig.add_subplot(gs[0, 1])
for k, s in enumerate(short):
    ax.plot([0, 1], list(mad[s]), color=CAT[s], lw=1.1, zorder=2); ax.plot([0, 1], list(mad[s]), 'o', ms=5, color=CAT[s], mec=SURF, mew=1, zorder=3)
    pass
ys = sorted((mad[s][1], s) for s in short); pos = [y for y, _ in ys]
for k in range(1, len(pos)): pos[k] = max(pos[k], pos[k - 1] + 0.055)
shift = np.mean([p - y for p, (y, _) in zip(pos, ys)]); pos = [p - shift for p in pos]
for p_, (y, s) in zip(pos, ys): ax.text(1.07, p_, s.split()[1], fontsize=6, va='center', color=CAT[s], fontweight='semibold'); ax.plot([1.02, 1.06], [y, p_], color=AXIS, lw=0.5)
ax.set_xlim(-0.2, 1.3); ax.set_xticks([0, 1]); ax.set_xticklabels([f'Lead threats\n(n = {lead.sum()})', f'New threats\n(n = {new.sum()})'], fontsize=6.8, color=INK2)
ax.set_ylim(0.8, 1.9); ax.yaxis.grid(True, color=GRID, lw=0.6, zorder=0); ax.set_ylabel('MAD vs published, five DREAD ratings', fontsize=6.8)
ax.annotate('b', (0, 1), xytext=(-2, 24), xycoords='axes fraction', textcoords='offset points', fontsize=8.6, fontweight='bold')
ax.annotate('Closer to the analyst on the new threats', (0, 1), xytext=(10, 24), xycoords='axes fraction', textcoords='offset points', fontsize=8.0, fontweight='semibold')
ax.annotate(f'{sum(mad[s][1] < mad[s][0] for s in short)} of {len(short)} models; each line is one model', (0, 1), xytext=(0, 12), xycoords='axes fraction', textcoords='offset points', fontsize=6.3, color=INK2)
os.makedirs(os.path.join(A.out, 'figures', 'data'), exist_ok=True)
for ext in ('pdf', 'png'): fig.savefig(os.path.join(A.out, 'figures', f'fig4_leads_vs_new.{ext}'), dpi=300 if ext == 'png' else None, bbox_inches='tight', pad_inches=0.06)
with open(os.path.join(A.out, 'figures', 'data', 'fig4a_published_vs_panel.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'batch', 'published_dreads', 'panel_dreads']); w.writerows([[ids[i], 'lead21' if lead[i] else 'new31', round(base[i], 3), round(dsm[i], 3)] for i in range(len(ids))])
with open(os.path.join(A.out, 'figures', 'data', 'fig4b_mad_lead_new.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['model', 'MAD_lead', 'MAD_new']); w.writerows([[s, round(a, 3), round(b, 3)] for s, (a, b) in mad.items()])
