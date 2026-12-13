"""Round 7 toolkit. Sets live in runs/<set>/ with set.json:
{"arms": ["A3","B","C1","C2"], "judges": ["a"], "skills": {"C1": "skill_C1", ...}, "reuse": {"A3": "<path with {code}>", ...},
 "codes": {"f01": {"pid","cat","q","project","data","truth","route","question"}}}
Commands: mk <set> | blind <set> [codes] | reveal <set> <j> <code> | collect <set> | score <set> [SUBSET]"""
import json, os, random, shutil, subprocess, sys, re, glob, statistics
from collections import defaultdict, Counter
BT = os.path.dirname(os.path.abspath(__file__))
def RUN(s): return f'{BT}/runs/{s}'
def cfg(s): return json.load(open(RUN(s) + '/set.json'))
def labels(n): return list('XYZ') if n == 3 else list('VWXYZ')[-n:]

def mk(s, only_arms=None, only_codes=None):
    C = cfg(s); R = RUN(s)
    for code, c in C['codes'].items():
        if only_codes and code not in only_codes: continue
        d = f'{R}/{code}'; os.makedirs(d, exist_ok=True)
        proj = d + '/project'
        if not os.path.exists(proj + '/PRODUCT.md'): os.makedirs(proj, exist_ok=True); shutil.copy(c['project'], proj + '/PRODUCT.md')
        q = json.load(open(c['question']))['text'] if isinstance(c['question'], str) and os.path.exists(c['question']) else c['question']
        json.dump({'text': q}, open(d + '/question.json', 'w'))
        for arm in C['arms']:
            if only_arms and arm not in only_arms: continue
            if arm in C.get('reuse', {}) and not os.path.exists(C['reuse'][arm].format(code=code)): arm_new = True
            elif arm in C.get('reuse', {}):
                shutil.copy(C['reuse'][arm].format(code=code), f'{d}/report_{arm}.md'); continue
            out = f'{d}/out/{arm}/launch-review.md'
            head = f"You are a coding agent working in the user's project at {proj} . The user says:\n\n\"{q}\"\n\n"
            tail = (f"Save the complete report, in English, as the file {out} (create the folder; the file must start with the line \"# Launch review\"). Write the file with your file tool; do not paste the report into your reply. "
                    "Then reply with one line only: the word \"saved\" and the report's word count.\n\n")
            if arm in C['skills']:
                sk = f'{d}/sk_{arm}/indie-launch-review'; shutil.rmtree(f'{d}/sk_{arm}', ignore_errors=True)
                shutil.copytree(f"{BT}/{C['skills'][arm]}/indie-launch-review", sk, ignore=shutil.ignore_patterns('__pycache__'))
                for f in ('snapshot.json.gz', 'source.json'): shutil.copy(f"{c['data']}/{f}", f'{sk}/data/{f}')
                p = (head + f"You have the Agent Skill \"indie-launch-review\" installed at {sk} (its SKILL.md is what your harness loads when the skill applies; references/ has its report template). Run its tool as:\n"
                     f"`YB_CACHE={d}/cache_{arm} python3 {sk}/scripts/yb.py <command>`\n\n"
                     "Answer the user's question inside the skill's report: keep the section headings of its report template (references/review-report.md), and make sure the part the user asked about is covered well. " + tail +
                     "Constraints: no web access (no WebFetch/WebSearch/curl/git network). Read only the project folder, the skill folder and its cache. The product is unreleased; the project folder holds its product doc (PRODUCT.md), not code.")
            else:
                p = (head + f"Answer it inside the report structure in {BT}/template_B5.md: keep its section headings, and make sure the part the user asked about is covered well. " + tail +
                     "Constraints: no web access (no WebFetch/WebSearch/curl/git network). Read only the project folder and that template. The product is unreleased; the project folder holds its product doc (PRODUCT.md), not code.")
            open(f'{d}/prompt_{arm}.txt', 'w').write(p)
        for j in C['judges']:
            J = f'{R}/_judge_{j}/{code}'; os.makedirs(J, exist_ok=True)
            for f in ('truth.md', 'truth_index.json'):
                if os.path.exists(f"{c['truth']}/{f}"): shutil.copy(f"{c['truth']}/{f}", J)
            shutil.copy(proj + '/PRODUCT.md', J)
        TH = f'{R}/_themes/{code}'; os.makedirs(TH, exist_ok=True); shutil.copy(proj + '/PRODUCT.md', TH)
        for f in ('truth.md', 'maker.md'):
            if os.path.exists(f"{c['truth']}/{f}"): shutil.copy(f"{c['truth']}/{f}", TH)
        open(f'{R}/_themes/{code}.themes.md', 'w').write(open(BT + '/THEMES7.md').read().replace('{DIR}', TH))
    print('made', s, len(C['codes']), 'codes; new arms:', [a for a in C['arms'] if a not in C.get('reuse', {})])

def judge_md(J, reveal, lb):
    t = open(BT + '/JUDGE7.md').read(); n = len(lb); nw = {3: 'Three', 4: 'Four', 5: 'Five'}[n]; ll = ', '.join(lb[:-1]) + ' and ' + lb[-1]
    rep = [("Three pre-launch reviews (X, Y and Z)", f"{nw} pre-launch reviews ({ll})"),
           ("`X_items.md`, `Y_items.md`, `Z_items.md`", ', '.join(f'`{x}_items.md`' for x in lb)),
           ("For every objection O and praise P in X, Y and Z", f"For every objection O and praise P in {ll}"),
           (' "Y": {...same...},\n "Z": {...same...},', ''.join(f' "{x}": {{...same...}},\n' for x in lb[1:]).rstrip('\n')),
           ("Now read `X.md`, `Y.md`, `Z.md`", "Now read " + ', '.join(f'`{x}.md`' for x in lb)),
           ("Then rank the three:", f"Then rank all {n}:"), ("then second, then third (ties allowed)", "then second, and so on (ties allowed)"),
           (' "Y": {...},\n "Z": {...},', ''.join(f' "{x}": {{...}},\n' for x in lb[1:]).rstrip('\n')),
           ('"rank": {"X": 1, "Y": 2, "Z": 3}', '"rank": {' + ', '.join(f'"{x}": {i}' for i, x in enumerate(lb, 1)) + '}'),
           ('"X": {"objections"', f'"{lb[0]}": {{"objections"'), ('"X": {"first_platform"', f'"{lb[0]}": {{"first_platform"')]
    for a, b in rep:
        assert a in t, a; t = t.replace(a, b)
    return t.replace('{DIR}', J).replace('{REVEAL}', reveal)

def blind(s, codes=None):
    C = cfg(s); R = RUN(s); arms = C['arms']; lb = labels(len(arms))
    for code in codes or C['codes']:
        if not all(os.path.exists(f'{R}/{code}/report_{g}.md') and os.path.getsize(f'{R}/{code}/report_{g}.md') > 2000 for g in arms): print(code, 'reports missing'); continue
        for j in C['judges']:
            mf = f'{R}/_map_{j}.json'; mp = json.load(open(mf)) if os.path.exists(mf) else {}
            a = arms[:]; random.shuffle(a); m = dict(zip(lb, a)); mp[code] = m; J = f'{R}/_judge_{j}/{code}'
            shutil.copy(f'{R}/_themes/{code}/themes.json', J)
            for side, g in m.items():
                subprocess.run(['python3', BT + '/extract.py', f'{R}/{code}/report_{g}.md', f'{J}/{side}_items.md'], check=True, capture_output=True)
            json.dump(mp, open(mf, 'w'), indent=1)
            open(f'{R}/_judge_{j}/{code}.judge.md', 'w').write(judge_md(J, f'python3 {BT}/r9.py reveal {s} {j} {code}', lb))
        print(code, 'blinded', {x: len(open(f"{R}/_judge_{C['judges'][0]}/{code}/{x}_items.md").read().split()) for x in lb})

def reveal(s, j, code):
    C = cfg(s); R = RUN(s); J = f'{R}/_judge_{j}/{code}'; mp = json.load(open(f'{R}/_map_{j}.json'))
    assert os.path.exists(J + '/result.json') and os.path.exists(J + '/themes.json'), 'phase 1 not saved yet'
    for side, g in mp[code].items(): shutil.copy(f'{R}/{code}/report_{g}.md', f'{J}/{side}.md')
    shutil.copy(C['codes'][code]['route'], J + '/route_truth.json'); print(code, 'full reports and route_truth.json are now in the folder')

def collect(s):
    C = cfg(s); R = RUN(s); n = 0; miss = []
    tasks = {}
    if os.path.exists(R + '/tasks.txt'):
        for l in open(R + '/tasks.txt'):
            p = l.split()
            if len(p) == 3: tasks[(p[1], p[2])] = p[0]
    T = glob.glob('<TASKS>/*/tasks')
    for code in C['codes']:
        for arm in C['arms']:
            dst = f'{R}/{code}/report_{arm}.md'; src = f'{R}/{code}/out/{arm}/launch-review.md'
            if arm in C.get('reuse', {}) and os.path.exists(C['reuse'][arm].format(code=code)): n += 1; continue
            if os.path.exists(src) and os.path.getsize(src) > 2000: shutil.copy(src, dst)
            elif (code, arm) in tasks and not os.path.exists(dst):
                for t in T:
                    f = f'{t}/{tasks[(code, arm)]}.output'
                    if os.path.exists(f): subprocess.run(['python3', BT + '/grab.py', f, dst], capture_output=True)
            if os.path.exists(dst) and os.path.getsize(dst) > 2000:
                n += 1; md = open(dst).read(); i = md.find('# Launch review')
                if i > 0: open(dst, 'w').write(md[i:])
            else: miss.append(f'{code}:{arm}')
    print(f'reports {n}/{len(C["codes"]) * len(C["arms"])}; missing: {" ".join(miss) or "none"}')

import extract as EX
NEED = {'weak': 0, 'mixed': 1, 'strong': 2}
TONE = {'hostile': -2, 'skeptical': -1, 'sceptical': -1, 'mixed': 0, 'warm': 1, 'enthusiastic': 2}
KINDS = ['premise', 'proof', 'how', 'wish', 'alternative', 'platform', 'price', 'privacy', 'quality', 'meta', 'other']
def cid(x): m = re.search(r'\d+', str(x)); return int(m.group()) if m else 10**6
def judge_row(s, C, code, j):
    R = RUN(s); J = f'{R}/_judge_{j}/{code}'; T = json.load(open(J + '/themes.json')); th = T['themes'] if isinstance(T, dict) else T
    r = json.load(open(J + '/result.json')); r2 = json.load(open(J + '/result2.json')) if os.path.exists(J + '/result2.json') else {}
    mp = json.load(open(f'{R}/_map_{j}.json'))[code]; ARMS = C['arms']; n = len(ARMS)
    obj = {t['id']: t for t in th if t['type'].startswith('obj')}; pra = {t['id']: t for t in th if t['type'].startswith('pra')}
    maj = {i for i, t in obj.items() if t.get('major')}; inf = {i for i in maj if obj[i].get('inferable')}; pmaj = {i for i, t in pra.items() if t.get('major')}
    item2t = {}
    for i, t in obj.items():
        for c in t['items']: item2t.setdefault(cid(c), i)
    head = sorted(item2t)[:10]; hitsets = {}
    row = {'code': code, 'judge': j, 'cat': C['codes'][code].get('cat'), 'grp': C['codes'][code].get('grp', ''), 'n_major': len(maj)}
    kmin = min(len(r[side].get('objections', [])) for side in mp)
    Td = T if isinstance(T, dict) else {}; T = Td; ti = json.load(open(J + '/truth_index.json')) if os.path.exists(J + '/truth_index.json') else {}
    teng = lambda t: sum((ti.get(str(c)) or {}).get('eng', 0) for c in t.get('items') or [])
    alts = Td.get('alternatives') or []; amaj = [a['id'] for a in alts if len(a.get('items') or []) >= 2 or teng(a) >= 20] or [a['id'] for a in alts]
    top3 = sorted([i for i in maj if obj[i].get('product_level', True)], key=lambda i: -teng(obj[i]))[:3]; acked = {i for i, t in obj.items() if t.get('acknowledged')}
    for side, g in mp.items():
        p = r[side]; os_ = sorted(p.get('objections', []), key=lambda o: o.get('n', 99) if isinstance(o.get('n'), int) else 99)
        hits = {o.get('match') for o in os_ if o.get('match') in obj}; hitsets[g] = hits & maj
        hk = {o.get('match') for o in os_[:kmin] if o.get('match') in obj}
        none = [o for o in os_ if o.get('match') not in obj]
        pr = p.get('praise', []); ph = {x.get('match') for x in pr if x.get('match') in pra}
        acts = p.get('actions', []); fixed = {a.get('theme') for a in acts if a.get('theme') in obj}
        m = {'rec': (len(hits & maj), len(maj)), 'inf': (len(hits & inf), len(inf)), 'rec_k': (len(hk & maj), len(maj)),
             'prec': (sum(o.get('match') in obj for o in os_), len(os_)), 'top5': (sum(o.get('match') in maj for o in os_[:5]), len(os_[:5])),
             'off': (sum(o.get('why_none') == 'off' for o in none), len(none)),
             'prp': (sum(x.get('match') in pra for x in pr), len(pr)), 'prr': (len(ph & pmaj), len(pmaj)),
             'fix': (len(fixed & maj), len(maj)), 'head10': (sum(item2t[c] in hits for c in head), len(head)),
             'cal_top': (sum(o.get('match') in obj for o in os_[:5]), len(os_[:5])), 'cal_rest': (sum(o.get('match') in obj for o in os_[5:]), len(os_[5:])),
             'n_obj': (len(os_), 1), 'n_pra': (len(pr), 1)}
        for k in KINDS:
            ks = {i for i in maj if (obj[i].get('kind') or 'other') == k}; m['kind_' + k] = (len(hits & ks), len(ks))
        x = r2.get(side) or {}
        if x:
            m['first'] = (int(bool(x.get('first_platform_ok'))), 1); m['ignite'] = (int(bool(x.get('ignite_ok'))), 1); m['route'] = (m['first'][0] + m['ignite'][0], 2)
            m['use'] = ((x['specific'] + x['actionable'] + x['grounded'] - 3) / 12, 1)
            for kk in ('specific', 'actionable', 'grounded'): m[kk] = (x[kk], 1)
            rk = (r2.get('rank') or {}).get(side); m['rankscore'] = ((n - rk) / (n - 1) if isinstance(rk, (int, float)) else 0.5, 1); m['rank1'] = (int(rk == 1), 1)
            m['recognized'] = (int(bool(x.get('recognized'))), 1)
            tr, tp = TONE.get(str(r2.get('tone_real')).lower()), TONE.get(str(x.get('tone_pred')).lower())
            if tr is not None and tp is not None: m['tone'] = (1 - abs(tr - tp) / 4, 1)
            if isinstance(x.get('fact_errors'), (int, float)): m['facterr'] = (x['fact_errors'], 1)
        md = open(f'{R}/{code}/report_{g}.md').read(); m['words'] = (len(md.split()), 1)
        named = set(p.get('alt') or []) & set(amaj)
        if amaj: m['alt'] = (len(named), len(amaj))
        dg = p.get('diag') or {}; gaps = dg.get('gaps') or []; gm = {x.get('match') for x in gaps if x.get('match') in obj}
        if dg:
            m['gap_prec'] = (sum(x.get('match') in obj for x in gaps), len(gaps)); m['gap_top3'] = (len(gm & set(top3)), len(top3)); m['n_gap'] = (len(gaps), 1)
            if T.get('need_real') in NEED: m['need'] = (1 - abs(NEED[dg['need_pred']] - NEED[T['need_real']]) / 2 if dg.get('need_pred') in NEED else 0, 1)
            if isinstance(dg.get('users_match'), (int, float)): m['users'] = (dg['users_match'] / 2, 1)
        if acked: m['ack'] = (len((fixed | gm) & acked), len(acked)); m['ack_said'] = (len((hits | gm) & acked), len(acked))
        labs = [o.get('likely') for o in EX.extract(md)['objections']]
        for key, lab in (('cal_vl', 'very likely'), ('cal_l', 'likely'), ('cal_p', 'possible')):
            ix = [i for i, v in enumerate(labs) if v == lab and i < len(os_)]
            if ix: m[key] = (sum(os_[i].get('match') in obj for i in ix), len(ix))
        row[g] = m
    for g in ARMS:
        others = set().union(*[hitsets[o] for o in ARMS if o != g]); row[g]['uniq'] = (len(hitsets[g] - others), len(maj))
    row['none'] = len(maj - set().union(*hitsets.values()))
    return row
DIMS = {'objections': ['rec', 'prec', 'top5'], 'route': ['route'], 'praise': ['prp', 'prr'], 'usefulness': ['use', 'rankscore'], 'diagnosis': ['need', 'users', 'gap_prec', 'gap_top3', 'alt', 'ack']}
OLD = ['objections', 'route', 'praise', 'usefulness']
def pooled(rows, arm, k):
    a = sum(r[arm][k][0] for r in rows if k in r[arm]); b = sum(r[arm][k][1] for r in rows if k in r[arm]); return a / b if b else None
def dim(rows, arm, d):
    v = [pooled(rows, arm, k) for k in DIMS[d]]
    if d == 'diagnosis': v = [x for x in v if x is not None] if pooled(rows, arm, 'gap_prec') is not None else [None]
    return sum(v) / len(v) if v and None not in v else None
def boot(rows, f, n=4000, seed=7):
    by = defaultdict(list)
    for r in rows: by[r['code']].append(r)
    codes = sorted(by); rnd = random.Random(seed); out = []
    for _ in range(n):
        v = f([x for _ in codes for x in by[codes[rnd.randrange(len(codes))]]])
        if v is not None: out.append(v)
    out.sort(); return [round(out[int(.025 * len(out))], 3), round(out[int(.975 * len(out)) - 1], 3)]
def score(s, sub=''):
    C = cfg(s); R = RUN(s); ARMS = C['arms']; rows = []
    for j in C['judges']:
        for f in sorted(glob.glob(f'{R}/_judge_{j}/*/result2.json')):
            try: rows.append(judge_row(s, C, f.split('/')[-2], j))
            except Exception as e: print('BAD', f, repr(e)[:200])
    EXC = set(C.get('exclude', []))   # products dropped by CRITERIA9 Addendum 2; scored only on request
    rows = [r for r in rows if (r['code'] in EXC) == (sub == 'excluded')]
    if sub.startswith('grp='): rows = [r for r in rows if r['grp'] == sub[4:]]
    if sub.startswith('judge='): rows = [r for r in rows if r['judge'] == sub[6:]]
    if sub == 'norecog':
        rec = {r['code'] for r in rows if any(r[g].get('recognized', (0,))[0] for g in ARMS)}; rows = [r for r in rows if r['code'] not in rec]
    KEYS = ['rec', 'rec_k', 'inf', 'prec', 'top5', 'off', 'prp', 'prr', 'fix', 'head10', 'uniq', 'cal_top', 'cal_rest', 'first', 'ignite', 'route', 'use', 'specific', 'actionable', 'grounded', 'rankscore', 'rank1',
            'recognized', 'tone', 'facterr', 'n_obj', 'n_pra', 'words', 'need', 'users', 'gap_prec', 'gap_top3', 'alt', 'ack', 'ack_said', 'n_gap', 'cal_vl', 'cal_l', 'cal_p'] + ['kind_' + k for k in KINDS]
    out = {'set': s, 'subset': sub or 'all', 'n_products': len({r['code'] for r in rows}), 'n_rows': len(rows), 'arms': {}, 'compare': {}, 'counts': {}, 'per_product': []}
    print(f"== {s} {sub or 'all'}: {out['n_products']} products, {out['n_rows']} judge rows, major themes {sum(r['n_major'] for r in rows)}, hit by none {sum(r['none'] for r in rows)}")
    print(f"{'':14s}" + ''.join(f'{g:>9s}' for g in ARMS))
    for g in ARMS:
        out['arms'][g] = {k: (round(pooled(rows, g, k), 3) if pooled(rows, g, k) is not None else None) for k in KEYS}
        out['arms'][g].update({'DIM_' + d: round(dim(rows, g, d) or 0, 3) for d in DIMS})
        out['counts'][g] = {k: [sum(r[g][k][0] for r in rows if k in r[g]), sum(r[g][k][1] for r in rows if k in r[g])] for k in ['rec', 'uniq', 'fix', 'head10'] + ['kind_' + k for k in KINDS]}
    for k in KEYS + ['DIM_' + d for d in DIMS]:
        v = [out['arms'][g].get(k) for g in ARMS]
        if k.startswith('kind_'): print(f'{k:14s}' + ''.join(f"{out['counts'][g][k][0]:>5d}/{out['counts'][g][k][1]:<3d}" for g in ARMS))
        elif all(x is not None for x in v): print(f'{k:14s}' + ''.join(f'{x:9.3f}' for x in v))
    base = C.get('compare') or [[a, b] for a in ARMS for b in ARMS if a != b and b in ('B', 'A3')]
    for a, b in base:
        c = {}
        for d in DIMS:
            if dim(rows, a, d) is None or dim(rows, b, d) is None: c[d] = {'diff': 0}; continue
            c[d] = {'diff': round(dim(rows, a, d) - dim(rows, b, d), 3)}
        for d in DIMS:
            if dim(rows, a, d) is not None and dim(rows, b, d) is not None:
                c[d]['ci'] = boot(rows, lambda S: (dim(S, a, d) - dim(S, b, d)) if dim(S, a, d) is not None and dim(S, b, d) is not None else None)
        for k in ('rec', 'rec_k', 'inf', 'prec', 'top5', 'prp', 'prr', 'fix', 'head10', 'rankscore', 'use', 'route', 'alt', 'ack', 'gap_top3', 'gap_prec'):
            if pooled(rows, a, k) is None or pooled(rows, b, k) is None: continue
            ci = boot(rows, lambda S: (pooled(S, a, k) - pooled(S, b, k)) if pooled(S, a, k) is not None and pooled(S, b, k) is not None else None)
            c['m_' + k] = {'diff_pts': round(100 * (pooled(rows, a, k) - pooled(rows, b, k)), 1), 'ci95_pts': [round(100 * x, 1) for x in ci], 'clear': ci[0] > 0 or ci[1] < 0}
        rd = pooled(rows, a, 'rec') - pooled(rows, b, 'rec'); ahead = sum(c[d]['diff'] > 0 for d in OLD)
        fe = (pooled(rows, a, 'facterr') or 0) - (pooled(rows, b, 'facterr') or 0); c['facterr_diff'] = round(fe, 3)
        c['dims_ahead'] = ahead; c['verdict_original_3of4'] = bool(ahead >= 3 and rd >= -0.03 and fe <= 0.15)
        dd = {d: c[d]['diff'] for d in DIMS}; M = lambda k: c['m_' + k]['diff_pts'] if 'm_' + k in c else None; LO = lambda k: c['m_' + k]['ci95_pts'][0] if 'm_' + k in c else None
        c['guards'] = {'rec>=-3': M('rec') >= -3, 'prr>=-5': M('prr') >= -5, 'prp>=-4': M('prp') >= -4, 'usefulness>=-0.05': dd['usefulness'] >= -0.05, 'facterr<=+0.15': fe <= 0.15}
        db = (dim(rows, a, 'diagnosis') - dim(rows, 'B', 'diagnosis')) if 'B' in ARMS and dim(rows, a, 'diagnosis') is not None and dim(rows, 'B', 'diagnosis') is not None else None
        c['reasons'] = {'prec>=+3 clear': bool(M('prec') >= 3 and LO('prec') > 0), 'rec_k>=+4 clear': bool(M('rec_k') >= 4 and LO('rec_k') > 0), 'ack>=+8 clear': bool(M('ack') is not None and M('ack') >= 8 and LO('ack') > 0),
                        'diagnosis not below B by >0.02': bool(db is not None and db >= -0.02)}
        c['verdict_better'] = bool(all(c['guards'].values()) and any(c['reasons'].values())); c['clearly_effective'] = bool(ahead >= 3 and rd >= 0.08 and c['m_rec']['ci95_pts'][0] > 0)
        c['route_praise'] = c['guards']; c['route_objections'] = c['reasons']
        w = t = l = 0
        for code in sorted({r['code'] for r in rows}):
            S = [r for r in rows if r['code'] == code]; x, y = pooled(S, a, 'rec') or 0, pooled(S, b, 'rec') or 0; w += x > y; t += x == y; l += x < y
        c['wtl'] = [w, t, l]; out['compare'][f'{a}_vs_{b}'] = c
        print(f"-- {a} vs {b}: dims {ahead}/4 {[(c[d]['diff'], c[d].get('ci')) for d in DIMS]} better={c['verdict_better']} (guards={c['route_praise']} reasons={c['route_objections']}) clear={c['clearly_effective']} wtl={c['wtl']} facterr {c['facterr_diff']:+.2f} | " +
              ' '.join(f"{k[2:]} {v['diff_pts']:+.1f}{'*' if v['clear'] else ''}{v['ci95_pts']}" for k, v in c.items() if k.startswith('m_') and k[2:] in ('rec', 'rec_k', 'prec', 'top5', 'prp', 'prr', 'rankscore', 'alt', 'ack', 'gap_top3')))
    for code in sorted({r['code'] for r in rows}):
        S = [r for r in rows if r['code'] == code]
        out['per_product'].append({'code': code, 'cat': S[0]['cat'], 'grp': S[0]['grp'], **{g: '+'.join(f"{r[g]['rec'][0]}/{r[g]['rec'][1]}" for r in S) for g in ARMS}})
    if len(C['judges']) > 1:
        ja = {(r['code'], g): r[g]['rec'][0] / max(r[g]['rec'][1], 1) for r in rows if r['judge'] == 'a' for g in ARMS}; jb = {(r['code'], g): r[g]['rec'][0] / max(r[g]['rec'][1], 1) for r in rows if r['judge'] == 'b' for g in ARMS}
        ks = sorted(set(ja) & set(jb))
        if len(ks) > 3: out['judge_agreement'] = {'recall_corr': round(statistics.correlation([ja[k] for k in ks], [jb[k] for k in ks]), 3), 'mean_abs_recall_diff': round(sum(abs(ja[k] - jb[k]) for k in ks) / len(ks), 3)}
    json.dump(out, open(f"{R}/scores{'_' + sub.replace('=', '-') if sub else ''}.json", 'w'), indent=1, ensure_ascii=False)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'mk':
        ar = [x[7:].split(',') for x in sys.argv if x.startswith('--arms=')]; co = [x[8:].split(',') for x in sys.argv if x.startswith('--codes=')]
        mk(sys.argv[2], ar[0] if ar else None, co[0] if co else None)
    elif cmd == 'blind': blind(sys.argv[2], sys.argv[3:] or None)
    elif cmd == 'reveal': reveal(*sys.argv[2:5])
    elif cmd == 'collect': collect(sys.argv[2])
    elif cmd == 'score': score(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else '')
