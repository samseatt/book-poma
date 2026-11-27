from pathlib import Path
import html, math, json
root=Path(__file__).resolve().parents[1];out=root/'proposed/assets/19-chapter';out.mkdir(parents=True,exist_ok=True)
def start(title,desc,w=1000,h=850):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(desc)}</desc>',f'<rect width="{w}" height="{h}" fill="white"/>','''<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L9 4.5 L0 9 Z" fill="#222"/></marker><marker id="soft" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L9 4.5 L0 9 Z" fill="#777"/></marker></defs><style>text{font-family:Arial,Helvetica,sans-serif;font-size:24px;fill:#181818}.title{font-size:34px;font-weight:700}.bold{font-weight:700}.small{font-size:21px}.muted{fill:#555}.big{font-size:30px;font-weight:700}</style>''']
def text(s,x,y,t,cls='',anchor='start'):
 s.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{html.escape(t)}</text>')
def lines(s,x,y,items,cls='',anchor='middle',step=31):
 for i,t in enumerate(items):text(s,x,y+i*step,t,cls,anchor)
def box(s,x,y,w,h,fill='#f3f3f3',dash=''):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="#444" stroke-width="2"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def path(s,d,width=3,dash='',color='#222',marker='arrow'):
 s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+(f' marker-end="url(#{marker})"' if marker else '')+'/>')
s=start('A local commons, a wider bill','Illustrative map of Halloween festival decisions. Hosts supply labor, spending and reusable props; participants help sustain a shared evening. Discarded materials require waste handling, and sugar exposure can add health burdens. Those costs are outside the festival accounting shown here. A broken return path asks how they can change the decision. People can occupy roles on both sides; this is not a measured claim about Sam’s neighborhood.',h=900)
text(s,50,55,'A local commons, a wider bill','title');text(s,50,96,'A successful evening can leave costs outside its own account.')
box(s,50,135,900,285,'#fafafa','8 6');text(s,75,173,"THE FESTIVAL’S DECISIONS",'bold')
box(s,82,210,235,150);lines(s,199.5,245,['Hosts'],'bold');lines(s,199.5,282,['Labor, spending,','reusable props'],'small')
box(s,382,210,236,150,'#e8e8e8');lines(s,500,245,['Shared evening'],'bold');lines(s,500,282,['Candy, costumes,','conviviality'],'small')
box(s,683,210,235,150);lines(s,800.5,245,['Participants'],'bold');lines(s,800.5,282,['Children, neighbors,','many also hosts'],'small')
path(s,'M317 285 H382',4);path(s,'M683 285 H618',4)
# Outgoing arrows have a clear lane below the shared evening.
# Consequences cross the decision boundary. The second is explicitly conditional.
path(s,'M420 360 V462 H260 V535',4);path(s,'M580 360 V462 H740 V535',2,'7 5')
box(s,80,535,360,130);lines(s,260,570,['Waste handling'],'bold');lines(s,260,608,['Workers, capacity, disposal'],'small')
box(s,560,535,360,130);lines(s,740,570,['Family and health care'],'bold');lines(s,740,608,['Time, attention, treatment'],'small')
text(s,260,450,'Discarded materials','small','middle');text(s,740,450,'Possible health burdens','small','middle')
# Costs feed a question below; the dashed route back is broken, not an implemented institution.
path(s,'M260 665 V710 H360',2,marker='');path(s,'M740 665 V710 H640',2,marker='')
box(s,360,684,280,75,'white','6 5');lines(s,500,716,['Who can reopen','the decision?'],'small',step=27)
path(s,'M360 725 H28 V390 H50',2,'7 6',color='#777',marker='soft')
s.append('<path d="M21 476 L35 490 M21 490 L35 476" stroke="#222" stroke-width="3"/>')
text(s,50,805,'The broken return path is the missing assurance in this sketch.','small')
text(s,50,838,'People can belong on both sides; the boundary is what gets counted.','small')
text(s,50,871,'Illustrative relationships, not measured losses or one common currency.','small')
s.append('</svg>');(out/'local-commons-wider-bill.svg').write_text('\n'.join(s)+'\n')
s=start('The shortcut that slows everyone','Two versions of an idealized Braess network at fixed demand. Four thousand commuters split between two routes before the connector, with sixty-five-minute journeys. Adding a zero-time connector makes the selfish route-choice equilibrium use both congestible links, taking eighty minutes. A driver switching alone does worse. This is not induced demand.',h=760)
text(s,50,54,'The shortcut that slows everyone','title');text(s,50,95,'4,000 commuters; each chooses the quickest route available.')
text(s,250,144,'BEFORE','bold','middle');text(s,750,144,'WITH THE CONNECTOR','bold','middle')
def edge(s,a,b,active=True,zero=False):
 dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);u=(dx/n,dy/n)
 p=(a[0]+27*u[0],a[1]+27*u[1]);q=(b[0]-29*u[0],b[1]-29*u[1]);path(s,f'M{p[0]:.2f} {p[1]:.2f} L{q[0]:.2f} {q[1]:.2f}',4 if active else 2,'' if active else '6 6','#222' if active else '#999','arrow' if active else 'soft')
def label(s,x,y,t):
 w=len(t)*13+18;s.append(f'<rect x="{x-w/2}" y="{y-23}" width="{w}" height="30" fill="white"/>');text(s,x,y,t,'','middle')
for ox,after in [(0,False),(500,True)]:
 pts={'A':(ox+78,320),'C':(ox+250,208),'D':(ox+250,432),'B':(ox+422,320)}
 for a,b in [('A','C'),('C','B'),('A','D'),('D','B')]:edge(s,pts[a],pts[b],not after or (a,b) in [('A','C'),('D','B')])
 if after:edge(s,pts['C'],pts['D'])
 for n,(x,y) in pts.items():s.append(f'<circle cx="{x}" cy="{y}" r="26" fill="white" stroke="#222" stroke-width="2.5"/>');text(s,x,y+9,n,'bold','middle')
 label(s,ox+155,248,'x / 100');label(s,ox+345,248,'45')
 label(s,ox+155,410,'45');label(s,ox+345,410,'x / 100')
 if after:label(s,ox+289,325,'0')
 text(s,ox+250,503,'4,000 on A → C → D → B' if after else '2,000 on each route','small','middle')
 text(s,ox+250,547,'40 + 0 + 40 = 80 min' if after else '20 + 45 = 65 min','big','middle')
path(s,'M500 178 V566',1,color='#ddd',marker='')
text(s,50,603,'x = commuters using that link; all link labels are minutes.','small')
text(s,50,637,'With the connector, switching alone takes 85 minutes.','small')
text(s,50,683,'Idealized costs, fixed demand, identical drivers, selfish route choice.','small')
text(s,50,719,'This is route redistribution, not induced demand or a traffic forecast.','small')
s.append('</svg>');(out/'braess-shortcut.svg').write_text('\n'.join(s)+'\n')
# Check route loads explicitly, including the deviating driver's retained edge.
routes={'upper':('AC','CB'),'lower':('AD','DB'),'shortcut':('AC','CD','DB')}
def times(counts):
 loads={e:sum(n for route,n in counts.items() if e in routes[route]) for e in ('AC','CB','AD','DB','CD')}
 costs={e:(loads[e]/100 if e in ('AC','DB') else 0 if e=='CD' else 45) for e in loads}
 return {r:sum(costs[e] for e in edges) for r,edges in routes.items()}
before=times({'upper':2000,'lower':2000});after=times({'shortcut':4000})
upper_deviation=times({'shortcut':3999,'upper':1})['upper']
lower_deviation=times({'shortcut':3999,'lower':1})['lower']
checks={'demand':4000,'before':before['upper'],'after':after['shortcut'],'single_driver_upper_deviation':upper_deviation,'single_driver_lower_deviation':lower_deviation,'units':'minutes','note':'The deviator still uses one congestible edge with 3,999 others: (3,999+1)/100 + 45 = 85. Earlier first-pass scalar check of 84.99 was wrong; canonical prose had 85 correctly.'}
assert checks['before']==65 and checks['after']==80 and upper_deviation==lower_deviation==85
(root/'figure-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Created two SVGs; explicit route-load arithmetic checked.')
