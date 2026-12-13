"""Round 9 prep, step 2: MAKER.txt, meta/, extra_truth/, maker_replies/, maker_comment_ids.json, prelaunch_fields.json from products9.json.
products9.json: {"hn": {code: {pref,pid,name,one,cat,handles,tags,open,pricing,maker}}, "ph": {code: {pid,maker_ids,tags,pricing,maker}}}"""
import json, os, re, html, glob
BT = os.path.dirname(os.path.abspath(__file__)); API = '<REPO>/site/api'
P = json.load(open(BT + '/products9.json'))
def plain(t):
    t = re.sub(r'<p>', '\n\n', t or ''); t = re.sub(r'<[^>]+>', '', t); return html.unescape(t).strip()
def desc(x): return sum(1 + desc(k) for k in x.get('children') or [])
for d in ('meta', 'extra_truth', 'maker_replies'): os.makedirs(f'{BT}/{d}', exist_ok=True)
def load(f, dflt): return json.load(open(f)) if os.path.exists(f) else dflt
mids = load(BT + '/maker_comment_ids.json', {}); fields = load(BT + '/prelaunch_fields.json', {})
for code, h in P.get('hn', {}).items():
    d = json.load(open(glob.glob(f"{BT}/hn/{h['pref']}_*.json")[0])); day = d['created_at'][:10]; out, mk, rep, n = [], [], [], [0]
    def walk(x, dp, parent):
        for k in x.get('children') or []:
            t = plain(k.get('text'))
            if t:
                n[0] += 1
                if k.get('author') in h['handles']:
                    mk.append('hn%s' % k['id'])
                    if parent: rep.append({'date': k['created_at'][:10], 'to': parent[:300], 'text': t[:900]})
                else: out.append({'id': 'hn%s' % k['id'], 'platform': 'hn', 'thread': d['title'], 'author': k.get('author'), 'date': k['created_at'][:10], 'replies': desc(k), 'depth': dp,
                                  'url': 'https://news.ycombinator.com/item?id=%s' % k['id'], 'text': t})
            walk(k, dp + 1, t)
    walk(d, 0, '')
    json.dump(out, open(f"{BT}/extra_truth/{h['pid']}.json", 'w'), ensure_ascii=False, indent=1); mids[h['pid']] = mk
    json.dump(rep, open(f"{BT}/maker_replies/{h['pid']}.json", 'w'), ensure_ascii=False, indent=1)
    json.dump({'code': code, 'pid': h['pid'], 'in_dataset': False, 'name': h['name'], 'one_liner': h['one'], 'launch_date': day, 'category': h['cat'], 'hn_id': str(d['id']), 'maker_handle': h['handles'][-1],
               'route': {'first_platform': 'hn', 'ignition_platform': 'hn', 'posts': [{'date': day, 'platform': 'hn', 'title': d['title'], 'metrics': {'points': d['points'], 'comments': n[0]},
                                                                                     'url': 'https://news.ycombinator.com/item?id=%s' % d['id']}]}}, open(f'{BT}/meta/{code}.json', 'w'), ensure_ascii=False, indent=1)
    fields[code] = {'category': h['cat'], 'tags': h['tags'], 'open_source': h['open'], 'pricing': h['pricing'], 'country': None}
    open(f'{BT}/src/{code}/MAKER.txt', 'w').write(h['maker'] + '\n')
    print(code, h['pid'], day, 'truth', len(out), 'maker comments', len(mk), 'maker replies', len(rep))
for code, p in P.get('ph', {}).items():
    c = json.load(open(f"{API}/cases/{p['pid']}.json")); cs = json.load(open(f"{API}/comments/{p['pid']}.json"))['comments']; day = c['launch_date']
    ids = {x['id'] for x in cs}; assert all(m in ids for m in p['maker_ids']), code; mids[p['pid']] = p['maker_ids']
    json.dump({'code': code, 'pid': p['pid'], 'in_dataset': True, 'name': c['name'], 'one_liner': c['one_liner'], 'launch_date': day, 'category': c['category']}, open(f'{BT}/meta/{code}.json', 'w'), ensure_ascii=False, indent=1)
    fields[code] = {'category': c['category'], 'tags': p['tags'], 'open_source': bool(c.get('open_source')), 'pricing': p['pricing'], 'country': c.get('country')}
    open(f'{BT}/src/{code}/MAKER.txt', 'w').write(p['maker'] + '\n')
    rep = [{'date': x.get('date'), 'to': (x.get('thread') or x.get('post_title') or '')[:200], 'text': x['text'][:900]} for x in cs if (x.get('date') or '0') >= day and x.get('kind') == 'maker_reply']
    json.dump(rep, open(f"{BT}/maker_replies/{p['pid']}.json", 'w'), ensure_ascii=False, indent=1)
    real = [x for x in cs if (x.get('date') or '0') >= day and x['id'] not in p['maker_ids'] and x.get('kind') not in ('maker_reply', 'official_account')]
    print(code, p['pid'], day, 'truth', len(real), 'maker replies', len(rep))
json.dump(mids, open(BT + '/maker_comment_ids.json', 'w'), indent=1); json.dump(fields, open(BT + '/prelaunch_fields.json', 'w'), ensure_ascii=False, indent=1)
