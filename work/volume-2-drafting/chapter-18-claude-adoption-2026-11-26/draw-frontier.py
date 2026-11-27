"""Reproducible illustrative frontier; run in this packet. Standard library only."""
from pathlib import Path
import math,json,html
out=Path('proposed/assets/18-chapter');out.mkdir(parents=True,exist_ok=True)
def f(x):
 return 1-.3*x-.7*x*x-(.05*math.sin(math.pi*(x-.35)/.3)**2 if .35<=x<=.65 else 0)
pts=[(i/10000,f(i/10000)) for i in range(10001)]
assert all(pts[i][1]>pts[i+1][1] for i in range(len(pts)-1))
hull=[]
for p in pts:
 while len(hull)>1:
  a,b=hull[-2:]
  if (b[1]-a[1])/(b[0]-a[0]) <= (p[1]-b[1])/(p[0]-b[0]):hull.pop()
  else:break
 hull.append(p)
gaps=[(a,b) for a,b in zip(hull,hull[1:]) if b[0]-a[0]>.001]
assert len(gaps)==1
a,b=gaps[0]
checks={'normalization':'both illustrative objectives 0..1; maximize','frontier':'1 - 0.3x - 0.7x^2 - 0.05 sin^2(pi(x-0.35)/0.3) inside [0.35,0.65]; dent otherwise 0','samples':len(pts),'strictly_decreasing':True,'unsupported_interval_numerical':[a[0],b[0]],'weights':[]}
for w,x in [(.58,.2),(1.42,.8)]:
 winner=max(pts,key=lambda p:w*p[0]+p[1]);assert abs(winner[0]-x)<.00011
 checks['weights'].append({'weights':[w,1],'maximizer':winner,'score':w*x+f(x)})
checks['discount_PV_1_4']=1e9/1.014**100;checks['discount_PV_4_5']=1e9/1.045**100
checks['discount_ratio']=checks['discount_PV_1_4']/checks['discount_PV_4_5']
Path('figure-math-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
X=lambda x:125+x*700
Y=lambda y:590-y*415
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="880" viewBox="0 0 1000 880" role="img" aria-labelledby="title desc">
<title id="title">Where the values hide</title><desc id="desc">A decreasing Pareto frontier encloses the feasible region. Weights 0.58 and 1 select A at throughput 0.2 and safety 0.912. Weights 1.42 and 1 select B at throughput 0.8 and safety 0.312. Equal-score lines support the frontier. A central dent lies below a supporting chord, so positive weighted sums skip its interior. These are illustrative normalized scores, not measured safety data.</desc>
<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 Z" fill="#444"/></marker><clipPath id="plot"><rect x="124" y="140" width="703" height="451"/></clipPath></defs>
<rect width="1000" height="880" fill="white"/><style>text{font-family:Arial,Helvetica,sans-serif;fill:#161616;font-size:23px}.title{font-size:34px;font-weight:700}.small{font-size:21px}.bold{font-weight:700}.axis{stroke:#222;stroke-width:2.5;fill:none}</style>''']
def text(x,y,t,cls='',anchor='start'):
 svg.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{html.escape(t)}</text>')
def line(x1,y1,x2,y2,stroke='#555',width=2,dash=''):
 svg.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
text(55,54,'Where the values hide','title');text(55,91,'The same feasible choices; two different definitions of “best”.')
polygon=f'{X(0)},{Y(0)} '+' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in pts[::20])+f' {X(1)},{Y(0)}'
svg.append(f'<polygon points="{polygon}" fill="#e9e9e9"/>')
for v in [0,.5,1]:
 line(X(v),590,X(v),598,'#222');text(X(v),627,f'{v:g}','small','middle')
 line(117,Y(v),125,Y(v),'#222');text(105,Y(v)+7,f'{v:g}','small','end')
 if v:line(125,Y(v),825,Y(v),'#d3d3d3',1)
svg.append('<path d="M125 145 V590 H855" class="axis"/>')
segment=[p for p in pts if a[0]<=p[0]<=b[0]]
poly=' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in [a,b]+list(reversed(segment[::10])))
svg.append(f'<polygon points="{poly}" fill="#aaa"/>');line(X(a[0]),Y(a[1]),X(b[0]),Y(b[1]),'#888',1.5,'4 5')
path='M'+' L'.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in pts[::10]);svg.append(f'<path d="{path}" fill="none" stroke="#111" stroke-width="4.5"/>')
for w,x,dash in [(.58,.2,'12 7'),(1.42,.8,'3 6')]:
 c=w*x+f(x);svg.append('<g clip-path="url(#plot)">');line(X(0),Y(c),X(1),Y(c-w),'#555',2.5,dash);svg.append('</g>')
 svg.append(f'<circle cx="{X(x):.2f}" cy="{Y(f(x)):.2f}" r="7" fill="#111" stroke="white" stroke-width="2"/>')
text(X(.2)-24,Y(f(.2))-20,'A','bold');text(X(.8)+18,Y(f(.8))+6,'B','bold')
text(188,470,'Feasible region','bold');text(188,499,'Both scores can be worse.','small')
text(510,520,'Weighted sums skip','small');text(510,548,'this part of the frontier.','small')
svg.append(f'<path d="M510 491 L{X(.51):.2f} {Y(f(.51))+5:.2f}" fill="none" stroke="#444" stroke-width="1.8" marker-end="url(#arrow)"/>')
text(475,670,'Objective 1: throughput →','bold','middle');svg.append('<text x="43" y="374" class="bold" text-anchor="middle" transform="rotate(-90 43 374)">Objective 2: safety →</text>')
line(70,719,140,719,'#555',2.5,'12 7');text(157,727,'A: maximize 0.58 f₁ + f₂','small')
line(530,719,600,719,'#555',2.5,'3 6');text(617,727,'B: maximize 1.42 f₁ + f₂','small')
text(70,773,'Each dashed or dotted line joins choices with the same score.','small');text(70,805,'Move it upward: the last feasible contact is the winner.','small')
text(70,847,'Normalized illustrative scores. Higher is better on both axes.','small');svg.append('</svg>')
(out/'weights-and-frontier.svg').write_text('\n'.join(svg)+'\n');print(json.dumps(checks,indent=2))
