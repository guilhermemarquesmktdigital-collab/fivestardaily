"""Generate the deployable static site: one folder per page, each with its own title/description/canonical.
usage: python3 gensite.py <out_dir> <base_path> <origin> [noindex]
"""
import json, os, re, shutil, sys, html
from hubs import HUBS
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
def jsonld(path, url, title, desc, lang='en'):
    org = {'@type': 'Organization', 'name': 'Five Star Daily', 'url': origin + base, 'email': C['EMAIL'], 'sameAs': ['https://www.instagram.com/fivestardaily.news/']}
    if not path:
        d = [{'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Five Star Daily', 'url': origin + base, 'description': desc, 'inLanguage': ['en', 'es', 'pt-BR'], 'publisher': org}, dict(org, **{'@context': 'https://schema.org'})]
    elif path in ARTS:
        date, h, ab = ARTS[path]
        if lang != 'en': h = title.split(' | ')[0]; ab = desc
        d = [{'@context': 'https://schema.org', '@type': 'NewsArticle' if path.startswith('news/') else 'Article', 'headline': h, 'description': ab, 'datePublished': date, 'dateModified': MOD.get(path, date), 'image': origin + base + 'img/og/' + (path.replace('/', '-') if os.path.exists(f'{SC}/air/og/{path.replace(chr(47), chr(45))}.jpg') else 'default') + '.jpg', 'url': url, 'mainEntityOfPage': url, 'inLanguage': ('pt-BR' if lang == 'pt' else lang), 'author': org, 'publisher': org, 'about': {'@type': 'VideoGame', 'name': 'Grand Theft Auto VI'}}]
    else:
        d = [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'description': desc, 'url': url, 'isPartOf': {'@type': 'WebSite', 'name': 'Five Star Daily', 'url': origin + base}}]
    pfx = (lang + '/') if lang != 'en' else ''
    if path:
        _parts = path.split('/')
        _names = {'guides': {'en': 'Guides', 'es': 'Guías', 'pt': 'Guias'}[lang], 'news': {'en': 'News', 'es': 'Noticias', 'pt': 'Notícias'}[lang]}
        _items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': origin + base + pfx}]
        _acc = ''
        for _i, _p in enumerate(_parts):
            _acc += _p + '/'
            _nm = _names.get(_p) if _i < len(_parts) - 1 else (title.split(' | ')[0])
            _items.append({'@type': 'ListItem', 'position': _i + 2, 'name': _nm or _p.replace('-', ' ').title(), 'item': origin + base + pfx + _acc})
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
UIL = {'en': dict(byus='Written by Five Star Daily', upd='Updated', mn='min read', src='Sources', gd='Guides', nw='Today\u2019s news', more='More guides', ours='Our summary', rf='Read the full story at', menu='Menu'),
       'es': dict(byus='Escrito por Five Star Daily', upd='Actualizado', mn='min de lectura', src='Fuentes', gd='Guías', nw='Noticias de hoy', more='Más guías', ours='Nuestro resumen', rf='Lee la nota completa en', menu='Menú'),
       'pt': dict(byus='Escrito pelo Five Star Daily', upd='Atualizado', mn='min de leitura', src='Fontes', gd='Guias', nw='Notícias de hoje', more='Mais guias', ours='Nosso resumo', rf='Leia a matéria completa em', menu='Menu')}
def hreflangs(path):
    if path not in ARTS: return ''
    out_ = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (h, origin + base + p + path + '/') for h, p in (('en', ''), ('es', 'es/'), ('pt-BR', 'pt/')))
    return out_ + '<link rel="alternate" hreflang="x-default" href="%s">\n' % (origin + base + path + '/')
def _links(body, pfx):
    body = re.sub(r'href="#g-([\w-]+)"', lambda m: 'href="%s%sguides/%s/"' % (base, pfx, m.group(1)), body)
    body = re.sub(r'href="#n-([\w-]+)"', lambda m: 'href="%s%snews/%s/"' % (base, pfx, m.group(1)), body)
    return re.sub(r'href="#(map|checklist|live|videos|news|guides|about|contact|privacy|terms)"', lambda m: 'href="%s%s/"' % (base, m.group(1)), body)
def prerender(path, lang='en'):
    """Static copy of guide/news/site pages so crawlers see the text without running JS. The app replaces it on load."""
    U = UIL[lang]; pfx = (lang + '/') if lang != 'en' else ''
    parts = path.split('/')
    if parts[0] == 'guides' and len(parts) == 2:
        g = next((x for x in C['GUIDES'] if x['slug'] == parts[1]), None)
        if not g: return ''
        rel = ''.join('<li><a href="%s%sguides/%s/">%s</a></li>' % (base, pfx, x['slug'], _esc(x['title'][lang])) for x in C['GUIDES'] if x['slug'] != g['slug'] and x.get('cat') == g.get('cat'))
        more = ('<h2 class="sub2">%s</h2><ul>%s</ul>' % (U['more'], rel)) if rel else ''
        srcs = '<aside class="srcs"><h3>%s</h3><ul>' % U['src'] + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s &#8599;</a></li>' % (C['S'][k][1], _esc(C['S'][k][0])) for k in g['src']) + '</ul></aside>'
        return _shell(base + pfx + 'guides/', U['gd'], U['byus'], g['title'][lang], g['lede'][lang], '%s %s &middot; %s %s' % (U['upd'], g.get('upd') or '2026-11-13', g['mins'], U['mn']), _links(g['body'][lang], pfx) + srcs + more)
    if parts[0] == 'news' and len(parts) == 2:
        n = next((x for x in C['NEWS'] if x['slug'] == parts[1]), None)
        if not n: return ''
        first = C['S'][n['src'][0]]
        srcs = '<aside class="srcs"><h3>%s</h3><ul>' % U['src'] + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s &#8599;</a></li>' % (C['S'][k][1], _esc(C['S'][k][0])) for k in n['src']) + '</ul></aside>'
        return _shell(base + pfx + 'news/', U['nw'], U['ours'], n['title'][lang], '', n['date'][:10], _links(n['body'][lang], pfx) + '<p><a class="btn" href="%s" target="_blank" rel="noopener">%s %s &#8599;</a></p>' % (first[1], U['rf'], _esc(first[0].split(':')[0])) + srcs)
    if path in C['PAGES'] and lang == 'en':
        x = C['PAGES'][path]
        return _shell(base, U['menu'], 'Five Star Daily', x['title']['en'], '', '', _links(x['body']['en'], ''))
    return ''
def page_html(path, title, desc, robots_noindex=False, lang='en'):
    pfx = (lang + '/') if lang != 'en' else ''
    url = origin + base + pfx + (path + '/' if path else '')
    head = (f'<meta name="fsd-base" content="{base}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Five Star Daily">\n'
            f'<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:description" content="{html.escape(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<link rel="alternate" type="application/rss+xml" title="Five Star Daily" href="/rss.xml">\n' + ogimg(path, title) + FAV + '\n' + hreflangs(path) + jsonld(path, url, title, desc, lang)
            + ('<meta name="robots" content="noindex, nofollow">\n' if (noindex or robots_noindex) else ''))
    s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(title) + '</title>', src, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + html.escape(desc) + '">', s, count=1)
    if '<meta name="description"' not in s:
        s = s.replace('</title>', '</title>\n<meta name="description" content="' + html.escape(desc) + '">', 1)
    if path == '':
        _news = sorted(C['NEWS'], key=lambda n: n['date'], reverse=True)[:3]
        _lat = '<ul class="qn" aria-label="Latest news">' + ''.join(f'<li><small>{n["date"][5:10]}</small><a href="{base}news/{n["slug"]}/">{html.escape(n["title"]["en"])}</a></li>' for n in _news) + '</ul>'
        s = s.replace('__LATEST__', _lat)
        _intro = '<section class="sp" aria-label="About Five Star Daily"><h2>GTA 6 news, guides and tools, updated daily</h2><p>Five Star Daily is an independent fan site for Grand Theft Auto VI, written for players in English, Spanish and Portuguese. We follow what Rockstar and the press publish, explain it in our own words, and link every original source. Alongside the news you will find long-form <a href="%sguides/">guides</a> on the story, the map and the systems, an interactive <a href="%smap/">map of Leonida</a>, a 100%% <a href="%schecklist/">checklist</a>, and a hand-picked <a href="%svideos/">video</a> and <a href="%slive/">live stream</a> hub. Read <a href="%sabout/">how we work</a> or <a href="%scontact/">get in touch</a>.</p><h2>Latest news</h2>' % ((base,)*7)
        for n in _news:
            _fp = re.search(r'<p>(.*?)</p>', n['body']['en'], re.S)
            _intro += '<p><a href="%snews/%s/"><b>%s</b></a> - %s</p>' % (base, n['slug'], html.escape(n['title']['en']), _fp.group(1) if _fp else '')
        _intro += '</section>'
        s = s.replace('__INTRO__', _intro)
    elif path in HUBS or path in ('news', 'guides'):
        s = s.replace('__LATEST__', '')
        if path in HUBS:
            _h2, _body = HUBS[path]
            _hub = '<section class="sp" aria-label="%s"><h2>%s</h2>%s</section>' % (html.escape(_h2), html.escape(_h2), _body.replace('href="/', 'href="' + base))
        elif path == 'news':
            _items = ''.join('<li><a href="%snews/%s/"><b>%s</b></a> <small>%s</small></li>' % (base, n['slug'], html.escape(n['title']['en']), n['date'][:10]) for n in sorted(C['NEWS'], key=lambda n: n['date'], reverse=True))
            _hub = '<section class="sp" aria-label="About Five Star Daily news"><h2>How we write the GTA 6 news</h2><p>Every story here is a short article in our own words, not a copy of a headline. For each item we read at least two sources, explain what happened, give the numbers that matter, add the background you need to understand it, and separate what is confirmed from what is only reported. The original outlet is always linked at the bottom so you can check us. Stories come in English, Spanish and Portuguese, and we do not publish leaks as facts. New items go up every day, and older ones stay available below.</p><h2>All GTA 6 news</h2><ul>%s</ul></section>' % _items
        else:
            _items = ''.join('<li><a href="%sguides/%s/"><b>%s</b></a>: %s</li>' % (base, g['slug'], html.escape(g['title']['en']), html.escape(g['lede']['en'])) for g in C['GUIDES'])
            _hub = '<section class="sp" aria-label="About our GTA 6 guides"><h2>GTA 6 guides written by Five Star Daily</h2><p>Our guides answer the questions players keep asking: when the game came out and on what, how to pre-load it, what the story and the cast are, how combat, police and cars work, what there is to do in Leonida, and which edition to buy. Each guide cites the sources it uses, keeps official information apart from rumors, and is updated when Rockstar or the platforms change something. Pick a topic below or start with the release date guide.</p><ul>%s</ul></section>' % _items
        s = s.replace('__INTRO__', _hub)
    else:
        s = s.replace('__LATEST__', '').replace('__INTRO__', '')
    if path == '':
      s = s.replace('<span class="logo">Five Star Daily</span>', '<h1 class="logo" style="margin:0 0 -.16em">Five Star Daily<span style="position:absolute;left:-9999px">: GTA 6 news, videos, live streams and guides</span></h1>', 1)
    _pre = prerender(path, lang)
    if lang != 'en': s = s.replace('<html lang="en">', '<html lang="%s">' % ('pt-BR' if lang == 'pt' else lang), 1)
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
shutil.copy(f'{SC}/fsd/img/mandy-pic.jpg', f'{out}/img/mandy-pic.jpg')
os.makedirs(out + '/img/og', exist_ok=True)
for f in os.listdir(f'{SC}/air/og'):
    shutil.copy(f'{SC}/air/og/{f}', f'{out}/img/og/{f}')
for path, title, desc in pages:
    d = os.path.join(out, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page_html(path, title, desc))
for _l in ('es', 'pt'):
    for g_ in C['GUIDES']:
        _p = 'guides/' + g_['slug']; d = os.path.join(out, _l, _p); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(page_html(_p, g_['title'][_l] + ' | Five Star Daily', g_['lede'][_l], lang=_l))
    for n_ in C['NEWS']:
        _p = 'news/' + n_['slug']; d = os.path.join(out, _l, _p); os.makedirs(d, exist_ok=True)
        _ds = re.sub('<[^>]+>', '', n_['body'][_l]).strip()
        open(os.path.join(d, 'index.html'), 'w').write(page_html(_p, n_['title'][_l] + ' | Five Star Daily', _ds[:155].rsplit(' ', 1)[0] + '…' if len(_ds) > 158 else _ds, lang=_l))
open(out + '/404.html', 'w').write(page_html('', HOME_T, HOME_D, True))
open(out + '/.nojekyll', 'w').write('')
K = open(SC + '/air/indexnow.key').read().strip()
open(f'{out}/{K}.txt', 'w').write(K)
# indexnow
if not noindex:
    def _alt(p):
        return ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (h, origin + base + q + p + '/') for h, q in (('en', ''), ('es', 'es/'), ('pt-BR', 'pt/'))) + '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % (origin + base + p + '/')
    def _u(loc, p=None, lm=None, alt=False):
        return '<url><loc>%s</loc>%s%s</url>' % (loc, ('<lastmod>%s</lastmod>' % lm) if lm else '', _alt(p) if alt else '')
    urls = ''
    for p, _, _ in pages:
        lm = MOD.get(p) or (ARTS[p][0] if p in ARTS else TODAY) if (p in ARTS or p in ('', 'live', 'videos', 'news', 'guides')) else None
        urls += _u(origin + base + (p + '/' if p else ''), p, lm, p in ARTS)
        if p in ARTS:
            for _l in ('es', 'pt'): urls += _u(origin + base + _l + '/' + p + '/', p, lm, True)
    urls += ''.join(_u(origin + base + c, lm=TODAY) for c in ('chat/', 'chat/es/', 'chat/pt/', 'today/', 'today/es/', 'today/pt/'))
    open(out + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + '</urlset>\n')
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
