#!/usr/bin/env python3
"""Writes latex/fig_llm_leads_vs_new.tex: a native TikZ version of figure 4 (published vs LLM-panel DREAD-S, and MAD on lead vs new threats).
Usage: python3 analysis/make_tikz_figure.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out latex/fig_llm_leads_vs_new.tex"""
import argparse, csv
import numpy as np
from scipy.stats import kendalltau
ap = argparse.ArgumentParser(); ap.add_argument('--pub', required=True); ap.add_argument('--ratings', required=True); ap.add_argument('--out', required=True); A = ap.parse_args()
D = ['D', 'R', 'E', 'A', 'D2', 'S']; pr = list(csv.DictReader(open(A.pub))); ids = [r['id'] for r in pr]; ix = {i: k for k, i in enumerate(ids)}; n = len(ids)
pub = np.array([[int(r[k]) for k in D] for r in pr], float); lead = np.array([r['batch'] == 'lead21' for r in pr]); raw = np.zeros((7, 3, n, 6))
for r in csv.DictReader(open(A.ratings)): raw[ord(r['model'].split()[1][0]) - 65, int(r['run']) - 1, ix[r['id']]] = [float(r[k]) for k in D]
nu = lambda x: 1 + 4 * (np.asarray(x, float) - 1) / 9; ds = lambda a: (nu(a[..., :5]).sum(-1) + a[..., 5]) / 6
base = ds(pub); panel = ds(raw.reshape(21, n, 6)).mean(0); tau = kendalltau(base, panel)[0]
mad = {m: (np.abs(raw[m][:, lead, :5] - pub[lead, :5]).mean(), np.abs(raw[m][:, ~lead, :5] - pub[~lead, :5]).mean()) for m in range(7)}
col = ['2a78d6', 'eb6834', '1baf7a', 'eda100', 'e87ba4', '008300', '6250d6']
X0, X1 = 2.0, 4.6; W = 5.6; sc = lambda v: (v - X0) / (X1 - X0) * W
o = [r'\begin{figure*}[!t]', r'\centering', r'\definecolor{leadc}{HTML}{184F95}\definecolor{newc}{HTML}{9EC5F4}\definecolor{newe}{HTML}{256ABF}\definecolor{gridc}{HTML}{DEDDD5}',
     r'\begin{tikzpicture}[x=1cm,y=1cm,font=\scriptsize,>=stealth]']
# panel a
o.append(r'\begin{scope}')
for t in (2.6, 3.4, 4.2): o += [rf'\draw[gridc,very thin] ({sc(t):.3f},0) -- ({sc(t):.3f},{W}); \draw[gridc,very thin] (0,{sc(t):.3f}) -- ({W},{sc(t):.3f});']
o.append(rf'\draw[black!35,dashed] (0,0) -- ({W},{W});')
o.append(rf'\draw[black!60] (0,0) rectangle ({W},{W});')
for t in (2.0, 2.5, 3.0, 3.5, 4.0, 4.5):
    o.append(rf'\draw[black!60] ({sc(t):.3f},0) -- ({sc(t):.3f},-0.08) node[below,inner sep=1pt] {{{t:.1f}}}; \draw[black!60] (0,{sc(t):.3f}) -- (-0.08,{sc(t):.3f}) node[left,inner sep=1pt] {{{t:.1f}}};')
o.append(r'\foreach \x/\y in {' + ','.join(f'{sc(base[i]):.2f}/{sc(panel[i]):.2f}' for i in np.where(~lead)[0]) + r'} \draw[newe,fill=newc,line width=0.3pt] (\x,\y) circle (0.075);')
dm = lambda x, y: rf'\fill[leadc] ({x:.3f},{y + 0.095:.3f}) -- ({x + 0.095:.3f},{y:.3f}) -- ({x:.3f},{y - 0.095:.3f}) -- ({x - 0.095:.3f},{y:.3f}) -- cycle;'
o.append(r'\foreach \x/\y in {' + ','.join(f'{sc(base[i]):.2f}/{sc(panel[i]):.2f}' for i in np.where(lead)[0]) + r'} \fill[leadc] (\x,\y) ++(0,.095) -- ++(.095,-.095) -- ++(-.095,-.095) -- ++(-.095,.095) -- cycle;')
for nm, dx, dy, an in (('INF-02-D', 0.13, 0.0, 'west'), ('INF-01-D', -0.02, 0.12, 'south east'), ('SVC-04-D', -0.12, 0.0, 'east'), ('INF-07-T', 0.1, -0.2, 'north west'), ('GOV-03-R', 0.1, -0.2, 'north west')):
    i = ids.index(nm); o.append(rf'\node[font=\tiny,anchor={an},inner sep=0.5pt,text=black!70] at ({sc(base[i]) + dx:.3f},{sc(panel[i]) + dy:.3f}) {{{nm}}};')
o.append(rf'\node[anchor=north] at ({W / 2},-0.5) {{Published DREAD-S}};')
o.append(rf'\node[rotate=90,anchor=south] at (-0.75,{W / 2}) {{LLM panel DREAD-S (mean of 21 runs)}};')
o.append(rf'\node[anchor=south west,font=\small\bfseries] at (-0.75,{W + 0.6:.2f}) {{(a) The panel ranks like the analyst, but lower}};')
o.append(rf'\node[anchor=south west,font=\tiny,text=black!70] at (-0.75,{W + 0.2:.2f}) {{Kendall $\tau{{=}}{tau:.2f}$; grid: band limits; dashed: equality}};')
o.append(dm(0.35, W - 0.3) + rf' \node[anchor=west,inner sep=1pt] at (0.5,{W - 0.3}) {{Lead threats ({lead.sum()})}};')
o.append(rf'\draw[newe,fill=newc,line width=0.3pt] (0.35,{W - 0.72}) circle (0.075); \node[anchor=west,inner sep=1pt] at (0.5,{W - 0.72}) {{New threats ({(~lead).sum()})}};')
o.append(r'\end{scope}')
# panel b
BX = 9.6; Y0, Y1 = 0.9, 1.8; WB = 7.2; sy = lambda v: (v - Y0) / (Y1 - Y0) * W; xl, xr = BX + 1.5, BX + 1.5 + 3.6
o.append(rf'\begin{{scope}}')
for t in (1.0, 1.2, 1.4, 1.6): o.append(rf'\draw[gridc,very thin] ({BX},{sy(t):.3f}) -- ({BX + WB},{sy(t):.3f}); \node[anchor=east,inner sep=2pt,text=black!60] at ({BX},{sy(t):.3f}) {{{t:.1f}}};')
o.append(rf'\draw[black!60] ({BX},0) -- ({BX},{W}); \draw[black!60] ({BX},0) -- ({BX + WB},0);')
for x, t in ((xl, f'Lead threats\\\\($n{{=}}{lead.sum()}$)'), (xr, f'New threats\\\\($n{{=}}{(~lead).sum()}$)')): o.append(rf'\draw[black!60] ({x},0) -- ({x},-0.08); \node[below,align=center,inner sep=2pt] at ({x},-0.08) {{{t}}};')
for m in range(7): o.append(rf'\definecolor{{m{m}}}{{HTML}}{{{col[m]}}}')
for m in range(7):
    a, b = mad[m]; o.append(rf'\draw[m{m},line width=0.8pt] ({xl},{sy(a):.3f}) -- ({xr},{sy(b):.3f}); \fill[m{m}] ({xl},{sy(a):.3f}) circle (0.09); \fill[m{m}] ({xr},{sy(b):.3f}) circle (0.09);')
ys = sorted((mad[m][1], m) for m in range(7)); pos = [v for v, _ in ys]
for k in range(1, 7): pos[k] = max(pos[k], pos[k - 1] + 0.055)
sh = np.mean([p - v for p, (v, _) in zip(pos, ys)]); pos = [p - sh for p in pos]
for p, (v, m) in zip(pos, ys): o.append(rf'\node[anchor=west,inner sep=1pt,text=m{m},font=\scriptsize\bfseries] at ({xr + 0.3},{sy(p):.3f}) {{{"ABCDEFG"[m]}}}; \draw[black!30,very thin] ({xr + 0.1},{sy(v):.3f}) -- ({xr + 0.3},{sy(p):.3f});')
o.append(rf'\node[rotate=90,anchor=south] at ({BX - 0.75},{W / 2}) {{MAD vs published, five DREAD ratings}};')
o.append(rf'\node[anchor=south west,font=\small\bfseries] at ({BX - 0.75:.2f},{W + 0.6:.2f}) {{(b) Closer to the analyst on the new threats}};')
o.append(rf'\node[anchor=south west,font=\tiny,text=black!70] at ({BX - 0.75:.2f},{W + 0.2:.2f}) {{six of seven models; each line is one model (A--G)}};')
o.append(r'\end{scope}'); o.append(r'\end{tikzpicture}')
o.append(r'\caption{Agreement of the LLM panel with the published ratings of the 52 threats. (a) Published DREAD-S against the mean of the 21 LLM runs; the panel keeps the order of the analyst but rates lower, by about one point on Exploitability, Affected assets, and Discoverability. (b) Mean absolute deviation from the published ratings of the five DREAD ratings, per model, on the 21 lead threats and on the 31 further threats: six of seven models are closer on the further threats, so the lead threats were not an unusually easy sample.}')
o.append(r'\label{fig:llm-scatter}'); o.append(r'\end{figure*}')
open(A.out, 'w').write('\n'.join(o) + '\n'); print('ok', len(o), 'lines; tau', round(tau, 3))
