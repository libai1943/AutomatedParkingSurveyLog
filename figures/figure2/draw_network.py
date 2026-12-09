"""Reproducible vector coauthorship figure from the retained publication ledger."""
from pathlib import Path
import sys,json,math,collections,itertools,random,html
HERE=Path(__file__).resolve().parent

import numpy as np
import networkx as nx
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor,white
OUT=HERE/'figures'
D=json.loads((HERE/'data/authorship805.json').read_text(encoding='utf-8'))
A=D['authors'];T=3
G=nx.Graph();G.add_nodes_from(A)
for e in D['edges']:G.add_edge(e['source'],e['target'],weight=e['weight'])
components=sorted([set(c) for c in nx.connected_components(G) if any(A[a]['publication_count']>=T for a in c)],key=lambda s:(-sum(A[a]['publication_count'] for a in s),min(s)))
for n,fn in [('NetSans','arial.ttf'),('NetBold','arialbd.ttf')]:pdfmetrics.registerFont(TTFont(n,'C:/Windows/Fonts/'+fn))
pdfmetrics.registerFont(TTFont('NetSerif','C:/Windows/Fonts/times.ttf'))
palette=['#277CA5','#C8723C','#719645','#9770B3','#D19734','#388F84','#B65F77','#5978A4','#748542','#BB7763','#7198A0','#9C8494']
def count(a):return A[a]['publication_count']
def radius(a):return 1.10*math.sqrt(count(a))
def size(a):return 6.2 if count(a)>=8 else 5.5 if count(a)>=5 else 4.9
def font(a):return 'NetBold' if count(a)>=5 else 'NetSans'
def lines(a):
    name=A[a]['name'];s=size(a);f=font(a)
    if pdfmetrics.stringWidth(name,f,s)<=66:return [name]
    words=name.split();k=min(range(1,len(words)),key=lambda i:max(pdfmetrics.stringWidth(' '.join(words[:i]),f,s),pdfmetrics.stringWidth(' '.join(words[i:]),f,s)))
    return [' '.join(words[:k]),' '.join(words[k:])]
def box(a):
    r=radius(a)
    if count(a)<T:return np.array([2*r+1.5,2*r+1.5])
    ll=lines(a);w=max(pdfmetrics.stringWidth(t,font(a),size(a)) for t in ll)
    return np.array([max(w+3,2*r+2),2*r+len(ll)*(size(a)+.7)+4]) if count(a)>=5 else np.array([w+2*r+5,max(2*r,len(ll)*(size(a)+.7))+3])
def relax(pos,half,steps=800):
    for it in range(steps):
        delta=pos[:,None,:]-pos[None,:,:]
        overlap=half[:,None,:]+half[None,:,:]+.8-np.abs(delta)
        hit=np.all(overlap>0,axis=2);np.fill_diagonal(hit,False)
        if not hit.any():break
        dim=overlap[:,:,0]/(half[:,None,0]+half[None,:,0]) < overlap[:,:,1]/(half[:,None,1]+half[None,:,1])
        push=np.stack([np.where(hit&dim,np.sign(delta[:,:,0]+1e-8)*overlap[:,:,0]*.24,0).sum(axis=1),np.where(hit&~dim,np.sign(delta[:,:,1]+1e-8)*overlap[:,:,1]*.24,0).sum(axis=1)],axis=1)
        pos+=np.clip(push,-1.7,1.7)
    return pos

frozen_path=HERE/'data/figure_layout.json'
if '--relayout' in sys.argv or not frozen_path.exists():
    groups=[]
    for ci,comp in enumerate(components):
        nodes=sorted(comp);g=G.subgraph(nodes);n=len(nodes)
        pos0=nx.spring_layout(g,seed=111+ci,iterations=250,weight='weight') if n>1 else {nodes[0]:np.array([0.,0.])}
        pos=np.array([pos0[a] for a in nodes]);half=np.array([box(a)/2 for a in nodes])
        # Compact local force layout; the whole node/name rectangle moves together.
        pos*=max(5,3.2*math.sqrt(n));pos[:,0]*=1.4
        pos=relax(pos,half)
        lo=(pos-half).min(axis=0)-2.5;hi=(pos+half).max(axis=0)+2.5
        pos-=lo
        groups.append({'id':ci,'nodes':nodes,'pos':pos,'half':half,'w':float(hi[0]-lo[0]),'h':float(hi[1]-lo[1])})
    
    # Preserve the accepted constellation style, including genuine disconnected groups.
    W,H=516,267
    seed=json.loads((HERE/'data/layout_reference.json').read_text(encoding='utf-8'))
    oldheight=265.6399397699798
    nodes=sorted(set().union(*components));ix={a:i for i,a in enumerate(nodes)}
    half=np.array([box(a)/2 for a in nodes]);pos=np.zeros((len(nodes),2));component_id={a:i for i,cc in enumerate(components) for a in cc}
    rng=np.random.default_rng(20261123);group_centers=[]
    for ci,comp in enumerate(components):
        anchors=[seed[A[a]['name']] for a in comp if A[a]['name'] in seed and count(a)>=3]
        if anchors:center=np.array([np.mean([v['x'] for v in anchors]),22+(np.mean([v['y'] for v in anchors])-22)*(H-42)/(oldheight-42)])
        else:
            choices=rng.uniform([35,42],[W-35,H-38],(200,2))
            if group_centers:
                ds=np.linalg.norm(choices[:,None,:]-np.array(group_centers)[None,:,:],axis=2)
                center=choices[np.argmax(np.min(ds,axis=1))]
            else:center=np.array([W/2,H/2])
        group_centers.append(center)
        local=groups[ci]
        localcenter=np.mean(local['pos'],axis=0)
        for a,q in zip(local['nodes'],local['pos']):
            if A[a]['name'] in seed:
                sp=seed[A[a]['name']];pt=np.array([sp['x'],22+(sp['y']-22)*(H-42)/(oldheight-42)])
                # Convert from the actual node center into its node+label rectangle.
                if count(a)>=5:pt[1]-=half[ix[a],1]-radius(a)-1
                elif count(a)>=T:pt[0]+=half[ix[a],0]-radius(a)-1
            else:pt=center+(q-localcenter)*.50
            pos[ix[a]]=pt
    boundslo=np.column_stack((6+half[:,0],23+half[:,1]));boundshi=np.column_stack((W-6-half[:,0],H-22-half[:,1]))
    pos=np.minimum(np.maximum(pos,boundslo),boundshi)
    for it in range(450):
        delta=pos[:,None,:]-pos[None,:,:]
        overlap=half[:,None,:]+half[None,:,:]+.65-np.abs(delta)
        hit=np.all(overlap>0,axis=2);np.fill_diagonal(hit,False)
        if not hit.any():break
        dim=overlap[:,:,0]/(half[:,None,0]+half[None,:,0]) < overlap[:,:,1]/(half[:,None,1]+half[None,:,1])
        fx=np.where(hit&dim,np.sign(delta[:,:,0]+1e-8)*overlap[:,:,0]*.22,0).sum(axis=1)
        fy=np.where(hit&~dim,np.sign(delta[:,:,1]+1e-8)*overlap[:,:,1]*.22,0).sum(axis=1)
        pos+=np.clip(np.stack([fx,fy],axis=1),-1.3,1.3)
        pos=np.minimum(np.maximum(pos,boundslo),boundshi)
    # Final exact rectangle placement resolves contacts near constrained page edges.
    placed=[]
    for i in sorted(range(len(nodes)),key=lambda i:(-count(nodes[i]),nodes[i])):
        candidate=pos[i].copy();found=False
        for rr in [0]+list(np.arange(1.5,520,1.5)):
            angles=[0] if rr==0 else np.linspace(0,2*np.pi,32,endpoint=False)
            for angle in angles:
                q=candidate+rr*np.array([math.cos(angle),math.sin(angle)])
                if np.any(q<boundslo[i]) or np.any(q>boundshi[i]):continue
                if placed:
                    jj=np.array(placed);dd=np.abs(q-pos[jj])
                    if np.any(np.all(dd < half[i]+half[jj]+.5,axis=1)):continue
                pos[i]=q;found=True;break
            if found:break
        assert found,('No non-overlapping placement',nodes[i])
        placed.append(i)
    positions={};boxes={}
    for a,center,hh in zip(nodes,pos,half):
        x,y=center
        if count(a)>=5:y+=hh[1]-radius(a)-1
        elif count(a)>=T:x-=hh[0]-radius(a)-1
        positions[a]=(float(x),float(y))
        boxes[a]=[float(center[0]-hh[0]),float(center[1]-hh[1]),float(center[0]+hh[0]),float(center[1]+hh[1])]
    
else:
    W,H=516,267
    frozen=json.loads(frozen_path.read_text(encoding='utf-8'))
    positions={a:(r['x'],r['y']) for a,r in frozen.items()}
    component_id={a:r['component'] for a,r in frozen.items()}
    assert set(positions)==set().union(*components), 'Membership changed; use --relayout.'

svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}">', '<rect width="100%" height="100%" fill="white"/>']
c=canvas.Canvas(str(OUT/'coauthorship-network.pdf'),pagesize=(W,H),pageCompression=1)
c.setTitle('Coauthorship across 805 retained parking publications');c.setAuthor('')
def line(x,y,u,v,color,width,alpha=1):
    c.setStrokeColor(HexColor(color));c.setStrokeAlpha(alpha);c.setLineWidth(width);c.line(x,y,u,v);c.setStrokeAlpha(1)
    svg.append(f'<line x1="{x:.3f}" y1="{H-y:.3f}" x2="{u:.3f}" y2="{H-v:.3f}" stroke="{color}" stroke-width="{width:.3f}" opacity="{alpha:.3f}"/>')
def circle(x,y,r,color,alpha=1):
    c.setFillColor(HexColor(color));c.setFillAlpha(alpha);c.setStrokeColor(white);c.setLineWidth(.35);c.circle(x,y,r,fill=1,stroke=1);c.setFillAlpha(1)
    svg.append(f'<circle cx="{x:.3f}" cy="{H-y:.3f}" r="{r:.3f}" fill="{color}" fill-opacity="{alpha:.3f}" stroke="white" stroke-width="0.35"/>')
def text(x,y,s,sz=6.4,bold=False,anchor='left',color='#24333B',halo=False,face=None):
    ff=face or ('NetBold' if bold else 'NetSans');ww=pdfmetrics.stringWidth(s,ff,sz)
    xx=x-ww/2 if anchor=='center' else x-ww if anchor=='right' else x
    c.setFont(ff,sz);c.setFillColor(HexColor(color))
    if halo:
        c.saveState();c.setStrokeColor(white);c.setLineWidth(1.3)
        obj=c.beginText(xx,y);obj.setFont(ff,sz);obj.setTextRenderMode(2);obj.textOut(s);c.drawText(obj);c.restoreState()
        c.setFillColor(HexColor(color));c.setFont(ff,sz);c.drawString(xx,y,s)
    else:c.drawString(xx,y,s)
    st=' stroke="white" stroke-width="1.3" paint-order="stroke" stroke-linejoin="round"' if halo else ''
    family='Times New Roman, serif' if ff=='NetSerif' else 'Arial, sans-serif'
    svg.append(f'<text x="{xx:.3f}" y="{H-y:.3f}" font-family="{family}" font-size="{sz}" font-weight="{"bold" if bold else "normal"}" fill="{color}"{st}>{html.escape(s)}</text>')
for e in sorted(D['edges'],key=lambda e:e['weight']):
    a,b=e['source'],e['target']
    if a not in positions or b not in positions:continue
    co=palette[component_id[a]%len(palette)];w=e['weight'];rec=count(a)>=T and count(b)>=T
    line(*positions[a],*positions[b],co,.28+.23*math.sqrt(w) if rec else .24,.38 if rec else .20)
for a in sorted(positions,key=lambda a:count(a)):
    circle(*positions[a],radius(a),palette[component_id[a]%len(palette)],.94 if count(a)>=T else .27)
rects=[]
label_offsets={'Li Li':(-4.0,-3.2),'Zhijiang Shao':(3.0,1.0)}
for a in sorted(positions):
    if count(a)<T:continue
    x,y=positions[a];sz=size(a)
    for k,s in enumerate(lines(a)):
        yy=(y-radius(a)-2-sz*.73 if count(a)>=5 else y+(len(lines(a))-1)*(sz+.7)/2-sz*.3)-k*(sz+.7)
        ww=pdfmetrics.stringWidth(s,font(a),sz);xx=x-ww/2 if count(a)>=5 else x+radius(a)+2
        dx,dy=label_offsets.get(A[a]['name'],(0,0));xx+=dx;yy+=dy
        text(xx,yy,s,sz,count(a)>=5,halo=True)
        rects.append((a,[xx,yy-sz*.2,xx+ww,yy+sz*.8]))
line(5,18,W-5,18,'#DAE3E6',.45)
legend_dx=100
text(5+legend_dx,7,'Node area: publications',7.0,color='#435965',face='NetSerif')
for x,v in zip([89,117,146],[3,6,12]):
    circle(x+legend_dx,9,1.10*math.sqrt(v),'#497C93');text(x+6+legend_dx,7,str(v),7.0,color='#435965',face='NetSerif')
text(171+legend_dx,7,'Joint publications',7.0,color='#435965',face='NetSerif')
for x,v in zip([230,260,290],[1,3,7]):
    line(x+legend_dx,9,x+12+legend_dx,9,'#648897',.28+.23*math.sqrt(v));text(x+15+legend_dx,7,str(v),7.0,color='#435965',face='NetSerif')
c.save();svg.append('</svg>');(OUT/'coauthorship-network.svg').write_text('\n'.join(svg),encoding='utf-8')
overlaps=[]
for i,(a,r) in enumerate(rects):
    for b,s in rects[:i]:
        if a!=b and min(r[2],s[2])-max(r[0],s[0])>.05 and min(r[3],s[3])-max(r[1],s[1])>.05:overlaps.append([a,b])
assert not overlaps,overlaps
stats={'publications':805,'all_identified_authors':len(A),'all_coauthor_pairs':G.number_of_edges(),'all_components':nx.number_connected_components(G),'label_threshold':T,'named_authors':sum(count(a)>=T for a in positions),'displayed_nodes':len(positions),'displayed_edges':G.subgraph(positions).number_of_edges(),'displayed_components':len(components),'display_rule':'Connected components containing at least one author with three or more corpus publications; all coauthors in each displayed component remain as nodes.','page_size_points':[W,H],'label_overlaps':overlaps,'minimum_label_font_points':4.9,'publication_credit':'One credit per distinct author per retained publication. Edge weight is the count of shared retained publications.','layout_seed':20261123}
(HERE/'data/network_statistics.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
(HERE/'data/figure_layout.json').write_text(json.dumps({a:{'name':A[a]['name'],'x':p[0],'y':p[1],'component':component_id[a],'papers':count(a)} for a,p in positions.items()},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(stats,indent=2))
