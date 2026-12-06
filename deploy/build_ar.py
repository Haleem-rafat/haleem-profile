#!/usr/bin/env python3
"""Builds ar/index.html, the Arabic (right-to-left) copy of index.html.

Every visible English string is swapped for its line in deploy/ar.json, so
after editing index.html run this again and add any new strings to ar.json.
Run from the repo root:  python3 deploy/build_ar.py
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://haleem.framecasts.com'
src = (ROOT / 'index.html').read_text(encoding='utf8')
ar = json.loads((ROOT / 'deploy' / 'ar.json').read_text(encoding='utf8'))

head, body = src.split('<body', 1)
body = '<body' + body

# 1. visible text: swap whole text nodes, outside <script>, <style> and <svg>
def swap_text(chunk, missing):
    def rep(m):
        raw = m.group(1)
        key = raw.strip()
        if not key or not re.search('[A-Za-z]', key):
            return m.group(0)
        if key in ar:
            return '>' + raw.replace(key, ar[key]) + '<'
        missing.add(key)
        return m.group(0)
    return re.sub(r'>([^<>]+)<', rep, chunk)

missing = set()
parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>)', body, flags=re.S)
body = ''.join(p if i % 2 else swap_text(p, missing) for i, p in enumerate(parts))

# Tech names, product names and the like stay in English on purpose
KEEP = re.compile(r'^(?:[A-Z0-9][\w.+/#-]*(?:[ .][\w.+/#-]+)*|[a-z0-9.]+(?: [a-z0-9.]+)*|[SAK]|X|axisapp\.com ↗|6 tickers · 500ms · socket\.io|Haleem Rafat|Framecast|Zaffa|Ezaha|Naqla|Asas|Xpence|Allatre|Zabnh|ZAP)$')
really_missing = sorted(k for k in missing if not KEEP.match(k))

# 2. the page itself: language, direction, links and asset paths one level up
html = head + body
html = html.replace('<html lang="en">', '<html lang="ar" dir="rtl">', 1)
for a in ['src="images/', 'src="videos/', 'href="images/', 'href="favicon.svg"']:
    html = html.replace(a, a.replace('="', '="../', 1))
html = re.sub(r"dir: '(frames/[a-z]+/)'", r"dir: '../\1'", html)
html = html.replace('href="ar/" hreflang="ar" lang="ar" aria-label="العربية">ع</a>',
                    'href="../" hreflang="en" lang="en" aria-label="English">EN</a>')

meta = {
    '<title>Haleem Rafat — Senior Front-end Engineer</title>': '<title>حليم رأفت — مهندس واجهات أمامية أول</title>',
    'content="Haleem Rafat — Senior Front-end Engineer"': 'content="حليم رأفت — مهندس واجهات أمامية أول"',
}
for a, b in meta.items():
    html = html.replace(a, b)
html = re.sub(r'(<meta name="description" content=")[^"]*', r'\1حليم رأفت، مهندس واجهات أمامية أول من مصر. بدأت متدرباً في Spiritude ببناء Zabnh، وأقود اليوم الواجهات الأمامية في Axis Pay. React وNext.js وTypeScript، وصانع Framecast وZaffa وKleano.', html)
html = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1من متدرب إلى مهندس واجهات أمامية أول. أبني واجهات يستمتع الناس باستخدامها، وأُطلق منتجاتي الخاصة.', html)
html = re.sub(r'(<meta name="twitter:description" content=")[^"]*', r'\1من متدرب إلى مهندس واجهات أمامية أول. React وNext.js وTypeScript.', html)
html = html.replace(f'<link rel="canonical" href="{SITE}/" />', f'<link rel="canonical" href="{SITE}/ar/" />')
html = html.replace(f'<meta property="og:url" content="{SITE}/" />', f'<meta property="og:url" content="{SITE}/ar/" />\n  <meta property="og:locale" content="ar_EG" />')

# 3. Arabic type: Alexandria for display, IBM Plex Sans Arabic for text
fonts = ('<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@600;800;900&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap" rel="stylesheet" />\n')
html = html.replace('</style>', '''
    /* Arabic: Arabic fonts first, no letter-spacing (it breaks joined letters),
       and looser line-height so marks above and below the line are not cut */
    html[lang="ar"] {
      --display: "Alexandria", "Big Shoulders Display", sans-serif;
      --body: "IBM Plex Sans Arabic", "Geist", system-ui, sans-serif;
      --mono: "Geist Mono", "IBM Plex Sans Arabic", ui-monospace, monospace;
    }
    html[lang="ar"] * { letter-spacing: 0 !important; }
    html[lang="ar"] .display { font-weight: 800; line-height: 1.15; }
    html[lang="ar"] .h2 { font-size: clamp(40px, 6vw, 92px); }
    html[lang="ar"] .hero-name { font-size: clamp(64px, 13vw, 210px); line-height: 1.05; }
    html[lang="ar"] .identity .display { font-size: clamp(40px, 6vw, 96px); }
    html[lang="ar"] .finale-h { font-size: clamp(52px, 9vw, 150px); line-height: 1.1; }
    html[lang="ar"] .chapter h3, html[lang="ar"] .proj-text h4, html[lang="ar"] .project h3 { line-height: 1.2; }
    html[lang="ar"] .marquee-track span { font-size: clamp(32px, 4.4vw, 64px); }
''' + '</style>', 1)
html = html.replace('<link rel="preconnect" href="https://fonts.googleapis.com" />', '<link rel="preconnect" href="https://fonts.googleapis.com" />\n  ' + fonts.strip(), 1)

out = ROOT / 'ar' / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf8')
print(f'wrote {out.relative_to(ROOT)}')
if really_missing:
    print('not translated yet (add to deploy/ar.json):')
    for k in really_missing:
        print('  ', k)
    sys.exit(1)
