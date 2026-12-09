import json
from pathlib import Path
import subprocess
import sys
import unittest
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
class Tags(HTMLParser):
    def __init__(self): super().__init__(); self.tags=[]
    def handle_starttag(self,tag,attrs): self.tags.append((tag,dict(attrs)))

class KitchenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True)
        cls.html=(ROOT/'dist/kitchen.html').read_text(); cls.page=Tags(); cls.page.feed(cls.html)
        cls.recipes=json.loads((ROOT/'content/kitchen.json').read_text())['recipes']
        cls.site=json.loads((ROOT/'content/site.json').read_text())
    def test_collection_and_varieties(self):
        cards=[a for t,a in self.page.tags if t=='article' and a.get('class')=='k-recipe']
        self.assertEqual(len(cards),21)
        self.assertEqual({a['id'] for a in cards},{'recipe-'+r['id'] for r in self.recipes})
        self.assertEqual({v for r in self.recipes for v in r['varieties']},{r[0] for r in self.site['microgreens'] if r[0]!='soy'})
        self.assertEqual(len([a for t,a in self.page.tags if t=='article' and a.get('class')=='k-pairing']),8)
    def test_recipe_details_and_quantities(self):
        self.assertEqual(sum(t=='details' for t,a in self.page.tags),21)
        qty=[a for t,a in self.page.tags if 'data-quantity' in a]
        self.assertEqual(len(qty),sum(len(r['ingredients']) for r in self.recipes))
        self.assertTrue(all(float(a['data-quantity'])>0 for a in qty))
        self.assertEqual(sum(t=='select' and a.get('class')=='k-serving' for t,a in self.page.tags),21)
    def test_nav_and_sections(self):
        for name in ['index','microgreens']:
            text=(ROOT/f'dist/{name}.html').read_text(); self.assertIn('href="kitchen.html">آشپزخانه رُستن</a>',text)
        for ident in ('ways','recipes','plating','pairings','care'):
            self.assertIn(f'id="{ident}"',self.html)
        self.assertNotIn('@@',self.html)
    def test_local_photos_and_safety(self):
        self.assertEqual(len(list((ROOT/'dist/assets/images/kitchen').glob('*.webp'))),12)
        for r in self.recipes:
            if 'soy' in r['varieties']:
                self.assertIn('کاملاً بپزید',r['method']); self.assertIn('آلرژن سویا',r['method'])
        self.assertIn('تصویر ماده اولیه',self.html)
        self.assertIn('تصاویر غذا برای الهام',self.html)

    def test_requested_refinements(self):
        ids={r['id'] for r in self.recipes}
        self.assertFalse(ids & {'ash','stir-fry','kuku','caprese'})
        tuna=next(r for r in self.recipes if r['id']=='tuna-wrap')
        self.assertEqual(tuna['varieties'],['basil'])
        self.assertEqual(tuna['category'],'snack')
        self.assertIn('تن ماهی',tuna['name'])
        self.assertIn('سلامتی، رنگ، بافت و طعم',self.html)
        self.assertNotIn('آلرژن و ایمنی',self.html)
        self.assertNotIn('دستورها برای الهام از آشپزی خانگی هستند.',self.html)
        self.assertNotIn('value="soy"',self.html)
        refs=[a for t,a in self.page.tags if t=='a' and a.get('class')=='k-variety-ref']
        self.assertEqual(len(refs),sum(len(r['varieties']) for r in self.recipes))
        for name in ['index','microgreens','kitchen']:
            self.assertNotRegex((ROOT/f'dist/{name}.html').read_text(),r'\d{2}\s*/\s*[A-Z]')
        css=(ROOT/'assets/kitchen.css').read_text()
        self.assertIn('.k-plating{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))',css)
        self.assertNotIn('.k-plating figure:first-child',css)
        self.assertIn('حاوی سویا (آلرژن)',(ROOT/'dist/microgreens.html').read_text())
