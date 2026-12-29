"""Validate the editorial CSV without requiring private archive files."""
import csv,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REQUIRED={'id','titulo','catalogo_atual','autor','fonte_autoria','grupo_autoria','integralidade_interna','pdf_interno_disponivel','pdf_referencia_sha256','pdf_referencia_folhas','epub_local_status','epub_sha256','original_editorial_editavel_status','revisao_humana_status'}
def validate(rows,columns):
 errors=[];seen=set()
 if not REQUIRED<=set(columns):errors.append('Required columns missing')
 for r in rows:
  bid=r.get('id','')
  if not re.fullmatch(r'L\d{3}',bid) or bid in seen:errors.append(f'{bid}: invalid/duplicate ID')
  seen.add(bid)
  for k in ['titulo','autor','fonte_autoria','integralidade_interna','original_editorial_editavel_status','revisao_humana_status']:
   if not r.get(k):errors.append(f'{bid}: missing {k}')
  if r.get('catalogo_atual') not in ('Sim','Não'):errors.append(f'{bid}: catalog scope')
  if r.get('pdf_interno_disponivel')=='Sim':
   if not re.fullmatch('[0-9a-f]{64}',r.get('pdf_referencia_sha256','')):errors.append(f'{bid}: PDF hash')
   if not r.get('pdf_referencia_folhas','').isdigit() or int(r['pdf_referencia_folhas'])<1:errors.append(f'{bid}: PDF sheets')
  elif r.get('pdf_interno_disponivel')!='Não':errors.append(f'{bid}: PDF availability')
  if r.get('epub_local_status')=='Presente':
   hashes=r.get('epub_sha256','').split('; ')
   if not all(re.fullmatch('[0-9a-f]{64}',h) for h in hashes):errors.append(f'{bid}: EPUB hash')
  elif r.get('epub_local_status') not in ('Não localizado','Somente piloto'):errors.append(f'{bid}: EPUB availability')
  for k,v in r.items():
   if not isinstance(v,str):errors.append(f'{bid}: malformed CSV cell');continue
   if v.lstrip().startswith(('=','+','-','@')):errors.append(f'{bid}/{k}: formula prefix')
   if re.search(r'/(?:root|home)/|\.openclaw/|telegram:|media/inbound/|memory/',v):errors.append(f'{bid}/{k}: private data/path')
 return errors
if __name__=='__main__':
 with (ROOT/'docs/ACERVO-EPUB.csv').open(encoding='utf-8-sig') as f:
  reader=csv.DictReader(f);rows=list(reader);errors=validate(rows,reader.fieldnames)
 print(json.dumps({'rows':len(rows),'columns':len(reader.fieldnames),'catalog':sum(r['catalogo_atual']=='Sim' for r in rows),'external':sum(r['catalogo_atual']=='Não' for r in rows),'errors':errors},ensure_ascii=False,indent=2))
 sys.exit(bool(errors))
