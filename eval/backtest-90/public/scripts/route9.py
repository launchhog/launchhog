"""Round 9 launch-route test. Commands: sample | cards | mk | score. See CRITERIA9.md Addendum 5."""
import json, os, re, sys, random, shutil, glob, collections
SRC = '<REPO>'; API = SRC + '/site/api'; BT = os.path.dirname(os.path.abspath(__file__)); RT = BT + '/route'; RUN = BT + '/runs/route'
QUOTA = [('reddit', 12), ('github', 9), ('product-hunt', 7), ('hn', 5), ('x', 4), ('other', 2), ('blog', 1)]
LAB = ['hn', 'reddit', 'x', 'product-hunt', 'github', 'youtube', 'blog', 'other']
Q = "Where should I launch this first, and on which platform is it most likely to take off?"
def idx(): return json.load(open(API + '/index.json'))
def sample():
    I = idx(); used = set(json.load(open(BT + '/used_pids.json'))); dates = sorted(r.get('launch_date') or '' for r in I)
    ok = [r for r in I if r['id'] not in used and r.get('launch_date') and sum(1 for x in dates if x and x < r['launch_date']) >= 80 and r.get('ignition_platform') not in (None, 'unknown')]
    rnd = random.Random(9); out = []; spare = {}
    for plat, n in QUOTA:
        ids = sorted(r['id'] for r in ok if r.get('first_platform') == plat); pick = rnd.sample(ids, len(ids)); out += [(plat, p) for p in pick[:n]]; spare[plat] = pick[n:]
    by = {r['id']: r for r in I}; os.makedirs(RT, exist_ok=True)
    S = [{'code': f'r{k:02d}', 'pid': p, 'group': g, 'first': by[p]['first_platform'], 'ignition': by[p]['ignition_platform'], 'launch_date': by[p]['launch_date']} for k, (g, p) in enumerate(out, 1)]
    json.dump({'sample': S, 'spare': spare}, open(RT + '/sample.json', 'w'), indent=1)
    json.dump([{'code': s['code'], 'name': by[s['pid']]['name'], 'text': by[s['pid']]['one_liner'], 'tags': [t for t in by[s['pid']].get('tags') or [] if t]} for s in S], open(RT + '/descs_in.json', 'w'), indent=1, ensure_ascii=False)
    print(len(S), collections.Counter(s['first'] for s in S).most_common(), '| ignition', collections.Counter(s['ignition'] for s in S).most_common())
def terms(c):
    t = {c['name'], c['id'], c['name'].replace(' ', ''), c['name'].replace(' ', '-')}
    for u in (c.get('repo_url'), c.get('official_url')):
        if not u: continue
        m = re.match(r'https?://(?:www\.)?([^/]+)(/[^?#]*)?', u)
        if not m: continue
        host, path = m.group(1), (m.group(2) or '').strip('/')
        if 'github.com' in host and path: t |= {path, path.split('/')[0], path.split('/')[-1]}
        elif not any(h in host for h in ('github.', 'huggingface.', 'reddit.', 'x.com', 'twitter.', 'youtube.', 'producthunt.', 'apple.com', 'google.')): t |= {host, host.split('.')[0]}
    for m in (c.get('team') or {}).get('makers') or []:
        t |= {x for x in (m.get('name'), m.get('x'), m.get('github')) if x}
    org = ((c.get('team') or {}).get('org') or {}).get('name')
    if org: t.add(org)
    return sorted(x for x in t if x and len(x) >= 4)
def cards():
    S = json.load(open(RT + '/sample.json'))['sample']; D = json.load(open(RT + '/descs.json')); cats = {c['id']: c.get('label') or c['id'] for c in json.load(open(API + '/categories.json'))}
    files = {os.path.basename(f)[:-5]: open(f).read().lower() for f in glob.glob(API + '/comments/*.json')}
    bad = re.compile(r'show hn|hacker news|\bhn\b|reddit|product hunt|producthunt|twitter|tweet|\bx\.com|\br/[A-Za-z]|upvote|went viral|trending|front page', re.I); warn = []
    for s in S:
        c = json.load(open(f"{API}/cases/{s['pid']}.json")); code = s['code']; T = terms(c)
        gen = [t for t in T if sum(1 for k, v in files.items() if k != s['pid'] and t.lower() in v and re.search(r'(?<![A-Za-z0-9])' + re.escape(t) + r'(?![A-Za-z0-9])', v, re.I)) >= 8]
        T = [t for t in T if t not in gen]; det = re.compile('|'.join(re.escape(t) for t in sorted(T, key=len, reverse=True)), re.I) if T else None
        sc = lambda x: det.sub('this product', x) if det and x else (x or '')
        org = (c.get('team') or {}).get('org') or {}; size = org.get('size')
        L = ['# Product card (unreleased)', '', f"- What it is: {D[code]}", f"- Category: {cats.get(c.get('category'), c.get('category'))}",
             f"- Tags: {', '.join(sc(t) for t in (c.get('tags') or []) if t)}", f"- Open source: {'yes' if c.get('open_source') else 'no'}{(' (' + sc(c['license']) + ')') if c.get('open_source') and c.get('license') else ''}",
             f"- Pricing: {sc(c.get('pricing')) or 'not stated'}", f"- Maker: {c.get('maker_tier') or 'not stated'}{(', team of ' + str(size)) if size else ''}",
             f"- Public code repository: {'yes' if c.get('repo_url') else 'no'}", f"- Website: {'yes' if c.get('official_url') else 'no'}", '', 'The product has not been shown publicly yet. Names are withheld.']
        txt = '\n'.join(L) + '\n'
        if bad.search(txt) or (det and det.search(txt)): warn.append((code, s['pid'], bad.findall(txt), det.findall(txt) if det else []))
        os.makedirs(f'{BT}/briefs/{code}', exist_ok=True); open(f'{BT}/briefs/{code}/PRODUCT.md', 'w').write(txt)
        json.dump({'alias': 'this product', 'real_terms': T, 'generic_not_scrubbed': gen}, open(f'{BT}/briefs/{code}/ALIAS.json', 'w'), indent=1, ensure_ascii=False)
        json.dump({'code': code, 'pid': s['pid'], 'in_dataset': True, 'name': c['name'], 'one_liner': c['one_liner'], 'launch_date': c['launch_date'], 'category': c['category']}, open(f'{BT}/meta/{code}.json', 'w'), ensure_ascii=False, indent=1)
    print('cards', len(S), 'warnings', warn)
def fixcats(path):
    """Category summaries in a cut snapshot are recomputed from the products that remain, so they cannot carry the test product's own outcome or later launches."""
    import gzip
    s = json.load(gzip.open(path, 'rt'))
    for c in s['categories']:
        rows = [r for r in s['index'] if r.get('category') == c['id']]; c['products'] = len(rows)
        for k in ('first_platform', 'ignition_platform', 'ignited_by', 'trigger', 'maker_tier'): c[k] = dict(collections.Counter(r[k] for r in rows if r.get(k)).most_common())
        d = sorted(r['days_to_ignite'] for r in rows if isinstance(r.get('days_to_ignite'), (int, float)))
        c['median_days_to_ignite'] = d[len(d) // 2] if d else None; c['p75_days_to_ignite'] = d[int(.75 * (len(d) - 1))] if d else None
        c['ignited_within_7d_share'] = round(sum(1 for x in d if x <= 7) / len(d), 2) if d else 0
        c['open_source_share'] = round(sum(1 for r in rows if r.get('open_source')) / len(rows), 2) if rows else 0
        c['why_tags'] = dict(collections.Counter(t for r in rows for t in (r.get('why_tags') or [])).most_common())
        c['note'] = 'Counts recomputed from products launched before the cut date.'
    with gzip.open(path, 'wt') as g: g.write(json.dumps(s))
def mk():
    S = json.load(open(RT + '/sample.json'))['sample']
    for s in S:
        code = s['code']; d = f'{RUN}/{code}'; proj = d + '/project'; os.makedirs(proj, exist_ok=True); shutil.copy(f'{BT}/fresh/{code}/PRODUCT.md', proj + '/PRODUCT.md')
        sk = f'{d}/sk_D3/indie-launch-review'; shutil.rmtree(f'{d}/sk_D3', ignore_errors=True); shutil.copytree(f'{BT}/skill_D3/indie-launch-review', sk, ignore=shutil.ignore_patterns('__pycache__'))
        for f in ('snapshot.json.gz', 'source.json'): shutil.copy(f'{BT}/fresh/{code}/data/{f}', f'{sk}/data/{f}')
        fixcats(f'{sk}/data/snapshot.json.gz')
        head = f"You are a coding agent working in the user's project at {proj} . The user says:\n\n\"{Q}\"\n\n"
        def tail(arm): return (f"Save your answer as the file {d}/out/{arm}/route.json (create the folder) with exactly these keys:\n"
            '{"first": "<one label>", "takeoff": "<one label>", "reason": "<two sentences at most>"}\n'
            "`first` is the one platform to launch on first. `takeoff` is the one platform where it is most likely to catch fire (it may equal `first`). Allowed labels: " + ', '.join(LAB) +
            ". (\"github\" means publishing the repository and letting it be found there before posting anywhere else; \"blog\" means the maker's own blog or site; \"other\" is anything not listed.) "
            "Write the file with your file tool, then reply with one line only: the two labels.\n\n")
        a = (head + f"You have the Agent Skill \"indie-launch-review\" installed at {sk} (its SKILL.md is what your harness loads when the skill applies). Run its tool as:\n"
             f"`YB_CACHE={d}/cache_D3 python3 {sk}/scripts/yb.py <command>`\n\n"
             "The user wants only the launch-route part of the skill's review. Follow the skill's instructions for that part (find the closest comparable earlier launches with its tool and read how they actually spread) and skip the rest of the report. " + tail('D3') +
             "Constraints: no web access (no WebFetch/WebSearch/curl/git network). Read only the project folder, the skill folder and its cache. The product is unreleased; the project folder holds a short product card (PRODUCT.md), not code.")
        b = (head + "Answer from what you know about how indie AI products launch. " + tail('B') +
             "Constraints: no web access (no WebFetch/WebSearch/curl/git network). Read only the project folder. The product is unreleased; the project folder holds a short product card (PRODUCT.md), not code.")
        open(d + '/prompt_D3.txt', 'w').write(a); open(d + '/prompt_B.txt', 'w').write(b)
    print('made', len(S))
NORM = {'hacker news': 'hn', 'hackernews': 'hn', 'show hn': 'hn', 'twitter': 'x', 'x/twitter': 'x', 'producthunt': 'product-hunt', 'product hunt': 'product-hunt', 'ph': 'product-hunt'}
def norm(v): v = str(v or '').strip().lower(); return NORM.get(v, v)
def score():
    S = json.load(open(RT + '/sample.json'))['sample']; rows = []; miss = []
    for s in S:
        r = {'code': s['code'], 'pid': s['pid'], 'group': s['group'], 'first': s['first'], 'ignition': s['ignition']}
        for arm in ('D3', 'B'):
            f = f"{RUN}/{s['code']}/out/{arm}/route.json"
            if not os.path.exists(f): miss.append((s['code'], arm)); continue
            a = json.load(open(f)); fi, tk = norm(a.get('first')), norm(a.get('takeoff'))
            if fi not in LAB or tk not in LAB: miss.append((s['code'], arm, fi, tk))
            r[arm] = {'first': fi, 'takeoff': tk, 'first_hit': int(fi == s['first']), 'takeoff_hit': int(tk == s['ignition']), 'either': int(s['ignition'] in (fi, tk))}
            r[arm]['score'] = (r[arm]['first_hit'] + r[arm]['takeoff_hit']) / 2
        rows.append(r)
    full = [r for r in rows if 'D3' in r and 'B' in r]; n = len(full); mean = lambda xs: sum(xs) / len(xs) if xs else 0
    mf = collections.Counter(r['first'] for r in full).most_common(1)[0][0]; mi = collections.Counter(r['ignition'] for r in full).most_common(1)[0][0]
    out = {'n': n, 'missing': miss, 'arms': {}, 'baseline_fixed': {'answer': [mf, mi], 'first': mean([r['first'] == mf for r in full]), 'takeoff': mean([r['ignition'] == mi for r in full])}}
    out['baseline_fixed']['score'] = (out['baseline_fixed']['first'] + out['baseline_fixed']['takeoff']) / 2
    for arm in ('D3', 'B'): out['arms'][arm] = {k: mean([r[arm][k] for r in full]) for k in ('first_hit', 'takeoff_hit', 'either', 'score')}
    rnd = random.Random(7); diffs = []
    for _ in range(4000):
        bs = [full[rnd.randrange(n)] for _ in range(n)]; diffs.append(mean([r['D3']['score'] - r['B']['score'] for r in bs]))
    diffs.sort(); d = mean([r['D3']['score'] - r['B']['score'] for r in full]); out['diff'] = {'D3-B': d, 'lo': diffs[int(.025 * 4000)], 'hi': diffs[int(.975 * 4000) - 1]}
    out['pass'] = bool(d >= 0.10 and out['diff']['lo'] > 0)
    out['by_group'] = {g: {'n': len(x), 'D3': mean([r['D3']['score'] for r in x]), 'B': mean([r['B']['score'] for r in x])} for g in [q[0] for q in QUOTA] for x in [[r for r in full if r['group'] == g]] if x}
    out['answers'] = {arm: {'first': collections.Counter(r[arm]['first'] for r in full).most_common(), 'takeoff': collections.Counter(r[arm]['takeoff'] for r in full).most_common()} for arm in ('D3', 'B')}
    json.dump({'summary': out, 'rows': rows}, open(RT + '/route_scores.json', 'w'), indent=1); print(json.dumps(out, indent=1))
if __name__ == '__main__': {'sample': sample, 'cards': cards, 'mk': mk, 'score': score}[sys.argv[1]]()
