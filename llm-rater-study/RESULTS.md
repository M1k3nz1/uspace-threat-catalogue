# 52-threat LLM-rater study: results at a glance

Seven LLMs (A Claude Sonnet 5.5, B Claude Haiku 5.5, C Claude Opus 4.6, D Claude Opus 5, E Claude Opus 5.5, F OpenAI GPT-6, G Gemini 3.5 Flash-Lite) rated all 52 threats three times each
(21 runs, 1,092 rating sets, 6,552 individual ratings) without seeing the published ratings. Run date: 5 December 2026.

| Rater | Run MAD | DREAD MAD | within 1 | offset DREAD | offset S | S within 1 | bands kept | tau |
|---|---|---|---|---|---|---|---|---|
| A | 0.57 | 1.39 | 61% | -1.09 | -0.54 | 93% | 38% | 0.62 |
| B | 0.70 | 1.34 | 62% | -0.79 | -0.45 | 91% | 47% | 0.55 |
| C | 0.56 | 1.10 | 71% | -0.51 | +0.34 | 96% | 68% | 0.58 |
| D | 0.46 | 1.45 | 58% | -1.27 | +0.06 | 97% | 42% | 0.62 |
| E | 0.57 | 1.38 | 62% | -0.79 | -0.08 | 98% | 49% | 0.55 |
| F | 0.68 | 1.16 | 71% | +0.38 | +0.26 | 90% | 61% | 0.48 |
| G | 0.76 | 1.19 | 70% | -0.67 | -0.08 | 93% | 61% | 0.55 |

Main findings
- Safety Impact (S) is reproduced within one level for 94% of the ratings; the five likelihood ratings are 1.1 to 1.5 points from the analyst, six models rate lower, GPT-6 higher.
- Kendall W of DREAD-S is 0.93 among the seven models and 0.90 with the published ratings; Krippendorff alpha is 0.69 and 0.67 (W ignores level differences).
- Rankings are partly reproduced (tau 0.45 to 0.65 per run); INF-02-D (published first) is never first in the 21 runs (rank 2 to 24); GNSS (INF-01-D) is first in 8.
- The 31 new threats are not harder than the 21 lead threats (MAD 1.18 vs 1.44; tau 0.65 vs 0.51; same-band 52% vs 53%).
- Under rater-calibrated resampling (21 lead entries): tau 0.87 -> 0.51, 8.5 bands change, top-7 stable in 67%, INF-02 first in 19%; 14 of 21 entries stay on the same side of the top-11 cut, 5 undecided, 2 contradicted.

Reproduce (needs numpy scipy matplotlib networkx):
```
python3 analysis/analyze.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out results --anchor INF-02-D --topk 10 --govk 12
python3 analysis/paper_numbers.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv
python3 analysis/calibrated_validation.py --subset lead --edges input/edges.csv    # and --subset all
python3 analysis/make_figures.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out figures --anchor INF-02-D
python3 analysis/lead_vs_new.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out .
python3 analysis/compact_figure.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out .
python3 analysis/make_tikz_figure.py --pub input/published_ratings_52.csv --ratings ratings/ratings_all_runs.csv --out latex/fig_llm_leads_vs_new.tex
```
Caveats: F ran on a free ChatGPT account whose interface did not show a model name (label kept as GPT-6 for consistency with the October pilot). G ran in Google AI Studio at High thinking with search grounding on.
