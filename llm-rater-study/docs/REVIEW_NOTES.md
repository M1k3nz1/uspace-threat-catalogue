# Open points before the results go into the paper

1. **Fields of the 31 new threats are proposals.** The 21 leads use the attack types, vectors and vulnerabilities from the published catalogue
   (`threat_model_all_assets.csv`), unchanged. The sheet only has a scenario sentence for the 31 new threats, so their three other fields
   (`attack_types`, `attack_vectors`, `vulnerabilities`) were written to match the style of the leads and the scenario. They are marked
   `PROPOSED - needs analyst review` in `input/prompt_entries_52.csv`. They must be approved (or changed) by Moiz or Naghmeh **before** the chats are run;
   a change afterwards means rebuilding the prompts and rerunning. They add no information that the scenario does not already state.
2. **Analyst review column is empty** for all 52 rows in the sheet and 31 are "Draft - needs analyst review". The paper says 52 threats are scored; the review status should be settled and recorded.
3. **Entry length.** Scenario text: leads 98 characters on average, new threats 108. Fields: 164 vs 188. The difference is small, so no rewriting was done;
   the analysis reports the lead / new split anyway.
4. **v5 names against old lead scenarios.** The lead scenarios still use the earlier wording (SVC-01 "Fake pilot identity registered" under *Network Identification Service*,
   SVC-02 "tracking system" under *Traffic Information Service*). The models see the v5 asset name with the lead wording. Either accept this or reword the two scenarios
   (and the sheet) first.
5. **Published scores of the 31 are first-draft analyst scores**, not reviewed ratings. The comparison "LLM vs published" for the new 31 therefore measures agreement with a draft;
   say so in the text (the lead / new split in the results makes this visible).
6. Sheet tabs of the four layers still use the legacy asset names; repository README says "51 STRIDE assignments" while the paper has 52.
