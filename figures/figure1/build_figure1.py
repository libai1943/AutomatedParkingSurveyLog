"""Rebuild Figure 1 from the final 805-paper classification."""
from pathlib import Path
import json,math,collections,csv,shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor,Color,white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
HERE=Path(__file__).resolve().parent
PACKAGED=(HERE/'data/corpus.json').exists()
ROOT=HERE.parents[1]
OUT=HERE/'output' if PACKAGED else ROOT/'outputs/figure1_805_20261124'
OUT.mkdir(parents=True,exist_ok=True)
rs=json.loads((HERE/'data/corpus.json' if PACKAGED else HERE/'corpus_with_topics.json').read_text(encoding='utf-8'))
byid={r['id']:r for r in rs}
families=[('G','III','Geometric / analytical','#356B9A'),('S','IV','Sampling and search','#21867A'),('O','V','Numerical optimization','#D47A36'),('K','VI','Knowledge-based','#8564A5'),('F','VII','Simulation-based','#B19B28'),('L','VIII','Learning-based','#BF4F70')]
colors={g:HexColor(col) for g,sec,name,col in families}
counts=collections.Counter((r['category'],int(r['year'])) for r in rs)
totals=collections.Counter(r['category'] for r in rs)
assert len(rs)==len(byid)==805 and totals==dict(G=179,S=160,O=186,K=76,F=41,L=163)
Y0,Y1=min(int(r['year']) for r in rs),max(int(r['year']) for r in rs)
assert (Y0,Y1)==(1989,2027)
# Labels identify selected contributions. Publication years refer to the indexed
# publication in the approved corpus, including conference/journal version choices.
selected=[
('A0009','Nonholonomic\nsearch',2,205,'early','Graph search over integrated forward/reverse controls; 60 citations in the stored Scopus export.'),
('A0250','Reeds-Shepp\npaths',0,277,'foundation','Reversible bounded-curvature path families; 1,264 citations; Pacific Journal of Mathematics.'),
('A0653','Fuzzy\nbacking',3,240,'early','Early explicit FAM rule-based backing of a rigid cab; IJCNN 1990. Citation count unavailable in the stored export.'),
('A0776','Polynomial\nparking paths',1,330,'early','Fifth-order boundary-conditioned parking curves with curvature constraints; IV 1992, 37 citations.'),
('A0069','RBF motion\ngeneration',3,420,'early','Optimization-trained RBF motion mapping; ACC 1994. Early conference contribution, with a 1996 TCST continuation.'),
('A0267','C-PRM',0,428,'early','Reusable roadmap adapted to vehicle constraints and parking; IROS 2001, 45 citations.'),
('A0132','Numerical time-\noptimal control',1,535,'early','Parking OCP, direct collocation and SQP; ICRA 2001, 62 citations.'),
('A0319','Neural-dynamic\nnavigation',0,590,'small-family representative','Activity-field propagation over kinematically admissible connections; TNN 2003, 147 citations. Explicit small-family exception to the usual topic-size guideline.'),
('A0064','CC Steer',2,610,'foundation','Clothoid-based curvature-continuous steering with bounded curvature derivative; TRO 2004, 403 citations.'),
('A0347','Robust fuzzy\nparking',3,590,'influential','Robust staged fuzzy parking and genetic tuning, including experiments; RAS 2005, 122 citations.'),
('A0216','Hybrid A*\nsearch',0,718,'foundation','Junior paper documents hybrid A* search continuous reachable states and parking; JFR 2008, 1,097 citations. Later detailed IJRR article is dated 2010.'),
('A0137','Closed-loop\nRRT',1,710,'influential','Sampling controller inputs and propagating the vehicle-controller system, including real parking; IROS 2008, 202 citations.'),
('A0001','Apprenticeship\nlearning',3,765,'influential','Learned planning-cost trade-offs from demonstration; IROS 2008, 101 citations.'),
('A0426','B-spline\noptimization',2,745,'influential','Optimized spline derivatives and switch-back configuration for a rigid mining truck; CAD 2010, 141 citations.'),
('A0437','PI-SRL\nsafe RL',0,824,'influential','Safe policy improvement evaluated on car parking; JAIR 2012, 129 citations. The corpus also contains an earlier, sparsely cited 2003 RL paper.'),
('A0161','Unified\nparking OCP',2,885,'influential','Unified state/control/time optimization with body-level constraints in irregular scenes; KBS 2015, 220 citations.'),
('A0007','HC Steer',0,932,'mechanism advance','Continuous curvature during travel with relaxation at reversals; ITSC 2017, 40 citations.'),
('A0334','H-OBCA',1,930,'influential','Hierarchical OBCA parking implementation; CDC 2018, 151 citations. General OBCA journal article is a separate 2021 corpus item with 411 citations.'),
('A0173','LIOM',0,1030,'influential','Iterative corridor construction and kinematic-feasibility recovery; TITS 2022, 213 citations.'),
('A0025','Recurrent neural\nplanning',3,960,'influential','LSTM motion-command generation and vehicle transfer from optimized demonstrations; TASE 2023, 292 citations.'),
('A0125','TargetTree-RRT*',2,1095,'mechanism advance','Obstacle-aware continuous-curvature goal trees; TASE 2024 issue, 78 citations. DOI/online year is 2022.'),
('A0529','ParkingE2E',1,1100,'emerging','Transformer-based visual imitation and autoregressive parking waypoints, with real-vehicle experiments; IROS 2024, 23 citations.'),
('A0109','HOPE',0,1127,'emerging','RL policy plus action masks and RS goal connections; TITS 2025, 30 citations and real-vehicle experiments.'),
('A0178','Conditional\nTransformer',3,1120,'emerging','Dual-branch intention-conditioned sequence generation with signed speed; OJITS 2026. Recent direction, 3 citations.'),
]
milestones=[]
for ident,label,tier,xc,role,why in selected:
 r=byid[ident]
 milestones.append(dict(id=ident,label=label,year=int(r['year']),family=r['category'],tier=tier,label_x=xc,role=role,selection_basis=why,title=r['title'],authors=r['authors_display'],doi=r['doi'],official_url=r['official_url'],venue=r['publication_venue'],citation_count=r['citation_count'],citation_source_file=Path(r['citation_source_file']).name if r['citation_source_file'] else '',evidence=r['evidence_note'],topics=r['topics']))
(OUT/'milestones.json').write_text(json.dumps(milestones,ensure_ascii=False,indent=2),encoding='utf-8')
with (OUT/'milestone_sources.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['id','label','year','family','title','authors','venue','doi','official_url','role','selection_basis','citation_count','citation_source_file','evidence']
 w=csv.DictWriter(f,fields,extrasaction='ignore');w.writeheader()
 for m in milestones:w.writerow({**m,'label':m['label'].replace('\n',' ')})
with (OUT/'annual_counts.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Year']+[a[0] for a in families]+['Total'])
 for y in range(Y0,Y1+1):w.writerow([y]+[counts[g,y] for g,_,_,_ in families]+[sum(counts[g,y] for g,_,_,_ in families)])
 w.writerow(['Total']+[totals[g] for g,_,_,_ in families]+[len(rs)])
with (OUT/'corpus_805.csv').open('w',encoding='utf-8-sig',newline='') as f:
 fields=['id','year','title','authors_display','category','category_en','doi','official_url','record_id']
 w=csv.DictWriter(f,fields,extrasaction='ignore');w.writeheader();w.writerows(rs)
for name,fn,fallback in [('FigSans','arial.ttf','Helvetica'),('FigBold','arialbd.ttf','Helvetica-Bold'),('FigItalic','ariali.ttf','Helvetica-Oblique')]:
 fp=Path('C:/Windows/Fonts')/fn
 if fp.exists():pdfmetrics.registerFont(TTFont(name,str(fp)))
 else:pdfmetrics.registerFont(pdfmetrics.Font(name,fallback,'WinAnsiEncoding'))
W,H=1200,565;pdf=OUT/'methods-timeline-805.pdf'
c=canvas.Canvas(str(pdf),pagesize=(W,H),pageCompression=1)
c.setTitle('Automated parking: selected developments and 805-publication distribution')
c.setAuthor('')
ink=HexColor('#263642');muted=HexColor('#596772');grid=HexColor('#DCE3E7')
x0,x1=254,1153
def xyear(y):return x0+(y-Y0)*(x1-x0)/(Y1-Y0)
axis=285
def txt(x,y,s,size=16,font='FigSans',color=ink,align='left'):
 c.setFont(font,size);c.setFillColor(color)
 {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)
txt(8,H-19,'SELECTED DEVELOPMENTS',13,'FigBold',muted)
txt(W-6,H-19,'Publication years',13,color=muted,align='right')
for a,b in [(1990,2000),(2010,2020)]:
 c.setFillColor(HexColor('#F7F9FA'));c.rect(xyear(a),38,xyear(b)-xyear(a),245,stroke=0,fill=1)
for y in range(Y0,Y1+1):
 c.setStrokeColor(grid if y%5==0 else HexColor('#EEF1F3'));c.setLineWidth(.8 if y%5==0 else .35)
 c.line(xyear(y),38,xyear(y),axis)
c.setStrokeColor(ink);c.setLineWidth(1.4);c.line(x0-20,axis,W-2,axis)
for y in [1990,1995,2000,2005,2010,2015,2020,2025]:
 x=xyear(y);c.line(x,axis-4,x,axis+4);txt(x,axis-21,str(y),15,color=muted,align='center')
txt(x0,22,str(Y0),12,color=muted,align='center');txt(x1,22,str(Y1),12,color=muted,align='center')
cards=[]
for m in milestones:
 x=xyear(m['year']);lines=m['label'].split('\n');fs=16
 width=max(pdfmetrics.stringWidth(s,'FigBold',fs) for s in lines)+14
 xc=m['label_x'];by=311+m['tier']*58;height=18*len(lines)+7
 cards.append(dict(**m,x=x,xc=xc,by=by,bw=width,bh=height,lines=lines))
for tier in range(4):
 row=sorted([r for r in cards if r['tier']==tier],key=lambda r:r['xc'])
 for a,b in zip(row,row[1:]):
  assert a['xc']+a['bw']/2+5<=b['xc']-b['bw']/2,(a['label'],b['label'],a['bw'],b['bw'])
for m in cards:
 col=colors[m['family']];c.setStrokeColor(Color(col.red,col.green,col.blue,alpha=.42));c.setLineWidth(.8)
 x,xc,by=m['x'],m['xc'],m['by'];c.line(x,axis+7,x,by-5);c.line(x,by-5,xc,by-5);c.line(xc,by-5,xc,by)
for y in sorted({r['year'] for r in milestones}):
 gs=list(dict.fromkeys(r['family'] for r in milestones if r['year']==y));x=xyear(y)
 for j,g in enumerate(gs):
  c.setFillColor(colors[g]);c.wedge(x-4.6,axis-4.6,x+4.6,axis+4.6,j*360/len(gs),360/len(gs),stroke=0,fill=1)
 c.setStrokeColor(white);c.setLineWidth(.8);c.circle(x,axis,4.6,stroke=1,fill=0)
for m in cards:
 xc,by,bw,bh,lines,g=(m[k] for k in ['xc','by','bw','bh','lines','family'])
 c.setFillColor(white);c.roundRect(xc-bw/2,by,bw,bh,3,stroke=0,fill=1)
 for j,line in enumerate(lines):txt(xc,by+bh-18-j*18,line,16,'FigBold',colors[g],'center')
 c.setStrokeColor(colors[g]);c.setLineWidth(1.6);c.line(xc-12,by+1,xc+12,by+1)
 c.setFillColor(white);c.rect(xc-17,by-15,34,14,stroke=0,fill=1)
 txt(xc,by-12,str(m['year']),11.5,color=muted,align='center')
txt(8,238,'ANNUAL PUBLICATIONS',13,'FigBold',muted)
txt(x1,238,'805 publications  |  one primary planning mechanism per publication',13,color=muted,align='right')
txt(1184,238,'n',12,'FigItalic',muted,'center')
maximum=max(counts.values())
def radius(n):return 3+(11-3)*(n-1)/(maximum-1)
for i,(g,sec,name,col) in enumerate(families):
 y=210-i*32
 c.setStrokeColor(HexColor('#E1E7EA'));c.setLineWidth(.7);c.line(x0-9,y,x1+9,y)
 c.setFillColor(colors[g]);c.roundRect(8,y-9,31,18,3,stroke=0,fill=1)
 txt(23.5,y-4.6,sec,12,'FigBold',white,'center');txt(47,y-4.5,name,14.2,'FigSans',ink)
 for year in range(Y0,Y1+1):
  n=counts[g,year]
  if n:
   c.setFillColor(colors[g]);c.setStrokeColor(white);c.setLineWidth(.9)
   c.circle(xyear(year),y,radius(n),stroke=1,fill=1)
 txt(1184,y-4.5,str(totals[g]),13,'FigBold',colors[g],'center')
txt(8,10,'Circle radius: linear count scale',12,color=muted)
for j,n in enumerate([1,10,20,maximum]):
 x=233+j*52;c.setFillColor(HexColor('#71818D'));c.circle(x,14,radius(n),stroke=0,fill=1);txt(x+14,10,str(n),12,color=muted)
txt(W-6,10,'Full corpus: 805 publications  |  Indexed years: 1989-2027',12,color=muted,align='right')
c.showPage();c.save()
print('Generated',pdf,'with',len(milestones),'selected developments;',sum(totals.values()),'annual counts; max cell',maximum)
