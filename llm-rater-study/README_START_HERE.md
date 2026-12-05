# 52-threat LLM-rater study: what to run

One study, one prompt: all 52 U-space threats (21 lead + 31 new) are rated in a single reply with the DREAD-S rubric.
Seven models, three runs each = **21 chats**, **1,092 ratings** (52 threats x 7 models x 3 runs x 6 dimensions = 6,552 numbers).
This replaces the October 21-threat study as the study that goes in the paper; the October study becomes an archived pilot.

## 1. The seven models and settings

| Label | Model | Settings | Where |
|---|---|---|---|
| LLM A | Claude Sonnet 5.5 | High effort / extended thinking | new chat |
| LLM B | Claude Haiku 5.5 | High effort / extended thinking | new chat |
| LLM C | Claude Opus 4.6 | High effort / extended thinking | new chat |
| LLM D | Claude Opus 5 | High effort / extended thinking | new chat |
| LLM E | Claude Opus 5.5 | High effort / extended thinking | new chat |
| LLM F | OpenAI GPT-6 (reasoning) | default reasoning effort | ChatGPT, new chat |
| LLM G | Google Gemini 3.5 Flash-Lite | default | Gemini, new chat |

Same set and same settings as October, so the two studies stay comparable. Settings for every chat:
web access **on**, memory **off** (temporary / incognito chat if the app has one), custom instructions **off**, no project, no attached files.
If a model is no longer selectable, stop and tell me; do not substitute silently.

## 2. Per chat (21 times)

1. Open a **new** chat with the model (never reuse a chat, never run two runs in one chat).
   Do not use the chat where this package was prepared: it contains the published scores.
2. Run n uses `prompts/prompt_order{n}.txt`: run 1 -> order 1, run 2 -> order 2, run 3 -> order 3.
   Paste the **whole file** as the first and only message. Do not add anything.
3. The model must answer with only a JSON array of 52 objects. Save the reply as `raw_responses/llm_{a..g}_run{1..3}.json`
   (for example `llm_c_run2.json`). A ```json fence or a sentence around the array is fine; the validator handles it.
4. Check it: `python3 tools/validate_response.py raw_responses/llm_c_run2.json --run 2 --write-clean`
   It rejects missing, duplicate or unknown ids, ratings out of range (D,R,E,A,D2 are 1-10, S is 1-5) and truncated replies.
5. If a reply is rejected or cut off (52 objects is long, so Haiku or Gemini may stop early): **do not ask the model to continue and do not stitch
   two replies**. Open a new chat and repeat the same run with the same prompt. Write what happened in `runs/run_log.csv` (notes column).
6. Fill one row of `runs/run_log.csv`: date, the exact model name the app shows, effort setting, and the yes/no columns.

Order of work does not matter, but do all three runs of a model with the same settings.

## 3. What to send back

Send the whole folder (or at least `raw_responses/` and `runs/run_log.csv`). I then add the ratings, run the analysis and the figures.
If you want the format confirmed before you do the other 20 chats, send me one validated file first (for example `llm_a_run1.json`).

## 4. What is in this folder

- `prompts/` the three prompts, `entry_orders.json` (the three seeded orders), `SHA256SUMS.txt` (check that the files were not edited: `sha256sum -c prompts/SHA256SUMS.txt`).
- `input/prompt_entries_52.csv` exactly what the models see (no ratings, bands, STRIDE labels or sources).
  `input/published_ratings_52.csv` the published ratings; this is the reference for the analysis and is **never** pasted into a chat.
- `runs/run_log.csv` the 21-row log to fill in.
- `tools/validate_response.py` the reply checker; `tools/build.py` + `tools/data52.py` rebuild every prompt from the sheet data
  (`python3 build.py <repo-root> <out-dir>`).
- `docs/ANALYSIS_AND_FIGURE_PLAN.md` how the results will be analysed and shown; `docs/REVIEW_NOTES.md` open points for Moiz and Naghmeh.

## 5. What changed against the October prompt

Only these, so the October method carries over unchanged: 21 -> 52 in the task and output lines; ConOps v5 asset names (NIS, TIS, FAS, GAS,
WIS, C2/VHF/CNS) and threat ids that now carry the STRIDE letter (e.g. `INF-02-D`); one added sentence (several entries may concern the same asset,
rate each on its own text); "U-Space" -> "U-space" to match the paper. Scales, anchors, SAIL/ARA calibration, the "be discriminating" line, the JSON schema
and the entry layout (asset, attack types, attack vectors, vulnerabilities, scenario) are identical.
Entry order: three seeded orders; no two entries of the same asset are adjacent, there is no run of four same-layer entries, lead and new threats are spread evenly,
and every entry sits at least 8 positions apart in any two orders.
