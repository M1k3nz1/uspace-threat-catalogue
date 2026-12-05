# Analysis and figure plan (52-threat study)

Same measures, same visual system as the October study, recomputed on 52 entries x 7 models x 3 runs. Nothing is added to the paper that is not in the repository.

## Pipeline
1. `validate_response.py` -> `raw_responses/` -> `ratings/ratings_all_runs.csv` (1,092 rows: id, model, run, D, R, E, A, D2, S, rationale).
2. Scripts of the October study generalised from `INF-02`-style asset ids to threat ids (`INF-02-D`); `published_ratings_52.csv` as input.
3. **Regression test first:** run the generalised scripts on the October 441 ratings and check that every number in `results/summary.md` and `paper_tables.md` is reproduced. Only then run them on the 52.
4. Outputs: `results/*.csv|md`, `figures/*.pdf|png`, `figures/data/*.csv` (the numbers behind each panel), as in October.

## Figures (same layout, palette, sizes, 300 dpi PNG + PDF with embedded fonts)
| Figure | Panels | 52-threat change |
|---|---|---|
| fig1_overview | a alpha heatmap model x dimension; b signed bias (LLM - published); c MAD per model; d band distribution vs published with % bands kept; e Kendall tau per run vs the +/-1 perturbation line; f INF-02 rank; g S confusion matrix | n = 52; panel f follows the rank of the INF-02 threats (4 entries) and the top tier; panel g stays published x LLM |
| fig2_where_models_disagree | a entry x rating signed-deviation heatmap, cells with difference >= 2 labelled; b twelve largest gaps, dot plot with published diamond | 52 rows: taller panel a; lead and new entries separated by a bracket on the y axis |
| fig3_models_vs_published | a tau triangle between models + published row; b pair MAD by family | unchanged |
| **fig4_lead_vs_new** (new) | a MAD and alpha for the 21 leads vs the 31 new threats; b bias by dimension for each batch; c band kept by batch | shows whether agreement with the published ratings holds on the 31 first-draft ratings |

## Tables for the paper (shorter than before; detail goes to the repository and the supplement)
- Table 9 (sensitivity of the model to rating perturbation) and Table 10 (the seven raters side by side) recomputed on 52; one more row group "lead 21 / new 31".
- Section 7.4 text: protocol, agreement, bias, bands kept, the top tier; one sentence on the October 21-threat pilot (archived, same conclusions or not, whichever the numbers say).
- Abstract and contribution bullet: the `\llmres{}` numbers replaced from the new results.

## Additional analyses (new, because there are now 52 threats)
- Asset criticality and adjusted severity (Algorithm 1) recomputed from the LLM-mean threat scores and compared with the published ones: does the asset ranking change?
- Which STRIDE class and which layer the models rate above / below the published ratings.
- Pilot vs full study on the 21 leads: same threats, v5 names, 52-entry context. A drift here is the effect of context and names and is reported, not hidden.
- Calibrated validation (top tier probabilities, rater-pool resampling) exactly as in October.
- The governance entries among the lowest ranked and the INF-02 rank are reported against 52 and not 21.

## Rule
Numbers go into the paper only from the scripts' output. If a result contradicts a sentence already in the paper, the sentence changes.
