"""Regression checks for the public reading editions; no private archive dependency."""
import hashlib,json,unittest,zipfile,posixpath
from pathlib import Path
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class ReadingEditionTests(unittest.TestCase):
 def test_manifest_files_and_covers(self):
  rows=json.loads((ROOT/'docs/EDICOES-LEITURA.json').read_text())
  self.assertEqual(len(rows),81)
  for row in rows:
   with self.subTest(book=row['id'],kind=row['kind']):
    p=ROOT/row['path'];self.assertTrue(p.is_file());self.assertEqual(hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),row['sha256'])
    if row['kind']!='epub':continue
    with zipfile.ZipFile(p) as z:
     self.assertEqual(z.read('mimetype'),b'application/epub+zip')
     container=ET.fromstring(z.read('META-INF/container.xml'));op=container.find('.//{*}rootfile').get('full-path');root=ET.fromstring(z.read(op));man=list(root.find('{*}manifest'));ids={x.get('id'):x for x in man}
     first=ids[root.find('{*}spine')[0].get('idref')].get('href')
     covers=[x for x in man if 'cover-image' in x.get('properties','').split()]
     if row['cover_configured']:
      self.assertEqual(len(covers),1);self.assertIn(posixpath.join(posixpath.dirname(op),covers[0].get('href')),z.namelist())
      meta=[x for x in root.find('{*}metadata') if x.get('name')=='cover'];self.assertEqual(len(meta),1);self.assertEqual(meta[0].get('content'),covers[0].get('id'))
      guide=[x for x in root.findall('.//{*}reference') if x.get('type')=='cover'];self.assertEqual(len(guide),1);self.assertEqual(urlsplit(guide[0].get('href')).path,first)
     else:self.assertEqual(row['id'],'L052')
     for item in man:
      href=item.get('href');target=posixpath.normpath(posixpath.join(posixpath.dirname(op),unquote(href)));self.assertIn(target,z.namelist())
      if item.get('media-type')=='application/xhtml+xml':
       text=' '.join(ET.fromstring(z.read(target)).itertext())
       for notice in ('Prova de conversão para revisão','Nota sobre esta prova digital','Prova de recuperação textual e conversão'):self.assertNotIn(notice,text)
if __name__=='__main__':unittest.main()
