#!/usr/bin/env python3
"""Build the portable static Rostan website; no runtime Python required."""
import html
import json
import os
from pathlib import Path
import shutil
import re
from kitchen import kitchen_tokens

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'

def esc(value):
    return html.escape(str(value), quote=True)

def render(name, tokens):
    page = (ROOT / 'templates' / name).read_text(encoding='utf-8')
    for key, value in tokens.items():
        page = page.replace(f'@@{key}@@', value)
    if re.search(r'@@[A-Z_]+@@', page):
        raise ValueError(f'Unresolved template token: {name}')
    return page

def product_cards(products):
    cards, seen = [], set()
    for item in products:
        ident = item['id']
        if ident in seen or not re.fullmatch(r'[a-z0-9-]+', ident):
            raise ValueError('Invalid or duplicate product ID')
        seen.add(ident)
        image = item['image']
        if item['category'] not in {'fresh','range'} or (image is not None and (not re.fullmatch(r'[a-z0-9-]+\.webp', image) or not (ROOT/'assets/images'/image).is_file())):
            raise ValueError('Invalid product category or image')
        p = {k:esc(v) for k,v in item.items() if isinstance(v,str)}
        if image:
            visual = f'<div class="product-image"><img src="assets/images/{p["image"]}" alt="تصویر کاتالوگ: {p["name"]}" loading="lazy" width="425" height="426"></div>'
        else:
            visual = f'<div class="product-image product-typography" aria-hidden="true"><span lang="en" dir="ltr">{p["english"]}</span><b>رُستن</b><span>از طبیعت تا سفره</span></div>'
        variants = ''.join(f'<li>{esc(v)}</li>' for v in item.get('variants', []))
        varieties = f'<ul class="product-variants" aria-label="انواع محصولات">{variants}</ul>' if variants else ''
        if item.get('detail'):
            if item['detail'] not in {'microgreens.html','microgreens.html#powders'}:
                raise ValueError('Invalid detail link')
            label = "اطلاعات بیشتر" if ident == "microgreens" else "آشنایی با انواع و ویژگی‌ها"
            link = f'<a href="{p["detail"]}">{label} <span aria-hidden="true">←</span></a>'
        else:
            link = '<a href="#contact" data-contact-topic="استعلام محصولات">اطلاعات بیشتر <span aria-hidden="true">←</span></a>'
        cards.append(f'''<article class="product-card" id="product-{p['id']}" data-category="{p['category']}">{visual}<div class="product-body"><h3>{p['name']}</h3><p class="english" dir="ltr" lang="en">{p['english']}</p><p>{p['description']}</p>{varieties}{link}</div></article>''')
    return '\n'.join(cards)

def variety_cards(items, powder=False):
    cards, seen = [], set()
    for item in items:
        ident, name, english, use, *nutrition = item
        if ident in seen or not re.fullmatch(r'[a-z0-9-]+', ident):
            raise ValueError('Invalid or duplicate variety ID')
        seen.add(ident)
        prefix = 'پودر میکروگرین' if powder else 'میکروگرین'
        details = f'<p class="nutrition"><b>ویژگی تغذیه‌ای:</b> {esc(nutrition[0])}</p>' if nutrition else ''
        visual = ''
        if not powder:
            filename = f'varieties/{ident}.webp'
            if not (ROOT / 'assets/images' / filename).is_file():
                raise ValueError(f'Missing variety image: {filename}')
            visual = f'<figure class="variety-photo"><img src="assets/images/{filename}" width="720" height="720" loading="lazy" decoding="async" alt="میکروگرین {esc(name)}"></figure>'
        card_class = 'variety-card' if powder else 'variety-card fresh-card'
        cards.append(f'<article class="{card_class}" id="{"powder" if powder else "fresh"}-{ident}">{visual}<div class="variety-body"><h3>{prefix} {esc(name)}</h3><p class="english" lang="en" dir="ltr">{esc(english)}</p><p>{esc(use)}</p>{details}</div></article>')
    return '\n'.join(cards)

def build():
    data = json.loads((ROOT / 'content/site.json').read_text(encoding='utf-8'))
    form_enabled = (os.environ.get('NETLIFY') == 'true' and os.environ.get('CONTEXT') == 'production')
    common = {'TAGLINE':esc(data['tagline'])}
    home = render('index.html', {**common,'PRODUCTS':product_cards(data['products']),'FORM_ENABLED':str(form_enabled).lower(),'FORM_DISABLED':'' if form_enabled else ' disabled'})
    micro = render('microgreens.html', {**common,'FRESH_VARIETIES':variety_cards(data['microgreens']),'POWDER_VARIETIES':variety_cards(data['powders'],powder=True)})
    kitchen = render('kitchen.html', {**common, **kitchen_tokens(ROOT, data)})
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT/'assets',DIST/'assets')
    (DIST/'index.html').write_text(home,encoding='utf-8')
    (DIST/'microgreens.html').write_text(micro,encoding='utf-8')
    (DIST/'kitchen.html').write_text(kitchen,encoding='utf-8')
    (DIST/'.nojekyll').touch()
    print(f'Built {DIST} (3 pages, {len(data["products"])} product groups)')

if __name__ == '__main__': build()
