from pathlib import Path
from html import escape as e
import math
import sys
O=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/poma-i21-regenerated')
O.mkdir(parents=True,exist_ok=True)
class Fig:
 def __init__(self,name,title,num,h,desc):
  self.name=name; self.h=h; self.a=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title desc"><title id="title">{e(title)}</title><desc id="desc">{e(desc)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#333"/></marker><marker id="bar" viewBox="0 0 10 14" refX="5" refY="7" markerWidth="7" markerHeight="10" orient="auto"><path d="M5 1V13" stroke="#333" stroke-width="2"/></marker></defs><style>text{{font-family:Arial,Helvetica,sans-serif;fill:#171717}}.title{{font-size:34px;font-weight:700}}.head{{font-size:27px;font-weight:700}}.label{{font-size:25px;font-weight:600}}.small{{font-size:23px}}.tiny{{font-size:21px}}.line{{fill:none;stroke:#333;stroke-width:2}}.flow{{fill:none;stroke:#333;stroke-width:3;marker-end:url(#arrow)}}.cause{{fill:none;stroke:#555;stroke-width:2;marker-end:url(#arrow)}}.inhibit{{fill:none;stroke:#333;stroke-width:3;marker-end:url(#bar)}}</style><rect width="1200" height="{h}" fill="white"/>'''];self.text(50,55,title,'title');self.text(50,88,f'Figure {num} · Original schematic; not a recorded experiment','small')
 def text(self,x,y,s,c='small',anchor='start'):
  for i,t in enumerate(s.split('\n')):self.a.append(f'<text x="{x}" y="{y+i*30}" class="{c}" text-anchor="{anchor}">{e(t)}</text>')
 def path(self,d,c='line',extra=''):self.a.append(f'<path d="{d}" class="{c}" {extra}/>')
 def box(self,x,y,w,h,fill='#f4f4f4',rx=8):self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#777" stroke-width="1.6"/>')
 def circle(self,x,y,r,fill='white'):self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#333" stroke-width="2.5"/>')
 def tri(self,x,y,r=26):self.a.append(f'<path d="M{x-r} {y+r}L{x} {y-r}L{x+r} {y+r}Z" fill="white" stroke="#333" stroke-width="2.5"/>')
 def save(self): (O/self.name).write_text('\n'.join(self.a)+ '\n</svg>\n')
# 21.2
f=Fig('action-potential.svg','A voltage spent and restored','21.2',840,'Schematic membrane voltage rises from rest through threshold to a spike, then repolarizes and undershoots. Channel states explain the phases; values vary across neurons.')
x0,x1=145,1100;y0,y1=200,625
X=lambda t:x0+t/5*(x1-x0)
Y=lambda v:y1-(v+90)/140*(y1-y0)
f.path(f'M{x0} 170V{y1}H{x1+20}')
for v in [-90,-70,-55,0,40]:
 y=Y(v);f.path(f'M{x0-8} {y}H{x0}');f.text(x0-18,y+7,str(v).replace('-','−'),'tiny','end')
 if v in [-70,-55]:f.path(f'M{x0} {y}H{x1}','line','stroke-dasharray="7 7" opacity="0.35"')
for t in range(6):
 x=X(t);f.path(f'M{x} {y1}V{y1+8}');f.text(x,y1+37,str(t),'tiny','middle')
f.text(50,137,'Membrane voltage (mV)','label');f.text(620,695,'Time (milliseconds)','label','middle')
pts=[(0,-70),(.45,-70),(.8,-66),(1,-55),(1.16,-20),(1.34,35),(1.5,40),(1.68,15),(1.9,-25),(2.15,-60),(2.45,-80),(2.8,-82),(3.2,-77),(3.7,-71),(4.2,-70),(5,-70)]
# Shape-preserving cubic Hermite interpolation: no artificial stops at samples.
h=[pts[i+1][0]-pts[i][0] for i in range(len(pts)-1)]
d=[(pts[i+1][1]-pts[i][1])/h[i] for i in range(len(h))]
m=[0.0]*len(pts)
for i in range(1,len(pts)-1):
 if d[i-1]*d[i]>0:
  w1=2*h[i]+h[i-1];w2=h[i]+2*h[i-1]
  m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
arr=[]
for i in range(len(pts)-1):
 a,b=pts[i],pts[i+1]
 for j in range(20):
  u=j/20;v=(2*u**3-3*u**2+1)*a[1]+(u**3-2*u**2+u)*h[i]*m[i]+(-2*u**3+3*u**2)*b[1]+(u**3-u**2)*h[i]*m[i+1]
  arr.append((X(a[0]+u*h[i]),Y(v)))
arr.append((X(5),Y(-70)));f.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in arr),'line','style="stroke-width:4"')
f.text(160,315,'Na⁺ channels open','label');f.path(f'M355 325L{X(1.2):.0f} {Y(-5):.0f}','cause')
f.text(650,230,'Na⁺ channels inactivate;\nK⁺ channels open','label');f.path(f'M665 275L{X(1.8):.0f} {Y(-5):.0f}','cause')
f.text(845,Y(-55)-13,'Threshold ≈ −55','tiny');f.text(850,Y(-70)-10,'Rest ≈ −70','tiny')
f.text(650,430,'Afterhyperpolarization','small');f.path(f'M700 446L{X(2.8):.0f} {Y(-82)-8:.0f}','cause')
f.box(50,735,1100,66);f.text(72,775,'Refractory interval: firing is briefly unavailable, then harder to provoke.','small')
f.save()
# 21.3
f=Fig('chemical-synapse.svg','A chemical crossing, and a coincidence gate','21.3',1050,'Presynaptic calcium triggers vesicle fusion and glutamate release. Postsynaptic AMPA currents depolarize the membrane. NMDA activation requires glutamate, a co-agonist and relief of magnesium block. Clearance resets the junction.')
f.box(50,130,1100,820,'#fafafa');f.text(75,170,'Axon terminal','head');f.text(75,203,'Inside the sending neuron','small')
f.path('M75 400H1125','line','style="stroke-width:7"');f.text(78,440,'Synaptic cleft','label')
f.path('M75 560H1125','line','style="stroke-width:7"');f.text(75,913,'Inside the receiving dendrite','label')
f.path('M185 250H365','flow');f.text(185,240,'Arriving spike','small')
f.box(405,377,70,46,'white',0);f.text(440,288,'Voltage-gated\nCa²⁺ channel','small','middle');f.path('M440 455V330','flow');f.text(455,466,'Ca²⁺ enters','tiny')
for x,y in [(600,255),(700,275),(610,345)]:
 f.circle(x,y,34,'#e5e5e5')
 for dx,dy in [(-10,-8),(12,-5),(0,13)]:f.circle(x+dx,y+dy,3,'#333')
f.text(755,257,'Vesicles carry\nglutamate','small');f.path('M475 335H520V385H657','cause');f.text(755,320,'Ca²⁺ triggers fusion','tiny')
f.path('M650 400C650 350 730 350 730 400','line','style="stroke-width:4"');f.text(770,371,'SNAREs dock and fuse','small')
for x,y in [(665,430),(705,437),(635,476),(735,488),(600,518),(845,510)]:f.circle(x,y,5,'#333')
f.path('M665 448L490 535','cause');f.path('M735 500L800 538','cause')
f.box(440,538,75,44,'white',0);f.text(477,630,'AMPA','label','middle');f.path('M477 490V598','flow');f.text(180,655,'Net inward current;\nmembrane depolarizes','small');f.path('M520 683H752','cause')
f.box(775,538,80,44,'white',0);f.circle(815,560,13,'#777');f.text(815,631,'NMDA','label','middle');f.text(880,556,'Mg²⁺ block at rest','tiny')
f.text(790,682,'Depolarization\nrelieves the block','small')
f.box(145,735,455,123,'white');f.text(165,772,'For NMDA current:','label');f.text(165,806,'glutamate + glycine or D-serine','small');f.text(165,836,'+ suitable membrane voltage','small')
f.box(650,767,430,90,'white');f.text(670,801,'When available, Ca²⁺ entry','small');f.text(670,833,'can start plasticity pathways.','small')
f.path('M815 725V757','cause')
f.path('M610 475H180V508','flow');f.text(190,503,'Uptake by neurons / glia','tiny')
f.text(50,996,'Chemistry carries the message across the gap; the electrical spike does not jump it.','small')
f.save()
# 21.4
f=Fig('circuit-motifs.svg','Small circuits, changing populations','21.4',860,'Three motifs distinguish feedforward inhibition, feedback inhibition and recurrent excitation. An illustrative oscillating population signal below is different from a single-cell action potential.')
for x,title in [(40,'Feedforward inhibition'),(435,'Feedback inhibition'),(830,'Recurrent excitation')]:
 f.box(x,130,330,390);f.text(x+165,175,title,'label','middle')
# first input split
f.text(80,245,'Input','small');f.path('M145 240H310V414','flow');f.path('M145 240H205V320','flow');f.circle(205,350,27);f.text(205,358,'I','small','middle');f.tri(310,444);f.text(310,454,'E','small','middle');f.path('M224 372L286 426','inhibit');f.text(65,492,'Limits the response window','tiny')
# second E->I and IbarE
f.tri(525,335);f.text(525,344,'E','small','middle');f.circle(690,335,28);f.text(690,343,'I','small','middle');f.path('M554 325H657','flow');f.path('M690 365V415H525V370','inhibit');f.text(465,492,'Checks the driving population','tiny')
# 3 E triangle nodes
for x,y in [(995,265),(905,425),(1085,425)]:f.tri(x,y);f.text(x,y+9,'E','small','middle')
f.path('M1009 294L1067 393','flow');f.path('M1055 437H939','flow');f.path('M913 397L975 300','flow');f.text(860,492,'Can sustain an active pattern','tiny')
f.text(50,562,'E: excitatory neuron or group     I: inhibitory neuron     → excites     ⊣ inhibits','small')
f.box(40,595,1120,210);f.text(65,632,'Coordinated population activity','label');f.text(65,662,'A schematic rhythm, not one giant spike','small')
f.path('M65 747H1115','line','opacity="0.35"')
pts=[(65+i*1.05,747-33*math.sin(i/29)*(.7+.2*math.sin(i/87))) for i in range(1001)]
f.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts),'line','style="stroke-width:3"');f.text(1115,789,'Time →','tiny','end');f.save()
#21.5 anatomical orientation and distinct relational layer
f=Fig('brain-landmarks.svg','An organ of landmarks and loops','21.5',1540,'Simplified lateral and medial orientation views identify cortical landmarks. A separate block map names deeper structures without pretending they lie in one slice. Selected reciprocal relationships are illustrative, not a complete connectome. A layer inset permits superficial and deep cortical outputs.')
f.box(40,125,545,450);f.box(615,125,545,450)
f.text(60,166,'A · Outer surface','head');f.text(635,166,'B · Medial surface','head')
# lateral outline anteriorleft
f.a.append('<path d="M110 352C70 282 123 232 193 230C225 193 351 189 415 232C497 235 541 302 518 361C498 409 460 420 414 402C384 441 287 464 241 422C171 431 119 401 110 352Z" fill="#ddd" stroke="#444" stroke-width="2.5"/>')
f.path('M268 220C250 270 256 292 277 317M121 349C206 328 322 342 410 377M420 244L404 340','line','opacity=".65"')
f.text(76,216,'Front','tiny');f.text(468,216,'Back','tiny');f.text(123,294,'Frontal','small');f.text(310,278,'Parietal','small');f.text(435,331,'Occipital','tiny');f.text(265,399,'Temporal','small')
f.text(60,491,'Prefrontal: front of frontal cortex','small');f.text(60,524,'Insula: hidden within the lateral fold','small')
# medial simplified
f.a.append('<path d="M686 342C665 266 730 212 813 219C885 187 998 222 1058 279C1101 320 1100 376 1043 401L953 422L880 399L808 410L732 379Z" fill="#e5e5e5" stroke="#444" stroke-width="2.5"/>')
f.path('M752 336C737 258 887 239 967 303C986 321 989 346 970 368','line','style="stroke-width:15;stroke:#bbb"')
f.path('M774 342C757 287 877 277 933 312L952 343L906 351C860 326 807 325 774 342Z','line','style="fill:white;stroke-width:2"')
f.text(805,253,'Cingulate','small');f.text(793,386,'Corpus callosum','tiny');f.path('M850 364V333','line')
f.text(1000,458,'Retrosplenial','tiny','middle');f.path('M1000 430L969 365','line')
f.text(635,496,'Approximate orientation, not a scan.','small');f.text(635,529,'Many cognitive networks span both views.','small')
f.text(50,622,'C · Deeper structures in interacting circuits','head');f.text(50,654,'Arrangement below shows relationships, not anatomical positions.','small')
f.box(380,687,440,65,'#ddd');f.text(600,729,'Distributed cortical areas','label','middle')
for x,label,sub in [(50,'Thalamus','Cortex ↔ thalamus'),(440,'Basal ganglia','Action / learning loops'),(830,'Hippocampus','Events / places')]:
 f.box(x,803,320,105,'white');f.text(x+160,841,label,'label','middle');f.text(x+160,878,sub,'tiny','middle')
f.path('M410 733H210V795','cause','marker-start="url(#arrow)"');f.path('M600 755V795','cause','marker-start="url(#arrow)"');f.path('M790 733H990V795','cause','marker-start="url(#arrow)"')
for x,label,sub in [(50,'Amygdala','Significance / learning'),(440,'Hypothalamus','Bodily regulation'),(830,'Cerebellum','Prediction / correction')]:
 f.box(x,967,320,105,'white');f.text(x+160,1005,label,'label','middle');f.text(x+160,1042,sub,'tiny','middle')
f.text(50,1120,'Brainstem: arousal, breathing and autonomic regulation; links to body and cortex.','small')
f.text(50,1152,'Selected loops may use intermediate relays. Other connections are omitted.','tiny')
# inset cortex lower
f.box(40,1190,1120,300);f.text(65,1231,'D · Six-layer neocortex (schematic)','label')
for i in range(6):
 y=1255+i*32;f.box(445,y,240,32,['#eee','#ddd'][i%2],0);f.text(460,y+24,['I','II','III','IV','V','VI'][i],'tiny')
f.text(65,1363,'Many sensory inputs','small');f.path('M293 1373H434','flow')
f.path('M686 1320H790','flow');f.text(810,1328,'Superficial outputs','small');f.path('M686 1416H790','flow');f.text(810,1424,'Deep outputs','small')
f.text(65,1472,'Input and output patterns differ by region; layers are interconnected.','tiny');f.save()
#21.6
f=Fig('event-to-inference.svg','From an event to an inference','21.6',1160,'Schematic fast neural activity and slower vascular response have different time axes. Event timing convolved with an assumed response enters a model with nuisance variables. Contrasts and uncertainty require a defined comparison. Data splitting is separate from contrast estimation.')
f.box(40,130,540,385);f.box(620,130,540,385)
f.text(65,170,'Neural event','head');f.text(645,170,'BOLD response','head');f.text(65,204,'Illustrative brief population activity','tiny');f.text(645,204,'Illustrative vascular signal change','tiny')
f.path('M90 435H540M90 435V245');f.path('M670 435H1120M670 435V245')
pts=[(90+i*4.5,435-170*math.exp(-((i-40)/7)**2)) for i in range(101)];f.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts),'line','style="stroke-width:3"')
for t in [0,50,100]:f.text(90+t*4.5,465,str(t),'tiny','middle')
f.text(315,497,'Time (milliseconds)','small','middle')
pts=[]
for i in range(201):
 t=i/10;g=(t**5*math.exp(-t)/120)-(t**15*math.exp(-t)/math.factorial(15))/6;pts.append((670+t*22.5,435-g*900))
f.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts),'line','style="stroke-width:3"')
for t in [0,5,10,15,20]:f.text(670+t*22.5,465,str(t),'tiny','middle')
f.text(895,497,'Time (seconds)','small','middle');f.text(600,553,'Different clocks; no fixed amplitude conversion.','tiny','middle')
f.box(40,600,325,130);f.text(60,636,'Task timings','label');f.text(60,674,'Convolve with an assumed','small');f.text(60,704,'vascular response shape','small')
f.box(438,600,325,130);f.text(458,636,'Design matrix X','label');f.text(458,674,'Task columns + motion','small');f.text(458,704,'and physiology terms','small')
f.box(835,600,325,130);f.text(855,636,'Fit voxel time series','label');f.text(855,679,'y = Xβ + residual','label');f.path('M367 665H428','flow');f.path('M765 665H825','flow')
f.box(438,798,722,115,'#eee');f.text(458,837,'Contrast coefficients; estimate uncertainty','label');f.text(458,879,'A comparison, not a photograph of a thought.','small');f.path('M995 733V786','flow')
f.text(50,843,'Task design determines','small');f.text(50,874,'what can be compared.','small')
f.box(40,968,1120,142);f.text(60,1005,'Structural reference + motion correction / alignment → analysis','small');f.text(60,1048,'Decoding adds a separate test: predict held-out runs or people.','small');f.text(60,1085,'Keep that test outside fitting and model selection.','small');f.save()
print('Wrote',len(list(O.glob('*.svg'))),'SVGs')
