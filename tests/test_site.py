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
        ids=[a['id'] for t,a in self.page.tags if 'id' in a]; self.assertEqual(len(ids),len(set(ids)))
        for t,a in self.page.tags:
            if t=='img': self.assertIn('alt',a)
            for k in ('href','src'):
                if k not in a: continue
                v=a[k]; u=urlsplit(v)
                if u.scheme: self.assertIn(u.scheme,('mailto','tel')); continue
                if u.fragment: self.assertIn(u.fragment,ids)
                if u.path: self.assertTrue((self.dist/u.path).is_file(),v); self.assertFalse(u.path.startswith('/'))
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
        self.assertEqual({p.name for p in self.dist.iterdir()},{'index.html','assets','.nojekyll'})
        self.assertTrue(all(p.suffix in {'.html','.css','.js','.webp','.svg',''} for p in self.dist.rglob('*') if p.is_file()))
    def test_no_external_runtime_dependencies(self):
        for t,a in self.page.tags:
            if t in {'script','img','link'}: self.assertFalse(a.get('src',a.get('href','')).startswith(('http:','https:','//')))
        self.assertNotRegex((self.dist/'assets/style.css').read_text(),r'@import|https?://')
if __name__=='__main__': unittest.main()
