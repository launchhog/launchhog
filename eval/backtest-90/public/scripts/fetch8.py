"""Round 8 prep: fetch maker-written launch material for HN products. Usage: python3 fetch8.py <code> <hn-name> [gh=owner/repo] [site=url ...]
Read-only public fetches with a generic User-Agent. Writes src/<code>/{POST.txt, README.md, LIVE_site_*.txt, launch_posts.txt, SOURCE.txt}."""
import json, sys, os, re, html, glob, subprocess, urllib.parse
from html.parser import HTMLParser
BT = os.path.dirname(os.path.abspath(__file__)); UA = 'Mozilla/5.0 (compatible; research-fetch/1.0)'
def get(url, binary=False):
    r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-m', '50', '-A', UA, url], capture_output=True)
    return r.stdout if binary else r.stdout.decode('utf-8', 'ignore')
def clean(t):
    t = t or ''; t = re.sub(r'<p>', '\n\n', t); t = re.sub(r'<a href="([^"]+)"[^>]*>[^<]*</a>', lambda m: html.unescape(m.group(1)), t)
    return html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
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
code, name = sys.argv[1], sys.argv[2]; opts = sys.argv[3:]
d = json.load(open(glob.glob(f'{BT}/hn/{name}_*.json')[0])); day = d['created_at'][:10]; mk = d['author']
out = f'{BT}/src/{code}'; os.makedirs(out, exist_ok=True); src = []
post = [d['title'], '']
if clean(d.get('text')): post += [clean(d['text']), '']
t0 = int(d['created_at_i'])
for c in d.get('children') or []:
    if c.get('author') == mk and int(c['created_at_i']) - t0 < 3600 and len(clean(c.get('text')).split()) > 40:
        post += ['--- Maker\'s own first comment under the post ---', clean(c['text']), '']
open(out + '/POST.txt', 'w').write('\n'.join(post)); src.append(f"POST.txt: HN post text and the maker's own launch comment, item {d['id']}, {day}")
open(out + '/launch_posts.txt', 'w').write(f"{day} hn title: {d['title']}\n")
for o in opts:
    k, v = o.split('=', 1)
    if k == 'gh':
        cm = json.loads(get(f'https://api.github.com/repos/{v}/commits?until={day}T23:59:59Z&per_page=1'))
        if not isinstance(cm, list) or not cm: print('no commit', v, str(cm)[:200]); continue
        sha = cm[0]['sha']; tree = json.loads(get(f'https://api.github.com/repos/{v}/contents?ref={sha}'))
        rd = [f['name'] for f in tree if isinstance(f, dict) and f['name'].lower().startswith('readme')] if isinstance(tree, list) else []
        if not rd: print('no readme', v, str(tree)[:200]); continue
        fn = sorted(rd, key=lambda n: (n.lower() != 'readme.md', n))[0]
        txt = get(f'https://raw.githubusercontent.com/{v}/{sha}/{urllib.parse.quote(fn)}')
        open(out + '/README.md', 'w').write(txt); src.append(f'README.md: {v}@{sha} (last commit before end of {day}; commit date {cm[0]["commit"]["committer"]["date"]})')
        print('README', len(txt.split()), 'words', sha[:10], cm[0]['commit']['committer']['date'], 'other files:', [f['name'] for f in tree][:25])
    if k == 'wb':
        import datetime
        av = json.loads(get(f'https://archive.org/wayback/available?url={urllib.parse.quote(v.split("://",1)[1])}&timestamp={day.replace("-","")}235959') or '{}')
        cl = (av.get('archived_snapshots') or {}).get('closest') or {}; ts = cl.get('timestamp')
        gap = abs((datetime.datetime.strptime(ts[:8], '%Y%m%d') - datetime.datetime.strptime(day, '%Y-%m-%d')).days) if ts else 999
        host = re.sub(r'[^A-Za-z0-9]+', '_', v.split('://', 1)[1]).strip('_')
        if ts and gap <= 4:
            h = get(f'https://web.archive.org/web/{ts}id_/{v}')
            if not h.strip(): h = get(f'https://web.archive.org/web/{ts}if_/{v}')  # original bytes in an encoding curl cannot decode -> ask Wayback for the decoded copy
            t = h if v.endswith('.txt') else totext(h)
            if len(t.split()) > 30:
                open(f'{out}/site_{host}.txt', 'w').write(t); src.append(f'site_{host}.txt: Wayback Machine snapshot {ts} of {v} (launch day {day})')
                print('wayback', v, ts, 'text words', len(t.split())); continue
        print('wayback none/too far', v, ts, gap, '-> LIVE'); k = 'site'
    if k == 'site':
        h = get(v); t = totext(h); host = re.sub(r'[^A-Za-z0-9]+', '_', v.split('://', 1)[1]).strip('_')
        open(f'{out}/LIVE_site_{host}.txt', 'w').write(t); src.append(f'LIVE_site_{host}.txt: LIVE fetch today {v}')
        links = sorted(set(re.findall(r'href="(https?://[^"]+|/[^"#]*)"', h)))
        print('site', v, 'html', len(h), 'text words', len(t.split()), 'links:', [l for l in links if not re.search(r'\.(css|js|png|jpg|svg|ico|woff2?)(\?|$)', l)][:30])
open(out + '/SOURCE.txt', 'a').write('\n'.join(src) + '\n')
