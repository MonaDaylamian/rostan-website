import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]
    def handle_starttag(self,tag,attrs): self.tags.append((tag,dict(attrs)))

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True,
                       env={**os.environ,'NETLIFY':'false','CONTEXT':'dev'})
        cls.dist=ROOT/'dist'; cls.html=(cls.dist/'index.html').read_text(); cls.page=Page(); cls.page.feed(cls.html)
        cls.data=json.loads((ROOT/'content/site.json').read_text())
    def test_persian_rtl(self):
        self.assertIn(('html',{'lang':'fa-IR','dir':'rtl'}),self.page.tags)
        self.assertEqual(sum(t=='h1' for t,a in self.page.tags),1)
    def test_links_and_images(self):
        pages={}
        for file in self.dist.glob('*.html'):
            page=Page(); page.feed(file.read_text(encoding='utf-8')); pages[file.name]=page
            ids=[a['id'] for t,a in page.tags if 'id' in a]; self.assertEqual(len(ids),len(set(ids)))
            self.assertIn(('html',{'lang':'fa-IR','dir':'rtl'}),page.tags)
            self.assertEqual(sum(t=='h1' for t,a in page.tags),1)
        for filename,page in pages.items():
            for t,a in page.tags:
                if t=='img': self.assertIn('alt',a)
                for k in ('href','src'):
                    if k not in a: continue
                    v=a[k]; u=urlsplit(v)
                    if u.scheme:
                        self.assertEqual(t,'a'); self.assertEqual(u.scheme,'https')
                        self.assertIn(u.netloc,{'pubmed.ncbi.nlm.nih.gov','doi.org'}); continue
                    self.assertFalse(u.netloc); self.assertFalse(u.path.startswith('/'))
                    if u.path: self.assertTrue((self.dist/u.path).is_file(),v)
                    if u.fragment:
                        target=pages[u.path or filename]
                        self.assertIn(u.fragment,{attrs['id'] for tag,attrs in target.tags if 'id' in attrs},v)
    def test_catalogue(self):
        products=[a for t,a in self.page.tags if 'product-card' in a.get('class','').split()]
        self.assertEqual(len(products),len(self.data['products']))
        self.assertEqual({a['data-category'] for a in products},{'fresh','range'})
    def test_form_has_labels_and_safe_submission(self):
        ids={a['id'] for t,a in self.page.tags if t in {'input','select','textarea'} and a.get('type')!='hidden'}
        labels={a['for'] for t,a in self.page.tags if t=='label'}
        self.assertEqual(ids,labels)
        self.assertTrue(any(t=='fieldset' and 'disabled' in a for t,a in self.page.tags))
        form = next(a for t,a in self.page.tags if t=='form')
        self.assertEqual(form['name'],'rostan-contact')
        self.assertEqual(form['data-netlify'],'true')
        self.assertEqual(form['netlify-honeypot'],'bot-field')
        self.assertEqual(form['data-form-enabled'],'false')
        self.assertEqual(form['method'],'post')
        self.assertNotIn('action',form)
        self.assertNotIn('formspree_endpoint',self.data)
        inputs={a.get('name'):a for t,a in self.page.tags if t in {'input','select','textarea'}}
        self.assertEqual(set(inputs),{'form-name','bot-field','name','reply','topic','message'})
        self.assertEqual(inputs['form-name']['value'],form['name'])
        self.assertEqual(sum(t=='button' and a.get('type')=='submit' for t,a in self.page.tags),1)
        js=(self.dist/'assets/app.js').read_text()
        self.assertIn('if (!configured)',js)
        self.assertIn("fetch('/',",js)
        self.assertIn('application/x-www-form-urlencoded',js)
        self.assertIn('new URLSearchParams(new FormData(form))',js)
        self.assertNotIn('formspree',js.lower())
        self.assertNotIn('mailto:',js)
    def test_netlify_production_and_preview_modes(self):
        try:
            for context,enabled in [('production',True),('deploy-preview',False),('branch-deploy',False)]:
                with self.subTest(context=context):
                    subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True,
                                   env={**os.environ,'NETLIFY':'true','CONTEXT':context})
                    page=Page(); page.feed((self.dist/'index.html').read_text())
                    form=next(a for t,a in page.tags if t=='form')
                    fieldset=next(a for t,a in page.tags if t=='fieldset')
                    self.assertEqual(form['data-form-enabled'],str(enabled).lower())
                    self.assertEqual('disabled' not in fieldset,enabled)
                    self.assertEqual(form['data-netlify'],'true')
        finally:
            subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True,
                           env={**os.environ,'NETLIFY':'false','CONTEXT':'dev'})
    def test_contact_copy_is_clean(self):
        self.assertNotIn('formspree', self.html.lower())
        self.assertIn('اطلاعات شما برای بررسی و پاسخ به پیام‌تان استفاده می‌شود.', self.html)
        js = (self.dist/'assets/app.js').read_text(encoding='utf-8')
        self.assertNotIn('ارسال پیام در نسخه آزمایشی هنوز فعال نشده است.', js)
        self.assertNotIn('formspree', js.lower())
        self.assertIn('if (!configured)', js)
    def test_requested_copy_and_contact_cleanup(self):
        for phrase in ('مطابق توضیحات تولیدکننده','طبق روش اعلام‌شده تولیدکننده','گونه‌های معرفی‌شده در کاتالوگ','لطفاً اطلاعات حساس یا پزشکی','باز کردن پیش‌نویس ایمیل','کپی متن پیام','mailto:','tel:','contact-links'):
            self.assertNotIn(phrase,self.html)
        self.assertNotRegex(self.html,r'class="eyebrow">[۰-۹]+ /')
        self.assertNotRegex(self.html,r'class="life-number">[0-9]+ /')
        self.assertIn('پیام خود را برای ما بفرستید. در اسرع وقت با شما تماس خواهیم گرفت.',self.html)
        self.assertLess(self.html.index('id="contact-title"'),self.html.index('id="contact-form"'))
    def test_public_artifacts(self):
        self.assertNotRegex(self.html,r'@@[A-Z_]+@@')
        self.assertEqual({p.name for p in self.dist.iterdir()},{'index.html','microgreens.html','kitchen.html','assets','.nojekyll'})
        self.assertTrue(all(p.suffix in {'.html','.css','.js','.webp','.svg',''} for p in self.dist.rglob('*') if p.is_file()))
        self.assertTrue((self.dist/'assets/images/microgreens-banner.webp').is_file())
    def test_expanded_catalogue_and_copy(self):
        self.assertEqual(len(self.data['products']),7)
        self.assertEqual(sum(len(x.get('variants',[])) for x in self.data['products']),28)
        for item in self.data['products']:
            for variant in item.get('variants',[]): self.assertIn(variant,self.html)
        self.assertNotIn('معرفی در کاتالوگ',self.html)
        self.assertNotIn('کشت عمودی · تصویر کاتالوگ',self.html)
        self.assertIn('Vertical Farming',self.html)
        self.assertLess(self.html.index('«از قدرت جوانه‌ها تا سلامت پایدار»'),self.html.index('داستان رُستن از یک تجربه'))
        self.assertNotIn('class="life-icon"',self.html)
        js=(self.dist/'assets/app.js').read_text(encoding='utf-8')
        self.assertNotIn('سلام، لطفاً درباره',js)
        self.assertNotIn('form.elements.message.value =',js)
        self.assertIn('if (form) {',js)
    def test_microgreens_page(self):
        html=(self.dist/'microgreens.html').read_text(encoding='utf-8'); page=Page(); page.feed(html)
        self.assertEqual(sum(t=='article' and a.get('id','').startswith('fresh-') for t,a in page.tags),8)
        self.assertEqual(sum(t=='article' and a.get('id','').startswith('powder-') for t,a in page.tags),5)
        for row in self.data['microgreens']+self.data['powders']: self.assertIn(row[1],html)
        self.assertFalse(any(t=='form' for t,a in page.tags))
        self.assertIn('href="microgreens.html">اطلاعات بیشتر',self.html)
        self.assertNotIn('href="microgreens.html#fresh-varieties"',self.html)
        self.assertIn('href="microgreens.html#powders"',self.html)
        self.assertNotRegex(html,r'@@[A-Z_]+@@')
        self.assertIn('class="hero shell micro-hero micro-hero-refined"', html)
        self.assertIn('assets/images/microgreens-banner.webp', html)
        self.assertNotIn('کوچک در اندازه', html)
        self.assertIn('فراتر از یک عنصر تزئینی؛ دنیایی از طعم، رنگ، بافت و ترکیبات گیاهی برای انتخاب‌های آگاهانه در زندگی روزمره.', html)
    def test_requested_guide_refinements(self):
        micro=(self.dist/'microgreens.html').read_text(encoding='utf-8')
        combined=self.html+micro
        for phrase in ('نان‌های پروتئینی رُستن','product-protein-bread','Green Sprinkle','Sport Mix','انواع تازه','مقدار مصرف، ترکیبات، شرایط نگهداری و آلرژن‌ها را طبق برچسب هر محصول رعایت کنید. ارزش غذایی دقیق پودرها نیازمند آزمون محصول نهایی است.','از آفتابگردان و نخودفرنگی تا بروکلی، ریحان و سویا؛ شناخت ویژگی‌های هر گونه به انتخاب آگاهانه کمک می‌کند.','شرایط نگهداری و تاریخ مصرف را بر اساس برچسب هر محصول رعایت کنید.'):
            self.assertNotIn(phrase,combined)
        self.assertIn('href="#fresh-varieties">مایکروگرین های ما</a>',micro)
        daily=micro.split('id="daily"',1)[1]
        self.assertEqual(daily.count('class="daily-icon"'),3)
        self.assertEqual(daily.count('<svg '),3)
        self.assertIn('حاوی سویا (آلرژن)',micro)
        self.assertIn('نه آزمون آزمایشگاهی محصولات رُستن',micro)
    def test_original_variety_photos(self):
        micro=(self.dist/'microgreens.html').read_text(encoding='utf-8')
        page=Page(); page.feed(micro)
        images=[a for t,a in page.tags if t=='img' and a.get('src','').startswith('assets/images/varieties/')]
        expected={f'assets/images/varieties/{row[0]}.webp' for row in self.data['microgreens']}
        self.assertEqual(len(images),8)
        self.assertEqual({a['src'] for a in images},expected)
        for a in images:
            self.assertEqual((a['width'],a['height']),('720','720'))
            self.assertEqual(a['loading'],'lazy')
            self.assertTrue(a['alt'])
            data=(self.dist/a['src']).read_bytes()
            self.assertEqual(data[:4],b'RIFF')
            self.assertEqual(data[8:12],b'WEBP')
        for ident,*_ in self.data['microgreens']:
            card=micro.split(f'id="fresh-{ident}"',1)[1].split('</article>',1)[0]
            self.assertIn(f'assets/images/varieties/{ident}.webp',card)
        self.assertEqual(micro.count('class="variety-photo"'),8)
    def test_microgreens_banner_photo_and_edges(self):
        page=Page(); page.feed((self.dist/'microgreens.html').read_text(encoding='utf-8'))
        image=next(a for t,a in page.tags if t=='img' and a.get('src')=='assets/images/microgreens-banner.webp')
        self.assertEqual((image['width'],image['height']),('1090','1233'))
        self.assertEqual(image['fetchpriority'],'high')
        self.assertTrue(image['alt'])
        self.assertNotIn('assets/images/microgreens-banner.webp',self.html)
        self.assertIn('assets/images/hero.webp',self.html)
        css=(self.dist/'assets/style.css').read_text(encoding='utf-8')
        self.assertRegex(css,r'\.micro-hero-visual\{[^}]*border-radius:0 0 110px 0')
        self.assertRegex(css,r'\.micro-hero-visual\{[^}]*border-radius:0 0 80px 0')
        self.assertRegex(css,r'\.micro-hero-refined\{[^}]*background:var\(--forest\)')
        self.assertRegex(css,r'\.micro-hero-copy \.eyebrow\{[^}]*color:var\(--lime\)')
        self.assertRegex(css,r'\.hero-visual\{[^}]*border-radius:24px 24px 125px 24px')
        self.assertIn('.micro-hero-visual>img{object-position:center 70%}',css)
    def test_no_external_runtime_dependencies(self):
        for file in self.dist.glob('*.html'):
            page=Page(); page.feed(file.read_text(encoding='utf-8'))
            for t,a in page.tags:
                if t in {'script','img','link'}: self.assertFalse(a.get('src',a.get('href','')).startswith(('http:','https:','//')))
        self.assertNotRegex((self.dist/'assets/style.css').read_text(),r'@import|https?://')
if __name__=='__main__': unittest.main()
