# Lead threats (21) versus new threats (31)
| Subset | n | Published mean DREAD-S | LLM mean DREAD-S | MAD five ratings | MAD S | Same band | tau (published vs LLM mean) |
|---|---|---|---|---|---|---|---|
| Lead | 21 | 3.71 | 3.43 | 1.44 | 0.73 | 53% | 0.51 |
| New | 31 | 3.44 | 3.19 | 1.18 | 0.54 | 52% | 0.65 |
| All | 52 | 3.55 | 3.29 | 1.29 | 0.62 | 52% | 0.62 |

Per model, MAD of the five DREAD ratings, lead vs new: LLM A 1.59 / 1.26; LLM B 1.51 / 1.23; LLM C 1.25 / 1.01; LLM D 1.66 / 1.31; LLM E 1.53 / 1.27; LLM F 1.16 / 1.16; LLM G 1.40 / 1.06

Per-run MAD lead 1.44 vs new 1.18 over 21 runs (Mann-Whitney p = 7.8e-05). Wins of new < lead: 7 of 7 models.
Krippendorff alpha across the 21 runs, DREAD-S, lead: 0.71
Krippendorff alpha across the 21 runs, DREAD-S, new: 0.60

Largest panel-minus-published DREAD-S differences (mean of 21 runs):
- DAT-04-T (new): published 3.41, panel 2.54, diff -0.87
- DAT-04-R (lead): published 3.63, panel 2.78, diff -0.85
- DAT-02-R (new): published 3.56, panel 2.80, diff -0.75
- INF-07-T (lead): published 4.19, panel 3.46, diff -0.72
- DAT-05-S (lead): published 3.78, panel 3.12, diff -0.66
- GOV-03-I (lead): published 3.09, panel 2.44, diff -0.65
- GOV-02-T (lead): published 2.87, panel 3.14, diff +0.27
- INF-04-D (lead): published 3.11, panel 3.31, diff +0.20
- SVC-05-I (new): published 2.78, panel 2.96, diff +0.19
- GOV-03-R (new): published 2.43, panel 2.59, diff +0.17
- SVC-04-D (lead): published 3.87, panel 4.02, diff +0.15
- SVC-05-S (lead): published 3.48, panel 3.62, diff +0.14

Panel mean DREAD-S exceeds published for 12 of 52 threats.

Panel top 10 (mean of 21 runs): INF-01-D 4.10, SVC-04-D 4.02, INF-01-S 3.96, DAT-01-T 3.93, INF-02-D 3.92, SVC-03-E 3.90, INF-02-S 3.89, DAT-02-T 3.78, DAT-06-T 3.74, SVC-02-T 3.73
Published top 10: INF-02-D 4.41, DAT-02-T 4.26, INF-02-S 4.26, INF-07-T 4.19, DAT-06-T 4.17, SVC-02-T 4.17, SVC-03-E 4.11, DAT-01-T 4.09, INF-01-D 4.09, INF-02-T 4.04
Overlap 8 of 10.
