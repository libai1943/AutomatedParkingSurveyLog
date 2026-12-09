"""Verify final literature sets, figure records and the Excel reading copy."""
from pathlib import Path
import csv,json,hashlib,collections,re,zipfile
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[1]
def read(name):
 with (R/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ids(s):return {x.strip() for x in s.split(';') if x.strip()}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
frozen=json.loads((R/'audit/frozen_membership.json').read_text(encoding='utf-8'))
assert frozen['public_flow']==[13561,805,167]
raw=read('data/01_scopus_raw_13561.csv');final=read('data/02_final_eligibility_13561.csv')
evidence=read('data/03_corpus_805_evidence.csv');amap={r['Assessment ID']:r for r in evidence}
retained=set(amap)
assert len(raw)==len(final)==13561 and len(evidence)==len(retained)==805
linked=set()
for n,(a,b) in enumerate(zip(raw,final),1):
 assert b['Record ID']==f'R{n:05d}'
 assert all(a[k]==b[k] for k in ['Title','Year','DOI'])
 members=ids(b['Retained corpus IDs']);assert members<=retained
 if b['Final eligibility outcome']=='Retained corpus link':
  assert members and not b['Exclusion or identity reason'];linked|=members
 else:assert not members and b['Exclusion or identity reason'].strip()
 if b['Source evidence IDs']:
  assert b['Source material identities'] and b['Source material fingerprints'] and b['Evidence locators'] and b['Source material types']
  assert len(re.findall(r'\b[0-9a-f]{64}\b',b['Source material fingerprints']))==len(ids(b['Source evidence IDs']))
assert linked==retained
assert hashlib.sha256('\n'.join(sorted(retained)).encode()).hexdigest()==frozen['retained_id_sha256']
for r in evidence:
 assert r['Evidence basis'] and r['Recorded text-reading pages']
 assert re.fullmatch('[0-9a-f]{64}',r['Source PDF SHA256'])
 assert ids(r['Actual matched record IDs'])<={x['Record ID'] for x in final}

selected=read('narrative/selected167.csv');sm={r['id']:r for r in selected}
membership=read('narrative/selection805_to167.csv');cm={r['id']:r for r in membership}
assert len(selected)==len(sm)==167 and set(sm)<retained and set(cm)==retained
assert sha(R/'narrative/selected167.csv')==frozen['selected167_csv_sha256']
assert hashlib.sha256('\n'.join(sorted(sm)).encode()).hexdigest()==frozen['selected_id_sha256']
assert {r['id'] for r in membership if r['selected']=='True'}==set(sm)
for aid,s in sm.items():
 assert s['contribution_en'].strip() and s['primary_section'] and s['cited_sections'] and s['evidence_pages']
 assert cm[aid]['primary_section']==s['primary_section']
 assert re.fullmatch('[0-9a-f]{64}',s['sha256'])
for r in membership:
 assert set(r)=={'id','title','year','doi','category','selected','primary_section','official_url'}
 if r['id'] not in sm:assert not r['primary_section']

markers=read('figures/figure1/data/marker_rationales.csv')
shown=json.loads((R/'figures/figure1/output/milestones.json').read_text(encoding='utf-8'))
cit={r['Assessment ID']:r for r in read('figures/figure1/data/citation_snapshot.csv')}
assert {r['id'] for r in markers}=={r['id'] for r in shown} and set(cit)==retained
for row in markers:
 assert row['rationale_en'] and row['topic_sizes'] and row['recorded_technical_evidence']
 assert row['citation_count']==cit[row['id']]['Archived citation count']
byline=read('figures/figure2/data/publication_authorship.csv');assert {r['Assessment ID'] for r in byline}==retained
credits=collections.defaultdict(set)
for p in byline:
 for author in ids(p['Author IDs']):credits[author].add(p['Assessment ID'])
ranking=read('figures/figure2/data/author_publication_ranking.csv')
assert {r['Author ID'] for r in ranking}==set(credits)
order=[(-int(r['Publication count']),r['Display name'].casefold(),r['Author ID']) for r in ranking]
assert order==sorted(order)
for i,r in enumerate(ranking,1):
 assert int(r['Rank'])==i and int(r['Publication count'])==len(credits[r['Author ID']])
 assert ids(r['Assessment IDs'])==credits[r['Author ID']]
 assert r['Named in figure']==str(len(credits[r['Author ID']])>=3)
 assert ',' not in r['Display name']
dist={int(r['Publications per author']):int(r['Authors']) for r in read('figures/figure2/data/author_frequency_distribution.csv')}
assert dist==dict(collections.Counter(len(v) for v in credits.values()))

NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def worksheet_rows(z,path,strings):
 with z.open(path) as f:
  for _,row in ET.iterparse(f,events=['end']):
   if row.tag!=NS+'row':continue
   values=[]
   for cell in row.findall(NS+'c'):
    col=0
    for c in re.match('[A-Z]+',cell.attrib['r'])[0]:col=26*col+ord(c)-64
    while len(values)<col:values.append('')
    assert cell.attrib.get('t')!='e' and cell.find(NS+'f') is None
    if cell.attrib.get('t')=='inlineStr':value=''.join(t.text or '' for t in cell.iter(NS+'t'))
    else:
     node=cell.find(NS+'v');value='' if node is None else node.text or ''
     if cell.attrib.get('t')=='s':value=strings[int(value)]
     if cell.attrib.get('t')=='b':value='True' if value=='1' else 'False'
    values[col-1]=value
   yield values;row.clear()
with zipfile.ZipFile(R/'workbooks/review_evidence.xlsx') as z:
 assert z.testzip() is None
 strings=[]
 if 'xl/sharedStrings.xml' in z.namelist():
  for node in ET.fromstring(z.read('xl/sharedStrings.xml')).findall(NS+'si'):strings.append(''.join(t.text or '' for t in node.iter(NS+'t')))
 for n,rows in enumerate([final,selected,membership,markers,ranking],1):
  actual=iter(worksheet_rows(z,f'xl/worksheets/sheet{n}.xml',strings));headers=next(actual)
  assert all(h in rows[0] for h in headers)
  if n==2:assert 'contribution_en' in headers
  count=0
  for count,values in enumerate(actual,1):
   assert count<=len(rows);values+=['']*(len(headers)-len(values))
   assert values==[rows[count-1][h] for h in headers],(n,count)
  assert count==len(rows),(n,count,len(rows))
print('Verified final 13,561 → 805 → 167 records, study features, figure data and CSV/Excel equality.')
