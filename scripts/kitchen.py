"""Render the kitchen from structured, local content."""
import html
import json
import re
from pathlib import Path

CATEGORIES = {'breakfast':'صبحانه','salad':'سالاد و مصرف خام','hot':'غذای گرم','persian':'غذاهای ایرانی','snack':'ساندویچ و پذیرایی','sauce':'سس و دیپ','drink':'نوشیدنی'}
SEASONS = {'yalda':'شب یلدا','nowruz':'نوروز'}

def esc(s): return html.escape(str(s), quote=True)
def fa(n): return str(n).translate(str.maketrans('0123456789.','۰۱۲۳۴۵۶۷۸۹٫'))
def options(items): return ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in items.items())

def kitchen_tokens(root, site):
    recipes = json.loads((root/'content/kitchen.json').read_text(encoding='utf-8'))['recipes']
    names = {row[0]:row[1] for row in site['microgreens']}
    seen=set(); cards=[]
    used_varieties={g for r in recipes for g in r['varieties']}
    for r in recipes:
        ident=r['id']; greens=r['varieties']; category=r['category']; season=r['season']; photo=r['photo']; base=r['servings']
        if ident in seen or not re.fullmatch(r'[a-z0-9-]+',ident) or category not in CATEGORIES or not greens or not set(greens)<=names.keys() or (season and season not in SEASONS) or not 1<=base<=8 or r['minutes']<=0: raise ValueError(f'Invalid recipe: {ident}')
        seen.add(ident)
        if photo and (not re.fullmatch(r'[a-z0-9-]+',photo) or not (root/f'assets/images/kitchen/{photo}.webp').is_file()): raise ValueError(f'Invalid recipe photo: {ident}')
        if photo:
            src=f'kitchen/{photo}.webp'; alt=f'تصویر الهام‌بخش {r["name"]}'; caption='تصویر الهام‌بخش'
        else:
            src=f'varieties/{greens[0]}.webp'; alt=f'میکروگرین {names[greens[0]]}، یکی از مواد دستور'; caption='تصویر ماده اولیه'
        ingredients=[]
        for item in r['ingredients']:
            q=item['quantity']
            if not isinstance(q,(int,float)) or not 0<q<10000: raise ValueError(f'Invalid quantity: {ident}')
            ingredients.append(f'<li><span data-quantity="{esc(q)}">{fa(q)}</span> {esc(item["unit"])} {esc(item["name"])}</li>')
        tags=''.join(f'<a class="k-variety-ref" href="microgreens.html#fresh-{g}"><img src="assets/images/varieties/{g}.webp" alt="" width="40" height="40" loading="lazy">{esc(names[g])}</a>' for g in greens)
        season_text=f'<span class="k-season">{SEASONS[season]}</span>' if season else ''
        safety='حاوی سویا (آلرژن). تنها پس از پخت کامل مطابق برچسب مصرف شود.' if 'soy' in greens else 'فقط از میکروگرین مناسب مصرف خام، طبق دستور محصول، استفاده کنید.'
        cards.append(f'''<article class="k-recipe" id="recipe-{ident}" data-category="{category}" data-varieties="{' '.join(greens)}" data-season="{season or ''}" data-base="{base}">
<figure class="k-recipe-photo"><img src="assets/images/{src}" alt="{esc(alt)}" loading="lazy" decoding="async" width="350" height="350"><figcaption>{caption}</figcaption></figure>
<div class="k-recipe-body"><p class="k-meta">{CATEGORIES[category]} · {fa(r['minutes'])} دقیقه {season_text}</p><h3>{esc(r['name'])}</h3><div class="k-variety-refs" aria-label="تصاویر گونه‌های میکروگرین این دستور">{tags}</div>
<details><summary>مشاهده دستور <span aria-hidden="true">←</span></summary><div class="k-details"><div class="k-servings" hidden><label for="servings-{ident}">تعداد نفرات</label><select id="servings-{ident}" class="k-serving">{''.join(f'<option value="{n}"'+(' selected' if n==base else '')+f'>{fa(n)}</option>' for n in range(1,9))}</select></div><h4>مواد لازم برای <span class="k-serving-count">{fa(base)}</span> نفر</h4><ul class="k-ingredients">{''.join(ingredients)}</ul><h4>روش تهیه</h4><p>{esc(r['method'])}</p><h4>ایده چیدمان</h4><p>{esc(r['plating'])}</p><p class="k-safety">{safety}</p><div class="k-recipe-links"><a href="#recipe-{ident}" class="k-permalink">پیوند این دستور</a><button type="button" class="k-share" hidden>اشتراک‌گذاری / کپی پیوند</button><button type="button" class="k-related" hidden data-related="{greens[0]}">دستورهای مشابه</button></div><p class="k-share-status" role="status"></p></div></details></div></article>''')
    pairings=[]
    for ident,name,english,use,*_ in site['microgreens']:
        related = f'<a href="kitchen.html?green={ident}#recipes" class="k-find">دستورهای مرتبط ←</a>' if ident in used_varieties else ''
        pairings.append(f'<article class="k-pairing"><img src="assets/images/varieties/{ident}.webp" alt="میکروگرین {esc(name)}" width="720" height="720" loading="lazy"><div><h3>{esc(name)}</h3><p>{esc(use)}</p><a href="microgreens.html#fresh-{ident}">آشنایی با محصول ←</a>{related}</div></article>')
    return {'RECIPES':'\n'.join(cards),'VARIETY_OPTIONS':options({k:v for k,v in names.items() if k in used_varieties}),'CATEGORY_OPTIONS':options(CATEGORIES),'SEASON_OPTIONS':options(SEASONS),'PAIRINGS':'\n'.join(pairings),'RECIPE_COUNT':fa(len(recipes))}
