"""Verify the final literature and figure archive using the standard library."""
from pathlib import Path
import csv,json,hashlib,subprocess,sys,zipfile,re
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((R/'search/snapshot_manifest.json').read_text(encoding='utf-8'))
assert m['displayed_flow']==[13561,805,167]
assert m['query_execution_date']=='2026-11-16' and m['publication_year_bounds'] is None
assert sha(R/m['raw_file'])==m['raw_csv_sha256']
assert sha(R/m['query_file'])==m['query_sha256']
with (R/m['raw_file']).open(encoding='utf-8-sig',newline='') as f:expected=list(csv.reader(f))
assert len(expected)-1==13561
NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
with zipfile.ZipFile(R/'workbooks/01_retrieval_13561.xlsx') as z:
 strings=[]
 if 'xl/sharedStrings.xml' in z.namelist():
  for node in ET.fromstring(z.read('xl/sharedStrings.xml')).findall(NS+'si'):strings.append(''.join(t.text or '' for t in node.iter(NS+'t')))
 count=0
 with z.open('xl/worksheets/sheet1.xml') as f:
  for _,row in ET.iterparse(f,events=['end']):
   if row.tag!=NS+'row':continue
   values=[]
   for cell in row.findall(NS+'c'):
    ix=0
    for c in re.match('[A-Z]+',cell.attrib['r'])[0]:ix=26*ix+ord(c)-64
    while len(values)<ix:values.append('')
    assert cell.attrib.get('t')!='e' and cell.find(NS+'f') is None
    if cell.attrib.get('t')=='inlineStr':value=''.join(t.text or '' for t in cell.iter(NS+'t'))
    else:
     n=cell.find(NS+'v');value='' if n is None else n.text or ''
     if cell.attrib.get('t')=='s':value=strings[int(value)]
    values[ix-1]=value
   values+=['']*(len(expected[count])-len(values));assert values==expected[count]
   count+=1;row.clear()
 assert count==len(expected)
for script in ['verify_narrative.py','verify_figures.py','verify_evidence.py','verify_validation.py']:
 subprocess.run([sys.executable,str(R/'scripts'/script)],check=True)
for line in (R/'audit/SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
 h,name=line.split('  ',1);assert sha(R/name)==h,name
assert all(p.relative_to(R).parts[0]=='figures' for p in R.rglob('*.pdf'))
print('Final archive verification passed.')
