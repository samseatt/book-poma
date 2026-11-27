from pathlib import Path
from html import escape
import math,json
R=Path(__file__).resolve().parents[1]; D=R/'assets/19-interlude';D.mkdir(parents=True,exist_ok=True)
class Fig:
 def __init__(self,title,subtitle,desc,h):
  self.h=h;self.items=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><rect width="1000" height="{h}" fill="white"/><defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L10 5 L0 10 Z" fill="#222"/></marker><marker id="bar" markerWidth="12" markerHeight="22" refX="6" refY="11" orient="auto" markerUnits="userSpaceOnUse"><path d="M6 1 V21" stroke="#222" stroke-width="3"/></marker></defs><style>text{{font-family:Arial,Helvetica,sans-serif;font-size:26px;fill:#181818}}.title{{font-size:34px;font-weight:700}}.bold{{font-weight:700}}.small{{font-size:24px}}.muted{{fill:#555}}.big{{font-size:28px;font-weight:700}}</style>''']
  self.t(45,52,title,'title');self.t(45,91,subtitle)
 def t(self,x,y,s,cl='',anchor='start'):
  self.items.append(f'<text x="{x}" y="{y}" class="{cl}" text-anchor="{anchor}">{escape(str(s))}</text>')
 def lines(self,x,y,ls,cl='',anchor='start',dy=31):
  for i,l in enumerate(ls):self.t(x,y+i*dy,l,cl,anchor)
 def rect(self,x,y,w,h,fill='#f3f3f3',dash=False):
  self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="#555" stroke-width="2"'+(' stroke-dasharray="9 6"' if dash else '')+'/>')
 def box(self,x,y,w,h,ls,cl='',fill='#f3f3f3',dy=31):
  self.rect(x,y,w,h,fill);self.lines(x+w/2,y+h/2-(len(ls)-1)*dy/2+8,ls,cl,'middle',dy)
 def path(self,d,width=2.5,end='arrow',dash=False,color='#222'):
  self.items.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"'+(f' marker-end="url(#{end})"' if end else '')+(' stroke-dasharray="9 7"' if dash else '')+'/>')
 def circle(self,x,y,r=6,fill='#222'):
  self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>')
 def save(self,name):
  (D/name).write_text(''.join(self.items)+'</svg>\n')
# 19.3: branches are influences, not literal biochemical transport or an exhaustive pathway map.
f=Fig('Growth needs more than an instruction','A signal meets switches, supplies and restraints.', 'A simplified growth-factor network. EGFR signaling influences Ras–RAF–MEK–ERK and PI3K–PIP3–Akt routes. PTEN reverses the PIP3 lipid modification. GAPs accelerate Ras inactivation. Nutrients and tissue context also constrain growth. Arrows omit intermediates.',1050)
f.box(335,120,330,65,['Growth factor, e.g. EGF'],'bold',fill='white')
f.path('M500 185 V220')
f.path('M50 258 H320',end=None,width=6,color='#aaa');f.path('M680 258 H950',end=None,width=6,color='#aaa')
f.box(320,220,360,75,['EGFR receptor partnership'],'bold')
f.t(60,242,'Outside','small');f.t(60,294,'Inside','small');f.t(760,242,'Cell membrane','small')
f.path('M440 295 V330 H245 V365');f.path('M560 295 V330 H745 V365')
f.box(130,365,230,64,['Ras–GTP: on'],'bold');f.box(640,365,210,64,['PI3K'],'bold')
f.box(40,485,155,90,['GAPs','speed the','off reaction'],cl='small',fill='white',dy=24)

f.path('M245 429 V585 H155 V600');f.path('M195 525 H245');f.box(50,600,210,64,['Ras–GDP: off'],cl='small',fill='white')
f.box(285,485,265,75,['RAF → MEK → ERK'],'bold');f.path('M300 429 V457 H410 V485')
f.path('M745 429 V462');f.t(630,472,'PIP2','bold');f.t(805,472,'PIP3','bold')
f.path('M695 462 H795');f.path('M810 490 Q750 555 680 490');f.t(745,555,'PTEN','bold','middle')
f.box(655,595,230,65,['Akt'],'bold');f.path('M840 480 V570 H770 V595')
f.box(285,625,250,95,['Gene-expression','changes']);f.path('M410 560 V625')
f.box(655,715,230,65,['mTORC1'],'bold');f.path('M770 660 V715')
f.box(40,725,190,95,['Nutrients','and energy']);f.path('M230 772 H275 V820 H395 Q410 799 425 820 H755 Q770 799 785 820 H935 V750 H885')
f.box(285,865,600,70,['Growth, survival and entry into the cycle'],'bold');f.path('M410 720 V865');f.path('M770 780 V865')
f.t(45,982,'Neighbors, anchorage and mechanics supply further conditions.','small');f.t(45,1017,'Arrows: influence or indicated conversion; intermediates omitted.','small')
f.save('cell-signals.svg')
# 19.4: cycle clockwise and checkpoint locations, no implication that M is just cytokinesis.
f=Fig('A cycle with several ways to wait','Passing one gate does not retire the other inspectors.', 'Simplified mammalian cell cycle. G1 growth precedes S DNA replication, G2 preparation and M chromosome segregation plus cytokinesis. A G0 branch leaves G1 and can return for some cells. Rb restrains E2F before S. DNA damage can engage p53 and p21. In M, unattached kinetochores keep the spindle checkpoint active and delay anaphase. Cyclin B–CDK1 activation triggers entry to M.',1035)
f.box(60,135,220,85,['G0','Quiescence'],'',fill='white')
f.box(365,135,325,105,['G1 — grow, assess','Cyclin D–CDK4/6'],'bold');f.path('M365 164 H280');f.path('M280 199 H365',dash=True);f.t(65,257,'Some cells return','small')
f.box(715,345,240,110,['S — copy DNA','Cyclin E/A–CDK2'],'bold')
f.path('M690 192 H835 V345',width=4)
f.box(375,565,320,100,['G2 — prepare'],'bold');f.path('M835 455 V615 H695',width=4)
f.box(45,345,250,150,['M — segregate','chromosomes,','then divide'],'bold');f.path('M375 615 H170 V495',width=4);f.path('M170 345 V290 H420 V240',width=4);f.lines(205,522,['Cyclin B–CDK1','activates entry to M'],'small',dy=28)
f.rect(370,335,290,130,'white',dash=True);f.lines(515,374,['Rb restrains E2F','CDKs release the brake','before DNA copying'],'small','middle',dy=30)
f.path('M660 400 H715');f.t(508,503,'Late G1: restriction point','small','middle')
f.rect(45,715,910,235,'white');f.t(70,755,'CHECKS REMAIN INSIDE THE CYCLE','bold')
f.lines(70,798,['DNA damage → p53 → p21 → CDK restraint','Unfinished replication / damage can delay entry into M.','Unattached kinetochores → spindle checkpoint → delay anaphase.'],dy=43)
f.t(45,995,'Thick arrows: cycle progression. G0 is an exit, not a required lap.','small')
f.save('cell-cycle.svg')
# 19.5: analytic sampling calculation, never a clinical assay performance claim.
f=Fig('The tube can be empty of the answer','Sampling alone sets a limit, even for a perfect reader.', 'Probability of at least one target molecule in N independent informative draws when q equals 0.001. At 1000 draws the probability is about 63.2 percent; 2995 draws reach 95 percent. Curve is 1 minus (1 minus q) to the N. This is an idealized sampling example, not clinical assay sensitivity.',790)
left,right,top,bottom=130,935,180,585
for v in [0,.25,.5,.75,1]:
 y=bottom-v*(bottom-top);f.path(f'M{left} {y} H{right}',end=None,width=1,color='#ccc');f.t(left-18,y+8,f'{v*100:.0f}%',anchor='end')
for n in [0,1000,2000,3000,4000]:
 x=left+n/4000*(right-left);f.path(f'M{x} {bottom} v8',end=None);f.t(x,bottom+40,f'{n:,}',anchor='middle')
f.path(f'M{left} {top-10} V{bottom} H{right+10}',end=None)
pts=[]
for n in range(0,4001,10):pts.append(f'{left+n/4000*(right-left):.3f},{bottom-(1-.999**n)*(bottom-top):.3f}')
f.items.append('<polyline points="'+' '.join(pts)+'" fill="none" stroke="#222" stroke-width="4"/>')
for n,label,lx,ly in [(1000,'1,000 → 63.2%',390,398),(2995,'2,995 → 95.0%',740,255)]:
 x=left+n/4000*(right-left);y=bottom-(1-.999**n)*(bottom-top);f.path(f'M{x} {bottom} V{y} H{left}',end=None,dash=True,color='#777',width=1.5);f.circle(x,y);f.t(lx,ly,label,'bold')
f.t(132,143,'Chance of capturing at least one target','bold');f.t(535,669,'Independent informative molecules sampled, N',anchor='middle')
f.t(45,727,'Target fraction q = 0.001.  P = 1 − (1 − q)ᴺ','bold');f.t(45,765,'Repeated reads of the same original molecule do not increase N.','small');f.save('sampling-floor.svg')
(R/'checks/sampling-values.json').write_text(json.dumps({'q':.001,'N1000':1-.999**1000,'N3000':1-.999**3000,'N_for_at_least_95pct':math.ceil(math.log(.05)/math.log(.999))},indent=2)+'\n')
# 19.6: researched components assembled into a proposed architecture, no autonomous clinical prescription.
f=Fig('A model that has to meet the next sample','The changing cancer and the surrounding body remain in the loop.', 'Proposed computational-oncology research architecture. Samples constrain multiple estimates of cancer populations, spatial context and host reserve. Computation and experimental comparisons inform an authorized clinical decision. Intervention changes the living system; the next observations update and can challenge the estimate. The model can also propose an informative measurement.',1070)
f.rect(45,130,910,150,'#eee');f.t(70,169,'THE LIVING SYSTEM','bold');f.lines(70,212,['Cancer populations + tissue neighborhoods + the body’s reserve','Interventions change all three; observations expose only parts.'])
f.path('M275 280 V330',width=4)
f.box(80,330,390,115,['Observe','Pathology · imaging · DNA/RNA','Symptoms · organ function'],'',fill='white')
f.path('M470 387 H560',width=4)
f.box(560,330,370,115,['Estimate, with alternatives','Populations · dependencies','Location · uncertainty'],'',fill='#eee')
f.path('M745 445 V520',width=4)
f.box(560,520,370,120,['Compare possible actions','Models + experiments','Benefits, injury, uncertainty'],'',fill='white')
f.path('M560 580 H470',width=4)
f.box(80,520,390,120,['Decide with patient and team','Clinical judgment + agreement','Authority outside the model'],'',fill='#eee')
f.path('M275 640 V705',width=4)
f.box(80,705,390,110,['Intervene and monitor','Delivery, exposure,','adverse effects'],'',fill='white',dy=28)
f.path('M80 752 H30 V204 H45',width=4)
f.path('M745 640 V750 H520 V595 Q539 580 520 565 V470 H275 V445',dash=True)
f.lines(550,796,['Propose a measurement that','separates competing explanations.'],'small',dy=28)
f.box(80,870,850,105,['Before the next sample: state what the model predicts.','After it: allow the observations to overturn the model.'],'bold',fill='white')
f.t(45,1025,'Thick arrows: information / action sequence. Dashed: proposed inquiry.','small')
f.save('oncology-loop.svg')
# 19.7: distinguish observation from killing and make the falsification branch explicit.
f=Fig('Can hiding be made costly?','Bob’s wager: first elicit a trace; then use what it reveals.', 'Speculative coupling of malignant capability to a readable trace and an intervention. Continued capability produces a trace only if the engineered coupling works. Escape may cost a needed capability, create a different vulnerability, or retain harmful fitness while silencing the trace. The last outcome defeats the wager. Dashed arrows are proposals. Healthy repair can share the same signals.',1060)
f.box(280,135,440,90,['A capability the cancer needs','e.g. a particular invasion route'],'bold',fill='#eee')
f.box(45,295,420,100,['Probe / engineered coupling','Responds to activity or RNA','May expose a target locally'],'',fill='white',dy=27)
f.path('M390 225 V260 H255 V295',dash=True)
f.box(535,295,420,100,['Attempted escape','Silence the trace, change route,','or lose the exposed target'],'',fill='white',dy=27)
f.path('M610 225 V260 H745 V295',dash=True)
f.box(45,475,420,90,['Readable trace / target','Evidence for a next intervention'],'',fill='#eee');f.path('M255 395 V475',dash=True)
f.box(45,635,420,100,['Next intervention','Uses the response; checks','selectivity, delivery and injury'],'',fill='white',dy=28);f.path('M255 565 V635',dash=True)
f.path('M745 395 V420 H505 V685',dash=True,end=None);f.path('M505 520 H535',dash=True);f.path('M505 685 H535',dash=True)
f.box(535,470,420,100,['Loses a needed capability','or reveals another dependency','→ proposed useful constraint'],'',fill='#eee',dy=28)
f.box(535,635,420,100,['Keeps harmful fitness','while the trace goes silent','→ the central wager fails'],'',fill='white',dy=28)
f.t(745,449,'Possible escape outcomes','small','middle')
f.rect(45,810,910,150,'white');f.t(70,850,'THE BODY IS NOT COLLATERAL TO THE TEST','bold');f.lines(70,892,['Normal repair may use the same activities and signals.','A useful coupling must distinguish enough of the harmful behavior.'],'small',dy=32)
f.t(45,1017,'Dashed arrows: proposed links, not established clinical pathways.','small');f.save('costly-concealment.svg')
print('Wrote',len(list(D.glob('*.svg'))),'SVG figures')
