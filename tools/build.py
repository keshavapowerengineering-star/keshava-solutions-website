#!/usr/bin/env python3
"""Build the static site.

Source of truth:  data/services.json, templates/home_main.html, assets/*
Output (committed): index.html, services/*.html, 404.html, sitemap.xml, robots.txt

Usage:  python3 tools/build.py
Config (environment variables, all optional):
  SITE_URL          public address of the site, no trailing slash
  CONTACT_EMAIL     contact email shown on the site
  CONTACT_PHONE     phone number shown on the site, e.g. "+91 99389 06602"
  SHOW_DRAFT_NOTES  1 shows the "draft copy" notes, 0 hides them (use 0 once the copy is final)
"""
import json, os, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = os.environ.get('SITE_URL', 'https://keshavapowerengineering-star.github.io/keshava-solutions-website').rstrip('/')
if os.environ.get('CF_PAGES') and not os.environ.get('SITE_URL'):
    print('WARNING: SITE_URL is not set, so canonical links and the sitemap will use the GitHub Pages address. Set SITE_URL in the Cloudflare Pages build settings.')
EMAIL = os.environ.get('CONTACT_EMAIL', 'hello@keshavasolutions.com')
PHONE = os.environ.get('CONTACT_PHONE', '+91 99389 06602')
PHONE_TEL = ''.join(c for c in PHONE if c.isdigit() or c == '+')
DRAFT = os.environ.get('SHOW_DRAFT_NOTES', '1') == '1'
YEAR = datetime.date.today().year

D = json.load(open(ROOT / 'data/services.json'))
BY = {d['k']: d for d in D}

GROUPS = [('Cloud', ['aws', 'azure', 'gcp']),
          ('Platform and delivery', ['kubernetes', 'docker', 'devops', 'terraform', 'monitoring']),
          ('Security, apps and AI', ['cybersecurity', 'api', 'qa', 'ai'])]
_T = {d['k']: d['title'] for d in D}
assert sorted(k for _, ks in GROUPS for k in ks) == sorted(_T), 'every service must be in the menu'
SVC_MENU = ''.join(
    '<div class="mcol"><h5>%s</h5>%s</div>' % (g, ''.join('<a role="menuitem" href="@ROOT@services/%s.html">%s</a>' % (k, _T[k]) for k in ks))
    for g, ks in GROUPS)
FOOT_SVCS = ''.join('<li><a href="@ROOT@services/%s.html">%s</a></li>' % (d['k'], d['title']) for d in D)
esc = lambda x: html.escape(html.unescape(x), quote=True)
plain = lambda x: html.unescape(x)

TOP = '''<canvas id="dots" aria-hidden="true"></canvas>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <linearGradient id="kg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffb347"/><stop offset=".55" stop-color="#ff5fa2"/><stop offset="1" stop-color="#8b6dff"/>
    </linearGradient>
  </defs>
  <symbol id="k-mark" viewBox="0 0 40 40">
    <rect width="40" height="40" rx="11" fill="url(#kg)"/>
    <g fill="none" stroke="#0a0a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
      <path d="M14 9v22"/>
      <path d="M28 9 14.5 21.5 28 31"/>
    </g>
  </symbol>
</svg>
'''

HEADER = '''<header class="nav">
  <div class="wrap">
    <a class="brand" href="@HOME@#top" aria-label="Keshava Solutions home">
      <svg aria-hidden="true"><use href="#k-mark"/></svg>
      <b>Keshava <span>Solutions</span></b>
    </a>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><span></span><span></span><span></span></button>
    <nav id="mainnav" aria-label="Primary"><ul>
      <li class="has-menu"><a href="@HOME@#services" aria-haspopup="true" aria-expanded="false">Services <i class="car" aria-hidden="true"></i></a>
        <div class="mega" role="menu" aria-label="All services"><div class="mega-grid">@SVCMENU@</div><a class="mega-all" href="@HOME@#services">See all services &rarr;</a></div></li>
      <li><a href="@HOME@#devops">DevOps &amp; APIs</a></li>
      <li><a href="@HOME@#products">Products</a></li>
      <li><a href="@HOME@#approach">Approach</a></li>
      <li><a href="@HOME@#contact">Contact</a></li>
    </ul></nav>
    <a class="pill" href="@HOME@#contact">Talk to us <i aria-hidden="true">&rarr;</i></a>
  </div>
</header>
'''

FOOTER = '''<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="@HOME@#top" aria-label="Back to top"><svg aria-hidden="true"><use href="#k-mark"/></svg><b>Keshava <span>Solutions</span></b></a>
        <p class="mono" style="margin-top:18px">IT services, consulting<br>and products</p>
      </div>
      <div><h4>Services</h4><ul>@FOOTSVCS@<li><a href="@HOME@#services">All services</a></li></ul></div>
      <div><h4>Products</h4><ul><li><a href="@HOME@#products">Ratevya</a></li><li><a href="@HOME@#products">Nirikhshan</a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="tel:@PHONE_TEL@">@PHONE@</a></li><li><a href="mailto:@EMAIL@">@EMAIL@</a></li><li><a href="@HOME@#approach">Approach</a></li></ul></div>
    </div>
    <p class="base">&copy; @YEAR@ Keshava Solutions.@FOOTNOTE@</p>
  </div>
</footer>
<a class="float" href="@HOME@#contact"><svg aria-hidden="true"><use href="#k-mark"/></svg>Talk to us</a>
'''


def fill(t, root, home):
    return (t.replace('@SVCMENU@', SVC_MENU).replace('@FOOTSVCS@', FOOT_SVCS).replace('@ROOT@', root).replace('@HOME@', home).replace('@EMAIL@', EMAIL)
             .replace('@PHONE_TEL@', PHONE_TEL).replace('@PHONE@', PHONE).replace('@YEAR@', str(YEAR))
             .replace('@FOOTNOTE@', ' Contact details and copy are draft.' if DRAFT else ''))


def head(title, desc, path, root, extra=''):
    url = SITE + '/' + path
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#050508">
<link rel="canonical" href="{url}">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Keshava Solutions">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/styles.css">
{extra}</head>
<body>
'''


def page(title, desc, path, root, home, main, scripts, extra='', robots=None):
    h = head(title, desc, path, root, extra)
    if robots:
        h = h.replace('<meta name="theme-color"', f'<meta name="robots" content="{robots}">\n<meta name="theme-color"', 1)
    js = ''.join(f'<script src="{root}assets/js/{s}" defer></script>\n' for s in list(scripts) + ['nav.js'])
    return h + fill(TOP + HEADER, root, home) + main + '\n' + fill(FOOTER, root, home) + '\n' + js + '</body>\n</html>\n'


def card(k, label):
    d = BY[k]
    return (f'<a class="svc" href="@ROOT@services/{k}.html"><span class="mono">{label}</span><div>'
            f'<h3>{d["title"]}</h3><p>{d["home"]}</p><span class="go">View service &rarr;</span></div></a>')


# ---------------- home ----------------
main = (ROOT / 'templates/home_main.html').read_text()
cards = '\n      '.join(card(d['k'], '%02d' % (i + 1)) for i, d in enumerate(D))
main = main.replace('<!-- SERVICES_CARDS -->', cards)
main = main.replace('<!-- NOTE_PRODUCTS -->', '<p class="mono note">Product descriptions are draft copy.</p>' if DRAFT else '')
ld = json.dumps({
    '@context': 'https://schema.org', '@type': 'Organization', 'name': 'Keshava Solutions', 'url': SITE + '/',
    'logo': SITE + '/assets/favicon.svg', 'telephone': PHONE_TEL, 'email': EMAIL,
    'description': 'IT services, consulting and products including Ratevya and Nirikhshan.'}, indent=1)
home = page('Keshava Solutions | IT services, consulting and products',
            'Keshava Solutions provides IT services and consulting: AWS, Azure, Kubernetes, DevOps, cybersecurity and API integration. We also build Ratevya and Nirikhshan.',
            '', '', '', fill(main, '', ''), ['background.js', 'home.js'],
            extra=f'<script type="application/ld+json">\n{ld}\n</script>\n')
(ROOT / 'index.html').write_text(home)

# ---------------- service pages ----------------
(ROOT / 'services').mkdir(exist_ok=True)
for d in D:
    k = d['k']
    items = ''.join(f'<article class="svc"><span class="mono">0{i+1}</span><div><h3>{a}</h3><p>{b}</p></div></article>' for i, (a, b) in enumerate(d['items']))
    outs = ''.join(f'<div class="row"><span class="mono">0{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(d['out']))
    tools = ''.join(f'<span>{t}</span>' for t in d['tools'])
    rel = ''.join(card(r, 'Related') for r in d['rel'])
    term = ''.join(f'<div class="{html.escape(c)}">{html.escape(t)}</div>' for t, c in d['term'])
    note = '<p class="mono note">Service descriptions are draft copy.</p>' if DRAFT else ''
    m = f'''<main id="top">
<section class="sv-hero"><div class="wrap">
  <a class="crumb" href="@HOME@#services">&larr; All services</a>
  <div class="sv-grid"><div>
    <h1><b>{d["title"]}</b>{d["sub"]}</h1>
    <p class="intro">{d["intro"]}</p>
    <div class="cta"><a class="pill" href="mailto:@EMAIL@">Talk to us <i aria-hidden="true">&rarr;</i></a><a class="pill line" href="tel:@PHONE_TEL@">Call @PHONE@</a><a class="pill line" href="@HOME@#services">All services</a></div>
  </div>
  <div class="panel"><div class="panel-head"><h3>In practice</h3><span class="mono live">Illustrative</span></div><div class="term" id="svterm" aria-label="Example terminal session">{term}</div></div></div>
</div></section>
<section class="sv-sec"><div class="wrap"><div class="sec-head"><h2><b>What we do.</b>Four areas we cover.</h2></div><div class="cards four">{items}</div></div></section>
<section class="sv-sec"><div class="wrap approach-grid"><div><h2><b>What you get.</b>Results you can measure.</h2></div><div class="rows">{outs}</div></div></section>
<section class="sv-sec"><div class="wrap"><div class="sec-head"><h2><b>Tools we use.</b>Matched to your stack.</h2></div><div class="stack" style="margin-top:0">{tools}</div></div></section>
<section class="sv-sec"><div class="wrap"><div class="sec-head"><h2><b>More services.</b>Often used alongside.</h2><a class="pill line" href="@HOME@#services">See all</a></div><div class="cards">{rel}</div></div></section>
<section class="cta-sec sv" style="border-top:1px solid var(--line)"><div class="wrap"><span class="mono">Start a conversation</span><h2><b>Talk to us about</b><em>{d["title"]}.</em></h2><div class="cta-row"><a class="pill" href="mailto:@EMAIL@">Email us <i aria-hidden="true">&rarr;</i></a><a class="mail" href="mailto:@EMAIL@">@EMAIL@</a><a class="mail" href="tel:@PHONE_TEL@">@PHONE@</a></div>{note}</div></section>
</main>'''
    t = plain(d['title'])
    out = page(f'{t} | Keshava Solutions', plain(d['intro']), f'services/{k}.html', '../', '../index.html',
               fill(m, '../', '../index.html'), ['background.js', 'service.js'])
    (ROOT / f'services/{k}.html').write_text(out)

# ---------------- 404 ----------------
m404 = '''<main id="top"><section class="cta-sec"><div class="wrap">
<span class="mono">Error 404</span>
<h2><b>Page not</b><em>found.</em></h2>
<div class="cta-row"><a class="pill" href="@HOME@">Back to home <i aria-hidden="true">&rarr;</i></a><a class="pill line" href="@HOME@#services">See our services</a></div>
</div></section></main>'''
base = SITE + '/'
p404 = page('Page not found | Keshava Solutions', 'This page could not be found.', '404.html', base, base,
            fill(m404, base, base), ['background.js'], robots='noindex')
(ROOT / '404.html').write_text(p404)

# ---------------- sitemap + robots ----------------
urls = [SITE + '/'] + [f'{SITE}/services/{d["k"]}.html' for d in D]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n'
(ROOT / 'sitemap.xml').write_text(sm)
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
(ROOT / '.nojekyll').write_text('')
print('built', len(urls), 'pages for', SITE)
