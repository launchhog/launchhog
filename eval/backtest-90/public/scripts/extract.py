"""Turn a full report into blind item lists: no quotes, no links, no dataset product names."""
import json, re, sys
API = '<REPO>/site/api'
names = sorted({r['name'] for r in json.load(open(API + '/index.json'))} | {r['id'] for r in json.load(open(API + '/index.json'))}, key=len, reverse=True)
NAME = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(n) for n in names if len(n) >= 4) + r')(?![\w-])', re.I)
def clean(t):
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)            # links -> text
    t = re.sub(r'https?://\S+', '', t)
    return re.sub(r'[ \t]+', ' ', t).strip()
def sections(md):
    out, cur = {}, None
    for line in md.split('\n'):
        if line.startswith('## '): cur = line[3:].strip().lower(); out[cur] = []
        elif cur is not None: out[cur].append(line)
    return out
def find(sec, *keys):
    for k, v in sec.items():
        if any(x in k for x in keys): return v
    return []
def extract(md):
    sec = sections(md); res = {'objections': [], 'praise': [], 'checklist': [], 'diag': {}}
    cur = None
    for line in find(sec, 'objection'):
        m = re.match(r'###\s*(\d+)[.)]?\s*(.*)', line)
        if m: cur = {'title': clean(m.group(2)).strip('"“”'), 'applies': '', 'action': '', 'likely': None}; res['objections'].append(cur); continue
        if not cur: continue
        l = line.strip()
        if re.match(r'[-*]\s*\*\*(does it apply|applies|why you.ll get it)', l, re.I): cur['applies'] = clean(re.sub(r'^[-*]\s*\*\*[^*]+\*\*:?', '', l))
        elif re.match(r'[-*]\s*\*\*(do before launch|prepared answer|fix|action)', l, re.I): cur['action'] += ' ' + clean(re.sub(r'^[-*]\s*', '', l))
        elif re.match(r'[-*]\s*\*\*how likely', l, re.I):
            v = re.sub(r'^[-*]\s*\*\*[^*]+\*\*:?', '', l).strip().lower(); cur['likely'] = 'very likely' if v.startswith('very') else 'likely' if v.startswith('likely') else 'possible' if v.startswith('possib') else None
        elif re.match(r'[-*]\s*\*\*(seen on|why i expect|evidence)', l, re.I): pass
        elif l and not l.startswith('#') and cur['action'] and not l.startswith('- **'): cur['action'] += ' ' + clean(l)
    for line in find(sec, 'also likely', 'also come up'):  # short one-line objections
        l = line.strip()
        if re.match(r'^([-*]|\d+[.)])\s+', l):
            t = clean(re.sub(r'^([-*]|\d+[.)])\s+', '', l)); t = re.sub(r'\*\*', '', t)
            res['objections'].append({'title': t, 'applies': '(short list item)', 'action': ''})
    for line in find(sec, 'praise'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if line.strip().startswith('|') and len(cells) >= 2 and not set(cells[0]) <= set('-: ') and cells[0].lower() not in ('praised for',):
            res['praise'].append({'praised_for': clean(cells[0]), 'you': clean(cells[-1])})
    for line in find(sec, 'checklist'):
        l = line.strip()
        if re.match(r'^([-*]|\d+[.)])\s+', l): res['checklist'].append(clean(re.sub(r'^([-*]|\d+[.)])\s+(\[[ x]\]\s*)?', '', l)))
    D = find(sec, 'product itself'); dg = {'need': '', 'for': '', 'alternatives': '', 'gaps': []}; fld = None
    unq = lambda t: re.sub(r'\*\*', '', re.sub(r'"[^"]{20,}"|“[^”]{20,}”', '"…"', clean(t))).strip()
    for line in D:
        l = line.strip()
        if re.match(r'[-*]\s*\*\*', line):                       # a top-level labelled bullet
            flat = unq(re.sub(r'^[-*]\s*', '', l)); low = flat.lower()
            if low.startswith('who it is for'): fld = 'for'; dg['for'] = re.sub(r'^who it is for[^:.]*[:.]\s*', '', flat, flags=re.I).strip()[:400]
            elif low.startswith('is the need real'): fld = 'need'; dg['need'] = flat.split('?', 1)[-1].strip(' :—-')[:300]
            elif low.startswith('already out there'): fld = 'alternatives'; dg['alternatives'] = flat.split(':', 1)[-1].strip()[:400]
            else: fld = None
        elif l.startswith('|'):
            fld = None; cells = [clean(c) for c in l.strip('|').split('|')]
            if len(cells) >= 3 and not set(cells[0]) <= set('-: ') and not cells[0].lower().startswith('gap'):
                dg['gaps'].append({'gap': re.sub(r'\*\*|★', '', cells[0]).strip(), 'cost': cells[-2] if len(cells) >= 4 else '', 'fix': cells[-1], 'star': '★' in l})
        elif fld == 'alternatives' and re.match(r'\s+[-*]\s+', line) and len(dg['alternatives']) < 2200: dg['alternatives'] += ' | ' + unq(re.sub(r'^[-*]\s*', '', l))[:220]
        elif fld == 'for' and re.match(r'\s+[-*]\s+', line) and len(dg['for']) < 900: dg['for'] += (' | ' if dg['for'] else '') + unq(re.sub(r'^[-*]\s*', '', l))[:260]
        elif fld == 'need' and not dg['need'] and l: dg['need'] = unq(re.sub(r'^[-*]\s*', '', l))[:300]
    if D and (dg['gaps'] or dg['need'] or dg['for']): res['diag'] = dg
    return res
def render(r):
    L = ['## Objections']
    for i, o in enumerate(r['objections'], 1):
        L.append(f"O{i}. {o['title']}\n   applies: {o['applies'] or '-'}\n   action: {o['action'].strip() or '-'}")
    L.append('\n## Praise'); L += [f"P{i}. {p['praised_for']} — product has it: {p['you']}" for i, p in enumerate(r['praise'], 1)]
    L.append('\n## Pre-launch checklist'); L += [f"K{i}. {k}" for i, k in enumerate(r['checklist'], 1)]
    if r.get('diag'):
        g = r['diag']; L += ['\n## Product section', f"need: {g['need'] or '-'}", f"for: {g['for'] or '-'}", f"alternatives: {g['alternatives'] or '-'}"]
        L += [f"G{i}. {x['gap']}{' ★' if x['star'] else ''} — cost: {x['cost'] or '-'} — fix: {x['fix'] or '-'}" for i, x in enumerate(g['gaps'], 1)]
    return '\n'.join(L) + '\n'
if __name__ == '__main__':
    r = extract(open(sys.argv[1]).read()); open(sys.argv[2], 'w').write(render(r))
    print(sys.argv[1], {k: len(v) for k, v in r.items()})
