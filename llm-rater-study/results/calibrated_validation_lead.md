# Calibrated validation results

## 1. Rating perturbation: paper scheme vs disagreement observed between raters
pm1: tau=0.87 bands_changed=2.5 top7=0.94 INF-02_first=0.74 INF-02_top3=0.96 gov_in_lowest5=0.99
pool_independent: tau=0.51 bands_changed=8.5 top7=0.67 INF-02_first=0.19 INF-02_top3=0.50 gov_in_lowest5=0.83
one_rater: tau=0.53 bands_changed=9.4 top7=0.69 INF-02_first=0.09 INF-02_top3=0.59 gov_in_lowest5=0.85

Tier membership (independent rater-pool draws): P(entry in top 11 of 21)
  SVC-04 published 3.87 rank 8  P(top11)=1.00  P(keeps published band)=0.92
  DAT-01 published 4.09 rank 7  P(top11)=1.00  P(keeps published band)=0.95
  INF-02 published 4.41 rank 1  P(top11)=1.00  P(keeps published band)=0.06
  SVC-03 published 4.11 rank 6  P(top11)=1.00  P(keeps published band)=0.98
  INF-01 published 3.87 rank 8  P(top11)=0.99  P(keeps published band)=0.94
  SVC-02 published 4.17 rank 4  P(top11)=0.98  P(keeps published band)=1.00
  DAT-02 published 4.26 rank 2  P(top11)=0.98  P(keeps published band)=0.01
  DAT-06 published 4.17 rank 4  P(top11)=0.96  P(keeps published band)=0.97
  SVC-05 published 3.48 rank 15  P(top11)=0.85  P(keeps published band)=0.92
  INF-07 published 4.19 rank 3  P(top11)=0.58  P(keeps published band)=0.62
  INF-03 published 3.65 rank 13  P(top11)=0.48  P(keeps published band)=0.55
  DAT-03 published 3.41 rank 16  P(top11)=0.37  P(keeps published band)=0.52
  SVC-01 published 3.78 rank 10  P(top11)=0.26  P(keeps published band)=0.39
  INF-04 published 3.11 rank 18  P(top11)=0.21  P(keeps published band)=0.69
  INF-05 published 3.72 rank 12  P(top11)=0.20  P(keeps published band)=0.27
  GOV-02 published 2.87 rank 21  P(top11)=0.07  P(keeps published band)=0.86
  INF-06 published 3.19 rank 17  P(top11)=0.05  P(keeps published band)=0.92
  DAT-05 published 3.78 rank 10  P(top11)=0.03  P(keeps published band)=0.05
  DAT-04 published 3.63 rank 14  P(top11)=0.00  P(keeps published band)=0.00
  GOV-01 published 3.09 rank 19  P(top11)=0.00  P(keeps published band)=0.60
  GOV-03 published 3.09 rank 19  P(top11)=0.00  P(keeps published band)=0.27
stable upper tier (>=0.8): 9 ['SVC-04', 'DAT-01', 'INF-02', 'SVC-03', 'INF-01', 'SVC-02', 'DAT-02', 'DAT-06', 'SVC-05']
stable lower tier (<=0.2): 7 ['GOV-03', 'GOV-01', 'DAT-04', 'DAT-05', 'INF-06', 'GOV-02', 'INF-05']
uncertain: 5 ['SVC-01', 'DAT-03', 'INF-03', 'INF-04', 'INF-07']
published top 11: ['DAT-01', 'DAT-02', 'DAT-05', 'DAT-06', 'INF-01', 'INF-02', 'INF-07', 'SVC-01', 'SVC-02', 'SVC-03', 'SVC-04']
published side of the top-11 cut reproduced in >=80% of draws: 14 ['GOV-01', 'GOV-02', 'GOV-03', 'SVC-02', 'SVC-03', 'SVC-04', 'DAT-01', 'DAT-02', 'DAT-04', 'DAT-06', 'INF-01', 'INF-02', 'INF-05', 'INF-06']
contradicted in >=80% of draws: 2 ['SVC-05', 'DAT-05']
uncertain: 5 ['SVC-01', 'DAT-03', 'INF-03', 'INF-04', 'INF-07']
mean share of entries on the same side of the top-11 cut as the published ranking: 0.79

## 2. Agreement of the published ratings with the LLM panel
consensus (mean of 7 models) vs published: tau=0.51 rho=0.75  top11 overlap=0.82
leave-one-out tau with the mean of the other raters: published 0.51; LLM models 0.72-0.93
per-dimension Spearman rho, published vs consensus: D 0.74, R 0.54, E 0.48, A 0.19, D2 0.22, S 0.73
Krippendorff alpha with published as 8th rater (model means): D 0.72, R 0.59, E 0.48, A 0.64, D2 0.51, S 0.81
dropping D2: tau(published, consensus) 0.51 -> 0.60
Kendall's W of the DREAD-S rankings: 7 models (mean of runs) 0.92 (p=6.1e-18); all 21 runs 0.85 (p=2.2e-63); 7 models plus published as 8th rater 0.88
Kendall's W per model over its 3 runs: A 0.95, B 0.94, C 0.94, D 0.97, E 0.95, F 0.83, G 0.93

Krippendorff alpha vs Kendall W, same raters (DREAD-S, then Exploitability and Discoverability):
  DREAD-S  within a model (range over 7)  alpha 0.75-0.94  W 0.83-0.97
  DREAD-S  7 models                       alpha 0.73       W 0.92
  DREAD-S  all 21 runs                    alpha 0.71       W 0.85
  DREAD-S  7 models + published           alpha 0.68       W 0.88
  E        within a model (range over 7)  alpha 0.44-0.88  W 0.67-0.92
  E        7 models                       alpha 0.64       W 0.81
  E        all 21 runs                    alpha 0.58       W 0.69
  E        7 models + published           alpha 0.48       W 0.74
  D2       within a model (range over 7)  alpha 0.75-0.93  W 0.82-0.96
  D2       7 models                       alpha 0.67       W 0.82
  D2       all 21 runs                    alpha 0.63       W 0.76
  D2       7 models + published           alpha 0.51       W 0.70

## 3. Alternative aggregation schemes on the published ratings (vs Eq. 1)
  S only                       tau=0.81 rho=0.91 top7=0.86
  mean of five nu (no S)       tau=0.84 rho=0.95 top7=1.00
  L x I (L=R,E,D2; I=D,A,S)    tau=0.98 rho=1.00 top7=1.00
  mean five nu x S             tau=0.94 rho=0.99 top7=1.00
  max                          tau=0.82 rho=0.91 top7=0.86
  ordinal 5x5 matrix           tau=0.88 rho=0.95 top7=0.86
  z-score mean                 tau=0.92 rho=0.98 top7=1.00
  PC1                          tau=0.97 rho=1.00 top7=1.00
  PC1 explains 61% of variance

## 4. Propagation graph: structure vs score, and edge noise
Spearman rho of DREAD-S with downstream reach -0.17, with out-degree 0.39
baseline core 8, within two hops of a catastrophic asset: 16 of 16
  p=0.1 delete: core size mean 7.1, P(core>=6)=0.86, core members kept 0.89, SVC-03 and DAT-02 both in core 0.95, mean assets within 2 hops 14.7 of 16
  p=0.1 rewire: core size mean 9.2, P(core>=6)=0.97, core members kept 0.94, SVC-03 and DAT-02 both in core 0.98, mean assets within 2 hops 15.0 of 16
  p=0.2 delete: core size mean 6.1, P(core>=6)=0.65, core members kept 0.76, SVC-03 and DAT-02 both in core 0.84, mean assets within 2 hops 13.2 of 16
  p=0.2 rewire: core size mean 10.7, P(core>=6)=0.97, core members kept 0.90, SVC-03 and DAT-02 both in core 0.95, mean assets within 2 hops 14.2 of 16
  p=0.3 delete: core size mean 5.0, P(core>=6)=0.41, core members kept 0.62, SVC-03 and DAT-02 both in core 0.68, mean assets within 2 hops 11.6 of 16
  p=0.3 rewire: core size mean 11.8, P(core>=6)=0.97, core members kept 0.88, SVC-03 and DAT-02 both in core 0.92, mean assets within 2 hops 13.5 of 16
