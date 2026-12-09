from pathlib import Path
import csv,json,hashlib,collections
R=Path(__file__).resolve().parents[1]
def read(name):
 with (R/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
membership=read('narrative/selection805_to167.csv');selected=read('narrative/selected167.csv')
assert len(membership)==len({r['id'] for r in membership})==805
assert len(selected)==len({r['id'] for r in selected})==167
assert {r['id'] for r in membership if r['selected']=='True'}=={r['id'] for r in selected}
assert collections.Counter(r['category'] for r in selected)==dict(G=22,S=39,O=43,K=8,F=12,L=43)
for r in selected:assert r['contribution_en'] and r['primary_section'] and r['cited_sections'] and r['evidence_pages'] and len(r['sha256'])==64
frozen=json.loads((R/'audit/frozen_membership.json').read_text(encoding='utf-8'))
assert hashlib.sha256((R/'narrative/selected167.csv').read_bytes()).hexdigest()==frozen['selected167_csv_sha256']
print('Verified the fixed 805 corpus, 167 study features and manuscript-section mapping.')
