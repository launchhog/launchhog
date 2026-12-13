"""Pull the final '# Launch review' markdown out of a subagent transcript."""
import json, sys
src, dst = sys.argv[1], sys.argv[2]; last = None
for l in open(src):
    try: o = json.loads(l)
    except Exception: continue
    m = o.get('message') or {}; c = m.get('content')
    if not isinstance(c, list): continue
    for b in c:
        t = None
        if b.get('type') == 'text' and m.get('role') == 'assistant': t = b['text']
        if b.get('type') == 'tool_use' and b.get('name') == 'SubagentHandback':
            t = next((v for v in b['input'].values() if isinstance(v, str) and '# Launch review' in v), None)
        if t and '# Launch review' in t: last = t
assert last, 'no report found'
txt = last[last.find('# Launch review'):]
open(dst, 'w').write(txt.rstrip() + '\n'); print(dst, len(txt), 'chars')
