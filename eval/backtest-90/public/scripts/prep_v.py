"""Round 8 prep: source material for dataset (Product Hunt) products. Usage: python3 prep_v.py <code> <pid> <intro_comment_id> <site_url> [more urls]"""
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
code, pid, cid = sys.argv[1:4]; urls = sys.argv[4:]
c = json.load(open(f'{API}/cases/{pid}.json')); cs = {x['id']: x for x in json.load(open(f'{API}/comments/{pid}.json'))['comments']}; day = c['launch_date']
out = f'{BT}/src/{code}'; os.makedirs(out, exist_ok=True); src = []
open(out + '/ph_maker_intro.txt', 'w').write(f"PRODUCT HUNT LISTING\nTagline: {c['one_liner']}\n\n---\nMaker launch comment [{cs[cid]['date']}]\n{cs[cid]['text']}\n")
src.append(f'ph_maker_intro.txt: Product Hunt tagline and the maker\'s own launch comment ({cid}) from the dataset')
open(out + '/launch_posts.txt', 'w').write(f"{day} product-hunt title: {c['name']}\n")
for v in urls:
    host = re.sub(r'[^A-Za-z0-9]+', '_', v.split('://', 1)[1]).strip('_')
    av = json.loads(get(f'https://archive.org/wayback/available?url={urllib.parse.quote(v.split("://",1)[1])}&timestamp={day.replace("-","")}235959') or '{}')
    ts = ((av.get('archived_snapshots') or {}).get('closest') or {}).get('timestamp')
    gap = abs((datetime.datetime.strptime(ts[:8], '%Y%m%d') - datetime.datetime.strptime(day, '%Y-%m-%d')).days) if ts else 999
    t = totext(get(f'https://web.archive.org/web/{ts}id_/{v}')) if ts and gap <= 6 else ''
    if len(t.split()) > 60:
        open(f'{out}/site_{host}.txt', 'w').write(t); src.append(f'site_{host}.txt: Wayback Machine snapshot {ts} of {v} (launch day {day})'); print('wayback', v, ts, len(t.split()), 'words')
    else:
        t = totext(get(v)); open(f'{out}/LIVE_site_{host}.txt', 'w').write(t); src.append(f'LIVE_site_{host}.txt: LIVE fetch today {v}'); print('LIVE', v, '(wayback', ts, gap, ')', len(t.split()), 'words')
open(out + '/SOURCE.txt', 'w').write('\n'.join(src) + '\n')
