#!/usr/bin/env python3
"""Check one raw LLM reply before it is accepted.

Usage:  python3 tools/validate_response.py raw_responses/llm_c_run2.json --run 2 [--write-clean]
Accepts a bare JSON array, a ```json fenced array, or an array with text around it. Checks: 52 entries, the exact id set,
no duplicates, whole-number ratings in range (D,R,E,A,D2 1-10; S 1-5), a rationale per entry, and (warning only) that the
order matches prompts/entry_orders.json for the run. --write-clean rewrites the file as a clean JSON array (the original is
kept as <name>.orig). Exit code 0 = accepted, 1 = rejected. Standard library only.
"""
import argparse, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
RANGE = {'D': (1, 10), 'R': (1, 10), 'E': (1, 10), 'A': (1, 10), 'D2': (1, 10), 'S': (1, 5)}

def extract(text):
    t = text.strip()
    m = re.search(r'```(?:json)?\s*(.*?)```', t, re.S)
    if m: t = m.group(1).strip()
    try: return json.loads(t)
    except json.JSONDecodeError: pass
    a, b = t.find('['), t.rfind(']')
    if a < 0 or b <= a: raise ValueError('no JSON array found (reply truncated or not JSON?)')
    return json.loads(t[a:b + 1])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('--run', type=int, choices=(1, 2, 3), required=True)
    ap.add_argument('--write-clean', action='store_true'); a = ap.parse_args()
    expected = json.load(open(os.path.join(ROOT, 'prompts/entry_orders.json')))[str(a.run)]
    err, warn = [], []
    try: data = extract(open(a.file, encoding='utf-8').read())
    except Exception as e: print('REJECTED:', e); return 1
    if not isinstance(data, list): print('REJECTED: top level is not an array'); return 1
    if len(data) != len(expected): err.append(f'{len(data)} entries instead of {len(expected)}')
    ids = [d.get('id') if isinstance(d, dict) else None for d in data]
    dup = sorted({i for i in ids if ids.count(i) > 1}, key=str)
    if dup: err.append(f'duplicate ids: {dup}')
    miss = [i for i in expected if i not in ids]; extra = [i for i in ids if i not in expected]
    if miss: err.append(f'missing ids: {miss}')
    if extra: err.append(f'unknown ids: {extra}')
    clean = []
    for d in data:
        if not isinstance(d, dict): err.append(f'non-object entry: {d!r}'); continue
        row = {'id': d.get('id')}
        for k, (lo, hi) in RANGE.items():
            v = d.get(k)
            if isinstance(v, bool) or not isinstance(v, (int, float)): err.append(f"{d.get('id')}: {k} missing or not a number ({v!r})"); continue
            if v != int(v): err.append(f"{d.get('id')}: {k}={v} is not a whole number"); continue
            if not lo <= v <= hi: err.append(f"{d.get('id')}: {k}={v} outside {lo}-{hi}"); continue
            row[k] = int(v)
        r = d.get('rationale')
        if not isinstance(r, str) or not r.strip(): warn.append(f"{d.get('id')}: empty rationale")
        row['rationale'] = (r or '').strip(); clean.append(row)
    if not err and ids != expected: warn.append('entries are not in the order of the prompt (ids are right, so this is accepted)')
    if not err:
        for k in RANGE:
            vals = [r[k] for r in clean]
            if len(set(vals)) == 1: warn.append(f'every entry has {k}={vals[0]}: check that the model did not flatten its ratings')
    for w in warn: print('warning:', w)
    if err:
        print('REJECTED:'); [print('  -', e) for e in err[:25]]
        if len(err) > 25: print(f'  ... and {len(err) - 25} more')
        return 1
    print(f'OK: {len(clean)} entries, ids and ranges valid (run {a.run}).')
    for k in RANGE: print(f'  {k}: mean {sum(r[k] for r in clean) / len(clean):.2f}  min {min(r[k] for r in clean)}  max {max(r[k] for r in clean)}')
    if a.write_clean:
        shutil.copyfile(a.file, a.file + '.orig'); json.dump(clean, open(a.file, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        print('clean array written; original kept as', os.path.basename(a.file) + '.orig')
    return 0
if __name__ == '__main__': sys.exit(main())
