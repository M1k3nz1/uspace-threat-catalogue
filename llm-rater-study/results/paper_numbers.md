## Per model (means over 3 runs)
| Rater | Run MAD | DREAD MAD | +-1 | Offset DREAD | Offset S | Offset E | Offset D2 | S +-1 | Bands kept | tau | mean DS | alpha range dims | alpha DREAD-S | W DREAD-S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0.57 | 1.39 | 61% | -1.09 | -0.54 | -1.58 | -1.29 | 93% | 38% | 0.62 | 3.05 | 0.72-0.94 | 0.90 | 0.94 |
| B | 0.70 | 1.34 | 62% | -0.79 | -0.45 | -0.87 | -1.37 | 91% | 47% | 0.55 | 3.18 | 0.75-0.90 | 0.86 | 0.92 |
| C | 0.56 | 1.10 | 71% | -0.51 | +0.34 | -0.96 | -0.81 | 96% | 68% | 0.58 | 3.42 | 0.63-0.89 | 0.86 | 0.92 |
| D | 0.46 | 1.45 | 58% | -1.27 | +0.06 | -1.71 | -1.87 | 97% | 42% | 0.62 | 3.09 | 0.84-0.92 | 0.92 | 0.97 |
| E | 0.57 | 1.38 | 62% | -0.79 | -0.08 | -0.95 | -1.04 | 98% | 49% | 0.55 | 3.24 | 0.81-0.95 | 0.89 | 0.94 |
| F | 0.68 | 1.16 | 71% | +0.38 | +0.26 | -0.26 | +0.47 | 90% | 61% | 0.48 | 3.73 | 0.48-0.92 | 0.66 | 0.85 |
| G | 0.76 | 1.19 | 70% | -0.67 | -0.08 | -0.47 | -0.90 | 93% | 61% | 0.55 | 3.29 | 0.67-0.89 | 0.88 | 0.93 |

Published mean DREAD-S 3.55; lead 3.71; new 3.44

## Ranges

run MAD range 0.46-0.76; models with run MAD <=0.58: ['A', 'C', 'D', 'E']
alpha per dimension per model (min,max over models): D 0.89-0.95, R 0.48-0.86, E 0.67-0.84, A 0.79-0.92, D2 0.70-0.90, S 0.87-0.94
models whose per-dimension alpha all >=0.63: ['A', 'B', 'C', 'D', 'E', 'G']; overall min 0.48 max 0.95
DREAD MAD range 1.10-1.45; within1 58%-71%; S within1 90%-98%
Exploitability offset per model: A -1.58, B -0.87, C -0.96, D -1.71, E -0.95, F -0.26, G -0.47
model mean DREAD-S: A 3.05, B 3.18, C 3.42, D 3.09, E 3.24, F 3.73, G 3.29

## Per run
| run | tau | bands changed | raised | lowered | top10 overlap | INF-02-D rank | gov in 12 lowest | top band | Critical entries |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 0.64 | 32 | 0 | 32 | 60% | 4 | 83% | INF-01-D | [] |
| A2 | 0.59 | 32 | 0 | 32 | 60% | 5 | 83% | INF-01-D | [] |
| A3 | 0.64 | 32 | 0 | 32 | 70% | 3 | 67% | INF-01-D | [] |
| B1 | 0.51 | 24 | 3 | 21 | 60% | 4 | 50% | SVC-04-D | ['SVC-04-D'] |
| B2 | 0.56 | 29 | 2 | 27 | 70% | 3 | 83% | SVC-03-E | [] |
| B3 | 0.60 | 30 | 2 | 28 | 50% | 2 | 100% | INF-01-D | ['INF-01-D'] |
| C1 | 0.60 | 17 | 2 | 15 | 60% | 4 | 50% | INF-01-S | [] |
| C2 | 0.56 | 18 | 1 | 17 | 60% | 6 | 67% | INF-01-S | [] |
| C3 | 0.58 | 15 | 3 | 12 | 70% | 11 | 33% | DAT-01-T | [] |
| D1 | 0.61 | 29 | 0 | 29 | 70% | 4 | 67% | INF-01-D | [] |
| D2 | 0.65 | 35 | 0 | 35 | 80% | 3 | 83% | INF-01-S | [] |
| D3 | 0.61 | 26 | 0 | 26 | 60% | 4 | 67% | INF-01-S | [] |
| E1 | 0.55 | 27 | 0 | 27 | 70% | 4 | 100% | INF-01-D | [] |
| E2 | 0.56 | 29 | 2 | 27 | 70% | 8 | 83% | INF-01-D | ['INF-01-D'] |
| E3 | 0.56 | 24 | 3 | 21 | 70% | 5 | 67% | INF-01-S | ['DAT-01-T', 'INF-01-S', 'INF-01-D', 'INF-02-S'] |
| F1 | 0.47 | 17 | 9 | 8 | 40% | 7 | 50% | SVC-04-D | ['SVC-03-E', 'SVC-04-D', 'DAT-01-T'] |
| F2 | 0.53 | 18 | 7 | 11 | 60% | 24 | 50% | INF-01-D | ['INF-01-D'] |
| F3 | 0.45 | 26 | 22 | 4 | 60% | 4 | 33% | DAT-01-T | ['SVC-01-S', 'SVC-03-E', 'DAT-01-T', 'DAT-06-T', 'DAT-06-D', 'INF-01-D', 'INF-02-D', 'INF-07-E'] |
| G1 | 0.53 | 21 | 1 | 20 | 60% | 10 | 67% | SVC-04-D | [] |
| G2 | 0.51 | 19 | 1 | 18 | 60% | 10 | 83% | SVC-04-D | [] |
| G3 | 0.61 | 21 | 1 | 20 | 60% | 11 | 100% | SVC-04-D | [] |

all runs: tau 0.45-0.65; Claude median tau 0.59; bands changed 15-35; top10 overlap 40%-80%; gov 33%-100%
anchor INF-02-D rank range 2-24; first in 0 of 21 runs; most frequent first place: INF-01-D (8 runs)
runs with a Critical entry: Claude 4 of 15; F 3 of 3; G 0 of 3; entries reaching Critical (count of runs): {'DAT-01-T': 3, 'DAT-06-D': 1, 'DAT-06-T': 1, 'INF-01-D': 5, 'INF-01-S': 1, 'INF-02-D': 1, 'INF-02-S': 1, 'INF-07-E': 1, 'SVC-01-S': 1, 'SVC-03-E': 2, 'SVC-04-D': 2}
bands raised per run: Claude max 3, F [9, 7, 22], G [1, 1, 1]; lowered per run Claude 12-35
tau between model means: within Claude 0.72-0.86; Claude vs F/G 0.65-0.79; F vs G 0.75; with published ranking (model means): A 0.64, B 0.58, C 0.61, D 0.64, E 0.59, F 0.52, G 0.57
share of entries whose band differs between two models (model means): 12%-83%
S within 1 level overall 94%; total ratings 6552
pooled: 7 model means alpha 0.69 W 0.93; 21 runs alpha 0.66 W 0.86; with published alpha 0.67 W 0.90
