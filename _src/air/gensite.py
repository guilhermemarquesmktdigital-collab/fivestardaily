"""Generate the deployable static site: one folder per page, each with its own title/description/canonical.
usage: python3 gensite.py <out_dir> <base_path> <origin> [noindex]
"""
import json, os, re, shutil, sys, html
SC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import datetime; TODAY = datetime.date.today().isoformat()
out, base, origin = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/')
noindex = len(sys.argv) > 4
C = json.load(open(SC + '/air/content.json'))
src = open(SC + '/fsd/index.html').read()
# The 100% checklist tile is replaced by the Cheats tile until the checklist has real content (see NEWS-HOWTO).
CHEAT_TILE = '<a class="tile t-cheats" href="#g-cheats"><div class="hd"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.5 18.5h3"/></svg><h2 data-i18n="cheats">Cheats</h2></div><p data-i18n="cheats_d">What early reports say about GTA 6 cheats. Not official.</p><div class="body cheatbody"><span>Phone</span><span>Money</span><span>Cars</span><span>Ammo</span></div></a>'
# The launch tile is gone: the Cheats tile takes its slot, the real checklist tile stays.
src = re.sub(r'<a class="tile t-launch".*?</a>', CHEAT_TILE, src, count=1, flags=re.S)

# images and icons load from the site root, so nested pages find them
for n in ['island', 'water', 'rocks']:
    src = src.replace(f'img/{n}.webp', f'{base}img/{n}.webp')
src = src.replace('img/leonida-map.jpg', f'{base}img/leonida-map.jpg')
src = src.replace('<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">', '')

HOME_T = 'Five Star Daily: GTA 6 news, videos, live streams and guides'
HOME_D = 'Unofficial GTA 6 fan hub. Live streams, new videos, daily news with our own summaries, guides in English, Spanish and Portuguese.'
pages = [('', HOME_T, HOME_D),
 ('live', 'GTA 6 live streams right now | Five Star Daily', 'Who is streaming GTA 6 right now on YouTube, plus recent streams you can rewatch.'),
 ('videos', 'New GTA 6 videos and official trailers | Five Star Daily', 'The latest GTA 6 gameplay, tips and news videos from creators, and every official Rockstar trailer, playable on one page.'),
 ('news', 'GTA 6 news today | Five Star Daily', 'Today\'s GTA 6 headlines from across the web, with short summaries we write ourselves and a link to every source.'),
 ('guides', 'GTA 6 guides | Five Star Daily', 'Step-by-step GTA 6 guides: release date and platforms, how to pre-load, every trailer and the regions of Leonida.'),
 ('map', 'GTA 6 map of Leonida | Five Star Daily', 'A zoomable fan-made map of Leonida, the state where GTA 6 takes place, with Vice City, the Keys and the surrounding counties. Unofficial until launch.'),
 ('checklist', 'GTA 6 100% checklist | Five Star Daily', 'Track your GTA 6 progress toward 100% completion. Every requirement from the in-game 100% menu, with counters saved on your device.')]
for g in C['GUIDES']:
    pages.append(('guides/' + g['slug'], g['title']['en'] + ' | Five Star Daily', g['lede']['en']))
for n in C['NEWS']:
    desc = re.sub('<[^>]+>', '', n['body']['en']).strip()
    pages.append(('news/' + n['slug'], n['title']['en'] + ' | Five Star Daily', desc[:155].rsplit(' ', 1)[0] + '…' if len(desc) > 158 else desc))
for k in ['about', 'contact', 'privacy', 'terms']:
    pages.append((k, C['PAGES'][k]['title']['en'] + ' | Five Star Daily', {'about': 'Who runs Five Star Daily, what you will find here and how we work.', 'contact': 'How to reach the Five Star Daily team.', 'privacy': 'How Five Star Daily handles your data, cookies and ads.', 'terms': 'The terms for using Five Star Daily.'}[k]))

FAV = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Crect width=%2724%27 height=%2724%27 rx=%275%27 fill=%27%23140E2E%27/%3E%3Cpath d=%27M12 4l2.3 5 5.5.5-4.2 3.6 1.3 5.4L12 15.6l-4.9 2.9 1.3-5.4-4.2-3.6 5.5-.5z%27 fill=%27%23FFC94A%27/%3E%3C/svg%3E">'

ARTS = {('guides/' + g['slug']): ('2026-11-13', g['title']['en'], g['lede']['en']) for g in C['GUIDES']}
MOD = {('guides/' + x['slug']): (x.get('upd') or '2026-11-13') for x in C['GUIDES']}
ARTS.update({('news/' + n['slug']): (n['date'][:10], n['title']['en'], re.sub('<[^>]+>', '', n['body']['en'])[:200]) for n in C['NEWS']})
def jsonld(path, url, title, desc):
    org = {'@type': 'Organization', 'name': 'Five Star Daily', 'url': origin + base, 'email': C['EMAIL'], 'sameAs': ['https://www.instagram.com/fivestardaily.news/']}
    if not path:
        d = [{'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Five Star Daily', 'url': origin + base, 'description': desc, 'inLanguage': ['en', 'es', 'pt-BR'], 'publisher': org}, dict(org, **{'@context': 'https://schema.org'})]
    elif path in ARTS:
        date, h, ab = ARTS[path]
        d = [{'@context': 'https://schema.org', '@type': 'NewsArticle' if path.startswith('news/') else 'Article', 'headline': h, 'description': ab, 'datePublished': date, 'dateModified': MOD.get(path, date), 'image': origin + base + 'img/og/' + (path.replace('/', '-') if os.path.exists(f'{SC}/air/og/{path.replace(chr(47), chr(45))}.jpg') else 'default') + '.jpg', 'url': url, 'mainEntityOfPage': url, 'inLanguage': 'en', 'author': org, 'publisher': org, 'about': {'@type': 'VideoGame', 'name': 'Grand Theft Auto VI'}}]
    else:
        d = [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'description': desc, 'url': url, 'isPartOf': {'@type': 'WebSite', 'name': 'Five Star Daily', 'url': origin + base}}]
    if path:
        _parts = path.split('/')
        _names = {'guides': 'Guides', 'news': 'News'}
        _items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': origin + base}]
        _acc = ''
        for _i, _p in enumerate(_parts):
            _acc += _p + '/'
            _nm = _names.get(_p) if _i < len(_parts) - 1 else (title.split(' | ')[0])
            _items.append({'@type': 'ListItem', 'position': _i + 2, 'name': _nm or _p.replace('-', ' ').title(), 'item': origin + base + _acc})
        d.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': _items})
    return ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in d)

def ogimg(path, title):
    name = path.replace('/', '-') if os.path.exists(f'{SC}/air/og/{path.replace("/", "-")}.jpg') else 'default'
    u = f'{origin}{base}img/og/{name}.jpg'
    return (f'<meta property="og:image" content="{u}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{html.escape(title)}">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{u}">\n')


def _esc(t): return html.escape(t, quote=True)
def _srcs(keys):
    return '<aside class="srcs"><h3>Sources</h3><ul>' + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s &#8599;</a></li>' % (C['S'][k][1], _esc(C['S'][k][0])) for k in keys) + '</ul></aside>'
def _shell(back, backlabel, kicker, title, lede, meta, body):
    return ('<div class="pg-head"><a class="back" href="%s">&larr; %s</a></div><article class="panel art"><p class="kick">%s</p><h1>%s</h1>%s<p class="meta">%s</p><div class="prose">%s</div></article>'
            % (back, _esc(backlabel), _esc(kicker), _esc(title), ('<p class="lede">%s</p>' % _esc(lede)) if lede else '', meta, body))
def prerender(path):
    """Static English copy of guide/news/site pages so crawlers see the text without running JS. The app replaces it on load."""
    parts = path.split('/')
    if parts[0] == 'guides' and len(parts) == 2:
        g = next((x for x in C['GUIDES'] if x['slug'] == parts[1]), None)
        if not g: return ''
        rel = ''.join('<li><a href="%sguides/%s/">%s</a></li>' % (base, x['slug'], _esc(x['title']['en'])) for x in C['GUIDES'] if x['slug'] != g['slug'] and x.get('cat') == g.get('cat'))[:2400]
        more = ('<h2 class="sub2">More guides</h2><ul>' + rel + '</ul>') if rel else ''
        return _shell(base + 'guides/', 'Guides', 'Written by Five Star Daily', g['title']['en'], g['lede']['en'], 'Updated %s &middot; %s min read' % (g.get('upd') or '2026-11-13', g['mins']), g['body']['en'] + _srcs(g['src']) + more)
    if parts[0] == 'news' and len(parts) == 2:
        n = next((x for x in C['NEWS'] if x['slug'] == parts[1]), None)
        if not n: return ''
        first = C['S'][n['src'][0]]
        return _shell(base + 'news/', 'Today\u2019s news', 'Our summary', n['title']['en'], '', n['date'][:10], n['body']['en'] + '<p><a class="btn" href="%s" target="_blank" rel="noopener">Read the full story at %s &#8599;</a></p>' % (first[1], _esc(first[0].split(':')[0])) + _srcs(n['src']))
    if path in C['PAGES']:
        x = C['PAGES'][path]
        return _shell(base, 'Menu', 'Five Star Daily', x['title']['en'], '', '', x['body']['en'])
    return ''
def page_html(path, title, desc, robots_noindex=False):
    url = origin + base + (path + '/' if path else '')
    head = (f'<meta name="fsd-base" content="{base}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Five Star Daily">\n'
            f'<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:description" content="{html.escape(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<link rel="alternate" type="application/rss+xml" title="Five Star Daily" href="/rss.xml">\n' + ogimg(path, title) + FAV + '\n' + jsonld(path, url, title, desc)
            + ('<meta name="robots" content="noindex, nofollow">\n' if (noindex or robots_noindex) else ''))
    s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(title) + '</title>', src, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + html.escape(desc) + '">', s, count=1)
    if '<meta name="description"' not in s:
        s = s.replace('</title>', '</title>\n<meta name="description" content="' + html.escape(desc) + '">', 1)
    if path == '':
        _news = sorted(C['NEWS'], key=lambda n: n['date'], reverse=True)[:3]
        _lat = '<ul class="qn" aria-label="Latest news">' + ''.join(f'<li><small>{n["date"][5:10]}</small><a href="{base}news/{n["slug"]}/">{html.escape(n["title"]["en"])}</a></li>' for n in _news) + '</ul>'
        s = s.replace('__LATEST__', _lat)
    else:
        s = s.replace('__LATEST__', '')
    if path == '':
      s = s.replace('<span class="logo">Five Star Daily</span>', '<h1 class="logo" style="margin:0 0 -.16em">Five Star Daily<span style="position:absolute;left:-9999px">: GTA 6 news, videos, live streams and guides</span></h1>', 1)
    _pre = prerender(path)
    if _pre:
        s = s.replace('<main class="page" data-page aria-live="polite">', '<main class="page" data-page aria-live="polite">' + _pre, 1)
        s = s.replace('<body class="', '<body class="inner ', 1)
    return s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + head, 1)

if os.path.exists(out):
    for f in os.listdir(out):
        if f in ('.git', 'CNAME', '.github', 'README.md', 'ads.txt', 'data', '_src', 'social', 'admin'):
            continue
        p = os.path.join(out, f)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(out + '/img', exist_ok=True)
for n in ['island', 'water', 'rocks']:
    shutil.copy(f'{SC}/fsd/img/{n}.webp', f'{out}/img/{n}.webp')
shutil.copy(f'{SC}/fsd/img/leonida-map.jpg', f'{out}/img/leonida-map.jpg')
os.makedirs(out + '/img/og', exist_ok=True)
for f in os.listdir(f'{SC}/air/og'):
    shutil.copy(f'{SC}/air/og/{f}', f'{out}/img/og/{f}')
for path, title, desc in pages:
    d = os.path.join(out, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page_html(path, title, desc))
open(out + '/404.html', 'w').write(page_html('', HOME_T, HOME_D, True))
open(out + '/.nojekyll', 'w').write('')
K = open(SC + '/air/indexnow.key').read().strip()
open(f'{out}/{K}.txt', 'w').write(K)
# indexnow
if not noindex:
    urls = ''.join(f'<url><loc>{origin}{base}{p + "/" if p else ""}</loc>' + (f'<lastmod>{MOD.get(p) or (ARTS[p][0] if p in ARTS else TODAY)}</lastmod>' if (p in ARTS or p in ('', 'live', 'videos', 'news', 'guides')) else '') + '</url>' for p, _, _ in pages) + ''.join(f'<url><loc>{origin}{base}{c}</loc><lastmod>{TODAY}</lastmod></url>' for c in ('chat/', 'chat/es/', 'chat/pt/', 'today/', 'today/es/', 'today/pt/'))
    open(out + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + '</urlset>\n')
    llms = ['# Five Star Daily', '', '> Unofficial fan site about Grand Theft Auto VI (GTA 6). Live streams, new videos, daily news with our own summaries, guides in English, Spanish and Portuguese. Not affiliated with Rockstar Games or Take-Two Interactive.', '', '## Guides']
    llms += [f'- [{g["title"]["en"]}]({origin}{base}guides/{g["slug"]}/): {g["lede"]["en"]}' for g in C['GUIDES']]
    llms += ['', '## News (our summaries)'] + [f'- [{n["title"]["en"]}]({origin}{base}news/{n["slug"]}/)' for n in C['NEWS']]
    llms += ['', '## Sections', f'- [Live streams]({origin}{base}live/)', f'- [Videos and official trailers]({origin}{base}videos/)', f'- [News]({origin}{base}news/)', f'- [Fan-made map of Leonida]({origin}{base}map/)', f'- [Chat with GTA 6 characters (fan parody): Lucia, Jason and Mandy]({origin}{base}chat/)', f'- [GTA 6 today: daily headlines, guide and easter egg]({origin}{base}today/)', f'- [GTA 6 hoje]({origin}{base}today/pt/)', f'- [GTA 6 hoy]({origin}{base}today/es/)', f'- [Fale com os personagens de GTA 6]({origin}{base}chat/pt/)', f'- [Habla con los personajes de GTA 6]({origin}{base}chat/es/)', '', '## About', f'- [About]({origin}{base}about/)', f'- [Contact]({origin}{base}contact/)', f'- [Privacy]({origin}{base}privacy/)']
    open(out + '/llms.txt', 'w').write('\n'.join(llms) + '\n')
    open(out + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {origin}{base}sitemap.xml\n')
    import email.utils, datetime
    def _rss():
        items=[]
        for n in sorted(C['NEWS'], key=lambda x: x['date'], reverse=True)[:30]:
            d = re.sub('<[^>]+>', '', n['body']['en']).strip()
            d = d[:300].rsplit(' ', 1)[0] + '...' if len(d) > 300 else d
            pd = email.utils.format_datetime(datetime.datetime.fromisoformat(n['date'][:10]).replace(hour=12, tzinfo=datetime.timezone.utc))
            u = f"{origin}{base}news/{n['slug']}/"
            items.append(f"<item><title>{html.escape(n['title']['en'])}</title><link>{u}</link><guid>{u}</guid><pubDate>{pd}</pubDate><description>{html.escape(d)}</description></item>")
        return '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Five Star Daily</title><link>' + origin + base + '</link><description>GTA 6 news, guides and tools. Unofficial fan site.</description><language>en</language>' + ''.join(items) + '</channel></rss>\n'
    open(out + '/rss.xml', 'w').write(_rss())
print(len(pages), 'pages ->', out)
