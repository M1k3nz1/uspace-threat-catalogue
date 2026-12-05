#!/usr/bin/env python3
"""Builds the 52-threat LLM-rater package: entries, seeded entry orders, three prompts, checksums.
Usage: python3 build.py <repo-root with threat-model/threat_model_all_assets.csv> <out-dir>"""
import csv, hashlib, json, os, random, sys
from data52 import ASSET, ROWS, DRAFT_FIELDS, STRIDE
repo, out = sys.argv[1], sys.argv[2]
for d in ('prompts', 'input', 'raw_responses', 'runs', 'tools', 'docs'): os.makedirs(os.path.join(out, d), exist_ok=True)

# ---- lead fields come from the published repo file, the 31 new ones from data52.DRAFT_FIELDS
lead = {r['id']: r for r in csv.DictReader(open(os.path.join(repo, 'threat-model/threat_model_all_assets.csv'), encoding='utf-8'))}
nu = lambda x: 1 + 4 * (x - 1) / 9
def dreads(D, R, E, A, D2, S): return (sum(nu(v) for v in (D, R, E, A, D2)) + S) / 6
def band(v): return 'Minimal' if v <= 1.8 else 'Low' if v <= 2.6 else 'Medium' if v <= 3.4 else 'High' if v <= 4.2 else 'Critical'
entries = []
for tid, scen, D, R, E, A, D2, S, src in ROWS:
    aid, st = tid[:6], tid[7]
    layer, asset = ASSET[aid]
    if src == 'L':
        l = lead[aid]; at, av, vu = l['attack_types'], l['attack_vectors'], l['vulnerabilities']; fs = 'repo threat_model_all_assets.csv (unchanged)'
    else:
        at, av, vu = DRAFT_FIELDS[tid]; fs = 'PROPOSED - needs analyst review'
    v = dreads(D, R, E, A, D2, S)
    entries.append(dict(id=tid, asset_id=aid, stride=STRIDE[st], layer=layer, asset=asset, attack_types=at, attack_vectors=av,
                        vulnerabilities=vu, threat_scenario=scen, D=D, R=R, E=E, A=A, D2=D2, S=S, dreads=round(v, 2), band=band(v),
                        batch='lead21' if src == 'L' else 'new31', field_source=fs))
assert len(entries) == 52 and len({e['id'] for e in entries}) == 52
ids = [e['id'] for e in entries]; E = {e['id']: e for e in entries}

# published ratings (ground truth for the analysis; NEVER put into a prompt)
cols = ['id', 'asset_id', 'stride', 'asset', 'layer', 'batch', 'D', 'R', 'E', 'A', 'D2', 'S', 'dreads', 'band']
with open(os.path.join(out, 'input/published_ratings_52.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, cols, extrasaction='ignore'); w.writeheader(); w.writerows(entries)
# everything that goes into the prompts (and nothing else)
pcols = ['id', 'layer', 'asset', 'attack_types', 'attack_vectors', 'vulnerabilities', 'threat_scenario', 'batch', 'field_source']
with open(os.path.join(out, 'input/prompt_entries_52.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, pcols, extrasaction='ignore'); w.writeheader(); w.writerows(entries)

# ---- three entry orders: seeded simulated annealing under hard constraints
MIN_DIFF = 8                                            # every entry sits at least 8 places apart in any two orders
def adj_viol(o):
    v = sum(o[i][:6] == o[i + 1][:6] for i in range(len(o) - 1))                                   # same asset adjacent
    v += sum(len({E[o[j]]['layer'] for j in range(i, i + 4)}) == 1 for i in range(len(o) - 3))    # run of 4 same-layer entries
    L = [E[t]['batch'] == 'lead21' for t in o]                                                     # leads spread: 5-9 of 21 per third
    v += sum(not (5 <= sum(L[a:b]) <= 9) for a, b in ((0, 17), (17, 34), (34, 52)))
    return v
def diff_viol(o, prev):
    pos = {t: i for i, t in enumerate(o)}
    return sum(abs(pos[t] - {u: i for i, u in enumerate(p)}[t]) < MIN_DIFF for p in prev for t in ids)
def cost(o, prev): return adj_viol(o) + diff_viol(o, prev)
def make(seed, prev):
    rng = random.Random(seed); o = ids[:]; rng.shuffle(o); c = cost(o, prev); T = 1.0
    for it in range(400_000):
        if c == 0: return o
        i, j = rng.sample(range(52), 2); o[i], o[j] = o[j], o[i]; c2 = cost(o, prev)
        if c2 <= c or rng.random() < pow(2.718, (c - c2) / T): c = c2
        else: o[i], o[j] = o[j], o[i]
        T = max(0.05, T * 0.99997)
    raise SystemExit(f'no order found for seed {seed} (cost {c})')
orders = {}; prev = []
for n, seed in ((1, 20261205), (2, 20261206), (3, 20261207)):
    o = make(seed, prev); orders[str(n)] = o; prev.append(o)
json.dump(orders, open(os.path.join(out, 'prompts/entry_orders.json'), 'w'))

# ---- prompt text (October wording; changes marked in docs: 21 -> 52, ConOps v5 names, one added sentence, 'U-space' casing)
HEAD = """You are an expert in unmanned-aircraft (UAS) and U-space cybersecurity and aviation safety. U-space is the European framework for managing unmanned aircraft in low-altitude airspace; its services are delivered by a federation of service providers across four architectural layers (governance and strategic, service, data and information, infrastructure and physical).

Task: rate each of the 52 threat entries below with the DREAD-S rubric. Rate the threat described by each entry (the attack on that asset), using only the text given and your own expert knowledge. Several entries may concern the same asset with different attacks; rate each entry on its own text. Use whole numbers.

Rating scales
- D, Damage potential: how severe is the damage if the attack succeeds? 1 = negligible ... 10 = catastrophic.
- R, Reproducibility: how easily can the attack be repeated? 1 = very hard ... 10 = trivial.
- E, Exploitability: how little effort and skill does it take to launch the attack? 1 = very hard ... 10 = trivial.
- A, Affected assets: how many users or assets are impacted? 1 = few ... 10 = all.
- D2, Discoverability: how easy is it to find the vulnerability? 1 = hidden ... 10 = obvious.
- S, Safety Impact (scale 1-5, calibrated to the SORA SAIL and the EUROCONTROL ARA severity categories): 1 = no safety consequence (SAIL I); 2 = minor (SAIL II); 3 = moderate (SAIL III); 4 = serious (SAIL IV-V); 5 = catastrophic (SAIL V-VI / ARA Cat C).

Be discriminating: use the full range where warranted and do not give every entry similar ratings.

Output format: reply with ONLY a JSON array of 52 objects, one per entry, in the order given, each exactly of the form {"id":"...","D":n,"R":n,"E":n,"A":n,"D2":n,"S":n,"rationale":"one short sentence"}. No other text.

=== ENTRIES ===
"""
def block(t):
    e = E[t]
    return (f"--- {t} | {e['layer']} ---\nAsset: {e['asset']}\nAttack types: {e['attack_types']}\nAttack vectors: {e['attack_vectors']}\n"
            f"Vulnerabilities: {e['vulnerabilities']}\nThreat scenario: {e['threat_scenario']}\n")
sums = []
for n, o in orders.items():
    txt = HEAD + '\n' + '\n'.join(block(t) for t in o)
    p = os.path.join(out, f'prompts/prompt_order{n}.txt'); open(p, 'w', encoding='utf-8', newline='\n').write(txt)
    sums.append(f"{hashlib.sha256(txt.encode('utf-8')).hexdigest()}  prompts/prompt_order{n}.txt")
open(os.path.join(out, 'prompts/SHA256SUMS.txt'), 'w').write('\n'.join(sums) + '\n')
print('\n'.join(sums))
