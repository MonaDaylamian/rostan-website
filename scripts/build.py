#!/usr/bin/env python3
"""Build a portable, dependency-free static site from the approved public content."""
import html
import json
import os
from pathlib import Path
import shutil
import re

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'

def esc(value):
    return html.escape(str(value), quote=True)

def build():
    data = json.loads((ROOT / 'content/site.json').read_text(encoding='utf-8'))
    form_enabled = (os.environ.get('NETLIFY') == 'true' and
                    os.environ.get('CONTEXT') == 'production')
    cards = []
    seen = set()
    for item in data['products']:
        if item['id'] in seen or not re.fullmatch(r'[a-z0-9-]+',item['id']):
            raise ValueError('Invalid or duplicate product ID')
        seen.add(item['id'])
        if item['category'] not in {'fresh','range'} or not re.fullmatch(r'[a-z0-9-]+\.webp',item['image']) or not (ROOT/'assets/images'/item['image']).is_file():
            raise ValueError('Invalid product category or image')
        p = {k:esc(v) for k,v in item.items()}
        cards.append(f'''<article class="product-card" id="product-{p['id']}" data-category="{p['category']}"><div class="product-image"><img src="assets/images/{p['image']}" alt="تصویر کاتالوگ: {p['name']}" loading="lazy" width="425" height="426"></div><div class="product-body"><span class="product-label">{p['status']}</span><h3>{p['name']}</h3><p class="english" dir="ltr" lang="en">{p['english']}</p><p>{p['description']}</p><a href="#contact" data-contact-topic="استعلام محصولات" data-product="{p['name']}">اطلاعات بیشتر <span aria-hidden="true">←</span></a></div></article>''')
    page = (ROOT/'templates/index.html').read_text(encoding='utf-8')
    tokens = {'PRODUCTS':'\n'.join(cards),'FORM_ENABLED':str(form_enabled).lower(),'FORM_DISABLED':'' if form_enabled else ' disabled','TAGLINE':esc(data['tagline'])}
    for token,value in tokens.items():
        page = page.replace(f'@@{token}@@',value)
    if re.search(r'@@[A-Z_]+@@',page): raise ValueError('Unresolved template token')
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT/'assets',DIST/'assets')
    (DIST/'index.html').write_text(page,encoding='utf-8')
    (DIST/'.nojekyll').touch()
    print(f'Built {DIST} ({len(cards)} product groups)')

if __name__ == '__main__': build()
