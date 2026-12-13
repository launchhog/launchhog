"""Round 7: cut data + truth + route for fresh products (h = from HN, not in the dataset; u = unused dataset products).
Needs meta/<code>.json, briefs/<code>/{PRODUCT.md,ALIAS.json}; optional extra_truth/<pid>.json, maker_comment_ids.json. Output: fresh/<code>/"""
import json, gzip, os, re, shutil, sys, glob
SRC = '<REPO>'; API = SRC + '/site/api'; BT = os.path.dirname(os.path.abspath(__file__))
COMMON = {'brew', 'strata', 'acti', 'whiteboard', 'echo', 'tracer', 'anatomy', 'swipe', 'upstream', 'goldfish', 'open source', 'show hn'}
snap = json.load(gzip.open(BT + '/skill_base/indie-launch-review/data/snapshot.json.gz', 'rt')); INDEX = json.load(open(API + '/index.json'))
MAKER = json.load(open(BT + '/maker_comment_ids.json')) if os.path.exists(BT + '/maker_comment_ids.json') else {}
EXCL = json.load(open(BT + '/excl.json')) if os.path.exists(BT + '/excl.json') else {}
FUTURE = ['hot_date', 'hot_on', 'ignition_platform', 'ignited_by', 'trigger', 'days_to_ignite', 'heat_score', 'github_stars', 'comment_count', 'rank']
NARR = ['why_hot', 'playbook', 'teardown', 'comment_summary', 'heat', 'channels', 'why_tags']
def spreading(c, cut): return (c.get('hot_date') or '0') >= cut or any((p.get('date') or '0') >= cut for p in c.get('posts') or [])
def cut_case(c, cut):
    c = json.loads(json.dumps(c)); sp = spreading(c, cut); c['posts'] = [p for p in c.get('posts') or [] if (p.get('date') or '0') < cut]
    if sp:
        for k in NARR: c.pop(k, None)
        for k in FUTURE: c[k] = None
        if isinstance(c.get('route'), dict): c['route'] = {'first_platform': c['route'].get('first_platform')}
        c['note'] = f'Still spreading on {cut}: later outcome fields removed.'
    else:
        td = c.get('teardown') or {}
        if td.get('timeline'): td['timeline'] = [t for t in td['timeline'] if (t.get('date') or '0') < cut]
        cs = c.get('comment_summary') or {}
        if cs.get('representative'): cs['representative'] = [r for r in cs['representative'] if (r.get('date') or '9') < cut]
    return c, sp
def cut_row(r, sp):
    r = dict(r)
    if sp:
        for k in FUTURE + ['why_tags']: r[k] = None
    return r
for code in sys.argv[1:]:
    M = json.load(open(f'{BT}/meta/{code}.json')); pid = M['pid']; ind = M.get('in_dataset')
    case = json.load(open(f'{API}/cases/{pid}.json')) if ind else {'name': M['name'], 'launch_date': M['launch_date'], 'one_liner': M.get('one_liner', ''), 'route': M.get('route') or {}, 'posts': (M.get('route') or {}).get('posts') or []}
    cut = case['launch_date']; al = json.load(open(f'{BT}/briefs/{code}/ALIAS.json')); ex = [e.lower() for e in EXCL.get(code, [])]
    terms = [t for t in al['real_terms'] + [case['name'], pid] if len(t) >= 4 and t.lower() not in COMMON and not any((e[1:] == t.lower()) if e.startswith('=') else (e in t.lower()) for e in ex)]
    det = re.compile(r'(?<![A-Za-z0-9])(?:' + '|'.join(re.escape(t) for t in sorted(set(terms), key=len, reverse=True)) + r')(?![A-Za-z0-9])', re.I)
    scrub = lambda txt: det.sub('[another project]', txt)
    d = f'{BT}/fresh/{code}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d + '/api/cases'); os.makedirs(d + '/api/comments'); os.makedirs(d + '/data'); os.makedirs(d + '/truth')
    shutil.copy(f'{BT}/briefs/{code}/PRODUCT.md', d + '/PRODUCT.md'); leak = det.findall(open(d + '/PRODUCT.md').read())
    keep = {r['id'] for r in INDEX if r['id'] != pid and (r.get('launch_date') or '9') < cut}; spread = {}; ncom = 0
    for i in keep:
        c, sp = cut_case(json.load(open(f'{API}/cases/{i}.json')), cut); spread[i] = sp
        open(f'{d}/api/cases/{i}.json', 'w').write(scrub(json.dumps(c, ensure_ascii=False)))
        o = json.load(open(f'{API}/comments/{i}.json')); o['comments'] = [x for x in o['comments'] if (x.get('date') or '9') < cut]; o['count'] = len(o['comments']); ncom += o['count']
        open(f'{d}/api/comments/{i}.json', 'w').write(scrub(json.dumps(o, ensure_ascii=False)))
    open(d + '/api/index.json', 'w').write(scrub(json.dumps([cut_row(r, spread[r['id']]) for r in INDEX if r['id'] in keep], ensure_ascii=False)))
    cats = json.load(open(API + '/categories.json'))
    for c in cats: c['product_ids_by_heat'] = [i for i in c['product_ids_by_heat'] if i in keep]
    open(d + '/api/categories.json', 'w').write(scrub(json.dumps(cats, ensure_ascii=False)))
    for f in ('platforms.json', 'meta.json'): shutil.copy(f'{API}/{f}', d + '/api')
    s = json.loads(json.dumps(snap)); s['index'] = [cut_row(r, spread[r['id']]) for r in s['index'] if r['id'] in keep]
    s['cases'] = {k: cut_case(v, cut)[0] for k, v in s['cases'].items() if k in keep}
    for c in s['categories']: c['product_ids_by_heat'] = [i for i in c['product_ids_by_heat'] if i in keep]
    s['meta']['note'] = f'Data as of {cut}: only products launched before this date and comments posted before it.'
    s = json.loads(scrub(json.dumps(s, ensure_ascii=False)))
    with gzip.open(d + '/data/snapshot.json.gz', 'wt') as g: g.write(json.dumps(s))
    json.dump({'api': d + '/api'}, open(d + '/data/source.json', 'w'))
    own = json.load(open(f'{API}/comments/{pid}.json'))['comments'] if ind else []
    xf = f'{BT}/extra_truth/{pid}.json'
    if os.path.exists(xf): own = own + json.load(open(xf))
    mk = set(MAKER.get(pid, [])); real = [c for c in own if (c.get('date') or '0') >= cut and c.get('id') not in mk and c.get('kind') not in ('maker_reply', 'official_account')]
    num = lambda v: float(v) if str(v or '').replace('.', '', 1).isdigit() else 0
    eng = lambda c: num(c.get('score')) + 2 * num(c.get('replies')); real.sort(key=lambda c: -eng(c)); real = real[:220]
    L = [f"# Real reception of {case['name']} (shown to reviewers as \"{al['alias']}\") — {case.get('one_liner','')}",
         f"{len(real)} most-engaged public reactions after launch, all platforms (posts and comments, maker launch intros excluded). Some items may be loosely related; judge what is about this product.\n"]
    for k, c in enumerate(real, 1):
        meta = ' · '.join(str(x) for x in [c['platform'], c.get('kind') or 'comment', c.get('date'), f"{c['score']} pts" if c.get('score') is not None else None, f"{c['replies']} replies" if c.get('replies') else None] if x)
        where = ' — '.join(x for x in (c.get('thread'), c.get('post_title')) if x); t = re.sub(r'\s+', ' ', c['text']).strip()
        L.append(f"[c{k}] ({meta}) {('in: ' + where) if where else ''}\n{t[:700]}{' …' if len(t) > 700 else ''}\n")
    open(d + '/truth/truth.md', 'w').write('\n'.join(L))
    json.dump({f'c{k}': {'platform': c['platform'], 'eng': eng(c), 'date': c.get('date')} for k, c in enumerate(real, 1)}, open(d + '/truth/truth_index.json', 'w'))
    mrf = f"{BT}/maker_replies/{pid}.json"; mr = json.load(open(mrf)) if os.path.exists(mrf) else []
    if mr: open(d + '/truth/maker.md', 'w').write("# The maker's own replies in the launch thread\n\n" + '\n'.join(f"[m{k}] ({r['date']}) replying to: \"{re.sub(chr(10), ' ', r['to'])}\"\n{re.sub(chr(10), ' ', r['text'])}\n" for k, r in enumerate(mr, 1)))
    rt = case.get('route') or {}
    route = {'first_platform': case.get('first_platform') or rt.get('first_platform'), 'ignition_platform': case.get('ignition_platform') or rt.get('ignition_platform'), 'hot_on': case.get('hot_on'), 'days_to_ignite': case.get('days_to_ignite'),
             'trigger': case.get('trigger'), 'ignited_by': case.get('ignited_by'), 'route': {k: v for k, v in rt.items() if k != 'posts'},
             'posts': [{k: p.get(k) for k in ('date', 'platform', 'title', 'metrics', 'author') if p.get(k)} for p in case.get('posts') or []][:12], 'timeline': ((case.get('teardown') or {}).get('timeline') or [])[:10]}
    json.dump(route, open(d + '/route.json', 'w'), ensure_ascii=False, indent=1)
    hits = [os.path.basename(f) for f in glob.glob(d + '/api/**/*.json', recursive=True) if det.search(open(f).read())]
    sz = gzip.open(d + '/data/snapshot.json.gz', 'rt').read(); hits += ['snapshot'] if det.search(sz) else []
    print(f"{code} {pid:24} cut {cut} alias {al['alias']!r} | brief leaks {sorted(set(leak))[:4]} | A sees {len(keep)} products, {ncom} comments, name hits {hits[:3]} | truth {len(real)}")
