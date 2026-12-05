#!/usr/bin/env python3
"""Compact paper figure: signed deviation (LLM panel mean minus published) per asset and rating, plus per-layer summary.
Usage: python3 analysis/compact_figure.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out .
Writes figures/fig5_compact_deviation.(pdf|png) and figures/data/fig5_asset_deviation.csv"""
import argparse, csv, os
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
ap = argparse.ArgumentParser(); ap.add_argument('--pub', required=True); ap.add_argument('--ratings', required=True); ap.add_argument('--out', default='.')
A = ap.parse_args(); D = ['D', 'R', 'E', 'A', 'D2', 'S']; LBL = ['D', 'R', 'E', 'A', 'D₂', 'S']
pr = list(csv.DictReader(open(A.pub))); ids = [r['id'] for r in pr]; idx = {i: k for k, i in enumerate(ids)}
pub = np.array([[int(r[k]) for k in D] for r in pr], float)
raw = list(csv.DictReader(open(A.ratings))); sums = np.zeros((len(ids), 6)); cnt = np.zeros(len(ids))
for r in raw: sums[idx[r['id']]] += [float(r[k]) for k in D]; cnt[idx[r['id']]] += 1
dev = sums / cnt[:, None] - pub
assets = list(dict.fromkeys((r['layer'], r['asset']) for r in pr))
rows = [(l, a, dev[[k for k, r in enumerate(pr) if r['asset'] == a]].mean(0), sum(r['asset'] == a for r in pr)) for l, a in assets]
for f in font_manager.findSystemFonts():
    if 'Inter' in os.path.basename(f) and 'Display' not in os.path.basename(f): font_manager.fontManager.addfont(f)
INK, INK2, MUTED = '#0b0b0b', '#52514e', '#898781'
plt.rcParams.update({'font.family': 'Inter', 'font.size': 6.6, 'pdf.fonttype': 42, 'text.color': INK})
cm = LinearSegmentedColormap.from_list('d', ['#2a78d6', '#ffffff', '#e0524f'])
n = len(rows); fig, ax = plt.subplots(figsize=(3.45, 0.17 * n + 0.9))
M = np.array([r[2] for r in rows]); ax.imshow(M, cmap=cm, vmin=-2.5, vmax=2.5, aspect='auto')
ax.set_xticks(range(6)); ax.set_xticklabels(LBL, fontsize=6.6); ax.xaxis.tick_top(); ax.tick_params(length=0)
ax.set_yticks(range(n)); ax.set_yticklabels([f'{r[1]}' for r in rows], fontsize=5.8, color=INK2)
for i in range(n):
    for j in range(6): ax.text(j, i, f'{M[i, j]:+.1f}', ha='center', va='center', fontsize=5.2, color='#ffffff' if abs(M[i, j]) > 1.6 else INK)
prev = rows[0][0]
for i, r in enumerate(rows):
    if r[0] != prev: ax.axhline(i - 0.5, color=INK, lw=0.7); prev = r[0]
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks(np.arange(-.5, 6, 1), minor=True); ax.set_yticks(np.arange(-.5, n, 1), minor=True); ax.grid(which='minor', color='white', lw=0.8); ax.tick_params(which='minor', length=0)
fig.text(0.0, 0.995, 'LLM panel minus published rating, per asset', fontsize=7.4, fontweight='semibold', va='top')
os.makedirs(os.path.join(A.out, 'figures', 'data'), exist_ok=True)
for ext in ('pdf', 'png'): fig.savefig(os.path.join(A.out, 'figures', f'fig5_compact_deviation.{ext}'), dpi=300 if ext == 'png' else None, bbox_inches='tight', pad_inches=0.05)
with open(os.path.join(A.out, 'figures', 'data', 'fig5_asset_deviation.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['layer', 'asset', 'n_threats'] + D); w.writerows([[r[0], r[1], r[3]] + list(np.round(r[2], 2)) for r in rows])
print(n, 'assets;', 'overall mean signed dev', np.round(dev.mean(0), 2))
