import unittest,tempfile,json,zipfile
from pathlib import Path
from brandkit.cli import load_config,build,pack
ROOT=Path(__file__).resolve().parents[1]
class KitTests(unittest.TestCase):
 def config(self):return load_config(ROOT/'examples/starter/brand.json')
 def test_build_and_pack_complete_scaffold(self):
  with tempfile.TemporaryDirectory() as td:
   kit=build(self.config(),Path(td)/'kit');z=pack(kit,Path(td)/'kit.zip')
   self.assertTrue((kit/'06_Certificates/Appreciation.html').exists());self.assertTrue((kit/'05_Documents/Employment_Offer.html').exists())
   with zipfile.ZipFile(z) as a:self.assertIsNone(a.testzip());self.assertTrue(all(not p.startswith('/') and '..' not in Path(p).parts for p in a.namelist()))
 def test_manifest_includes_documents_and_site_files(self):
  with tempfile.TemporaryDirectory() as td:
   kit=build(self.config(),Path(td)/'kit');index=(kit/'asset-index.csv').read_text()
   self.assertIn('05_Documents/Invoice.html',index);self.assertIn('04_Website/site.webmanifest',index);self.assertIn('README.md',index)
 def test_reject_bad_config_and_escape_markup(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'brand.json';c=self.config();c['slug']='../escape';p.write_text(json.dumps(c))
   with self.assertRaises(ValueError):load_config(p)
   c['slug']='demo';c['colors']['primary']='red';p.write_text(json.dumps(c))
   with self.assertRaises(ValueError):load_config(p)
 def test_active_svg_is_rejected(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td);(p/'logo.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>');c=self.config();c['logo']='logo.svg';(p/'brand.json').write_text(json.dumps(c))
   with self.assertRaises(ValueError):load_config(p/'brand.json')
 def test_existing_output_and_archive_are_preserved(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td);kit=build(self.config(),p/'kit');z=pack(kit,p/'kit.zip');original=z.read_bytes()
   with self.assertRaises(ValueError):build(self.config(),kit)
   with self.assertRaises(ValueError):pack(kit,z)
   self.assertEqual(original,z.read_bytes())
 def test_logo_and_name_are_not_executable_markup(self):
  with tempfile.TemporaryDirectory() as td:
   c=self.config();c['name']='<script>demo</script>';kit=build(c,Path(td)/'kit');s=(kit/'01_Logos/horizontal-ink.svg').read_text();self.assertNotIn('<script>',s);self.assertIn('&lt;script&gt;',s)
 def test_output_zip_cannot_archive_itself_or_symlink(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td);kit=build(self.config(),p/'kit')
   with self.assertRaises(ValueError):pack(kit,kit/'self.zip')
   (kit/'link').symlink_to(p/'missing')
   with self.assertRaises(ValueError):pack(kit,p/'x.zip')
if __name__=='__main__':unittest.main()
