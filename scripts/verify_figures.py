"""Verify the published figure membership and statistics; no external services."""
from pathlib import Path
import csv,json,collections,itertools,hashlib
B=Path(__file__).resolve().parents[1];F=B/'figures'
def readcsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
corp=json.loads((F/'figure1/data/corpus.json').read_text(encoding='utf-8'))
ids={r['id'] for r in corp};assert len(corp)==len(ids)==805
assert collections.Counter(r['category'] for r in corp)==dict(G=179,S=160,O=186,K=76,F=41,L=163)
assert {r['Assessment ID'] for r in readcsv(B/'data/03_corpus_805_evidence.csv')}==ids
counts=collections.Counter((r['year'],r['category']) for r in corp)
for r in readcsv(F/'figure1/output/annual_counts.csv'):
 if r['Year']=='Total':assert int(r['Total'])==805;continue
 assert all(int(r[c])==counts[r['Year'],c] for c in ['G','S','O','K','F','L'])
 assert sum(int(r[c]) for c in ['G','S','O','K','F','L'])==int(r['Total'])
markers=json.loads((F/'figure1/output/milestones.json').read_text(encoding='utf-8'))
assert len(markers)==24 and {m['id'] for m in markers}<=ids
topics=readcsv(F/'figure1/data/topic_support.csv');assert {r['ID'] for r in topics}==ids
tc=collections.Counter(t.strip() for r in topics for t in r['Supporting topics'].split(';') if t.strip())
for r in readcsv(F/'figure1/data/topic_counts.csv'):assert tc[r['Topic']]==int(r['Publications'])
j=json.loads((F/'figure2/data/authorship805.json').read_text(encoding='utf-8'))
assert {r['assessment_id'] for r in j['papers']}==ids
authors=j['authors'];assert len(authors)==2342
credits=collections.defaultdict(set);edges=collections.defaultdict(set)
for r in j['papers']:
 aa=r['author_ids'];assert len(aa)==len(set(aa))
 for a in aa:credits[a].add(r['assessment_id'])
 for a,b in itertools.combinations(sorted(aa),2):edges[a,b].add(r['assessment_id'])
for a,r in authors.items():assert set(r['publications'])==credits[a] and r['publication_count']==len(credits[a]) and ',' not in r['name']
assert len(edges)==5676 and len(j['edges'])==5676
for e in j['edges']:assert edges[tuple(sorted([e['source'],e['target']]))]==set(e['publications']) and e['weight']==len(e['publications'])
parent={a:a for a in authors}
def find(a):
 while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
 return a
for a,b in edges:parent[find(a)]=find(b)
comps=collections.defaultdict(set)
for a in authors:comps[find(a)].add(a)
assert len(comps)==474
shown=[g for g in comps.values() if any(len(credits[a])>=3 for a in g)];shownids=set.union(*shown)
assert len(shown)==59 and len(shownids)==703
assert sum(a in shownids and b in shownids for a,b in edges)==2136
assert sum(len(credits[a])>=3 for a in shownids)==152
genre=readcsv(F/'genre_audit.csv');assert {r['Assessment ID'] for r in genre}==ids
assert sum(r['Genre finding']=='Mixed survey and original method' for r in genre)==1
for line in (F/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
 h,p=line.split('  ',1);assert hashlib.sha256((F/p).read_bytes()).hexdigest()==h,p
print('Verified 805 memberships, six primary families, annual/topic counts, 24 markers, complete author/edge counts, display thresholds, and file hashes.')
