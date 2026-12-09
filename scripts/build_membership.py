"""Rebuild the final corpus-to-manuscript membership flags."""
from pathlib import Path
import csv,json
R=Path(__file__).resolve().parents[1]
corpus=json.loads((R/'figures/figure1/data/corpus.json').read_text(encoding='utf-8'))
with (R/'narrative/selected167.csv').open(encoding='utf-8-sig',newline='') as f:selected={r['id']:r for r in csv.DictReader(f)}
assert len(corpus)==805 and len(selected)==167
rows=[{'id':r['id'],'title':r['title'],'year':r['year'],'doi':r.get('doi',''),'category':r['category'],'selected':r['id'] in selected,'primary_section':selected.get(r['id'],{}).get('primary_section',''),'official_url':r['official_url']} for r in corpus]
with (R/'narrative/selection805_to167.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
print('Final 805-corpus and 167-study membership table rebuilt.')
