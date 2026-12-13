"""Render the review (a JSON file the model writes) into one self-contained HTML page, using assets/report.html.

Called as `yb.py render review.json --out launch-review.html`. The input format is in references/review-report.md.
Inline markup allowed in any text field: `code`, **highlight**, [label](https://link), and gaps for the maker
written as [fill in: …] / [check: …] (or 填写/核实 and similar in other languages), which are highlighted.
"""
import datetime, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

LABELS = {
    'en': {
        'title': 'Pre-launch review', 'kind': 'LAUNCH REVIEW', 'roast': 'Launch roast',
        'top3': 'Most likely top replies on {platform}', 'need': 'Is the need real', 'praise_top': 'Most likely praise', 'first_hit': 'First to get hit',
        'copy_card': 'Copy card text', 'copy': 'Copy', 'copied': 'Copied',
        'say': 'What people will say', 'say_h': 'The top of the thread on launch day', 'evidence': 'Evidence and response ↓', 'praise_k': 'Praise',
        'product': 'The product itself', 'product_h': 'The product, before the comments',
        'who': 'Who it is for, what they do today', 'exists': 'What already exists', 'blockers': 'What would stop a willing user',
        'gaps': 'Fix first', 'gaps_h': 'Change the product before you prepare answers',
        'g_gap': 'Gap, biggest first', 'g_ev': 'Evidence', 'g_cost': 'Cost', 'g_fix': 'Fix (size)',
        'objections': 'Objections', 'objections_h': 'Each objection: the evidence, your exposure, what to do',
        'heard': 'What comparables heard', 'todo': 'Before launch', 'answer': 'If it comes up, reply',
        'also': 'Also likely', 'also_h': 'Also likely to come up',
        'praise': 'Praise', 'praise_h': 'What people are likely to praise',
        'route': 'Launch route', 'route_h': 'Where to launch', 'titles': 'Post titles',
        'check': 'Checklist', 'check_h': 'Before you launch',
        'read': 'What I read', 'comparables': 'Comparables', 'sources': 'Also read', 'limits': 'Not checked',
        'how': 'How this report was made', 'data': 'Data version',
        'method': 'Made by the indie-launch-review skill. It read your project to judge the product, picked the closest of 354 indie AI products that took off in 2026, read the real comments they got on Hacker News, Reddit, X and Product Hunt, and predicted what you will hear. Quotes are verbatim and link to the original. In backtests against real launches, about two in three of the first five predictions showed up in the real thread, and about one in three of the rest. The data holds only products that took off: it shows what successful launches were criticised for, not why others failed.',
        'very_likely': 'Very likely', 'likely': 'Likely', 'possible': 'Possible',
        'yes': 'Yes', 'partly': 'Partly', 'no': 'No',
        'blocks': 'Blocks adoption', 'hurts': 'Hurts', 'cosmetic': 'Cosmetic',
        'Strong': 'Strong', 'Mixed': 'Mixed', 'Weak': 'Weak',
    },
    'zh': {
        'title': '发布前评测', 'kind': 'LAUNCH REVIEW', 'roast': 'Launch roast',
        'top3': '{platform} 上最可能顶到前面的三条', 'need': '需求真不真', 'praise_top': '最可能被夸', 'first_hit': '最先挨打的地方',
        'copy_card': '复制卡片文字', 'copy': '复制', 'copied': '已复制',
        'say': '大家最可能怎么说', 'say_h': '发布当天，评论区前排大概率是这几条', 'evidence': '证据和应对 ↓', 'praise_k': '会被夸',
        'product': '产品本身', 'product_h': '先看产品，不看评论',
        'who': '为谁做，他们现在怎么办', 'exists': '已经有什么', 'blockers': '什么会挡住想用的人',
        'gaps': '先补的短板', 'gaps_h': '发布前先改产品，再准备回答',
        'g_gap': '短板，最大的在前', 'g_ev': '证据', 'g_cost': '代价', 'g_fix': '怎么补（工作量）',
        'objections': '质疑与应对', 'objections_h': '每条质疑：证据、你有没有、怎么办',
        'heard': '可比产品挨过的原话', 'todo': '发布前要做', 'answer': '评论里被问到时可以这样回',
        'also': '也可能出现', 'also_h': '其他可能被问到的',
        'praise': '会被夸什么', 'praise_h': '大家可能会夸的地方',
        'route': '发布路线', 'route_h': '去哪里发', 'titles': '帖子标题',
        'check': '发布前清单', 'check_h': '发布前要做完的事',
        'read': '我读了什么', 'comparables': '可比产品', 'sources': '还读了', 'limits': '没查到的',
        'how': '这份报告是怎么来的', 'data': '数据版本',
        'method': '由 indie-launch-review skill 生成：先读你的项目判断产品本身，再从 354 个 2026 年起火的独立 AI 产品里挑最像的几个，读它们在 Hacker News、Reddit、X、Product Hunt 收到的真实评论，预测你会听到什么。引文都是原文，可以点回原帖。在对真实发布的回测里，前五条预测大约三条有两条出现在了真实评论区，其余的大约三条有一条。数据只收录了起火的产品，所以它能告诉你成功的产品挨过什么骂，不能告诉你别人为什么失败。',
        'very_likely': '很可能', 'likely': '可能', 'possible': '也许',
        'yes': '有', 'partly': '部分', 'no': '没有',
        'blocks': '挡住采用', 'hurts': '伤口碑', 'cosmetic': '表面问题',
        'Strong': '强', 'Mixed': '有争议', 'Weak': '弱',
    },
}
LIKELY = {'very_likely': 'l3', 'likely': 'l2', 'possible': 'l1'}
APPLIES = {'yes': 'y2', 'partly': 'y1', 'no': 'y0'}
COST = {'blocks': 'c3', 'hurts': 'c2', 'cosmetic': 'c1'}
NEED = ('Strong', 'Mixed', 'Weak')
HOSTS = [('news.ycombinator.com', 'HN'), ('reddit.com', 'Reddit'), ('x.com', 'X'), ('twitter.com', 'X'), ('producthunt.com', 'PH'),
         ('github.com', 'GitHub'), ('youtube.com', 'YouTube'), ('youtu.be', 'YouTube'), ('lobste.rs', 'Lobsters')]
GAP = re.compile(r'\[((?:fill in|check|填写|核实|待填|確認|記入|입력|확인|à compléter|à vérifier|completar|verificar|ergänzen|prüfen|preencher|заполнить|проверить)\s*[:：][^\]]*)\]', re.I)


class Bad(Exception):
    pass


def esc(s):
    return html.escape(str(s or ''), quote=True)


def fmt(s):
    """Escape, then apply the small inline markup."""
    t = esc(s)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)
    t = GAP.sub(r'<span class="gapfill">[\1]</span>', t)
    return t


def says(o):
    """An objection in the commenter's words, in quotation marks (any the model added are dropped first)."""
    return '“' + fmt(re.sub(r'^[\s"“”「」『』]+|[\s"“”「」『』]+$', '', o['says'])) + '”'


def plat(url):
    host = re.sub(r'^https?://(www\.|old\.|m\.)?', '', url or '').split('/')[0].lower()
    for h, name in HOSTS:
        if host == h or host.endswith('.' + h):
            return name
    return host or 'link'


def need(d, key, kind=str, where=''):
    v = d.get(key)
    if v is None or v == '' or v == []:
        raise Bad(f'missing "{key}"' + (f' in {where}' if where else ''))
    if not isinstance(v, kind):
        raise Bad(f'"{key}"' + (f' in {where}' if where else '') + f' should be {kind.__name__}')
    return v


def enum(d, key, allowed, where, default=None):
    v = d.get(key, default)
    if v not in allowed:
        raise Bad(f'"{key}" in {where} is {v!r}; use one of: ' + ', '.join(allowed))
    return v


def quote_html(q, where):
    text, url = need(q, 'text', where=where), need(q, 'url', where=where)
    if not re.match(r'https?://', url):
        raise Bad(f'quote url in {where} must start with http')
    src = esc(q.get('from') or '')
    return (f'<div class="quote"><blockquote>{esc(text)}</blockquote><div class="src">{src}'
            f'<a class="plat" href="{esc(url)}">{esc(plat(url))} ↗</a></div></div>')


def build(r, L, data_version):
    product = need(r, 'product')
    platform = r.get('platform') or 'Hacker News'
    objs = need(r, 'objections', list)
    for i, o in enumerate(objs, 1):
        need(o, 'says', where=f'objection {i}')
        enum(o, 'likelihood', LIKELY, f'objection {i}')
        enum(o, 'applies', APPLIES, f'objection {i}', 'yes')
    gaps = r.get('gaps') or []
    for i, g in enumerate(gaps, 1):
        need(g, 'gap', where=f'gap {i}'); enum(g, 'cost', COST, f'gap {i}', 'hurts')
    praise = r.get('praise') or []
    for i, p in enumerate(praise, 1):
        need(p, 'what', where=f'praise {i}'); enum(p, 'have', APPLIES, f'praise {i}', 'yes')
    scan = r.get('product_scan') or {}
    nd = scan.get('need') or {}
    if nd:
        enum(nd, 'level', NEED, 'product_scan.need')
    B = []

    # header
    facts = ''.join(f'<span>{fmt(f)}</span>' for f in r.get('facts') or [])
    toc = [('say', L['say'])] + ([('product', L['product'])] if scan else []) + ([('gaps', L['gaps'])] if gaps else []) + [('objections', L['objections'])]
    toc += ([('also', L['also'])] if r.get('also') else []) + ([('praise', L['praise'])] if praise else []) + ([('route', L['route'])] if r.get('route') else []) + ([('check', L['check'])] if r.get('checklist') else [])
    B.append(f'<div class="head"><div class="cap">{esc(L["title"])}</div><h1>{esc(product)}</h1>'
             + (f'<div class="meta"><span>{fmt(r["tagline"])}</span>{facts}</div>' if r.get('tagline') else (f'<div class="meta">{facts}</div>' if facts else ''))
             + '<nav class="toc">' + ''.join(f'<a href="#{k}">{esc(v)}</a>' for k, v in toc) + '</nav></div>')

    # the roast card: built from the rest of the review, so it can never disagree with it
    top3 = ''.join(f'<li><span>{i:02d}</span><div>{says(o)}</div></li>' for i, o in enumerate(objs[:3], 1))
    side = []
    if nd:
        side.append(f'<div class="rbox"><div class="k"><span>{esc(L["need"])}</span></div><div class="need"><b>{esc(L[nd["level"]])}</b><small>{fmt(nd.get("why"))}</small></div></div>')
    if praise:
        side.append(f'<div class="rbox"><div class="k"><span>{esc(L["praise_top"])}</span></div><p>' + ' · '.join(fmt(p['what']) for p in praise[:3]) + '</p></div>')
    hit = next((g for g in gaps if g.get('first')), gaps[0] if gaps else None)
    if hit:
        side.append(f'<div class="rbox"><div class="k"><span>{esc(L["first_hit"])}</span></div><p>{fmt(hit["gap"])}</p></div>')
    B.append('<div class="roastw"><article class="roast" id="roast">'
             f'<div class="rtop"><span>🐗 {esc(L["roast"])}</span></div><div class="rname">{esc(product)}</div>'
             f'<p class="verdict">{fmt(need(r, "verdict"))}</p>' + (f'<p class="mood">{fmt(r["mood"])}</p>' if r.get('mood') else '')
             + f'<div class="rgrid"><div class="rbox"><div class="k"><span>{esc(L["top3"].format(platform=platform))}</span></div><ol class="rq">{top3}</ol></div>'
             + f'<div class="rside">{"".join(side)}</div></div>'
             + '<div class="rfoot"><span>LaunchHog</span>' + (f'<code>{esc(r["_install"])}</code>' if r.get('_install') else '') + '</div>'
             + f'</article><div class="ract"><button class="btn" type="button" data-copy="roast">{esc(L["copy_card"])}</button></div></div>')

    # what people will say: the first five objections, then the top praise
    sq = ''.join(f'<div class="sq"><span class="n">{i:02d}</span><div><div class="t">{says(o)}</div>'
                 f'<div class="w">{fmt(o.get("why"))} · <a href="#o{i}">{esc(L["evidence"])}</a></div></div>'
                 f'<span class="chip {LIKELY[o["likelihood"]]}">{esc(L[o["likelihood"]])}</span></div>' for i, o in enumerate(objs[:5], 1))
    pr3 = ''.join(f'<div class="pr"><div class="k">{esc(L["praise_k"])}</div><b>{fmt(p["what"])}</b><span>{fmt(p.get("note"))}</span></div>' for p in praise[:3])
    B.append(f'<section id="say"><div class="cap">{esc(L["say"])}</div><h2>{esc(L["say_h"])}</h2><div class="say">{sq}</div>'
             + (f'<div class="praise3">{pr3}</div>' if pr3 else '') + '</section>')

    if scan:
        tiles = []
        if scan.get('who'):
            tiles.append(f'<div class="panel"><div class="k"><span class="cap">{esc(L["who"])}</span></div><p>{fmt(scan["who"])}</p></div>')
        if nd:
            tiles.append(f'<div class="panel"><div class="k"><span class="cap">{esc(L["need"])}</span></div><div class="big">{esc(L[nd["level"]])}</div><p style="margin-top:8px">{fmt(nd.get("why"))}</p></div>')
        if scan.get('exists'):
            tiles.append(f'<div class="panel"><div class="k"><span class="cap">{esc(L["exists"])}</span></div><p>{fmt(scan["exists"])}</p></div>')
        if scan.get('blockers'):
            tiles.append(f'<div class="panel"><div class="k"><span class="cap">{esc(L["blockers"])}</span></div><p>{fmt(scan["blockers"])}</p></div>')
        B.append(f'<section id="product"><div class="cap">{esc(L["product"])}</div><h2>{esc(L["product_h"])}</h2><div class="four">{"".join(tiles)}</div></section>')

    if gaps:
        rows = ''.join(f'<div class="gap"><span class="st">{"★" if g.get("first") else ""}</span><b>{fmt(g["gap"])}</b><span class="ev">{fmt(g.get("evidence"))}</span>'
                       f'<span class="cost {COST[g.get("cost", "hurts")]}">{esc(L[g.get("cost", "hurts")])}</span>'
                       f'<span class="fx">{fmt(g.get("fix"))}' + (f'<small>{fmt(g["size"])}</small>' if g.get('size') else '') + '</span></div>' for g in gaps)
        B.append(f'<section id="gaps"><div class="cap">{esc(L["gaps"])}</div><h2>{esc(L["gaps_h"])}</h2>'
                 f'<div class="ghead cap"><span></span><span>{esc(L["g_gap"])}</span><span>{esc(L["g_ev"])}</span><span>{esc(L["g_cost"])}</span><span>{esc(L["g_fix"])}</span></div>'
                 f'<div class="gaps">{rows}</div></section>')

    det = []
    for i, o in enumerate(objs, 1):
        qs = ''.join(quote_html(q, f'objection {i}') for q in o.get('quotes') or [])
        ap = o.get('applies', 'yes')
        body = (f'<div class="why">{fmt(o.get("why"))}</div>' if o.get('why') else '')
        body += f'<div><div class="cap k">{esc(L["heard"])}</div><div class="quotes">{qs}</div></div>' if qs else ''
        body += f'<div class="apply"><span class="yes {APPLIES[ap]}">{esc(L[ap])}</span><span>{fmt(o.get("exposure"))}</span></div>' if o.get('exposure') else ''
        todo = o.get('before_launch') or []
        if isinstance(todo, str):
            todo = [todo]
        body += f'<div><div class="cap k">{esc(L["todo"])}</div><ul>' + ''.join(f'<li>{fmt(t)}</li>' for t in todo) + '</ul></div>' if todo else ''
        body += (f'<div class="ans"><button class="btn" type="button" data-copy-next>{esc(L["copy"])}</button><div class="cap k">{esc(L["answer"])}</div>{fmt(o["answer"])}</div>') if o.get('answer') else ''
        det.append(f'<details class="obj" id="o{i}"{" open" if i == 1 else ""}><summary><span class="n">{i:02d}</span><h3>{says(o)}</h3>'
                   f'<span class="chip {LIKELY[o["likelihood"]]}">{esc(L[o["likelihood"]])}</span><span class="ar"></span></summary><div class="ob">{body}</div></details>')
    B.append(f'<section id="objections"><div class="cap">{esc(L["objections"])}</div><h2>{esc(L["objections_h"])}</h2>{"".join(det)}</section>')

    if r.get('also'):
        li = ''.join(f'<li><span>{i:02d}</span><div>{says(a if isinstance(a, dict) else {"says": a})}' + (f'<small>{fmt(a["note"])}</small>' if isinstance(a, dict) and a.get('note') else '') + '</div></li>'
                     for i, a in enumerate(r['also'], 1))
        B.append(f'<section id="also"><div class="cap">{esc(L["also"])}</div><h2>{esc(L["also_h"])}</h2><ul class="also">{li}</ul></section>')

    if praise:
        rows = []
        for i, p in enumerate(praise, 1):
            q = p.get('quote')
            qh = ''
            if q:
                qh = (f'<blockquote>{esc(need(q, "text", where=f"praise {i}"))}</blockquote><div class="src">{esc(q.get("from") or "")}'
                      f'<a class="plat" href="{esc(need(q, "url", where=f"praise {i}"))}">{esc(plat(q["url"]))} ↗</a></div>')
            hv = p.get('have', 'yes')
            rows.append(f'<div class="prow"><b>{fmt(p["what"])}</b><div>{qh}</div><div><span class="yes {APPLIES[hv]}">{esc(L[hv])}</span> {fmt(p.get("note"))}</div></div>')
        B.append(f'<section id="praise"><div class="cap">{esc(L["praise"])}</div><h2>{esc(L["praise_h"])}</h2><div class="ptab">{"".join(rows)}</div></section>')

    rt = r.get('route')
    if rt:
        steps = ''.join(f'<div class="step"><div class="d">{fmt(s.get("when"))}</div><h3>{fmt(need(s, "where", where="route step"))}</h3><p>{fmt(s.get("what"))}</p></div>' for s in rt.get('steps') or [])
        titles = ''.join(f'<div class="title"><span class="cap">{esc(t.get("where"))}</span><span>{esc(need(t, "text", where="route title"))}</span><button class="btn" type="button" data-copy-prev>{esc(L["copy"])}</button></div>' for t in rt.get('titles') or [])
        B.append(f'<section id="route"><div class="cap">{esc(L["route"])}</div><h2>{fmt(rt.get("headline") or L["route_h"])}</h2>'
                 + (f'<p class="lede">{fmt(rt["basis"])}</p>' if rt.get('basis') else '')
                 + (f'<div class="steps">{steps}</div>' if steps else '') + (f'<div class="titles">{titles}</div>' if titles else '') + '</section>')

    if r.get('checklist'):
        items = []
        for c in r['checklist']:
            c = c if isinstance(c, dict) else {'text': c}
            items.append(f'<label><input type="checkbox"><span>' + ('<b class="st">★</b> ' if c.get('first') else '') + f'{fmt(c.get("text"))}</span></label>')
        B.append(f'<section id="check"><div class="cap">{esc(L["check"])}</div><h2>{esc(L["check_h"])}</h2><div class="check">{"".join(items)}</div></section>')

    rd = r.get('read') or {}
    if rd:
        parts = []
        if rd.get('comparables'):
            parts.append(f'<div><div class="cap">{esc(L["comparables"])}</div><ul>' + ''.join(
                f'<li><b>{esc(c.get("name"))}</b>' + (f' — {fmt(c["why"])}' if c.get('why') else '') + '</li>' if isinstance(c, dict) else f'<li>{fmt(c)}</li>' for c in rd['comparables']) + '</ul></div>')
        for k in ('sources', 'limits'):
            if rd.get(k):
                parts.append(f'<div><div class="cap">{esc(L[k])}</div><ul>' + ''.join(f'<li>{fmt(x)}</li>' for x in rd[k]) + '</ul></div>')
        B.append(f'<section id="read"><details class="read"><summary>{esc(L["read"])}<span class="ar"></span></summary><div class="rd">{"".join(parts)}</div></details></section>')

    B.append(f'<footer class="foot"><details class="how"><summary><span class="info">i</span>{esc(L["how"])}</summary><p>{esc(L["method"])}</p></details>'
             + (f'<span>LaunchHog · {esc(L["data"])} {esc(data_version)}</span>' if data_version else '<span>LaunchHog</span>') + '</footer>')
    return '\n'.join(B)


def norm(s):
    s = html.unescape(s or '').lower()
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-')
    return re.sub(r'\s+', ' ', s).strip()


def check_quotes(r, comment_files):
    """Quotes whose url is in the downloaded comments but whose text is not in that comment."""
    quotes = [q for o in r.get('objections') or [] for q in o.get('quotes') or []] + [p['quote'] for p in r.get('praise') or [] if p.get('quote')]
    want = {q.get('url'): q for q in quotes if q.get('url')}
    found, bad = {}, []
    for f in comment_files:
        try:
            for c in json.loads(f.read_text(encoding='utf-8')).get('comments', []):
                if c.get('url') in want:
                    found.setdefault(c['url'], []).append(norm(c.get('text')))
        except Exception:
            continue
    for url, q in want.items():
        if url not in found:
            continue
        pieces = [p.strip(' "\'') for p in re.split(r'…|\.\.\.|\[…\]|\[\.\.\.\]', norm(q.get('text')))]
        if not any(all(p in t for p in pieces if p) for t in found[url]):
            bad.append(f'  {url}\n    "{q.get("text", "")[:120]}"')
    return bad


def render(src, out, meta_version='', install='', comment_files=()):
    r = json.loads(sys.stdin.read() if src == '-' else Path(src).read_text(encoding='utf-8'))
    lang = (r.get('lang') or 'en').lower()
    L = dict(LABELS['en'])
    L.update(LABELS.get(lang.split('-')[0], {}))
    L.update(r.get('labels') or {})
    r['_install'] = install
    try:
        body = build(r, L, meta_version)
    except Bad as e:
        raise SystemExit(f'Review not rendered: {e}. Fix the JSON and run render again (format: references/review-report.md).')
    tpl = (HERE / 'assets' / 'report.html').read_text(encoding='utf-8')
    date = r.get('date') or datetime.date.today().isoformat()
    page = tpl
    for k, v in {'LANG': esc(lang), 'TITLE': esc(f'{L["title"]} · {r["product"]} · LaunchHog'), 'COPIED': esc(L['copied']),
                 'KEY': esc(f'{r["product"]}-{date}'), 'KIND': esc(L['kind']), 'DATE': esc(date)}.items():
        page = page.replace('{{' + k + '}}', v)
    page = page.replace('{{BODY}}', body)
    Path(out).write_text(page, encoding='utf-8')
    bad = check_quotes(r, comment_files)
    n = len(r['objections'])
    print(f'Wrote {Path(out).resolve()} ({n} objections, {len(r.get("also") or [])} also-likely, {len(r.get("praise") or [])} praise rows).')
    if bad:
        print('These quotes do not match the comment at their url. Copy the text verbatim from the data and render again:\n' + '\n'.join(bad))
    gaps = len(GAP.findall(json.dumps(r, ensure_ascii=False)))
    if gaps:
        print(f'{gaps} gap(s) left for the maker to fill in, highlighted in the page.')
