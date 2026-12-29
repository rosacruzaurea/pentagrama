import csv,unittest,copy
from check_acervo import ROOT,validate
class LedgerTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  with (ROOT/'docs/ACERVO-EPUB.csv').open(encoding='utf-8-sig') as f:
   reader=csv.DictReader(f);cls.rows=list(reader);cls.columns=reader.fieldnames
 def test_real_csv(self):self.assertEqual(validate(self.rows,self.columns),[])
 def test_duplicate_rejected(self):self.assertTrue(validate(self.rows+[self.rows[0]],self.columns))
 def test_formula_rejected(self):
  r=copy.deepcopy(self.rows);r[0]['titulo']='=1+1';self.assertTrue(validate(r,self.columns))
 def test_pdf_reference_requires_hash(self):
  r=copy.deepcopy(self.rows);r[0]['pdf_referencia_sha256']='';self.assertTrue(validate(r,self.columns))
 def test_unknown_author_is_explicit(self):
  r=copy.deepcopy(self.rows);r[0]['autor']='';self.assertTrue(validate(r,self.columns))
 def test_private_path_rejected(self):
  r=copy.deepcopy(self.rows);r[0]['pendencia_editorial_manual']='memory/private/example';self.assertTrue(validate(r,self.columns))
 def test_epub_presence_requires_hash(self):
  r=copy.deepcopy(self.rows);r[0]['epub_local_status']='Presente';r[0]['epub_sha256']='';self.assertTrue(validate(r,self.columns))
if __name__=='__main__':unittest.main()
