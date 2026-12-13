"""Round 9 prep: maker-written launch material for dataset products. Usage: python3 fetch9.py <code> <pid> [gh=owner/repo] [wb=url ...] [intro=<comment id> ...]
Read-only public fetches with a generic User-Agent. Writes src/<code>/{POST.txt, README.md, site_*.txt | LIVE_site_*.txt, launch_posts.txt, SOURCE.txt}."""
import json, sys, os, re, subprocess, urllib.parse, datetime
from html.parser import HTMLParser
BT = os.path.dirname(os.path.abspath(__file__)); UA = 'Mozilla/5.0 (compatible; research-fetch/1.0)'; API = '<REPO>/site/api'
def get(url): return subprocess.run(['curl', '-sS', '-L', '--compressed', '-m', '50', '-A', UA, url], capture_output=True).stdout.decode('utf-8', 'ignore')
class T(HTMLParser):
    def __init__(s): super().__init__(); s.out = []; s.skip = 0
    def handle_starttag(s, tag, a):
        if tag in ('script', 'style', 'noscript', 'svg', 'template'): s.skip += 1
        if tag in ('p', 'div', 'br', 'li', 'h1', 'h2', 'h3', 'h4', 'tr', 'section', 'pre'): s.out.append('\n')
        if tag in ('h1', 'h2', 'h3'): s.out.append('# ')
    def handle_endtag(s, tag):
        if tag in ('script', 'style', 'noscript', 'svg', 'template') and s.skip: s.skip -= 1
        if tag in ('p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'tr', 'section', 'pre'): s.out.append('\n')
    def handle_data(s, d):
        if not s.skip: s.out.append(d)
def totext(h):
    p = T(); p.feed(h); t = ''.join(p.out); t = re.sub(r'[ \t\r\f\v]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n\n', t)
    return '\n'.join(l.strip() for l in t.split('\n')).strip()
code, pid = sys.argv[1:3]; opts = sys.argv[3:]
c = json.load(open(f'{API}/cases/{pid}.json')); cs = {x['id']: x for x in json.load(open(f'{API}/comments/{pid}.json'))['comments']}; day = c['launch_date']
out = f'{BT}/src/{code}'; os.makedirs(out, exist_ok=True); src = []; post = []
lp = [p for p in c.get('posts') or [] if (p.get('date') or '9') <= day and p.get('platform') != 'github']
open(out + '/launch_posts.txt', 'w').write(''.join(f"{p['date']} {p['platform']} title: {p.get('title')}\n" for p in lp) or f'{day} launch\n')
for o in opts:
    k, v = o.split('=', 1)
    if k == 'intro':
        post += [f"--- Maker's own launch post ({cs[v]['platform']}, {cs[v].get('date')}) ---", cs[v]['text'], '']; src.append(f"POST.txt: the maker's own launch post {v} from the dataset")
    if k == 'gh':
        cm = json.loads(get(f'https://api.github.com/repos/{v}/commits?until={day}T23:59:59Z&per_page=1') or '[]')
        if not isinstance(cm, list) or not cm: print('no commit', v, str(cm)[:200]); continue
        sha = cm[0]['sha']; tree = json.loads(get(f'https://api.github.com/repos/{v}/contents?ref={sha}') or '[]')
        rd = [f['name'] for f in tree if isinstance(f, dict) and f['name'].lower().startswith('readme')] if isinstance(tree, list) else []
        if not rd: print('no readme', v, str(tree)[:200]); continue
        fn = sorted(rd, key=lambda n: (n.lower() != 'readme.md', n))[0]
        txt = get(f'https://raw.githubusercontent.com/{v}/{sha}/{urllib.parse.quote(fn)}')
        open(out + '/README.md', 'w').write(txt); src.append(f'README.md: {v}@{sha} (last commit before end of {day}; commit date {cm[0]["commit"]["committer"]["date"]})')
        print('README', len(txt.split()), 'words', sha[:10], cm[0]['commit']['committer']['date'])
    if k == 'wb':
        host = re.sub(r'[^A-Za-z0-9]+', '_', v.split('://', 1)[1]).strip('_')
        av = json.loads(get(f'https://archive.org/wayback/available?url={urllib.parse.quote(v.split("://",1)[1])}&timestamp={day.replace("-","")}235959') or '{}')
        ts = ((av.get('archived_snapshots') or {}).get('closest') or {}).get('timestamp')
        gap = abs((datetime.datetime.strptime(ts[:8], '%Y%m%d') - datetime.datetime.strptime(day, '%Y-%m-%d')).days) if ts else 999
        t = totext(get(f'https://web.archive.org/web/{ts}id_/{v}')) if ts and gap <= 6 else ''
        if ts and gap <= 6 and len(t.split()) < 60: t = totext(get(f'https://web.archive.org/web/{ts}if_/{v}'))
        if len(t.split()) > 60:
            open(f'{out}/site_{host}.txt', 'w').write(t); src.append(f'site_{host}.txt: Wayback Machine snapshot {ts} of {v} (launch day {day})'); print('wayback', v, ts, len(t.split()), 'words')
        else:
            t = totext(get(v)); open(f'{out}/LIVE_site_{host}.txt', 'w').write(t); src.append(f'LIVE_site_{host}.txt: LIVE fetch today {v}'); print('LIVE', v, '(wayback', ts, gap, ')', len(t.split()), 'words')
if post: open(out + '/POST.txt', 'w').write('\n'.join(post))
open(out + '/SOURCE.txt', 'w').write('\n'.join(src) + '\n')
